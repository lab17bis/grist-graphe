# Journal des modifications

Les adresses `/v1/` ne changent pas : chaque version ajoute ou corrige, sans retirer ce qui existe.

## Version 2, 2026-12-23

- Version 2 : une nouvelle adresse, `v2/`. La version 1 reste en service, inchangée. Pour changer, remplacez `v1` par `v2` dans l'adresse du widget ; tables et réglages sont repris tels quels.
- Groupes entourés : chaque groupe a un contour et un nom, modifiable.
- Cercles de proximité : un acteur au centre, les autres du plus proche au plus éloigné.
- Matrice : qui est relié à qui, en tableau ; se lit et s'imprime sans la carte.
- Dans le temps : un curseur montre les liens d'une date, si les colonnes `Debut` et `Fin` existent (facultatives, ajoutées à la demande).
- Bandeau de chiffres harmonisé dans tous les widgets : même présentation, mêmes repères au téléphone et en thème sombre.

## 2026-12-23

- Recherche d'un acteur : le bouton reste en face du champ quand un message d'erreur s'affiche.
- Tableau plus large que l'écran : il défile aussi au clavier dans Safari.
- Modifier un lien existant (nature, force, sens, précision) sans le supprimer.
- Chaque écran a son adresse : le bouton Retour du navigateur fonctionne et une page se partage par son lien (hors de Grist ; dans Grist, l'adresse visible reste celle du document).
- Un champ obligatoire vide ou mal rempli est signalé sous le champ, et le curseur s'y place.
- Clavier et lecteurs d'écran : à chaque changement d'écran, le titre reçoit le focus ; il est repris dans le titre de l'onglet du navigateur. Seuls les messages courts sont annoncés, pas la page entière.
- Thème clair, sombre ou automatique : un seul choix dans le pied de page, commun à tous les widgets.
- Bouton « Exporter », le même dans tous les widgets : tableau (CSV), image, impression ou PDF, copie. Les fichiers sont fabriqués dans le navigateur, avec les filtres en cours.
- Pied de page : liens obligatoires (mentions légales, données personnelles, cookies) et déclaration d'accessibilité à renseigner dans « En-tête et pied » ; la déclaration suit le modèle officiel et s'affiche depuis la mention du pied de page. L'onglet Publication signale ce qui manque pour une page publique.
- Volets dépliants : présentation de l'accordéon du DSFR.
- Choix de la vue : contrôle segmenté du DSFR.
- Éditeur : la barre et ses rubriques suivent le DSFR (navigation principale, puis onglets posés sur le panneau) ; « Enregistrer » est centré dans sa ligne ; sur un écran étroit, la navigation passe dessous et défile.
- Vue Liste : toutes les colonnes sont visibles sur ordinateur.
- Supprimer un lien demande une confirmation.

## 2026-12-22 (corrections issues de l'audit)
- Réglages : fermer ou recharger la page avec des réglages non enregistrés demande une confirmation. (Changer de page dans Grist retire le widget sans prévenir : aucun widget ne peut l'empêcher.)
- Accessibilité des réglages : la rubrique ouverte est annoncée comme titre et comme zone principale de la page.
- Téléphone : les sous-rubriques des réglages s'affichent sous les onglets, et non plus au-dessus ; plus de débordement en largeur.
- Pages publiques : un bandeau prévient quand le document affiché est hébergé sur un serveur qui n'est pas reconnu comme un serveur de l'administration (`commun/instances.js`). Rien n'est bloqué. Copie hébergée ailleurs : ajoutez votre serveur à la liste.
- Politique de sécurité : jsDelivr n'est plus autorisé.
- Publication : contrôle rapide des pages (`tests/test_fumee.py`), étiquette à chaque version stable (`outils/publier-version.sh`) et retour arrière (`outils/revenir-version.sh`).

## 2026-12-18 (détail du compteur de visites)
- `commun/configuration.js` recopié (option facultative `detail` de l'onglet Statistiques, sans effet sur cet outil).
- Compteur de visites : `commun/visites.js` recopié (nouvel appel facultatif `VisitesLab.evenement()` pour compter une action sur un élément ; colonnes `Action` et `Element` de la table `Visites`, ajoutées par le bouton *Activer le suivi détaillé* de l'onglet Statistiques ; un document sans ces colonnes continue de fonctionner tel quel). Cet outil ne compte aucun élément : rien ne change pour lui ; la case du détail se règle dans l'onglet Statistiques quand il en a un.

## 2026-12-15 (Correctif éditeur de page)
- Éditeur de page (bloc-marque, boutons, pied) : un clic sur un bouton n'est plus perdu quand un champ de saisie d'image vient de perdre le focus

## 2026-12-15 (réglages en sous-onglets)
- Réglages répartis en sous-onglets pour trouver la bonne rubrique plus vite. *Général* regroupe l'essentiel et le réglage *Document de démonstration* ; les autres sous-onglets portent chacun une famille de réglages. Aucun réglage n'est retiré ni renommé : les documents existants gardent leurs valeurs.

## 2026-12-15 (bloc-marque par défaut)
- Bloc-marque « République française » affiché par défaut dès l'installation (en-tête et pied de page). Il se modifie ou se retire dans *En-tête et pied*. Un bloc-marque déjà vidé volontairement reste vide.

## 2026-12-09 (espacement et débordements)
- Mise en page : correction d'un défaut qui collait ou faisait chevaucher les champs, cases à cocher et boutons. Dans un volet repliable (`<details>`), Chrome récent faisait déborder chaque champ de 2 rem sur son voisin ; les champs gardent maintenant leur largeur. Les cases à cocher qui se suivent, un champ suivi d'un bouton et les grilles de champs ont un espacement régulier (fichier partagé `commun/espacement.css`).
- Écrans étroits (520 px et moins) : plus de défilement horizontal de la page ; les onglets de la barre passent sur leur propre ligne et défilent, les tableaux défilent dans leur cadre.
- Graphe : espace entre les réglages de table et le bouton Retirer.


## 2026-12-03 (statistiques de visite)
- Onglet *Statistiques* dans l'éditeur : visites des pages du document (pages publiques et vues dans Grist) par jour ou par mois, par heure et par page. Compteur commun à tous les widgets (`commun/visites.js`) : une table `Visites` et un formulaire publié (droit d'ajout seul), créés d'un clic ; rien qui identifie une personne (ni adresse, ni cookie) ; robots déclarés, navigateurs pilotés et pages restées moins de 3 secondes sans action non comptés. Facultatif : sans mise en route, rien ne change. Le formulaire technique créé porte un titre explicite (« Compteur de visites », à ne pas remplir).

## 2026-12-02 (passerelles entre outils)
- Réglages : sources de liens détectées dans le document (membres d'un même groupe, présents à une même rencontre, équipe ou porteurs d'un même projet, participants d'une même réunion), ajoutées d'un clic.
- README : coquille corrigée dans « Données partagées ».

## 2026-11-28 (statut de l'éditeur)
- Barre de l'éditeur : le statut affiche « Non enregistré » (au lieu de « Modifications non enregistrées »), plus court ; la barre ne passe plus sur deux lignes sur un écran étroit.

## 2026-11-28 (hauteur de la zone du graphe)
- Correction : dans l'éditeur (Aperçu), la zone du graphe s'allongeait jusqu'au bas du panneau de gauche ; le graphe, centré dans cette zone, apparaissait très bas et le haut semblait vide. La zone tient maintenant dans l'écran et le panneau de gauche défile.

## 2026-11-28 (organigramme)
- Nouvelle vue **Organigramme**, à côté de Graphe, Positions et Liste : l'arbre de l'organisation, construit depuis les références entre tables d'acteurs (personne sous sa structure, structure sous sa structure mère). Les personnes d'une même structure s'empilent en colonne ; un clic ouvre la fiche.
- Réglages › Organigramme : vue à l'ouverture (le graphe reste la vue par défaut), sens (de haut en bas ou de gauche à droite), autres liens en pointillé (non par défaut).
- Les boutons Animer et Réorganiser sont bien masqués hors de la vue Graphe (l'attribut hidden ne suffisait pas avec les boutons DSFR).
- Rattachement : d'abord une colonne `Parent`, puis une référence vers une autre table (la structure d'une personne) ; la colonne `Fusionne_dans` de l'annuaire (doublons fusionnés) est ignorée.
- Nouveau test `tests/test_organigramme.py` (démonstration et Grist simulé) ; test du graphe fiabilisé (acteur visé hors de la fenêtre, stabilisation plus longue).

## 2026-11-27 (accès au document)
- Barre de l'éditeur : le nom du widget et son statut restent sur une ligne ; la barre ne change plus de hauteur quand le statut passe à « non enregistré ».
- Dans Grist, quand le widget ne peut pas lire le document (accès complet non accordé, ou compte sans droit de lecture), un message le dit et indique quoi faire, au lieu d'un outil vide ou d'un écran d'installation. Contrôle commun, dans `commun/barre.js`.

## 2026-11-27 (barre commune de l'éditeur)
- Barre commune à tous les widgets (fichier partagé `commun/barre.js` et `commun/barre.css`) : nom du widget et statut à gauche, onglets Réglages, En-tête et pied, Aperçu, Publication au centre, Enregistrer à droite ; barre collante en haut de l'écran.
- L'outil n'a plus d'onglet à son nom : il s'utilise dans l'Aperçu, ouvert par défaut, avec l'en-tête et le pied de page (affichés une seule fois). Les rubriques propres à l'outil sont des sous-onglets de Réglages quand il y en a plusieurs.
- Liens et boutons « Réglages » ou « Configurer » de l'outil masqués : la barre suffit.
- Même lien, deux affichages : chaque vue Grist choisit, dans Publication, l'éditeur du widget ou la page d'usage (l'outil avec son en-tête et son pied, sans barre, avec un lien « Éditer le widget »). Le choix est une option de la vue Grist ; par défaut, l'éditeur s'affiche comme avant.
- Affichage de la vue : après « Appliquer à cette vue », un texte rappelle de cliquer sur Enregistrer en haut de la vue Grist pour garder le choix (vérifié dans Grist).

## 2026-11-27 (adresse refusée)
- Publication : une adresse de page contenant l'identifiant long du document est refusée avec un message qui explique quoi copier (Grist ignore la page dans ce cas).

## 2026-11-27 (barre stable)
- Barre de réglages : la place du bouton Enregistrer est réservée sur l'onglet de la vue, la barre ne saute plus d'un onglet à l'autre.

## 2026-11-27 (publication réservée)

### Ajouté

- Onglet Publication : section « Lien réservé aux personnes invitées » (collez l'adresse de la page Grist, le lien plein écran se construit, au choix en consultation seule ou avec saisie) et rappel de la différence entre page publique et lien réservé.

## 2026-11-27 (cohérence de la barre de réglages)

### Corrigé

- Le bouton Enregistrer est aligné sur la barre d'onglets, les onglets sont centrés et la pastille « Enregistré / Non enregistré » reste visible sur toutes les pages.

## 2026-11-26 (tables déjà présentes dans le document)

### Ajouté
- Le panneau signale ce qui empêche de lire les données : table d'acteurs absente, colonne du nom introuvable, table des liens sans colonnes `De` et `Vers`, liens ignorés parce que leur acteur ne correspond à aucun acteur affiché.

## 2026-11-26 (style commun de configuration)

### Corrigé
- Configuration : sur l'onglet de l'outil, le style commun masquait par erreur tout champ dont l'identifiant finit par « -etat » (dans grist-projet : le filtre « État » de la banque et la liste « État » du formulaire de projet). Seul le badge « Enregistré » de la barre est maintenant masqué. Rien à refaire : rechargez la page.

## 2026-11-25 (mention de conception)

### Ajouté
- Mention discrète en pied de page, sur l'outil comme sur ses pages publiques : « Widget conçu par le Lab 17 bis, le laboratoire d'innovation publique de l'académie de Reims ».

## 2026-11-25 (graphe en mouvement et analyse du réseau)

### Ajouté
- Bouton « Animer » au-dessus du graphe : les acteurs se placent sous vos yeux, les liens se tendent puis se stabilisent ; le mouvement s'arrête seul quand plus rien ne bouge. En mouvement, déplacer un acteur fait réagir les autres. « Figer » garde la disposition obtenue.
- Panneau « Analyse du réseau » :
  - « Regrouper les acteurs » : par proximité (communautés détectées automatiquement, méthode de Louvain pondérée par la force des liens), selon la table ou selon le type. Les acteurs d'un même groupe se rassemblent et prennent la couleur du groupe ; les liens entre groupes s'allongent.
  - Chaque groupe peut être mis en avant d'un clic : il vient au centre, se resserre, et les autres acteurs s'écartent et s'estompent.
  - « Taille des acteurs » : selon le nombre de liens, le rôle de passerelle (acteurs par qui passent beaucoup de chemins entre les autres) ou l'influence.
- Vue Liste : colonne « Groupe » quand un regroupement est choisi.
- Réglages : « Regroupement à l'ouverture » et taille « selon le rôle de passerelle ». Chaque personne peut changer ces choix pour elle-même dans le panneau, sans toucher aux réglages enregistrés.

### Amélioré
- Un acteur déplacé à la main garde sa place.
- La disposition tient compte de la force des liens : un lien fort rapproche davantage.

### Accessibilité
- Si l'appareil demande moins d'animations (réglage « réduire les animations »), la disposition est calculée d'un coup, sans mouvement. L'état du mouvement est annoncé aux lecteurs d'écran.

## 2026-11-25 (aperçu réel)

### Amélioré
- Onglet « Aperçu » de la configuration : il montre maintenant le graphe elle-même, entre l'en-tête et le pied de page, au lieu d'un exemple fixe. Les réglages en cours de saisie, même non enregistrés, s'appliquent le temps de l'aperçu ; en quittant l'onglet, l'outil revient à ses réglages enregistrés.
- Dans l'aperçu, l'outil est réellement actif : ce que vous y faites s'applique au document. Un message le rappelle.

## 2026-11-25 (audit de sécurité)

### Sécurité
- Les liens venant des données ou des réglages sont vérifiés par le navigateur lui-même : une adresse déguisée (« java⇥script: » avec tabulation, retour à la ligne ou caractère de contrôle) n'est plus acceptée. Elle permettait, sur le portail, d'exécuter du script au clic depuis une adresse fabriquée.
- Politique de sécurité de contenu stricte : seuls les scripts du site, l'API Grist et les scripts de la page connus par leur empreinte peuvent s'exécuter. L'évaluation de texte (« unsafe-eval ») reste permise : l'API officielle de Grist en a besoin (sans elle, les widgets restaient bloqués sur « Chargement… » dans Grist le 25/11 au matin). Un script injecté (lien javascript:, attribut onerror…) est bloqué même si un filtre le laissait passer.
- Page publique : message clair si le document Grist est injoignable (au lieu de « Failed to fetch »).

## 2026-11-24 (durcissement)

### Sécurité
- Les pages ajoutent une politique de sécurité de contenu minimale (pas d'objets embarqués, pas de balise base).
- Les pages publiques n'acceptent plus qu'un lien de document Grist en https (http seulement pour localhost, en développement).

## 2026-11-24 (message de lecture publique)

### Corrigé
- Page publique : quand une table est masquée par les règles d'accès du document, le message nomme la table et explique la cause (erreur 403), au lieu de demander si le document est partagé. Comportement vérifié sur un vrai document Grist : une table refusée au public répond 403, une colonne refusée disparaît des lignes, les personnes connectées gardent leurs droits.

## 2026-11-24 (règles d'accès)

### Corrigé
- Page publique : une table ou une colonne masquée par les règles d'accès du document (par exemple les adresses de courriel) n'empêche plus d'afficher le reste de la page.

### Ajouté
- Documentation de la page publique (README) : réglages, ce qui est lu, ce qui reste caché, règles d'accès à poser.

## 2026-11-24 (page publique)

### Ajouté
- Page publique en lecture seule : le graphe, les fiches, les chemins et la liste. L'adresse `index.html?public=1&doc=<lien du document Grist>&table=<table>` affiche l'outil en pleine page, sans compte Grist, avec l'en-tête et le pied de page DSFR configurés ; aucune commande d'écriture n'est proposée.
- Onglet Publication : saisissez le lien du document Grist partagé en lecture publique, l'outil construit le lien de la page publique (réglages et association des colonnes compris), à copier ou à ouvrir. Le lien du document est enregistré avec les réglages.
- Option `integre=1` : la page s'affiche sans en-tête ni pied propres, pour être intégrée dans un autre site.
- Module commun `commun/grist-public.js` (et `.css`) : lit le document par l'API REST de Grist, en lecture seule.

## 2026-11-24 (documentation)

### Modifié
- Documentation : l'outil de consultation s'appelle désormais `grist-consultation` (ancien nom `grist-decision`).

## 2026-11-24 (barre d'onglets permanente)

### Modifié
- Le widget s'ouvre désormais sur une barre d'onglets, comme le catalogue et le questionnaire : *Graphe*, puis les onglets de réglages, En-tête et pied, Aperçu, Publication. L'outil lui-même est le premier onglet.
- Le bouton « Configurer » laisse la place à la barre d'onglets ; les anciens liens et boutons « Réglages » restent actifs et ouvrent l'onglet Réglages.
- L'enregistrement des réglages reste dans la colonne de configuration existante : rien à migrer.

## 2026-11-24

### Ajouté
- Bouton « Configurer » en bas du panneau : ouvre une page de configuration pleine largeur, en quatre onglets (Réglages, En-tête et pied, Aperçu, Publication). Le bouton « Réglages » du panneau et « Ouvrir la configuration » de Grist restent actifs.
- Prise en charge de l'en-tête et du pied de page (bloc-marque, titre, liens, mention d'accessibilité) autour du graphe.
- Module commun `commun/configuration.js` et `commun/configuration.css`, partagé avec les autres widgets de la famille.
- Onglet Aperçu : l'en-tête et le pied de page tels qu'ils seront affichés, avec les réglages en cours, même non enregistrés.
- Onglet Publication : explique comment inviter l'équipe ou partager le document par lien public, et donne l'adresse du widget à copier.

### Modifié
- Les réglages existants (tables d'acteurs, liens, participations, affichage) sont conservés tels quels, dans les options du widget.
- Sans en-tête ni pied de page réglés, l'affichage est identique à avant.

## Versions antérieures

Voir l'historique des commits.
