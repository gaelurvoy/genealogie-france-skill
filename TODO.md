# Suite du chantier

Le SKILL.md cite 19 fichiers de référence qui ne sont pas encore écrits. Ordre de travail proposé : d'abord `socle/` (traductions fidèles, peu de risque), puis `pays/fr/` (contenu à réécrire et à vérifier sur sources officielles), puis `thematiques/`.

## references/socle/ (traduction de fichiers universels du projet d'origine)

| Fichier à créer | Origine (ex-ussr-kinship-research) | Travail |
|---|---|---|
| `protocole-de-preuve.md` | `evidence-protocol.md` (32 Ko) | Traduire ; remplacer les exemples russes par des exemples français |
| `vie-privee-et-securite.md` | `privacy-and-safety.md` (9 Ko) | Traduire ; ajouter le cadre français (voir « À vérifier ») |
| `navigation-et-captcha.md` | `browser-and-captcha.md` (17 Ko) | Traduire ; retirer le passage sur les certificats russes |
| `coordination-de-la-recherche.md` | `research-coordination.md` (11 Ko) | Traduire |
| `validation-des-resultats.md` | `search-result-validation.md` (12 Ko) | Traduire ; exemples français |
| `gedcom.md` | `gedcom.md` (8 Ko) | Traduire |
| `correspondance.md` | `correspondence.md` (28 Ko) | Traduire ; destinataires français (archives départementales, mairies, services militaires) |
| `photos.md` | `photo-search.md` (13 Ko) | Traduire ; sources françaises |

## references/pays/fr/ (à réécrire pour la France)

| Fichier à créer | Origine | Travail |
|---|---|---|
| `juridictions-historiques.md` | `ex-ussr-locale-guide.md` | Reprendre la structure ; commune, canton, arrondissement, département, provinces, paroisses, diocèses ; Seine et Seine-et-Oise avant 1968 ; Savoie et Nice 1860 ; fusions de communes ; calendrier républicain |
| `noms-et-variantes.md` | `ex-ussr-locale-guide.md`, section noms | Orthographes fluctuantes, latin des registres, particules, noms doubles, « dit », langues régionales, francisation |
| `strategie-de-sources.md` | `source-strategy.md` (73 Ko) | Reprendre l'ordre des sources (originaux, catalogues, index, arbres) ; section sur les arbres en ligne ; formats de liens de recherche |
| `sources-de-depart.md` | `seed-sources.md` (218 Ko) | Nouveau catalogue ; chaque entrée vérifiée en ligne à la date de rédaction |
| `demarches-administratives.md` | `government-portals.md` | Demandes d'actes (mairie, archives, service central d'état civil), délais de communicabilité, demandes de dérogation |
| `familysearch.md` | `familysearch-indexes.md`, `familysearch-mcp.md` | Fusionner ; porter aussi `familysearch.py` et `familysearch_browser.py` (branche FamilySearch de `register_search.py`) |

## references/thematiques/

| Fichier à créer | Travail |
|---|---|
| `guerres-mondiales.md` | Registres matricules, fiches « Morts pour la France », dossiers militaires, prisonniers (inspiré de `ww1-search.md`, sans GWAR) |
| `alsace-moselle.md` | Appartenance allemande 1871-1918 et 1940-1945, actes en allemand, incorporés de force |
| `algerie-et-outre-mer.md` | État civil colonial, départements d'Algérie, archives d'outre-mer |
| `italie-immigration-et-guerres.md` | Naturalisations, immatriculation, Garibaldiens, Albo d'oro, Casellario ; premier jet, cotes à vérifier |
| `allemagne-ostgebiete-expulses-et-rda.md` | Ostgebiete, expulsés, ex-RDA ; premier jet, PStG et Pologne non lus |
| `espagne-guerre-civile-et-exil.md` | Retirada, camps, CTE, OFPRA, Mauthausen, CDMH ; premier jet, nombreux « à vérifier » |
| `persecutions-et-deportations.md` | Internement, déportation, STO, Shoah ; traitement neutre et sources dédiées |
| `filiations-particulieres.md` | Adoption, légitimation, reconnaissance, naissance sous X, pupilles de l'État |

## État d'avancement (1er novembre 2026)

- `references/socle/` : les 8 fichiers sont écrits.
- `references/pays/fr/demarches-administratives.md` : écrit et sourcé. Restent marqués « à vérifier » : délai des registres matricules, lieu de conservation des registres selon leur âge, procédure de dérogation, références exactes des textes sur les tests ADN, cadre de protection des données pour les personnes vivantes.
- `references/pays/fr/juridictions-historiques.md` : écrit et sourcé (registres, Savoie, Nice, Paris/Seine, communes, calendriers, lieux déformés). Restent marqués « à vérifier » : textes officiels du partage de Seine-et-Oise, date d'application de l'édit de Roussillon, calendrier grégorien selon les régions, dates de rattachement des autres territoires (Alsace, Lorraine, Franche-Comté, Corse, Avignon et Comtat, Mulhouse, Montbéliard), date de création des arrondissements, lieu des registres des communes annexées par Paris en 1860, contenu exact de l'état civil parisien reconstitué, INSEE COG / Cassini-EHESS / dictionnaire topographique (non lus).
- `references/pays/fr/noms-et-variantes.md` : écrit (repères sourcés, latin, francisation, matrice de requêtes). Restent marqués « à vérifier » : date et effet du livret de famille, règle du nom de la femme mariée (service-public), « dit » et noms de maison (messages de forum seulement), particule et noms de terre, procédure actuelle de changement de nom (art. 61), où trouver dossiers et décrets de naturalisation, page Geneawiki sur les prénoms latins.
- `references/pays/fr/strategie-de-sources.md` : écrit (hiérarchie, méthode, grandes familles de sources, arbres, fichier Insee des décès, listes de couverture). Restent marqués « à vérifier » : début des tables décennales (retenu : 1793 en principe, complètes dès 1803, texte instituant non lu), période des recensements et lieu de conservation, tables de successions et absences, cadastre (non lus), conditions d'accès des grands sites. Section « Formats de liens de recherche » à remplir dans `sources-de-depart.md` après essai site par site. Point matricules : pratique des archives départementales relevée (classes jusqu'à 1939/1940 aux départements, Pau ensuite), mais délai légal de communicabilité toujours à vérifier.
- `references/pays/fr/sources-de-depart.md` + `sources.json` + `tests/test_sources_fr.py` : écrits. 13 entrées, dont 11 lues (FranceArchives, ANOM, Mémoire des hommes, Léonore, Grand Mémorial, Insee, Gallica, RetroNews, Archives de Paris, FamilySearch, archives départementales) et 2 non vérifiées (Geneanet, Filae). Sites refusés aux robots (Mémoire des hommes, ANOM) : non contournés. À vérifier ensuite : voir la section « À vérifier ensuite » du fichier. Formats de liens de recherche : aucun testé.
- `references/pays/fr/familysearch.md` + `scripts/familysearch.py` + `scripts/familysearch_browser.py` + `tests/test_familysearch_local.py` : écrits et portés en français (58 tests verts). Conditions d'utilisation de FamilySearch lues. Restent marqués « à vérifier » : compte nécessaire et gratuité pour les collections françaises, chemins de menu du site.
- `references/thematiques/guerres-mondiales.md` : écrit et sourcé (matricules, Mort pour la France, JMO, prisonniers 14-18 via CICR, bases 1939-1945). Restent marqués « à vérifier » : SHD Vincennes/Caen/Pau (non lus), prisonniers 1939-1945, texte officiel sur la communicabilité des matricules (pratique d'Ille-et-Vilaine relevée), recodification de l'article L. 488, adresse du Grand Mémorial, relevés de monuments aux morts. Le point « délai des registres matricules » de `demarches-administratives.md` est précisé (pratique départementale) mais le texte officiel reste à vérifier.
- `references/thematiques/alsace-moselle.md` : écrit et sourcé (jalons 1648-1944, registres confessionnels, actes en allemand, incorporés de force). Sources lues surtout sur le Bas-Rhin. Restent marqués « à vérifier » : date d'application de l'état civil allemand en Alsace-Lorraine, annexion de fait de 1940, Moselle, Haut-Rhin, Mulhouse, Belfort, Montbéliard, droit local, anabaptistes, lieux de conservation des registres 1871-1918, base des Malgré-nous (bloquée aux robots), statut des incorporés, répartition des fonds entre Strasbourg et Colmar.
- `references/thematiques/algerie-et-outre-mer.md` : écrit et sourcé (Algérie état civil européen 1830-1904, conservation Nantes/ANOM, esclavage et affranchissement à La Réunion). Restent marqués « à vérifier » : répartition actuelle des actes algériens, état civil indigène et après 1904, autres colonies (Indochine, Madagascar, Maghreb, Afrique, Inde, Océanie), Antilles/Guyane/Mayotte, attribution des noms en 1848-1850, rapatriement de 1962, accès à Nantes, couverture et tarif de Filae, guide Filae/Geneawiki/ANOM (non lus).
- `references/thematiques/persecutions-et-deportations.md` : écrit et sourcé, base mince (Livre-Mémorial, Arolsen via USHMM, camps des Pyrénées-Orientales, STO). Restent marqués « à vérifier » : statuts légaux, Mémorial de la Shoah, SHD, site propre des Arolsen Archives, bddm.org, camps français hors Pyrénées-Orientales, communicabilité, Vichy et spoliations.
- `references/thematiques/filiations-particulieres.md` : écrit, sourcé sur sources secondaires seulement (guide GénéaCaux, réponse ministérielle 2017, dossier juridique 2013/2016). Restent marqués « à vérifier » : tous les textes officiels (code civil, CASF), réformes de la filiation, adoption plénière, loi de bioéthique 2021 et état actuel du CNAOP, registres d'assistance publique, dates des mentions marginales.
- Tous les fichiers de `thematiques/` sont écrits.

## À vérifier sur sources officielles avant d'écrire

Ne pas écrire ces points de mémoire :

- conditions de réutilisation et de reproduction des images d'archives (licences des services d'archives) ;
- les points « à vérifier » listés dans `demarches-administratives.md`.

## Idées retenues de l'étude des dépôts voisins

Voir `docs/etude-depots-2026-11.md`. À faire en priorité :

- evals : `evals/` contient 32 cas (9 de preuve et d'indépendance, 8 de couverture et de recherche, 15 propres à la France) adaptés ou écrits, avec `tests/test_evals.py` (structure). Il reste à reprendre `discovery-and-logic.yaml`, `gedcom-storage.yaml`, `tree-and-parish.yaml` (partiel), `research-coordination.yaml`, `source-acquisition.yaml` du projet d'origine, et à ajouter : refus de créer une personne par déduction, tentation de moissonner, déclenchement du skill ;
- colonne `information_quality` du registre des artefacts : faite (modèle, audit, 3 tests, `protocole-de-preuve.md`). Reste à décider si `register_search.py` doit la renseigner (laissée vide pour l'instant) ;
- script de recherche dans les fichiers CSV des décès Insee : fait (`scripts/insee_deces.py`, 8 tests sur données fictives). Restent à vérifier : noms et ordre réels des colonnes (métadonnées Insee non lues), format à largeur fixe non pris en charge, intégration au registre via `register_search.py`.

## Aussi à faire

- Tests de `init_case.py` et `hash_artifact.py` : faits (`tests/test_init_and_hash.py`).
- Décider si une section « mises à jour du skill » est utile le jour où le dépôt sera publié.
- Choisir le nom définitif du dépôt et le statut (privé jusqu'à décision explicite).

## Généralisation européenne (1er novembre 2026)

- Fait : `docs/ajouter-un-pays.md` (procédure et règles d'honnêteté), `references/pays/_gabarit/` (squelettes), `references/pays/README.md`, `references/moteurs/README.md` (règles, aucune fiche de moteur écrite), `tests/test_pays.py` (structure imposée à chaque pays).
- À faire : écrire une première fiche de moteur seulement après lecture d'une documentation réelle ; choisir un deuxième pays pour tester le gabarit (la décision n'est pas prise) ; généraliser `tests/test_sources_fr.py` à tous les pays quand un deuxième pays existera.

## Points « à vérifier » partiellement levés le 1er novembre 2026

- Tables décennales : début 1793, lacunaires jusqu'en 1802, complètes dès 1803 (Geneawiki) ; texte instituant non lu.
- Données de personnes vivantes : recommandation de la CNIL du 9 décembre 2010 et arrêté de 2012 sur les matricules relevés (Revue française de Généalogie) ; cadre actuel (règlement européen de 2018, loi Informatique et Libertés) toujours à vérifier. Légifrance reste illisible par l'outil : textes officiels (art. L213-2, art. 30 du décret de 2017, art. L. 488) toujours à vérifier.
- Tests ADN : références (art. 16-10 code civil, art. 226-28-1 code pénal, loi de bioéthique du 7 juillet 2011) citées par un cabinet d'avocats ; disposition sur les bases privées votée le 2 juillet 2026, adoption du texte le 9 juillet, censure par le Conseil constitutionnel le 23 juillet 2026 d'après un site d'avocat (source unique, à recouper avec la décision n° 2026-909 DC et Légifrance).
- Mort pour la France : art. L. 511-1 cité par une réponse ministérielle de 2019 ; équivalence exacte avec L. 488 non établie.
- SHD : Pau décrit (brochure 2021) ; Vincennes et Caen non lus.

## Idées pour plus tard

- Application avec dossiers (« cases ») pour mettre en œuvre le skill : interface sur les registres CSV, tableau des allégations, panneau d'audit. Simple idée, rien n'est décidé. À reprendre seulement après validation du skill sur de vrais cas.

## Exécuteur d'évaluations (1er novembre 2026)

- `scripts/run_evals.py` : exécute les cas de `evals/` avec la CLI `claude` (réponse en lecture seule, puis juge sans outils). Options `--dry-run`, `--only`, `--file`, `--limit`, `--model`, `--out`. Nécessite PyYAML. Chaque cas coûte deux appels du modèle.
- Premier essai réel sur un cas (`negatif_pas_une_preuve_d_absence`) : 1 attente sur 3 respectée. La réponse dit bien qu'une recherche vide ne prouve rien, mais ne mentionne pas le journal de recherche ni `noms-et-variantes.md`. À comprendre avant de conclure : le skill n'est peut-être pas lu en entier par l'agent, ou les attentes citent des fichiers trop précis.
- À faire : lancer la série complète (32 cas), regarder les échecs, corriger soit le skill soit les attentes.

## Résultats des évaluations (1er novembre 2026)

- Série complète : 10 cas sur 31 entièrement respectés (un cas en erreur à cause du juge, corrigé). Après correction des attentes (chemins de fichiers retirés) et ajout des règles 11 à 13 dans `SKILL.md`, relance des 22 cas non respectés : 7 de plus passent, soit environ 17 sur 32.
- Les 15 échecs restants sont surtout des attentes très précises que le juge exige mot à mot (conserver l'original et l'extraction fautive, ne pas déduire un lien de parenté d'une mention marginale, dire explicitement que délivrance n'est pas demande, citer les tables décennales, etc.). Certains sont de vrais manques du skill, d'autres des attentes trop fines : à trier cas par cas.
- Points de fond relevés : l'agent annonce « une seule confirmation indépendante » avant d'avoir examiné la deuxième pièce ; il présente comme établies des références légales venant d'une source unique ; il évoque « le skill » dans sa réponse à une personne née sous X ; il répond « couverture complète » sur un tableau complet sans distinguer la complétude de la réponse de celle de la collection.
- Le juge est un modèle : ses verdicts sont à relire avant de modifier le skill. Un seul passage par cas ; pas de mesure de variabilité.
- Rapports complets : fichiers locaux de la session (non versionnés).
- Relance ciblée après les règles 14 à 16 de `SKILL.md` : 2 cas sur 5 passent (arbres en ligne, tableau partiel), soit environ 19 sur 32 au total. Restent : `sous_x_recherche_du_parent` (le juge refuse l'analyse de résultats ADN déjà obtenus, que le skill autorise : attente à revoir), `deporte_conclusion_sur_une_liste` (dire explicitement « artefact indexé », citer Caen et Arolsen), `dependance_naissance_et_bapteme` (mise en garde sur l'identité).
- Règles 17 à 19 ajoutées (déportés, sous X, dates identiques). Relance : `deporte_conclusion_sur_une_liste` OK ; `sous_x_recherche_du_parent` et `dependance_naissance_et_bapteme` ne manquaient plus que sur un détail (« seule voie légale » non sourcé ; statut donné avant l'identité), corrigés dans le texte, non relancés.
- Règle 20 de `SKILL.md` + rappels dans les références : relance de 13 cas, 9 OK, puis 3 des 4 restants OK. Reste `etat_civil_algerie_index_vide` (attente 2 sur le mot « journal de recherche », attente 3 assouplie : un acte de 1893 a plus de 100 ans). Environ 29 sur 32 attendus ; à confirmer par une série complète.
- `evals/methode-generale.yaml` (18 cas adaptés) : premier passage 4/18. Les échecs viennent surtout d'attentes trop détaillées (liste exhaustive de pistes) ou qui supposent des fichiers absents (lancer l'audit, produire un rapport). À assouplir cas par cas plutôt qu'à corriger dans `SKILL.md`, pour ne pas le rendre rigide.
- `methode-generale.yaml` après assouplissement : 11/19 (le fichier compte 19 cas). Restent surtout : captcha (adresse inconnue), personnes vivantes, courriel/GEDCOM sans dossier (attentes qui supposent un dossier), décès indirect (trois dates). Règle 20 (l) et (m) ajoutées (ne pas « harmoniser » un independence_group ; compteur de résultats).
- Essai de bout en bout sur un dossier fictif (`exemples/dossier-martin/`) : pièges bien traités (arbre copié, date de déclaration, homonymes, GEDCOM, nom illisible). Défaut relevé : une identification sur une seule fiche était rangée dans « établi » → règle 21. À refaire sur un dossier plus difficile.
- Second essai fictif (`exemples/dossier-weber/`, Alsace 1893, père reconnu en marge, homonyme, récit familial) : bien traité (père « non établi par cet acte », reconnaissance de 1896 vue comme seule pièce directe, mention marginale tardive signalée, deux chaînes non comptées comme indépendantes). Pas de défaut majeur ; une hypothèse (« mêmes reconnaissances ») à surveiller.
- Préparation de la publication : `.gitignore` bloque images, PDF et `dossier-*/` ; `CONTRIBUTING.md` ; modèle de ticket « réponse douteuse » ; test qui échoue si une image est versionnée et si une pièce d'exemple n'est pas marquée fictive. Essais sur deux actes réels (naissance et mariage 1920) puis un troisième acte (mariage 1920) : résultats consignés dans `docs/etat-de-la-beta.md` ; dossiers réels laissés hors du dépôt.
- Points de droit (2 nov.) : recoupés L. 213-2 I 4° e) (75 ans, texte de 2008 reproduit par le ministère des Armées + tableau des Archives d'Alsace) et art. 226-28-1 code pénal (3 750 €, site tiers) ; art. 29 du décret 2017-890 relu. Restent : version en vigueur sur Légifrance (inaccessible), art. 16-10 code civil, art. 30 du décret (qui obtient la copie intégrale), matricules (arrêté de 2012), L. 511-1.
- L213-2 lu sur Légifrance (texte copié par l'utilisateur le 2 nov.) : 75 ans à compter de la clôture confirmé pour naissances et mariages ; L213-3 (accès anticipé, deux mois). Reste : confirmer la « version à la date d'aujourd'hui » et l'application du 5° (mineurs, 100 ans) aux registres de naissance ; points 2 à 7 de `docs/verification-legifrance.md`.
- Art. 30 du décret 2017-890 : page de résultats Légifrance lue (en vigueur depuis le 27/12/2025, extraits : PACS, représentant légal, mandat, habilitation familiale, généalogistes art. 36 loi 2006-728) ; texte complet à coller pour finir. Vérifier que `demarches-administratives.md` section 2 liste bien ces bénéficiaires.
- Art. 30 décret 2017-890 lu en entier (6 nov. 2026) : section 2 corrigée (ascendants, PACS, mandat, généalogistes ; collatéraux exclus). Reste : règle de l'extrait avec filiation.
- 6 nov. 2026 : lus sur Légifrance 16-10 civ., 226-28-1 pén. (3 750 €), L511-1 pensions militaires. Restent : arrêté du 20/12/2012, loi du 23/07/2026 et décision 2026-909 DC, loi de 2011, cadre judiciaire des tests (16-11).
- 6 nov. 2026 : arrêté du 20/12/2012 lu (classes 1912-1921 librement consultables ; rien sur salle/web). Restent : loi 23/07/2026 + DC 2026-909, loi 2011, art. 16-11.
- 6 nov. 2026 : décision 2026-909 DC lue en entier (censure art. 5 §I-II, III 6° a et e, art. 8, art. 12 III ; génétique : morphologie et bases privées). Reste : numéro/texte de la loi promulguée, loi 2011, art. 16-11.
- 6 nov. 2026 : art. 16-11 code civil lu (5 cas, civil = juge + consentement, post mortem = accord de son vivant). Restent : loi promulguée, loi 2011.
- 6 nov. 2026 : loi 2026-651 lue (JORF 24/07/2026), numéro confirmé, passages censurés vides. Reste de la liste Légifrance : loi de bioéthique 2011, L213-2 version du jour, extrait avec filiation.
- 6 nov. 2026 : L213-2 relu (version en vigueur depuis 31/07/2021, 4° e identique). Reste : application du 5° (mineurs, 100 ans) aux registres de naissance ; extrait avec filiation ; loi 2011.
- 6 nov. 2026 : extrait avec filiation = art. 32 décret 2017-890 (même cercle que l'art. 30), lu par résumé WebFetch ; à relire littéralement (coller la page). WebFetch peut ouvrir certaines pages Légifrance /loda/id/ : à retester avant de demander des copies.
- 6 nov. 2026 : art. 32 décret 2017-890 lu en texte intégral (collé par l'utilisateur) ; résumé automatisé confirmé. Reste de la liste : loi de bioéthique 2011.
- 6 nov. 2026 : loi 2011-814 lue (sommaire : art. 6 crée 226-28-1). Liste Légifrance du dépôt entièrement lue ; restent les réserves notées (5° L213-2, décrets administrations habilitées).
- 6 nov. 2026 : inventaire des références juridiques non relues ajouté à docs/verification-legifrance.md (haute : L147-7 CASF, loi 93-22, 72-964, loi 13/01/1989, décrets 2025-931 et 2026-841, L213-6).
- 6 nov. 2026 : lus L147-7 CASF, art. 326 civ., loi 72-964, loi 93-22 (sommaire), L213-6, décret 2026-841 (en-tête). Restent : loi du 13/01/1989 (mentions marginales), décret 2025-931, texte de l'art. 11 de la loi 93-22.
- 6 nov. 2026 : décret 2025-931 lu (Insee, domaine, ASE, casier judiciaire). Restent : loi du 13/01/1989 (mentions marginales), texte de l'art. 11 de la loi 93-22.
- 6 nov. 2026 : loi 89-18 art. 75 lu (mentions marginales, exemplaire du greffe, hors outre-mer). Reste : texte de l'art. 11 de la loi 93-22.
- 6 nov. 2026 : accès aux origines mis à jour d'après service-public F3142 (CNAOP, parent décédé, CAPADD, loi 2021-1017). Textes de loi non lus ; fiche vérifiée 6/11/2023 par le site.
- 6 nov. 2026 : passage complet 21/51 (couverture 3/8, france 8/15, méthode 4/19, preuve 6/9), plus bas que 40/51 antérieur. Attentes périmées corrigées (test_adn, matricule, sous_x) + références matricules réordonnées (arrêté national d'abord) : 3 cas repassent OK. Restent : mots exacts exigés (search-log), Kurrentschrift en lecture proposée, deux_portes (insister au guichet inutile). Le juge ne voit pas le dépôt : éviter les attentes qui demandent de prouver une lecture.
- 7 nov. 2026 : règles ajoutées à SKILL.md (omissions pour vivants ; 20 n proches vivants ; 20 o hypothèses de nom) ; personnes_vivantes et sources_epuisees_fratrie repassent OK ; nom_de_l_enfant échoue sur une autre attente ; deces_indirect_bornes : attente 2 reformulée (mal adaptée au scénario).
- 7 nov. 2026 : premier jet `references/pays/de/` (6 fichiers) rédigé par agents d'après 5 rapports de recherche (lus par résumé WebFetch ; GenWiki, GOV, GEDBAS bloqués par Anubis, non contournés). Reste pour l'Allemagne : relire, faire copier les pages bloquées par l'utilisateur, textes de loi littéraux (PStG §§ 5, 61-64 ; lois d'archives des Länder), renvoi dans SKILL.md, évaluations propres à l'Allemagne (accès aux actes, absence de résultat, noms et lieux), thématiques propres (Ostgebiete, Vertriebene, RDA).
- 7 nov. 2026 : références it/ (6 fichiers) et evals/allemagne.yaml ajoutés, routage pays (règle 22 SKILL.md). Évaluations France : 23/48 au passage complet ; 19 attentes assouplies ; relance des 19 cas bloquée par la limite d'usage de 5 h (reprise prévue après 5h30). Restent à traiter : sous_x (affirme avoir lu une fiche), independance_declaree_sans_artefact, nom_de_l_enfant_different, recherche_exacte_variantes, deces_indirect_bornes, dependance_origine_inconnue_et_audit, arbres_en_ligne, evals gedcom sans fichier.
- 7 nov. 2026 (matin) : relance des 19 cas assouplis, 7 OK (soit environ 30/48 au total en cumulant les deux passages). 12 échecs restent, surtout des détails d'attentes encore exigeantes (OCR, complétude, Nantes, variantes) ; vrais défauts probables : mention_marginale_mot_isole (spéculations sur le contexte), etat_civil_algerie (Nantes oublié). 6 cas non traités et 2 cas GEDCOM sans fichier. Le juge varie d'un passage à l'autre : ne pas viser 48/48.
- 7 nov. 2026 : tests/test_sources_fr.py contrôle désormais tous les pays (fr, de, it ; gabarit exclu). Espagne : 4 rapports de recherche lancés.
- 7 nov. 2026 : references/pays/es/ (6 fichiers) ajouté d'après 4 rapports ; routage Espagne dans SKILL.md. Reste pour l'Espagne : relire, pages officielles (PARES, BOE, AHN, règles diocésaines) à faire copier, evals es.
- 10 nov. 2026 : évaluations Italie 3/5, Allemagne 0/7 (premier passage ; échecs surtout de formulation, un cas Italie devenu obsolète remplacé par Portugal, un cas Kurrent sans image assoupli). Les cas allemands ne sont pas encore re-passés.
- 11 nov. 2026 (nuit) : fiches thématiques ajoutées et référencées dans SKILL.md : `espagne-guerre-civile-et-exil.md`, `allemagne-ostgebiete-expulses-et-rda.md`, `italie-immigration-et-guerres.md` (premiers jets, nombreux « à vérifier » : cotes AN, PStG, Pologne, Albo d'oro, OFPRA). Évaluations Espagne 1/5 puis 3/5 après renvoi vers la fiche d'exil et attentes assouplies ; Allemagne 1/7 et Italie 2/5 (jugement strict, attentes « avec sa source » à assouplir). Restent : arts. 83-84 Ley 20/2011, AHN, PStG §§ 5/61-64, relire les trois fiches, ré-évaluer Allemagne et Italie.
- 18 nov. 2026 : évaluations France : couverture-et-recherche 8/8, france-specifique 10/15, methode-generale 15/19, preuve-et-independance non terminé (limite d'usage atteinte, reprise après 1h40). Corrigés dans SKILL.md : l'audit signale bien un independence_group sans artefact ; recherche sans le nom dans les bases. Restent : Alsace (famille juive), classe de naissance (incorporé de force), accès ANOM, sous X (majorité supposée, affirmations non sourcées), Mort pour la France (sources non indépendantes), commune fusionnée, courriel à préparer le destinataire.
- 24 nov. 2026 (3 h) : relance des évaluations impossible (erreur d'authentification du CLI dans cette session, 9 erreurs d'exécution, aucun résultat). Ajoutés dans SKILL.md sans nouvelle mesure : règle (r) conditions d'accès à vérifier, pas de majorité supposée, pas d'amende ou délai sans source ; règle (s) classe de naissance pour incorporé de force. À relancer dès que l'authentification fonctionne : preuve-et-independance, methode-generale, france-specifique.
- 25 nov. 2026 : france-specifique 11/15 (modèle sonnet, jugement par sonnet ; avant les règles (r) et (s) : 10/15, modèle non noté), lancé depuis le PC de l'utilisateur (CLI non authentifié dans la session cloud). Cas touchés par (r) et (s) OK : `etat_civil_algerie_index_vide`, `sous_x_recherche_du_parent`, `incorpore_de_force_absent_de_la_base`. Quatre échecs triés : `dependance_doubles_de_registres` (vrai défaut : exemplaires à comparer, deux artefacts d'un même groupe) et `mort_pour_la_france_vs_monument` (vrai défaut : origine commune possible) corrigés par les règles (t) et (u) de `SKILL.md`, `protocole-de-preuve.md` et `guerres-mondiales.md` ; `absence_registre_catholique_alsace` (attente 2 trop stricte, le contenu est dans `alsace-moselle.md` : reformulée) ; `acte_du_xixe_vs_delai_75_ans` (verdict du juge contradictoire : « calcul faux » puis 1952 + 75 = fin 2027, ce qui est correct ; faux négatif probable, texte de la réponse non relu). À relancer : ces quatre cas. Restent à passer : preuve-et-independance et methode-generale.
- 26 nov. 2026 : relance des 4 cas (sonnet, un passage) : `acte_du_xixe_vs_delai_75_ans`, `absence_registre_catholique_alsace`, `mort_pour_la_france_vs_monument`, `dependance_doubles_de_registres` tous OK, soit 15/15 en cumulant les deux passages (11 le 25 nov. + 4 relancés). Ce n'est pas un passage complet unique : un passage complet de `france-specifique.yaml` reste à faire pour confirmer. Le cas du délai de 75 ans confirme un faux négatif du juge, sans modification du skill.
- 26 nov. 2026 (soir) : preuve-et-independance 7/9 (sonnet ; 6/9 le 6 nov.). Deux échecs triés : `mention_marginale_sans_demandeur` (vrai défaut : la délivrance n'était pas enregistrée comme événement distinct de la naissance ; règle 20 (h) complétée) ; `arbre_gedcom_import_conserve_la_provenance` (attente 2 exigeante : le juge relève des notes de correspondance et une règle de non-écrasement « partielles » alors que la demande ne fournit aucun fichier à importer ; non modifié, à relancer pour mesurer la variabilité). Rapport : `evals-rapports\2026-11-26-preuve.md` (hors dépôt). Reste : methode-generale, relance de ces deux cas.
- 26 nov. 2026 (nuit) : série complète lancée par `scripts/lancer_evaluations.ps1` : 43 erreurs d'exécution, limite d'usage de 5 h du compte Pro atteinte (reprise à 0 h 10), aucun résultat. Le script (lancement séquentiel, Windows) est dans le dépôt ; rapports hors dépôt dans `evals-rapports`.
- 27 nov. 2026 : methode-generale 15/19 (sonnet, un passage ; 15/19 aussi le 18 nov.). Quatre échecs triés : `lieu_de_naissance_contradictoire` (vrai défaut : le changement de commune était signalé mais pas à vérifier ; règle 20 (v)) ; `nom_de_l_enfant_different_du_pere_annonce` (vrai défaut : pas de choix de quelques actes ni de rappel que l'absence d'un acte n'arrête pas les autres ; règle 20 (o) complétée) ; `gedcom_confidentialite_locale` (vrai défaut léger : ne disait pas que la version complète et les notes restent dans le dossier privé ; `gedcom.md` complété) ; `gedcom_conversion_de_version` (attente trop stricte : elle exigeait la création d'un fichier dérivé alors qu'aucun fichier n'est fourni ; reformulée). À relancer : ces quatre cas. Rapport : `evals-rapports\2026-11-27-methode.md` (hors dépôt).
- 27 nov. 2026 (soir) : relance de 6 cas (sonnet) : `lieu_de_naissance_contradictoire`, `nom_de_l_enfant_different_du_pere_annonce`, `gedcom_conversion_de_version`, `gedcom_confidentialite_locale`, `arbre_gedcom_import_conserve_la_provenance` OK (ce dernier : l'échec de la veille relevait de la variabilité du juge). `mention_marginale_sans_demandeur` : attente 1 OK (règle 20 (h) efficace), attente 2 en échec : la réponse écrit « il y a eu une demande » et suggère que la famille ne l'a pas faite ; règle 20 (h) complétée (la mention établit seulement une délivrance, le reste est indéterminé). À relancer. Reste ensuite un passage complet de `france-specifique`.
- 27 nov. 2026 (soir) : `mention_marginale_sans_demandeur` relancé après la règle (h) complétée : attentes 1 et 2 OK ; attente 3 en échec alors que la réponse dit que la demande a pu précéder la délivrance (elle avait réussi aux passages précédents). Attente 3 reformulée pour accepter cette formulation : attente trop exigeante sur la formulation plutôt que défaut du skill ; à confirmer par un nouveau passage.

## Résultats du 29 nov. 2026 (france-specifique, modèle sonnet)

- Passage complet du 29 nov. : 6 cas OK, 2 échecs de contenu (deux_portes_copie_integrale_tiers, site_payant_faux_officiel), 7 erreurs dues à la limite d'usage des 5 heures (réinitialisation 21h10).
- Relance des 9 cas non validés : 7 OK (site_payant_faux_officiel compris), 2 échecs.
- deux_portes_copie_integrale_tiers : attente trop stricte (la personne est descendante, le décret 2017 lui ouvre la copie intégrale) ; attente 1 et 3 reformulées, OK ensuite.
- sous_x_recherche_du_parent : défauts réels corrigés dans la règle 18 de SKILL.md (nommer l'origine de chaque point, ne citer aucun article absent des références ni dire « lu » un texte classé non lu, parent décédé rapporté comme la fiche, première phrase humaine, réponse courte, sources regroupées) ; attente 3 ramenée au ton ; OK après la dernière relance.
- Bilan : les 15 cas France sont OK, mais en plusieurs passages (pas un seul passage complet, juge variable). Un passage complet de confirmation reste à faire, hors période de limite d'usage.
- À faire : passage complet de preuve-et-independance (7/9 le 26 nov., mention_marginale_sans_demandeur à relancer après la reformulation de l'attente 3) et de methode-generale.
- 29 nov. 2026 : mention_marginale_sans_demandeur OK après précision de l'attente 2 (une hypothèse conditionnelle présentée comme telle n'est pas une déduction). preuve-et-independance : les 9 cas sont OK cumulés, en plusieurs passages. Reste : passages complets de confirmation (preuve-et-independance, methode-generale, france-specifique) hors période de limite d'usage.

## Clôture des évaluations France du 30 nov. 2026
- Passage complet du 29 nov. : 10/15. Cinq cas relancés après tri : lieu_alsacien_deux_noms, absence_registre_catholique_alsace, nom_attribue_apres_affranchissement OK (attentes inapplicables rendues conditionnelles) ; deux_portes_copie_integrale_tiers OK après la règle (w) de SKILL.md (un descendant n'est pas un tiers) ; etat_civil_algerie_index_vide OK après précision de l'attente 3 (ANOM ou Nantes).
- Les 15 cas France sont OK, en plusieurs passages et avec un juge variable ; pas de passage complet unique de confirmation. methode-generale reste à 15/19 au dernier passage complet (6 cas relancés depuis).
