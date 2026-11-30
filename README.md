# genealogie-france-skill

![Deux arbres qui dérivent du même acte comptent pour une source ; un acte et un recensement indépendants comptent pour deux](docs/images/couverture.svg)

**Un skill de généalogie pour la France, fondé sur la preuve : il sépare le document de son interprétation et compte les sources honnêtement.**

Un assistant de recherche généalogique pour la France, qui s'utilise avec Claude. Sa spécialité : **ne pas se tromper sur ce qui est prouvé**.

> **Bêta (version 0.1).** Utilisable, mais peu éprouvé. Lisez d'abord [ce qui est testé et ce qui ne l'est pas](docs/etat-de-la-beta.md).

## À quoi ça sert

Quand on cherche ses ancêtres, les erreurs viennent rarement d'un manque de recherche. Elles viennent de conclusions trop rapides : deux arbres en ligne qui se copient comptés comme deux confirmations, deux homonymes fusionnés, une recherche vide prise pour la preuve qu'un acte n'existe pas, une filiation déduite d'un nom.

Ce skill apprend à Claude à travailler comme un généalogiste prudent :

- **Il sépare le document de son interprétation.** Chaque pièce (acte, fiche, arbre, souvenir familial) est enregistrée avec ce qu'elle dit, de qui elle tient son information et à quelle distance de l'événement.
- **Il compte les preuves honnêtement.** Deux documents qui dérivent de la même source comptent pour une seule. Un statut (« une source », « corroboré »…) n'est relevé que si les pièces le justifient.
- **Il dit ce qui est établi, probable et non établi**, avec la prochaine pièce à chercher.
- **Il lit les actes avec prudence** : lecture proposée, passages douteux entre crochets, jamais de mot inventé pour boucher un trou.
- **Il connaît le cadre français** : délais de communication des actes, deux portes (guichet de l'état civil et archives), Alsace-Moselle, Algérie et outre-mer, guerres, persécutions, filiations particulières, règles sur l'ADN.
- **Il protège** : pas de recherche de personnes vivantes, pas de contournement des sites fermés aux robots, pas de téléversement de vos documents sans votre accord.

Il **ne remplace pas** les archives, Geneanet ou FamilySearch : c'est vous qui allez chercher les pièces. Il vous aide à savoir où chercher, à les lire, à les ranger et à conclure sans vous tromper.

## Un exemple

Un acte de naissance de 1893 en Alsace, en allemand, ne nomme pas le père ; une mention en marge dit qu'il a reconnu l'enfant en 1896. Question : qui est le père ?

Le skill répond, en substance : « Père non établi par cet acte, mais pas inconnu. La reconnaissance de 1896 est la seule pièce qui l'établirait directement ; il faut la chercher. Les pièces de 1919 vont dans le même sens, mais je ne les compte pas comme indépendantes tant que leur origine est inconnue. Le récit familial est conservé comme piste, sans source. Un homonyme est possible, je le garde séparé. »

Le dossier complet, **entièrement fictif**, est dans [exemples/dossier-weber](exemples/dossier-weber), avec un autre exemple, [dossier-martin](exemples/dossier-martin).

## Usage responsable

Une généalogie, c'est de l'histoire de famille, pas de la surveillance. Le skill est conçu pour :

- **ne pas chercher de personnes vivantes** et ne pas aider à remonter à l'identité d'un parent protégé par le secret (naissance sous X : il renvoie vers le CNAOP) ;
- **ne pas contourner** les sites qui refusent les robots, ni les règles de communication des actes (délais, copies intégrales réservées à certains demandeurs) ;
- **ne rien téléverser** de vos documents sans votre accord, et ne jamais demander un mot de passe dans la conversation ;
- **dire ce qu'il n'a pas vérifié** : le droit et les règles d'accès évoluent, chaque fichier de référence indique sa date de vérification et ce qui n'a pas été lu.

## Comment l'essayer

Prérequis : Claude Code (ou un autre outil compatible avec les skills d'agents), Python 3.

1. Copiez ce dépôt dans le dossier des skills de votre outil (pour Claude Code : un dossier `genealogie-france` dans `~/.claude/skills/`, à vérifier selon votre version).
2. Créez un dossier de recherche **hors de ce dépôt** :
   ```
   python3 scripts/init_case.py --case-dir ~/recherches/mon-dossier --research-question "Qui sont les parents de ... ?"
   ```
3. Dans Claude, travaillez depuis ce dossier : décrivez ce que vous savez, donnez vos pièces (transcriptions ou images) et posez votre question.
4. À chaque étape, Claude met à jour les registres CSV du dossier et peut lancer `scripts/audit_evidence.py` pour contrôler la cohérence.

Ne placez jamais de scans ni de données de personnes vivantes dans ce dépôt (voir [CONTRIBUTING.md](CONTRIBUTING.md)).

## Ce qu'il contient

```
SKILL.md        règles impératives et façon de travailler
references/
  socle/        méthode, preuve, vie privée, navigation, GEDCOM (tous pays)
  pays/fr/      France (référence) ; pays/de, it, es : premiers jets expérimentaux (nombreux points « à vérifier »)
  pays/_gabarit/ pour en ajouter d'autres (docs/ajouter-un-pays.md)
  thematiques/  guerres, Alsace-Moselle, outre-mer, persécutions, filiations
  moteurs/      portails transnationaux (rien d'écrit pour l'instant)
scripts/        audit, initialisation, hachage, FamilySearch local, Insee, évaluations
evals/          cas de contrôle du raisonnement
exemples/       dossiers fictifs
tests/          tests automatiques (python3 -m unittest discover -s tests)
```

Chaque fichier de référence porte une date de vérification et une liste de sources, y compris celles qui n'ont pas été lues. Tout ce qui n'est pas confirmé est marqué « à vérifier » (voir [TODO.md](TODO.md)).

## Origine

Adaptation du projet [ex-ussr-kinship-research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research) de Denis Shiryaev (@DenisSergeevitch), sous licence MIT. La méthode de preuve (statuts, groupes d'indépendance, registres CSV, audit) vient de ce projet. Le contenu régional est réécrit pour la France ; la colonne `information_quality`, la recherche locale dans les fichiers de décès de l'Insee et les évaluations françaises sont ajoutées. Détails dans [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Licence

[MIT](LICENSE) © 2026 Denis Shiryaev, © 2026 Gaël Urvoy.
