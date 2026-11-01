# France : sources de départ

Lire ce fichier à l'étape de choix des collections. Le registre factuel est `references/pays/fr/sources.json` ; un test (`tests/test_sources_fr.py`) vérifie que chaque entrée du registre figure ici. Méthode de choix et d'ordre : `references/pays/fr/strategie-de-sources.md`. Droits d'accès : `references/pays/fr/demarches-administratives.md`.

**Vérifié le 1er novembre 2026.** Ce catalogue est volontairement court : il ne contient que des sources dont une page a pu être lue. Une source absente n'est pas écartée ; elle n'a simplement pas encore été vérifiée. Ne jamais ajouter une entrée de mémoire.

## Niveaux de vérification

| Niveau | Sens |
|---|---|
| `officiel-lu` | page ou document de l'organisme producteur ou de sa tutelle, lu directement |
| `article-presse-specialisee` | article daté de la Revue française de Généalogie : bonne piste, non officielle, peut être périmée |
| `non-verifie` | non lu ou illisible : à contrôler avant tout usage |

Un niveau `officiel-lu` décrit ce que la page dit du fonds, pas la qualité de la base. Les conditions d'accès (gratuit, compte, abonnement) sont indiquées seulement quand la page lue les donne ; sinon elles sont **à vérifier sur le site**.

## 1. Services d'archives

- **Archives départementales** (`departementales`) : chaque département a son site et son cadre de classement. Fonds usuels : registres paroissiaux, état civil, tables décennales, recensements, registres matricules (série R dans un des départements consultés), notaires (série 5 E), enregistrement (séries C et 3 Q). Dates et séries varient : lire le site du département concerné. Sources : fiches de Maine-et-Loire et de Vaucluse, voir `strategie-de-sources.md`, section 6.
- **FranceArchives** (`francearchives`) : <https://francearchives.gouv.fr/>. Portail national ; d'après le ministère de la Culture, le « Portail généalogie » (moteur sur plusieurs bases nominatives) est remplacé progressivement par une base de noms de FranceArchives. Le site n'est pas lisible sans JavaScript : contenu et accès **à vérifier**.
- **Archives nationales d'outre-mer** (`anom`) : <https://anom.archivesnationales.culture.gouv.fr/>. À Aix-en-Provence. Archives des ministères et secrétariats d'État chargés des colonies (XVIIe-XXe siècle) et archives transférées des anciennes colonies et de l'Algérie entre 1954 et 1962. Bases en ligne citées : état civil, dossiers individuels de condamnés au bagne, Ulysse (images), Personnes et Familles, registres matricules militaires. Salle de lecture ouverte à toute personne de 15 ans ou plus, avec pièce d'identité en cours de validité. Voir `references/thematiques/algerie-et-outre-mer.md` (à venir).
- **Archives de Paris** (`archives-paris`) : <https://archives.paris.fr/>. D'après un article de mai 2019 : naissances 1860-1924, mariages 1860-1943 et décès 1860-1986 numérisés ; tables décennales 1860-1932 puis compléments ; avant 1860, registres détruits en 1871 et quelques actes reconstitués. Situation de 2019 : **à vérifier** sur le site.

## 2. Bases militaires et d'honneur

- **Mémoire des hommes** (`memoire-des-hommes`) : <https://www.memoiredeshommes.sga.defense.gouv.fr/>. Service historique de la Défense. Fonds en ligne d'après la plaquette 2023 : Morts pour la France, journaux des marches et opérations, livres d'or, fusillés, déportés, militaires décédés 1939-1945, Alsaciens-Mosellans incorporés de force, registres matricules et d'enrôlement (Ancien Régime au XIXe siècle), inscription maritime de certains quartiers, bagne de Brest, militaires décédés en opérations extérieures depuis 1963. La plaquette ne mentionne pas de fonds sur les prisonniers. Le site n'a pas pu être lu par l'outil : accès **à vérifier**. Voir `references/thematiques/guerres-mondiales.md` (à venir).
- **Grand Mémorial** (`grand-memorial`) : d'après le ministère de la Culture, registres matricules des soldats français de la Première Guerre mondiale, classes 1887 à 1921, et base des Morts pour la France 14-18. Adresse et accès **à vérifier**.
- **Base Léonore** (`leonore`) : titulaires de la Légion d'honneur décédés avant 1977, environ 390 000 dossiers d'après la fiche du ministère de la Culture ; originaux aux Archives nationales ou à la Grande Chancellerie. Adresse et accès **à vérifier**.

## 3. Décès récents

- **Fichier des personnes décédées de l'Insee** (`insee-deces`) : <https://www.data.gouv.fr/datasets/fichier-des-personnes-decedees/>. Décès depuis 1970, publication mensuelle, Licence Ouverte 2.0. Ne certifie pas qu'une personne est décédée ou vivante ; un fichier d'opposition des ayants droit existe. Détails : `strategie-de-sources.md`, section 8.

## 4. Presse et livres

- **Gallica** (`gallica`) : <https://gallica.bnf.fr/>. Bibliothèque numérique de la BnF et de partenaires : presse et périodiques, livres, manuscrits, partitions, enregistrements sonores, images et cartes. La page lue indique la gratuité de l'application mobile ; celle du site et la recherche en plein texte ne sont pas précisées : **à vérifier**.
- **RetroNews** (`retronews`) : <https://www.retronews.fr/>. Service de presse de la BnF, archives de presse de 1631 à 1954, plus de 2 000 titres. Connexion et abonnement proposés ; ce qui est gratuit n'est pas précisé : **à vérifier**.

## 5. Agrégateurs et arbres en ligne

Leurs arbres sont des pistes `lead-only` (`strategie-de-sources.md`, section 7).

- **FamilySearch** (`familysearch`) : <https://www.familysearch.org/>. Un article d'août 2025 cite des collections françaises récentes : Aude (registres paroissiaux et d'état civil 1537-1882), Ariège (1583-1923), recensements du Calvados, de la Marne et des Hautes-Alpes, registres de la Martinique. Les collections indexées se cherchent par nom ; les non indexées par la recherche d'images, puis le département. Compte et gratuité non précisés dans l'article : **à vérifier**. Port du script FamilySearch du projet d'origine : voir `references/pays/fr/familysearch.md` (à venir).
- **Geneanet** (`geneanet`) : <https://www.geneanet.org/>. **Non vérifié** : le site n'a pas pu être lu. Usage connu : arbres en ligne, fonds d'archives, relevés collaboratifs ; à confirmer.
- **Filae** (`filae`) : <https://www.filae.com/>. **Non vérifié** : redirection sans issue lors de la vérification.

## À vérifier ensuite

Sources non encore examinées, à lire avant de les inscrire : Archives nationales (Pierrefitte), Service historique de la Défense (Vincennes), Centre des archives du personnel militaire de Pau, service central d'état civil de Nantes (téléservice), Archives nationales du monde du travail, Cassini-EHESS, code officiel géographique de l'Insee, dictionnaire topographique du CTHS, portails régionaux et départementaux d'archives, projets de relevés collaboratifs et cercles généalogiques, Légifrance (Journal officiel, naturalisations), sites de cimetières, bibliothèques numériques régionales.

## Formats de liens de recherche

Aucun format d'adresse de recherche n'a encore été testé pour la France. Ne pas deviner la syntaxe : passer par le formulaire du site, puis noter l'adresse obtenue et les filtres appliqués. Quand un format est testé, l'ajouter ici avec la date d'essai, sans donnée de personne vivante dans l'exemple.

## Ajouter une source

1. Lire une page du site ou un document de l'organisme (pas un résumé de forum).
2. Ajouter l'entrée à `sources.json` : `id`, `name`, `url` (ou `null`), `publisher`, `category`, `coverage`, `access`, `level`, `basis` (adresses lues).
3. Décrire l'entrée dans ce fichier avec l'identifiant entre accents graves et l'adresse, en séparant ce que la page dit de ce qui reste à vérifier.
4. Lancer `python3 -m pytest -q tests`.

## Sources consultées le 1er novembre 2026

- [Ministère de la Culture, fiche des ANOM](https://www.culture.gouv.fr/espace-documentation/Repertoire-des-ressources-documentaires/Archives/archives-nationales-d-outre-mer-anom) : adresse, fonds, bases en ligne, conditions d'accès à la salle de lecture.
- [Ministère de la Culture, bases de données](https://www.culture.gouv.fr/espace-documentation/Bases-de-donnees) : Léonore, Portail généalogie remplacé par la base de noms de FranceArchives, Grand Mémorial.
- [Plaquette des fonds en ligne sur Mémoire des hommes, 2023](https://www.memoiredeshommes.sga.defense.gouv.fr/fr/_depot_mdh/_depot_front/articles/4881/plaquette-des-fonds-en-ligne-sur-memoire-des-hommes-2023_doc.pdf)
- [data.gouv.fr, Fichier des personnes décédées](https://www.data.gouv.fr/datasets/fichier-des-personnes-decedees/)
- [Gallica](https://gallica.bnf.fr/) et [RetroNews](https://www.retronews.fr/) : pages d'accueil.
- [Revue française de Généalogie, Archives de Paris (28 mai 2019)](https://www.rfgenealogie.com/infos/archives-de-paris-les-naissances-en-ligne-jusqu-en-1918-et-les-mariages-jusqu-en-1943)
- [Revue française de Généalogie, FamilySearch étoffe ses fonds français (1er août 2025)](https://www.rfgenealogie.com/infos/familysearch-etoffe-ses-fonds-francais)
- Fiches des Archives départementales de [Maine-et-Loire](https://archives.maine-et-loire.fr/fileadmin/rechercher_consulter/conseils_recherche/FICHE_RECHERCHES_GENEALOGIQUES.pdf) et de [Vaucluse](https://archives.vaucluse.fr/fileadmin/Minisites/Archives/00_AD_PDF_DOCX_XLS_PPT/A_accueil/a_lire/20200615_plaquette_rech_gen.pdf).
- Illisibles ou refusés lors de la vérification : FranceArchives (JavaScript requis), Mémoire des hommes et ANOM (accès refusé aux robots, non contourné), Geneanet, Filae.
- Structure du catalogue : adaptée de `seed-sources.md` du projet d'origine (MIT).
