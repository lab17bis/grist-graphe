"""Groupes entourés et nommés, cercles autour d'un acteur, matrice, réseau dans le temps.
PORT=… python3 tests/test_groupes_cercles_matrice.py"""
import os, json
from playwright.sync_api import sync_playwright
ok = ko = 0
def verifier(nom, cond, detail=''):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom + ('' if cond else ' — ' + str(detail))); ok += bool(cond); ko += (not cond)
ICI = os.path.dirname(os.path.abspath(__file__))
U = f'http://localhost:{os.environ.get("PORT", 8783)}/'
GRAPHE = "echarts.getInstanceByDom(document.getElementById('gg-graphe'))"
SERIES = "() => " + GRAPHE + ".getOption().series.map(s => (s.data || []).map(d => ({id: d.id, nom: d.name, x: d.x, y: d.y, t: d.symbolSize})))"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1300, 'height': 1000}); erreurs = []
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    pg.goto(U + 'index.html'); pg.wait_for_selector('#gg-regrouper'); pg.wait_for_timeout(1500)
    verifier('sans regroupement : graphe d\'origine, une seule série', len(pg.evaluate(SERIES)) == 1)

    # Groupes entourés
    pg.select_option('#gg-regrouper', 'communautes'); pg.wait_for_timeout(700)
    s = pg.evaluate(SERIES); ronds = [d for d in s[0] if d['id'].startswith('__e:')]; noeuds = {d['id']: d for d in s[1]}
    tags = pg.locator('[data-groupe]')
    verifier('un cercle par groupe', len(ronds) == tags.count() and len(ronds) >= 3, len(ronds))
    chevauche = [(a['nom'], c['nom']) for i, a in enumerate(ronds) for c in ronds[i + 1:] if ((a['x'] - c['x']) ** 2 + (a['y'] - c['y']) ** 2) ** .5 < (a['t'] + c['t']) / 2 - 1]
    verifier('les cercles ne se chevauchent pas', not chevauche, chevauche)
    dim = pg.evaluate("() => { const e = document.getElementById('gg-graphe'); return [e.clientWidth, e.clientHeight]; }")
    verifier('tout tient dans la zone', all(r['x'] - r['t'] / 2 >= -1 and r['x'] + r['t'] / 2 <= dim[0] + 1 and r['y'] - r['t'] / 2 >= 0 and r['y'] + r['t'] / 2 <= dim[1] + 1 for r in ronds), dim)
    dedans = sum(1 for d in s[1] if not d['id'].startswith('__') and any(((d['x'] - r['x']) ** 2 + (d['y'] - r['y']) ** 2) ** .5 <= r['t'] / 2 for r in ronds))
    verifier('chaque acteur est dans un cercle', dedans == len([d for d in s[1] if not d['id'].startswith('__')]), dedans)
    tags.first.click(); pg.wait_for_timeout(300)
    pg.fill('#gg-nom-groupe', 'Direction <b>et</b> pilotage'); pg.locator('[data-form=nom-groupe] button').click(); pg.wait_for_timeout(500)
    verifier('groupe nommé, texte non interprété', 'Direction <b>et</b> pilotage' in tags.first.inner_text())
    pg.locator('[data-groupe]').first.click(); pg.wait_for_timeout(200)
    pg.locator('[data-cat]').first.evaluate('e => e.click()'); pg.wait_for_timeout(400)
    pg.locator('[data-cat]').first.evaluate('e => e.click()'); pg.wait_for_timeout(400)
    verifier('le nom revient avec son groupe', 'Direction <b>et</b> pilotage' in pg.locator('.gg-groupes').inner_text(), pg.locator('.gg-groupes').inner_text())
    # Déplacer un acteur dans son groupe : il garde sa place, les autres ne bougent pas.
    avant = {d['id']: (d['x'], d['y']) for d in pg.evaluate(SERIES)[1]}; ida = next(k for k in avant if k.startswith('Personnes:'))
    c0 = pg.locator('#gg-graphe').bounding_box(); x, y = c0['x'] + avant[ida][0], c0['y'] + avant[ida][1]
    pg.mouse.move(x, y); pg.mouse.down(); pg.mouse.move(x + 8, y + 4); pg.mouse.move(x + 16, y + 9); pg.mouse.up(); pg.wait_for_timeout(300)
    pg.select_option('#gg-taille', 'passerelle'); pg.wait_for_timeout(300); pg.select_option('#gg-taille', 'liens'); pg.wait_for_timeout(400)
    apres = {d['id']: (d['x'], d['y']) for d in pg.evaluate(SERIES)[1]}
    bouges = [k for k in avant if abs(avant[k][0] - apres[k][0]) + abs(avant[k][1] - apres[k][1]) > 1]
    verifier('un acteur déplacé garde sa place, les autres ne bougent pas', bouges == [ida], bouges)
    if pg.locator('#gg-panneau [data-action=retour]').count(): pg.locator('#gg-panneau [data-action=retour]').click()
    pg.locator('#gg-animer').click(); pg.wait_for_timeout(900)
    verifier('Animer : la disposition en force revient', len(pg.evaluate(SERIES)) == 1)
    pg.locator('#gg-animer').click(); pg.wait_for_timeout(600)
    verifier('Figer : les groupes sont de nouveau entourés', len(pg.evaluate(SERIES)) == 2)

    # Cercles
    pg.select_option('#gg-regrouper', ''); pg.wait_for_timeout(300)
    pg.goto(U + 'index.html#/cercles/acteur/Structures:3'); pg.reload(); pg.wait_for_selector('.gg-cercles'); pg.wait_for_timeout(600)
    attendu = pg.evaluate("""async () => { const d = await fetch('exemples/demo.json').then(r => r.json()); return d.tables.Structures.lignes.find(l => l.id === 3).Nom; }""")
    phrase = pg.locator('.gg-cercles p').inner_text()
    n1 = int(phrase.split(' : ')[1].split(' ')[0]); direct = pg.locator('.gg-voisins li [data-acteur]').evaluate_all('l => new Set(l.map(x => x.getAttribute("data-acteur"))).size')
    verifier('adresse directe, phrase exacte sur les contacts directs', phrase.startswith(attendu) and n1 == direct, (phrase, direct))
    s = pg.evaluate(SERIES); verifier('anneaux dessinés sous les acteurs', len([d for d in s[0] if d['id'].startswith('__c') and not d['id'].startswith('__coin')]) >= 2)
    pg.locator('.gg-cercles [data-action=quitter-cercles]').click(); pg.wait_for_timeout(400)
    verifier('retour au graphe, fiche gardée', pg.locator('.gg-cercles').count() == 0 and pg.locator('#gg-fiche-titre').count() == 1)

    # Matrice
    pg.locator('label[for=gg-v-matrice]').click(); pg.wait_for_timeout(400)
    m = pg.evaluate("() => Array.from(document.querySelectorAll('.gg-matrice tbody tr')).map(r => Array.from(r.querySelectorAll('td')).map(c => c.textContent))")
    verifier('matrice carrée, 25 acteurs au plus, symétrique', len(m) <= 25 and all(len(l) == len(m) for l in m) and all(m[i][j] == m[j][i] for i in range(len(m)) for j in range(len(m))))
    verifier('en-têtes de lignes et de colonnes déclarés', pg.locator('.gg-matrice th[scope=row]').count() == len(m) and pg.locator('.gg-matrice th[scope=col]').count() == len(m))
    relies = sum(1 for i in range(len(m)) for j in range(i + 1, len(m)) if m[i][j]); verifier('nombre de relations annoncé exact', pg.locator('.gg-matrice-vue p').first.inner_text().startswith(str(relies) + ' relation'))
    pg.locator('.gg-matrice tbody th button').first.click(); pg.wait_for_timeout(300)
    verifier('un nom ouvre la fiche', pg.locator('#gg-fiche-titre').is_visible())

    # Dans le temps
    pg.locator('label[for=gg-v-graphe]').click(); pg.locator('#gg-panneau [data-action=retour]').click(); pg.wait_for_timeout(300)
    total = int(pg.locator('#gg-panneau > .gg-compte').inner_text().split('·')[1].split()[0])
    pg.locator('[data-temps=ouvrir]').click(); pg.wait_for_timeout(500)
    def bilan(): return pg.locator('#gg-temps-bilan').inner_text()
    def mettre(a, mo): pg.locator('#gg-date').evaluate('(e, v) => { e.value = v; e.dispatchEvent(new Event("input", {bubbles: true})); }', a * 12 + mo - 1); pg.wait_for_timeout(300)
    mettre(2023, 9); debut = int(bilan().split()[0])
    mettre(2026, 6); juin = bilan()
    verifier('moins de liens au début qu\'à la fin', debut < int(juin.split()[0]), (debut, juin))
    mettre(2026, 7); verifier('lien terminé : retiré des actifs, compté comme terminé', '2 terminés' in bilan() or '1 terminé' in bilan(), bilan())
    pg.locator('[data-temps=derouler]').click(); pg.wait_for_timeout(1700); d1 = pg.locator('#gg-date-texte').inner_text(); pg.locator('[data-temps=derouler]').click(); pg.wait_for_timeout(1000)
    verifier('Dérouler avance, Arrêter arrête', d1.lower() != 'juillet 2026' and pg.locator('#gg-date-texte').inner_text() == d1, d1)
    pg.locator('[data-temps=fermer]').click(); pg.wait_for_timeout(300)
    verifier('« Voir tous les liens » rend le graphe d\'origine', int(pg.locator('#gg-panneau > .gg-compte').inner_text().split('·')[1].split()[0]) == total)
    verifier('aucune erreur JavaScript', not erreurs, erreurs)
    pg.close()

    # Ancienne table de liens, sans dates : rien ne change, les colonnes sont proposées dans les réglages.
    mock = {'tables': {'Structures': {'colonnes': {'Nom': {'type': 'Text'}}, 'lignes': [{'id': 1, 'Nom': 'A'}, {'id': 2, 'Nom': 'B'}, {'id': 3, 'Nom': 'C'}]},
                       'Liens': {'colonnes': {'De': {'type': 'Text'}, 'Vers': {'type': 'Text'}, 'Type': {'type': 'Text'}, 'Force': {'type': 'Int'}, 'Sens': {'type': 'Text'}, 'Note': {'type': 'Text'}}, 'lignes': [{'id': 1, 'De': 'A', 'Vers': 'B', 'Type': 'Finance', 'Force': 2, 'Sens': 'Réciproque', 'Note': ''}]}},
            'table': 'Structures', 'utilisateur': {'email': 'a@exemple.fr', 'nom': 'A'}}
    pg = b.new_page(viewport={'width': 1300, 'height': 1000}); erreurs = []
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    pg.route('**/grist-plugin-api.js', lambda r: r.fulfill(status=200, content_type='application/javascript', body=open(os.path.join(ICI, 'grist-mock.js')).read()))
    pg.goto(U + 'tests/hote.html'); pg.evaluate("([m, u]) => { window.MOCK = m; document.getElementById('w').src = u; }", [mock, '../index.html']); pg.wait_for_timeout(2500)
    f = pg.frames[1]
    verifier('liens sans date : pas de barre du temps', f.locator('#gg-temps').is_hidden())
    f.locator('.cl-barre button, .cl-barre label', has_text='Réglages').first.click(); pg.wait_for_timeout(300)
    f.locator('.cl-sous button', has_text='Liens').first.click(); pg.wait_for_timeout(300)
    f.locator('[data-action=ajouter-dates]').click(); pg.wait_for_timeout(700)
    cols = pg.evaluate('Object.keys(MOCK.tables.Liens.colonnes)')
    verifier('colonnes Debut et Fin ajoutées à la demande, les autres gardées', cols[:6] == ['De', 'Vers', 'Type', 'Force', 'Sens', 'Note'] and set(cols[6:]) == {'Debut', 'Fin'}, cols)
    verifier('aucune erreur JavaScript (dans Grist)', not erreurs, erreurs)
    b.close()
print(f'\n{ok} réussis, {ko} échecs')
raise SystemExit(1 if ko else 0)
