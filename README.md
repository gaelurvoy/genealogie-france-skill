# genealogie-france-skill

Compétence (skill) de généalogie pour agents IA (Claude Code, Codex et autres runtimes compatibles Agent Skills), adaptée à la recherche en histoire familiale en France.

## Origine du projet

Ce dépôt est une adaptation du projet [ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) de Denis Shiryaev (@DenisSergeevitch), publié sous licence MIT. La méthode (preuve traçable, séparation du document et de son interprétation, statuts de preuve, groupes d'indépendance, registres CSV, audit) vient de ce projet. Le contenu régional est réécrit pour la France.

## Ce qui est repris, ce qui change

- Repris : registres CSV, script d'audit, modèles de rapport. Le protocole de preuve complet reste à traduire.
- Traduit en français : scripts, messages et modèles.
- Réécrit : juridictions historiques, sources, variantes de noms et cadre légal pour la France (en cours).
- Non repris : tout ce qui est propre à l'ex-URSS (sources russes, certificats, modèles de demande aux archives russes).

## État

Version de travail, dépôt privé.

- Fait : socle (licence, registres, scripts traduits, 40 tests) et SKILL.md français.
- À faire : les 19 fichiers de `references/` cités par le SKILL.md (voir [TODO.md](TODO.md)).

Tant que ces références ne sont pas écrites, le skill n'est pas utilisable de bout en bout.

## Données personnelles

Aucune donnée de cas réel ne doit être placée dans ce dépôt. Les dossiers de cas se créent hors du dépôt ; le `.gitignore` exclut les noms de dossiers usuels.

## Licence

[MIT](LICENSE) © 2026 Denis Shiryaev, © 2026 Gaël Urvoy.
