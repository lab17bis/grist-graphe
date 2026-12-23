"""Tests de bout en bout du mode démonstration : python3 tests/test_graphe.py
Variables : CHROME (chemin du navigateur), URL (par défaut http://localhost:8783/)."""
import os, sys
from playwright.sync_api import sync_playwright
URL = os.environ.get('URL', 'http://localhost:8783/')
ok = ko = 0
def verifier(nom, cond):
    global ok, ko
    print(('OK   ' if cond else 'ÉCHEC ') + nom); ok += cond; ko += (not cond)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': 1280, 'height': 860}); erreurs = []
    pg.on('pageerror', lambda e: erreurs.append(str(e)))
    etat = lambda: pg.evaluate('ggEtat()')
    pg.goto(URL); pg.wait_for_selector('.gg-filtre'); pg.wait_for_timeout(300)
    e = etat()
    verifier('28 acteurs (10 structures, 18 personnes)', e['acteurs'] == 28)
    verifier('liens : 13 saisis, 20 rattachements, 45 participations communes', e['aretes'] == 78 and pg.locator('.gg-filtre').nth(1).locator('input').count() == 8)
    verifier('graphe dessiné', pg.locator('#gg-graphe canvas').count() >= 1)
    pg.locator('.gg-filtre label', has_text='Membres du même groupe').click()
    verifier('filtre par nature de lien', etat()['visibles'] == 33)
    pg.locator('.gg-filtre label', has_text='Personnes').click()
    verifier('filtre par catégorie d\'acteurs', etat()['visibles'] == 7)
    pg.locator('.gg-filtre label', has_text='Personnes').click()
    pg.locator('.gg-filtre label', has_text='Membres du même groupe').click()
    pg.fill('#gg-q', 'SIMON Lou'); pg.locator('form[data-form=trouver] button').click()
    verifier('trouver un acteur : fiche', pg.locator('#gg-fiche-titre').inner_text() == 'SIMON Lou' and 'Chargée de mission' in pg.locator('.gg-infos').inner_text())
    verifier('fiche : liens par nature', pg.locator('.gg-type-lien').count() >= 3)
    pg.locator('.gg-voisins button[data-acteur]', has_text='MOREAU Charlie').first.click()
    verifier('navigation vers un voisin', pg.locator('#gg-fiche-titre').inner_text() == 'MOREAU Charlie')
    # Ajouter un lien
    pg.locator('summary', has_text='Ajouter un lien').click()
    pg.fill('#gg-vers', 'Médiathèque K'); pg.select_option('#gg-type', 'Conseille'); pg.locator('form[data-form=lien] button').click()
    verifier('ajouter un lien', etat()['aretes'] == 79 and pg.locator('.gg-voisins li', has_text='Médiathèque K').count() == 1)
    # Modifier ce lien, sous le lien
    lien = pg.locator('.gg-voisins li', has_text='Médiathèque K'); lien.locator('[data-modifier-lien]').click()
    verifier('modifier un lien : formulaire prérempli, focus dedans', pg.locator('.gg-lien-edition [name=type]').input_value() == 'Conseille' and pg.evaluate("document.activeElement.name") == 'type')
    pg.locator('.gg-lien-edition [name=force]').select_option('3'); pg.locator('.gg-lien-edition [name=note]').fill('Depuis 2024'); pg.locator('.gg-lien-edition [type=submit]').click(); pg.wait_for_timeout(300)
    verifier('modifier un lien : précision enregistrée, même nombre de liens', 'Depuis 2024' in lien.inner_text() and etat()['aretes'] == 79 and pg.locator('.gg-lien-edition').count() == 0)
    # Adresse de la fiche : rechargement et bouton Retour
    verifier('adresse de la fiche', '#/graphe/acteur/' in pg.url)
    pg.locator('.gg-voisins li', has_text='Médiathèque K').locator('[data-supprimer-lien]').click()
    pg.locator('dialog [data-oui]').click()  # confirmation avant suppression
    verifier('supprimer un lien', etat()['aretes'] == 78)
    # Chemin
    pg.locator('summary', has_text='Trouver un chemin').click()
    pg.fill('#gg-vers-chemin', 'Tiers-lieu L'); pg.locator('form[data-form=chemin] button').click()
    n = etat()['chemin']
    verifier('chemin le plus court trouvé', n is not None and n >= 3 and pg.locator('.gg-chemin li').count() == n)
    # Positions
    pg.locator('label[for=gg-v-positions]').click(); pg.wait_for_timeout(300)
    verifier('vue positions', '19 acteurs positionnés' in pg.locator('#gg-info').inner_text())
    pg.locator('#gg-panneau [data-action=retour]').click(); pg.fill('#gg-q', 'ROUX Inès'); pg.locator('form[data-form=trouver] button').click()
    pg.select_option('#gg-n-Influence', '4'); pg.select_option('#gg-n-Interet', '2')
    verifier('positionner un acteur', '20 acteurs positionnés' in pg.locator('#gg-info').inner_text())
    # Liste
    pg.locator('label[for=gg-v-liste]').click()
    verifier('vue liste : tableaux des acteurs et des liens', pg.locator('#gg-liste table').count() == 2 and pg.locator('#gg-liste tbody tr').count() == 28 + 78)
    pg.locator('label[for=gg-v-graphe]').click()
    # Analyse du réseau : communautés, mise en avant, taille, mouvement
    if pg.locator('#gg-panneau [data-action=retour]').count(): pg.locator('#gg-panneau [data-action=retour]').click()
    # Groupes non entourés : la disposition en mouvement, comme avant (les groupes entourés ont leur propre test).
    pg.evaluate('ggEtat().options.contours = false')
    pg.select_option('#gg-regrouper', 'communautes')
    e = etat()
    verifier('regrouper par proximité : communautés détectées', e['regroupement'] == 'communautes' and len(e['groupes']) >= 3 and pg.locator('[data-groupe]').count() == len(e['groupes']) and 'Autour de' in pg.locator('.gg-groupes').inner_text())
    verifier('regrouper : les acteurs se déplacent puis se figent', e['mouvement'] == 'temporaire')
    pg.wait_for_function("ggEtat().mouvement === 'non'", timeout=20000)
    verifier('disposition stable annoncée', 'stable' in pg.inner_text('#gg-statut'))
    pg.locator('[data-groupe]').nth(1).click()
    verifier('mettre un groupe en avant', etat()['exergue'] is not None and pg.locator('[data-groupe]').nth(1).get_attribute('aria-pressed') == 'true')
    pg.locator('[data-groupe]').nth(1).click()
    verifier('retirer la mise en avant', etat()['exergue'] is None)
    pg.select_option('#gg-taille', 'passerelle')
    verifier('taille selon le rôle de passerelle', pg.locator('#gg-taille').input_value() == 'passerelle')
    pg.locator('label[for=gg-v-liste]').click()
    verifier('liste : colonne Groupe quand on regroupe', pg.locator('#gg-liste th', has_text='Groupe').count() == 1)
    pg.locator('label[for=gg-v-graphe]').click()
    pg.click('#gg-animer')
    verifier('animer : bouton enfoncé', pg.get_attribute('#gg-animer', 'aria-pressed') == 'true' and pg.inner_text('#gg-animer') == 'Figer')
    pg.wait_for_function("document.getElementById('gg-statut').textContent.indexOf('stable') >= 0", timeout=45000)
    # L'acteur visé peut tomber sous le bas de la fenêtre (disposition aléatoire) : on fait défiler la page jusqu'à lui.
    def viser(ident):
        x, y = pg.evaluate("i => ggPixel(i)", ident)
        if y > 820 or y < 80:
            # Fait défiler le conteneur qui défile vraiment (la page, ou un ancêtre du graphe).
            pg.evaluate("""d => { var e = document.getElementById('gg-graphe');
              while (e && !(e.scrollHeight > e.clientHeight && /(auto|scroll)/.test(getComputedStyle(e).overflowY))) e = e.parentElement;
              (e || document.scrollingElement).scrollBy(0, d); }""", y - 430); pg.wait_for_timeout(300)
            x, y = pg.evaluate("i => ggPixel(i)", ident)
        return x, y
    avant = etat()['positions']; x, y = viser('Personnes:1')
    pg.mouse.move(x, y); pg.mouse.down()
    for i in range(10): pg.mouse.move(x - 15 * i, y + 8 * i)
    pg.mouse.up(); pg.wait_for_timeout(2000)
    apres = etat()['positions']
    autres = [k for k in avant if k in apres and not k.startswith('__') and k != 'Personnes:1' and abs(avant[k][0] - apres[k][0]) + abs(avant[k][1] - apres[k][1]) > 1]
    verifier('en mouvement : déplacer un acteur fait bouger les autres', len(autres) >= 5)
    pg.click('#gg-animer'); pg.wait_for_function("ggEtat().mouvement === 'non'"); pg.wait_for_timeout(1000)
    avant = etat()['positions']; x, y = viser('Structures:1')
    pg.mouse.move(x, y); pg.mouse.down()
    for i in range(8): pg.mouse.move(x + 10 * i, y)
    pg.mouse.up(); pg.wait_for_timeout(500)
    apres = etat()['positions']
    bouges = [k for k in avant if k in apres and not k.startswith('__') and abs(avant[k][0] - apres[k][0]) + abs(avant[k][1] - apres[k][1]) > 1]
    verifier('figé : seul l\'acteur déplacé bouge, et garde sa place', etat()['mouvement'] == 'non' and bouges == ['Structures:1'])
    pg.select_option('#gg-regrouper', ''); pg.wait_for_function("ggEtat().mouvement === 'non'", timeout=20000)
    verifier('sans regroupement : plus de groupes', etat()['regroupement'] == '' and pg.locator('[data-groupe]').count() == 0)
    # Aperçu réel : le graphe lui-même, avec le brouillon non enregistré
    pg.locator('.cl-onglets button', has_text='Réglages').click(); pg.locator('.cl-sous button', has_text='Affichage').click(); pg.wait_for_selector('#gg-reglages-titre', state='attached')
    pg.select_option('#rg-couleur', 'type')
    pg.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Aperçu').click(); pg.wait_for_timeout(1200)
    verifier('aperçu réel : le graphe est dans le cadre de l\'aperçu', pg.locator('.cl-apercu .gg-cadre').count() == 1 and pg.locator('.cl-apercu #gg-graphe canvas').count() >= 1)
    verifier('aperçu réel : les réglages non enregistrés s\'appliquent', etat()['options']['couleurPar'] == 'type')
    pg.locator('.cl-barre button:not([data-cl-enregistrer]), .cl-sous button', has_text='Réglages').click(); pg.wait_for_timeout(1200)
    verifier('aperçu quitté : graphe revenu dans son onglet, réglages enregistrés rétablis', pg.locator('.cl-apercu .gg-cadre').count() == 0 and etat()['options']['couleurPar'] != 'type')
    pg.locator('.cl-onglets button', has_text='Aperçu').click(); pg.wait_for_timeout(500)
    pg.locator('.cl-onglets button', has_text='Réglages').click(); pg.locator('.cl-sous button', has_text='Affichage').click(); pg.wait_for_selector('#rg-regrouper', state='attached')
    verifier('réglage : regroupement à l\'ouverture', pg.locator('#rg-regrouper option').count() == 4 and pg.locator('#rg-taille option').count() == 3)
    pg.locator('.cl-onglets button', has_text='Aperçu').click(); pg.wait_for_timeout(500)
    # Réglages
    pg.locator('.cl-onglets button', has_text='Réglages').click(); pg.locator('.cl-sous button', has_text='Affichage').click(); pg.wait_for_selector('#gg-reglages-titre', state='attached')
    pg.select_option('#rg-couleur', 'type'); pg.select_option('#rg-taille', 'influence')
    pg.locator('.cl-sous button', has_text='Liens').click(); pg.get_by_role('button', name='Retirer').click()
    pg.get_by_role('button', name='Enregistrer').click(); pg.wait_for_timeout(500)
    pg.locator('.cl-onglets button', has_text='Aperçu').click(); pg.wait_for_timeout(900)
    if pg.locator('#gg-panneau [data-action=retour]').count(): pg.locator('#gg-panneau [data-action=retour]').click()
    verifier('réglages : couleur par type, sans participation', etat()['options']['couleurPar'] == 'type' and etat()['aretes'] == 33 and pg.locator('.gg-legende-types li').count() >= 5)
    pg.screenshot(path='/tmp/graphe-type.png')
    pg.set_viewport_size({'width': 400, 'height': 800}); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/graphe-mobile.png', full_page=True)
    verifier('aucune erreur JavaScript', not erreurs)
    if erreurs: print(erreurs)
    b.close()
print(f'{ok} réussis, {ko} échoués'); sys.exit(1 if ko else 0)
