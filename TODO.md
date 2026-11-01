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
| `persecutions-et-deportations.md` | Internement, déportation, STO, Shoah ; traitement neutre et sources dédiées |
| `filiations-particulieres.md` | Adoption, légitimation, reconnaissance, naissance sous X, pupilles de l'État |

## À vérifier sur sources officielles avant d'écrire

Ne pas écrire ces points de mémoire :

- délais de communicabilité des actes d'état civil et des autres archives (naissance, mariage, décès, dossiers sensibles) et procédure de dérogation ;
- cadre légal français des tests génétiques à visée généalogique ;
- règles RGPD applicables à la recherche généalogique sur des personnes vivantes ;
- conditions de réutilisation et de reproduction des images d'archives (licences des services d'archives).

## Aussi à faire

- Ajouter des tests pour les scripts qui n'en ont pas encore (`init_case.py` seul, `hash_artifact.py`).
- Décider si une section « mises à jour du skill » est utile le jour où le dépôt sera publié.
- Choisir le nom définitif du dépôt et le statut (privé jusqu'à décision explicite).
