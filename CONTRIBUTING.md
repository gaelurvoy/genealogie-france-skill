# Contribuer

Ce skill est une bêta (voir [docs/etat-de-la-beta.md](docs/etat-de-la-beta.md)). Les retours les plus utiles viennent de vrais dossiers.

## Avant de partager quoi que ce soit

- **Ne publiez jamais** d'image d'acte, de livret de famille ou de document concernant une personne vivante, ni de coordonnées. Un acte ancien d'une personne décédée depuis longtemps peut être décrit, mais pas son image si elle n'est pas libre de droit.
- Décrivez la pièce plutôt que de la joindre : type d'acte, époque, région, ce qu'elle contient, sans les noms si possible.
- Les dossiers de recherche réels restent **hors de ce dépôt**. Le `.gitignore` bloque les images et les dossiers `dossier-*/`.

## Ce qui aide

- Une réponse du skill qui vous a paru fausse ou trop sûre d'elle : la demande, la réponse et ce qui aurait dû être dit.
- Une règle de droit ou un délai à corriger, avec la source officielle.
- Un cas d'évaluation à ajouter (`evals/`) : une demande, et ce qu'une bonne réponse doit contenir.
- L'ajout d'un pays : voir [docs/ajouter-un-pays.md](docs/ajouter-un-pays.md).

## Tests

```
python3 -m unittest discover -s tests
```

Chaque fichier de référence doit porter une date de vérification, une liste de sources (y compris celles non lues) et marquer « à vérifier » tout ce qui n'est pas confirmé.
