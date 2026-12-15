"""Liens calculés à partir des autres outils : le graphe propose les sources détectées (groupes, présences, projets…)
au lieu de faire ressaisir les liens. Seul, sans ces tables, rien n'est proposé.
Lancer un serveur à la racine du dépôt (python3 -m http.server PORT), puis : PORT=… python3 tests/test_passerelles.py"""
import os, json
from playwright.sync_api import sync_playwright
ok = ko = 0
def verifier(nom, cond):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom); ok += bool(cond); ko += (not cond)
def ouvrir(b, mock, erreurs):
    pg = b.new_page(viewport={'width': 1280, 'height': 860})
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    mockjs = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grist-mock.js')).read()
    pg.route('https://docs.getgrist.com/grist-plugin-api.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=mockjs))
    pg.goto(f'http://localhost:{os.environ.get("PORT", 8783)}/tests/hote.html')
    pg.evaluate('m => { window.MOCK = m; charger(); }', mock)
    return pg, pg.frame_locator('#w')
def reglages(pg, f):
    f.locator('.cl-barre .cl-onglets label', has_text='Réglages').click(); f.locator('.cl-sous label', has_text='Liens').click(); pg.wait_for_timeout(800)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    erreurs = []
    base = {'Personnes': {'colonnes': {'Nom': {'type': 'Text'}}, 'lignes': [{'id': 1, 'Nom': 'Camille'}, {'id': 2, 'Nom': 'Maxime'}, {'id': 3, 'Nom': 'Lou'}]}}
    m = {'tables': json.loads(json.dumps(base)), 'table': 'Personnes', 'utilisateur': {'email': 'a@b.fr', 'nom': 'A'}}
    pg, f = ouvrir(b, m, erreurs); pg.wait_for_timeout(1500)
    reglages(pg, f)
    verifier('seul : aucune source détectée', f.locator('[data-suggestion]').count() == 0)
    pg.close()
    t = json.loads(json.dumps(base))
    t['Groupes'] = {'colonnes': {'Nom': {'type': 'Text'}, 'Membres': {'type': 'RefList:Personnes'}}, 'lignes': [{'id': 1, 'Nom': 'Groupe A', 'Membres': ['L', 1, 2]}]}
    t['Presences'] = {'colonnes': {'Reunion': {'type': 'Ref:Reunions'}, 'Personne': {'type': 'Ref:Personnes'}, 'Presence': {'type': 'Choice'}},
                      'lignes': [{'id': 1, 'Reunion': 1, 'Personne': 2, 'Presence': 'Présent'}, {'id': 2, 'Reunion': 1, 'Personne': 3, 'Presence': 'Présent'}, {'id': 3, 'Reunion': 1, 'Personne': 1, 'Presence': 'Excusé'}]}
    t['Reunions'] = {'colonnes': {'Titre': {'type': 'Text'}}, 'lignes': [{'id': 1, 'Titre': 'Rencontre'}]}
    pg, f = ouvrir(b, dict(m, tables=t), erreurs); pg.wait_for_timeout(1500)
    reglages(pg, f)
    x = f.locator('body').inner_text()
    verifier('relié : groupes et présences proposés', f.locator('[data-suggestion]').count() == 2 and 'Même groupe' in x and 'Présents à une même rencontre' in x)
    f.locator('[data-suggestion]').first.click(); pg.wait_for_timeout(300)
    f.locator('[data-suggestion]').first.click(); pg.wait_for_timeout(300)
    verifier('sources ajoutées aux réglages, plus proposées', f.locator('[data-suggestion]').count() == 0)
    f.get_by_role('button', name='Enregistrer', exact=True).first.click(); pg.wait_for_timeout(1500)
    o = pg.evaluate('window.MOCK').get('options') or {}
    ps = o.get('participations', [])
    verifier('enregistré : deux participations, présence filtrée', len(ps) == 2 and any(p.get('table') == 'Presences' and p.get('condition', {}).get('valeur') == 'Présent' for p in ps))
    f.locator('.cl-barre .cl-onglets label', has_text='Aperçu').click(); pg.wait_for_timeout(1500)
    n = pg.evaluate("document.getElementById('w').contentWindow.document.body.innerText")
    verifier('aucune erreur JavaScript', not erreurs)
    if erreurs: print(erreurs)
    b.close()
print(f'\n{ok} réussis, {ko} échoués')
