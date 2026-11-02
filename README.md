# genealogie-france-skill

Compétence (skill) de généalogie pour agents IA (Claude Code, Codex et autres runtimes compatibles Agent Skills), adaptée à la recherche en histoire familiale en France.

## Origine du projet

Ce dépôt est une adaptation du projet [ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) de Denis Shiryaev (@DenisSergeevitch), publié sous licence MIT. La méthode (preuve traçable, séparation du document et de son interprétation, statuts de preuve, groupes d'indépendance, registres CSV, audit) vient de ce projet. Le contenu régional est réécrit pour la France.

## Ce qui est repris, ce qui change

- Repris et traduit : méthode de preuve (protocole, statuts, groupes d'indépendance), registres CSV, scripts d'audit, d'initialisation et de hachage, import FamilySearch par fragments locaux, modèles de rapport, une partie des cas d'évaluation.
- Réécrit pour la France : juridictions historiques, noms et variantes, démarches et droits d'accès, stratégie de sources, catalogue de sources vérifiées, cinq dossiers thématiques (guerres mondiales, Alsace-Moselle, Algérie et outre-mer, persécutions et déportations, filiations particulières).
- Ajouté : colonne `information_quality` du registre des artefacts, script de recherche locale dans les fichiers de décès de l'Insee, évaluations propres à la France, guide pour ajouter un pays.
- Non repris : tout ce qui est propre à l'ex-URSS (sources russes, certificats, modèles de demande aux archives russes).

## Principe d'honnêteté

Chaque fichier de référence porte une date de vérification et une section « Sources consultées » qui liste ce qui a été lu et ce qui ne l'a pas été. Tout ce qui n'est pas confirmé est marqué « à vérifier ». Les sites fermés aux robots ne sont pas contournés.

## Architecture

```
references/
  socle/        méthode, preuve, vie privée, navigation, GEDCOM (tous pays)
  pays/fr/      France ; pays/_gabarit/ pour en ajouter d'autres (docs/ajouter-un-pays.md)
  thematiques/  guerres, Alsace-Moselle, outre-mer, persécutions, filiations
  moteurs/      portails et normes transnationales (aucune fiche écrite pour l'instant)
scripts/        audit, initialisation, hachage, FamilySearch local, Insee, rapports
evals/          cas de contrôle du raisonnement
tests/          tests automatiques (python3 -m pytest -q tests)
```

## État

Version de travail, dépôt privé. Les fichiers de référence sont écrits ; de nombreux points restent « à vérifier » (voir [TODO.md](TODO.md)) : textes officiels non lus (Légifrance), sites fermés aux robots, pages réservées aux abonnés. Aucun accès automatisé aux portails d'archives n'est fourni : le skill est une couche de méthode et de preuve.

## Données personnelles

Aucune donnée de cas réel ne doit être placée dans ce dépôt. Les dossiers de cas se créent hors du dépôt ; le `.gitignore` exclut les noms de dossiers usuels.

## Licence

[MIT](LICENSE) © 2026 Denis Shiryaev, © 2026 Gaël Urvoy.

## Exemples

Le dossier `exemples/` contient deux dossiers de recherche entièrement fictifs, remplis avec ce skill, pour voir ce qu'il produit.

État de la bêta, ce qui est testé et ce qui ne l'est pas : [docs/etat-de-la-beta.md](docs/etat-de-la-beta.md).
