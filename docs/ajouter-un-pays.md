# Ajouter un pays

Le skill est conçu pour que la méthode (`references/socle/`) serve à tous les pays et que chaque pays n'apporte que ses spécificités dans `references/pays/<code>/`. Ce guide décrit comment en ajouter un sans réécrire la méthode. La France (`fr`) est le modèle.

Le code du dossier est le code ISO 3166-1 alpha-2 en minuscules (`fr`, `it`, `de`, `es`…). Pour un territoire historique qui n'a pas de code propre, utiliser le code du pays actuel et traiter l'histoire dans `juridictions-historiques.md`.

## 1. Fichiers obligatoires

Chaque dossier `references/pays/<code>/` contient au minimum ces cinq fichiers Markdown et un registre JSON, avec les mêmes rôles que pour la France :

| Fichier | Rôle |
|---|---|
| `demarches-administratives.md` | Qui peut obtenir quel acte, où, à quelles conditions, délais de communicabilité, formulaires officiels, sites frauduleux, cadre légal des tests ADN et des données de personnes vivantes |
| `juridictions-historiques.md` | Limites administratives passées, changements de frontières, calendriers, langues et écritures des registres, lieux déformés ou renommés |
| `noms-et-variantes.md` | Histoire des noms, sources de variantes, langue des actes, matrice de requêtes, pièges |
| `strategie-de-sources.md` | Hiérarchie des sources, méthode, tableau des sources par type de recherche, règles d'import d'arbres, listes de couverture |
| `sources-de-depart.md` | Catalogue lisible des sources vérifiées, avec niveau de vérification |
| `sources.json` | Même catalogue, lisible par machine (contrôle de cohérence automatique de tous les pays par `tests/test_sources_fr.py`) |

Fichiers facultatifs : un fichier par portail ou service majeur (comme `familysearch.md`), des dossiers thématiques propres au pays dans `references/thematiques/` (nommés avec le code pays si ce ne sont pas des thèmes transnationaux).

## 2. Règles d'honnêteté (communes à tous les pays)

- **Chaque fichier porte une date de vérification** (« Vérifié le … ») et une section « Sources consultées » qui liste ce qui a été lu **et ce qui n'a pas pu l'être**.
- **Tout ce qui n'est pas confirmé est marqué « à vérifier »**, jamais écrit comme une règle. Aucune URL, aucun identifiant, aucune loi, aucune date écrits de mémoire.
- **Un site fermé aux robots ou accessible seulement par JavaScript n'est pas contourné** : il est décrit via d'autres documents officiels, ou marqué non lu.
- **Une règle d'un territoire n'est pas étendue à un autre** sans source (comme pour les matricules français : pratique départementale, non nationale).
- **Niveaux de vérification des sources** : `officiel-lu`, `article-presse-specialisee`, `non-verifie`. Une entrée `officiel-lu` ou `article-presse-specialisee` cite une base (`basis`) en https.
- **Langue** : le contenu du pays est écrit en français tant que le skill reste en français ; les citations de sources gardent leur langue d'origine avec une traduction si nécessaire.

## 3. Droit et licences

- Les dépôts voisins sous licence MIT peuvent être réutilisés avec la notice de copyright (`THIRD-PARTY-NOTICES.md`). Les dépôts sous GPL ne sont pas copiés ; ceux sans licence ne fournissent que des idées et des sources de données publiques. Voir `docs/etude-depots-2026-11.md`.
- Chaque pays a son cadre de protection des données et son droit de la généalogie génétique : le documenter dans `demarches-administratives.md` d'après des sources officielles, sans transposer celui de la France.
- Les restrictions d'accès régionales ne se contournent pas par VPN ou proxy.

## 4. Procédure

1. Créer `references/pays/<code>/` en copiant les gabarits de `references/pays/_gabarit/` ; renseigner l'en-tête et la date de vérification.
2. Lire les sources officielles du pays (archives nationales et régionales, portails d'état civil, textes juridiques, législation sur les données personnelles) ; noter dans « Sources consultées » ce qui a été lu et ce qui ne l'a pas été.
3. Remplir `sources.json` avec **uniquement** des sources dont une page a été lue, puis `sources-de-depart.md`.
4. Renseigner les autres fichiers ; marquer « à vérifier » tout ce qui ne repose pas sur une source lue.
5. Ajouter dans `SKILL.md` un renvoi vers les nouveaux fichiers, et des cas dans `evals/` propres au pays (au moins un cas sur l'accès aux actes, un sur une absence de résultat, un sur les noms et lieux).
6. Lancer `python3 -m pytest -q tests` : `tests/test_pays.py` contrôle la structure de chaque pays, `tests/test_references_links.py` les renvois internes.
7. Mettre à jour `TODO.md` avec les points « à vérifier » restants.

## 5. Moteurs et normes transnationales

Quand plusieurs pays partagent un moteur de portail ou une norme (par exemple IIIF, OAI-PMH, Matricula, Arolsen), décrire le moteur une seule fois dans `references/moteurs/` et le référencer depuis le dossier pays. Voir `references/moteurs/README.md`.
