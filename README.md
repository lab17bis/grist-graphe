# grist-graphe

> **Widget pour Grist, au Système de design de l'État (DSFR).** Il dessine les acteurs d'un document Grist (personnes, structures…) et les liens qui les unissent : coopérations, financements, conseils, rattachements, participation aux mêmes groupes. Une fiche par acteur, un chemin entre deux acteurs, et une vue qui positionne chacun selon son influence et son intérêt.

Tout se règle dans Grist, sans toucher au code. Le dépôt ne contient que le code : aucune donnée réelle.

## À quoi ça sert

| Vue ou fonction | Ce qu'elle permet |
| --- | --- |
| **Graphe** | Voir le réseau d'un coup d'œil : la taille d'un acteur dépend de son nombre de liens (ou de son influence), l'épaisseur d'un lien de sa force, une flèche indique un lien à sens unique. Zoom, déplacement, survol |
| **Fiche d'un acteur** | Ses informations, ses liens classés par nature, l'ajout ou la suppression d'un lien, la saisie de son influence et de son intérêt. Ses voisins sont mis en avant dans le graphe |
| **Chemin** | Le plus court chemin entre deux acteurs : par qui passer pour atteindre telle structure ? |
| **Organigramme** | L'arbre de l'organisation : chaque acteur sous celui que vise une de ses références vers une table d'acteurs (une personne sous sa structure, un service sous sa structure mère, colonne `Parent` par exemple). Les personnes d'une même structure s'empilent en colonne. De haut en bas ou de gauche à droite ; les autres liens peuvent s'ajouter en pointillé. Un clic ouvre la fiche |
| **Positions** | La matrice influence / intérêt des parties prenantes : associer étroitement, satisfaire, informer, surveiller |
| **Liste** | Les acteurs (du plus au moins connecté) et tous les liens en tableaux : l'alternative accessible au graphe |
| **Filtres** | Par catégorie d'acteurs et par nature de lien ; les acteurs les plus connectés et les acteurs isolés |
| **Mouvement** | *Animer* : les acteurs se placent sous vos yeux et se stabilisent ; déplacer un acteur fait réagir les autres. *Figer* garde la disposition. Sans mouvement si l'appareil demande moins d'animations |
| **Analyse du réseau** | Regrouper les acteurs par proximité (communautés détectées automatiquement), par table ou par type ; mettre un groupe en avant d'un clic (il vient au centre, les autres s'écartent) ; taille selon le nombre de liens, le rôle de passerelle ou l'influence |

Les liens viennent de trois sources, que l'on peut combiner :

1. **Liens saisis** dans une table `Liens` : *De*, *Vers*, *Type* (coopère avec, finance, conseille…), *Force* (1 à 3), *Sens* (réciproque ou à sens unique), *Note*. Le widget la crée à la demande.
2. **Rattachements** : les références entre acteurs deviennent des liens, par exemple la structure d'une personne ou la structure mère d'une structure.
3. **Participation commune** : deux acteurs cités dans une même ligne (les membres d'un groupe) ou dans des lignes qui partagent une même valeur (les présents à une même rencontre) sont reliés ; la force augmente avec le nombre d'occasions partagées.

Démonstration avec des données fictives (rien n'est enregistré) : <https://lab17bis.github.io/grist-graphe/v1/>

## Le brancher en 3 minutes

1. **Ouvrir le document Grist** qui contient les acteurs, par exemple les tables `Structures` et `Personnes` partagées par les outils de la même famille.
2. **Ajouter le widget** : *Ajouter › Ajouter un widget à la page › Personnalisé*, de préférence sur la table `Personnes` ou `Structures`. Dans le panneau de droite, choisissez *URL personnalisée*, saisissez `https://lab17bis.github.io/grist-graphe/v1/` et donnez l'**accès complet au document**.
3. **Vérifier les réglages** (onglet *Réglages* de la barre de l'éditeur, qui réunit aussi *En-tête et pied*, *Aperçu*, *Publication* et *Statistiques* ; le graphe s'utilise dans *Aperçu*, ouvert par défaut ; *Ouvrir la configuration*, dans Grist, mène aux réglages) : le widget reconnaît seul les tables `Structures`, `Personnes`, `Acteurs` ou `Partenaires` et la table `Liens`. Cliquez sur *Créer la table Liens* pour commencer à saisir des liens.

**Éditeur du widget ou page d'usage, avec le même lien.** Chaque vue Grist choisit ce qu'elle affiche (onglet *Publication*, rubrique *Affichage de cette vue Grist*) : l'**éditeur du widget** (affichage par défaut) ou la **page d'usage** (l'outil avec son en-tête et son pied de page, sans barre de réglages ; un lien *Éditer le widget*, en bas de page, rouvre l'éditeur). Après *Appliquer à cette vue*, cliquez sur *Enregistrer* en haut à droite de la vue Grist pour garder le choix. Pour avoir les deux dans un document, ajoutez deux vues Personnalisées avec la même adresse. Ce choix n'est pas une protection : les droits restent ceux du document (Partager, Permissions avancées).

Le widget suit la ligne sélectionnée dans Grist : choisir une personne dans un tableau ouvre sa fiche dans le graphe, et inversement.

## Le régler

Les réglages sont enregistrés **avec le widget** (propres à la vue) :

- **Tables d'acteurs** : pour chacune, la colonne du nom, la colonne du type et un libellé (« Structures », « Personnes »…). Chaque table a sa forme : carré arrondi, rond, losange, triangle.
- **Table des liens**, **rattachements** (oui ou non) et **sources de participation commune** : table, colonne qui cite les acteurs (référence multiple, liste de choix ou texte séparé par des virgules), regroupement facultatif. Une source peut ne retenir que certaines lignes : dans les options du widget, `"condition": { "colonne": "Type", "operateur": "different", "valeur": "Plénière" }` écarte par exemple les plénières, où tout le monde se croise.
- **Affichage** : couleur selon la table ou selon le type, taille selon le nombre de liens, le rôle de passerelle ou l'influence, regroupement à l'ouverture (aucun, par proximité, par table, par type), noms toujours affichés, acteurs isolés masqués. Les choix de regroupement et de taille du panneau *Analyse du réseau* ne valent que pour la personne qui consulte.

- **Organigramme** : vue à l'ouverture (graphe par défaut, ou organigramme), sens (de haut en bas, ou de gauche à droite pour les longues listes), autres liens en pointillé (non par défaut). Un acteur rattaché à plusieurs parents est placé sous le premier trouvé (d'abord une colonne `Parent`, puis une référence vers une autre table, comme la structure d'une personne) ; la colonne `Fusionne_dans` de l'annuaire (doublons) est ignorée ; une boucle de rattachements est rompue ; les acteurs ni rattachés ni parents restent visibles dans la vue *Liste*.

Pour la vue *Positions*, le widget propose d'ajouter les colonnes `Influence` et `Interet` (entiers de 0 à 5) aux tables d'acteurs. Elles se renseignent dans la fiche de chaque acteur.

## Le reprendre et l'adapter

- **L'utiliser tel quel** : ajoutez le widget dans Grist. Aucune installation n'est nécessaire.
- **L'héberger chez vous** : copiez le dépôt (*Fork*), activez GitHub Pages ou déposez les fichiers sur un serveur web statique, puis changez l'adresse du widget dans Grist. Aucune compilation.
- **Modifier le code** :

| Dossier ou fichier | Rôle |
| --- | --- |
| `v1/` | Version stable figée, servie à l'adresse `…/v1/`. Ne pas modifier à la main. |
| `outils/figer-version.sh` | Copie la version en cours dans `vN/`. |
| `index.html`, `js/app.js`, `css/app.css` | L'application : construction du graphe, vues, fiche, chemin, réglages |
| `exemples/demo.json` | Document fictif utilisé par la démonstration (tables et réglages) |
| `tests/` | Tests automatisés de l'interface : `python3 tests/test_graphe.py` (Playwright), et fonctionnement dans Grist avec une API simulée : `python3 tests/test_dans_grist.py` |
| `vendor/` | DSFR et Apache ECharts, embarqués pour ne dépendre d'aucun service externe |

## Fonctionnement et sécurité

- Le widget lit les tables avec les droits de la personne connectée et n'écrit que dans la table `Liens` et les colonnes `Influence` et `Interet`, à la demande.
- Aucune donnée ne quitte le document : le graphe est calculé dans le navigateur.
- **Données personnelles.** Qualifier l'influence ou l'intérêt de personnes nommées, ou leurs relations, constitue un traitement de données personnelles. Préférez des structures et des fonctions, limitez l'accès au document aux personnes qui en ont besoin, et informez les personnes concernées. Le dépôt ne contient que des exemples fictifs.

## Lire un réseau autrement

- **Entourer les groupes** : un contour et un nom par groupe. Le nom se change d'un clic ; il est gardé dans les réglages de la vue.
- **Cercles** : choisissez un acteur, il se place au centre. Le premier cercle réunit ses liens directs, le suivant les liens de ses liens.
- **Matrice** : les mêmes liens en lignes et en colonnes. C'est la vue la plus lisible au-delà d'une trentaine de liens, et celle qui s'imprime le mieux.
- **Dans le temps** : si la table des liens a les colonnes facultatives `Debut` et `Fin`, un curseur montre le réseau à une date. Le widget les ajoute si vous le demandez.

## Statistiques de visite

L'onglet *Statistiques* de l'éditeur compte les affichages des pages du document : pages publiques et vues dans Grist. Il donne le nombre de visites par jour (ou par mois), les heures les plus fréquentées, le détail par page, et permet de filtrer par page et par type d'affichage.

- **Mise en route, une fois par document** : *Créer le compteur de visites* ajoute une table `Visites` (moment, outil, page, contexte) et une page « Formulaire des visites », publiée ; il reste à copier le lien de ce formulaire (bouton *Copier le lien* de la page) et à le coller dans l'onglet. Tous les widgets du document partagent ensuite ce compteur.
- **Rien d'identifiant** : ni adresse IP, ni cookie, ni identifiant, rien n'est gardé dans le navigateur. Le moment de la visite est posé par Grist à l'arrivée de la ligne. Chaque affichage passe par le formulaire publié (droit d'ajout seul) : il n'apparaît pas dans l'historique d'annulation des personnes connectées, et une personne en lecture seule est comptée.
- **Ce qui n'est pas compté** : les robots qui se déclarent, les navigateurs pilotés par un programme, les pages jamais affichées à l'écran (onglet en arrière-plan, préchargement) et celles restées moins de 3 secondes sans aucune action. Une page compte une fois par chargement ; une personne qui revient trois fois compte trois fois.
- **Réglages** : compter ou non les vues dans Grist ; effacer les visites de plus de 13 mois.
- C'est un indicateur, pas une mesure exacte : un robot qui imite un navigateur peut être compté, et une ligne peut être ajoutée à la main par le lien du formulaire. Le code est commun à tous les widgets (`commun/visites.js`).

## Limites

- Les liens saisis désignent les acteurs **par leur nom** (ou par une référence si les colonnes `De` et `Vers` sont des références vers une table d'acteurs) : renommer un acteur coupe ses liens saisis par nom. Deux acteurs de même nom sont confondus.
- Au-delà de quelques centaines d'acteurs, le graphe devient difficile à lire : utilisez les filtres ou la vue *Liste*.
- Les communautés sont détectées par la méthode de Louvain, sur les liens affichés : c'est une lecture possible du réseau, pas une vérité. Changer les filtres peut changer les groupes.
- Aucun audit RGAA n'a été mené. La vue *Liste* et les fiches sont l'alternative accessible au graphe.

## Version stable et version en cours

Dans Grist, utilisez l'adresse de la **version stable** : `https://lab17bis.github.io/grist-graphe/v1/`. Elle ne change que pour corriger un défaut, sans toucher aux tables ni aux réglages. Une évolution qui les modifie paraît sous une nouvelle adresse (`v2/`) : les documents déjà en service restent sur `v1/` tant que vous ne changez pas l'adresse du widget.

### Annoncer une nouvelle version

Le fichier `versions.json`, à la racine du dépôt, permet d'annoncer une future version (`v2/`) aux documents en service. Tant que `proposer` vaut `false`, rien ne s'affiche. Une fois à `true`, les propriétaires d'un document voient un bandeau dans l'éditeur du widget : ils lisent les nouveautés, puis changent de version d'un clic, pour ce widget ou pour tous ceux du document. Seule l'adresse du widget change dans les vues ; les données, les tables, les réglages et les règles d'accès restent en place, et le retour en arrière est possible. Le format du fichier est décrit au début de `commun/migration.js`.

L'adresse sans numéro (`https://lab17bis.github.io/grist-graphe/`) suit la version en cours de développement. Elle sert à essayer les nouveautés ; ne l'utilisez pas pour un document en service.

Pour publier une nouvelle version stable : essayez d'abord à l'adresse sans numéro, puis lancez `sh outils/publier-version.sh 1` (ou `2` pour une version qui change les tables). Le script contrôle les pages, copie la version, pose une étiquette et publie. En cas de problème, `sh outils/revenir-version.sh <étiquette>` (ou `<commit> 1`) remet la version stable dans un état antérieur.

## Données partagées avec les autres outils

Plusieurs outils de la même famille peuvent travailler dans un même document Grist. Ils suivent une règle commune pour ne pas dupliquer les données :

- **Une seule table `Personnes`** par document. Colonne commune : `Nom`. Colonnes facultatives reconnues par tous : `Email` et `Structure` (référence à `Structures`). Un outil lit cette table si elle existe et la crée seulement si elle manque. Il n'y ajoute que ses propres colonnes.
- **Une seule table `Structures`** pour les équipes, services ou établissements : `Nom`, `Sigle`, `Type`, `Parent` (structure de rattachement).
- **Aucun outil ne supprime ni ne renomme** une table ou une colonne qu'il n'a pas créée.
- **Seul ou relié** : chaque outil fonctionne seul. Quand les tables d'un autre outil sont présentes dans le document, il propose des liens facultatifs (colonnes `…_fiche` calculées par Grist, passerelles d'un outil à l'autre) ; rien n'est ajouté sans un clic d'un propriétaire, et retirer un lien ne perd aucune donnée.
- **Les autres tables portent des noms propres à chaque outil**, pour éviter les collisions (par exemple `Actions` pour grist-projet, `Actions_reunion` pour grist-reunion). Les réglages sont rangés dans la description d'une colonne technique propre à l'outil (`Config_…`).
- **Identifier la personne connectée** : un widget ne connaît pas l'adresse de la personne connectée. Les colonnes « créé par » utilisent une formule `user.Email` calculée à la création. Seul un outil qui doit relier la personne connectée à sa fiche crée la table `Comptes`.

Ce que fait cet outil : il lit `Personnes` et `Structures` (et toute autre table choisie) comme acteurs, sans les modifier, sauf pour ajouter à la demande ses deux colonnes `Influence` et `Interet`. Il crée à la demande sa table `Liens` (`De`, `Vers`, `Type`, `Force`, `Sens`, `Note`), qu'il partage avec [grist-carte](https://github.com/lab17bis/grist-carte).

**Liens calculés** : les réglages proposent les sources de liens détectées dans le document (membres d'un même groupe, présents à une même rencontre, équipe ou porteurs d'un même projet, participants d'une même réunion), pour obtenir un réseau sans ressaisir de liens.

## Espaces clés en main

Ce widget est assemblé, avec d'autres, dans des **espaces** : des documents Grist prêts à l'emploi.

- [espace-communaute](https://github.com/lab17bis/espace-communaute) : structures et membres de la communauté, liens saisis, rattachements et appartenance aux mêmes groupes (page *Liens entre acteurs*).
- [espace-pilotage](https://github.com/lab17bis/espace-pilotage) : parties prenantes des projets, reliées par les fiches projet (structure porteuse, porteurs, équipe), sans saisie supplémentaire (page *Parties prenantes*).

## Autres outils de la même famille

- [grist-questionnaire](https://github.com/lab17bis/grist-questionnaire) : questionnaires au DSFR avec logique conditionnelle.
- [grist-catalogue](https://github.com/lab17bis/grist-catalogue) : catalogue public de fiches au DSFR.
- [grist-graphique](https://github.com/lab17bis/grist-graphique) : tableaux de bord et graphiques au DSFR.
- [grist-projet](https://github.com/lab17bis/grist-projet) : espace d'équipe pour gérer des projets.
- [grist-reunion](https://github.com/lab17bis/grist-reunion) : réunions : ordre du jour, séance, compte rendu et suivi des actions.
- [grist-management](https://github.com/lab17bis/grist-management) : écran de management visuel d'équipe.
- [grist-consultation](https://github.com/lab17bis/grist-consultation) : consultations : boîte à idées, valorisation des réalisations, votes et suites données.
- [grist-annuaire](https://github.com/lab17bis/grist-annuaire) : annuaire des personnes et des structures d'un document : recherche, fiches, doublons, import, protection des données.
- [grist-carte](https://github.com/lab17bis/grist-carte) : carte interactive des lignes d'une table, au fond de l'IGN.

Les widgets qui ont un en-tête et un pied de page partagent les mêmes réglages.

## Écosystème

- **[Grist](https://grist.numerique.gouv.fr)** : tableur-base de données libre ([gristlabs/grist-core](https://github.com/gristlabs/grist-core)), proposé aux agents publics par la [DINUM](https://www.numerique.gouv.fr/) dans [La Suite numérique](https://lasuite.numerique.gouv.fr/).
- **[Système de design de l'État (DSFR)](https://www.systeme-de-design.gouv.fr/)** ([GouvernementFR/dsfr](https://github.com/GouvernementFR/dsfr)). Son usage est réservé aux sites des services de l'État.
- **[Communauté Grist francophone](https://forum.grist.libre.sh/)**.

## Mots-clés

Grist, widget Grist, graphe, réseau, cartographie des acteurs, cartographie des parties prenantes, sociogramme, analyse de réseau, liens, influence, intérêt, matrice influence intérêt, partenaires, écosystème, DSFR, Système de design de l'État, La Suite numérique, DINUM, service public, logiciel libre.

## Page publique

Paramètres de l'adresse : `public=1&doc=<lien>&table=<table des acteurs>`. La page affiche le graphe, les filtres et les fiches ; l'ajout, la modification et la suppression de liens sont retirés.

L'onglet **Publication** construit le lien d'une page publique : collez le lien du document Grist partagé en lecture publique (*Partager › Accès public : Lecteur*), puis copiez ou ouvrez le lien obtenu. La page est en lecture seule, sans compte, et n'écrit jamais dans le document. L'option `integre=1` retire l'en-tête et le pied de page pour intégrer la page dans un autre site ou dans le [portail](https://github.com/lab17bis/grist-portail).

Le partage en lecture publique rend lisibles **toutes** les tables du document, pas seulement celles que la page affiche. Pour masquer une table ou une colonne au public, utilisez les règles d'accès de Grist, par exemple avec la condition `not user.IsLoggedIn` (lecture refusée). La page tolère une table masquée. Testez en navigation privée avant de diffuser le lien.

## Licence

Code sous licence MIT (voir `LICENSE`). Le DSFR embarqué dans `vendor/dsfr/` et Apache ECharts dans `vendor/echarts/` (licence Apache 2.0) conservent leur propre licence. Réutilisation, adaptation et contributions bienvenues.

Conçu par le Lab 17 bis, laboratoire d'innovation publique de l'académie de Reims. Contact : <lab17bis@ac-reims.fr>

Widget conçu par le Lab 17 bis, le laboratoire d'innovation publique de l'académie de Reims.
