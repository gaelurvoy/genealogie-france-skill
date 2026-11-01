# FamilySearch : recherche ciblée, lecture des images et connexion MCP

Lire ce fichier pour chercher un acte par lieu ou par numéro DGS, pour analyser des extraits déjà obtenus légalement, ou si une connexion FamilySearch MCP est disponible. Un index prêt à l'emploi aide à trouver le bon document ; les images non indexées se lisent selon la section 5. Règles de navigation, de connexion et de CAPTCHA : `references/socle/navigation-et-captcha.md`. Choix des sources : `references/pays/fr/strategie-de-sources.md`.

**Vérifié le 1er novembre 2026** : les conditions d'utilisation de FamilySearch ont été lues (section 2) ; les collections françaises citées viennent d'un article de presse spécialisée d'août 2025 (section 6). Les chemins de menu du site peuvent changer : les vérifier à l'écran.

## 1. Portée

FamilySearch propose des index (recherche par nom) et des images numérisées de registres, avec ou sans index. Un index aide à trouver une image ; il n'est ni un original ni une confirmation indépendante de l'acte qu'il décrit. Le contenu des arbres FamilySearch est un ensemble de pistes, pas de preuves (`strategie-de-sources.md`, section 7).

Si une connexion FamilySearch MCP est disponible, faire les recherches et lectures structurées selon la section 7. Vérifier le schéma réel de recherche : tous les serveurs ne prennent pas en charge le DGS, la collection, les dates, les parents ou la consultation des images. Pour une opération indisponible, utiliser la voie du navigateur. Une connexion MCP ne veut pas dire qu'un registre est indexé ou accessible en entier.

## 2. Périmètre et accès

1. Établir à partir de la question le lieu historique, la paroisse ou la commune, la confession et les années (`references/pays/fr/juridictions-historiques.md`). Dans l'interface ordinaire (Rechercher, Images, Catalogue), trouver les registres pertinents par lieu ou DGS et vérifier la description de la partie concernée.
2. Utiliser la session de navigateur légitime existante et les outils standards de l'environnement pour une recherche et une consultation ciblées. Vérifier les actes pertinents par les noms, les proches, les témoins et les éléments distinctifs, en conservant le lien stable et le fragment minimal, seulement quand la source l'autorise.
3. Respecter les [conditions d'utilisation de FamilySearch](https://www.familysearch.org/en/legal/terms). D'après la section « Code of Conduct » lue le 1er novembre 2026, sauf autorisation écrite préalable, il est interdit d'utiliser un logiciel, une technologie ou un appareil pour télécharger en masse, extraire le contenu (scraping) ou collecter des informations du site ; il est aussi interdit de contourner les contrôles mis en place. Ne pas télécharger un registre entier. Connexion, CAPTCHA et restrictions : `navigation-et-captcha.md`.
4. Dans le plan de travail, noter la requête, l'acte consulté et la prochaine étape utile.

## 3. Fragment autorisé

Dans l'acte pertinent, conserver les graphies d'origine, le texte observé, l'adresse, l'heure et l'étendue réellement consultée. Ne pas exiger de conserver tous les résultats. Exemple de schéma (remplacer les valeurs par les valeurs réelles ; l'exemple est fictif) :

```json
{
  "url": "https://www.familysearch.org/en/search/record/results",
  "captured_at": "2026-11-01T12:00:00Z",
  "scope": {"description": "Un acte pertinent par lieu et années", "query": "Requête réelle"},
  "index_state": "indexed",
  "rows": [{
    "url": "https://www.familysearch.org/ark:/61903/1:1:EXEMPLE",
    "name": "Jean Dupont",
    "text": "Texte observé de l'acte, mentionnant Marie Martin",
    "image_url": ""
  }]
}
```

Si aucun identifiant ARK propre à l'acte n'est visible, utiliser le lien réel de l'image `/ark:/61903/3:1:...` et une étiquette stable `observed_id` dans la ligne, par exemple `<DGS>:<vue>:<numéro de ligne>`. C'est une étiquette locale d'observation, pas un identifiant de source ni une preuve d'identité. Le champ `people` peut contenir les `name` et `label` observés des proches et des témoins ; conserver les libellés sans les transformer en parentés établies.

## 4. État ambigu

Un JSON vide `{}`, un panneau vide, un chargement inachevé ou une connexion réussie ne prouvent ni l'accès à la vue ni l'absence d'index. Conserver `index_state: "unresolved"`, `rows: []`, l'adresse, le contexte et le message observé dans `state_evidence`. En cas de refus d'accès, utiliser `index_state: "blocked"`. `not-indexed` n'est admis qu'avec un message explicite de la source conservé dans `state_evidence` ; il ne signifie pas qu'il n'y a personne sur l'image. Les fragments incomplets ont toujours `coverage.complete: false` et ne ferment pas la recherche dans le registre.

## 5. Lire une image non indexée

Quand l'index manque ou ne trouve rien, ouvrir l'image du registre :

1. Identifier le registre par lieu, période et type d'actes (Images, puis le pays et le département ; l'article de 2025 décrit ce chemin pour les collections non indexées, et précise qu'il donne aussi accès aux images de collections déjà indexées, ce qui sert à vérifier une indexation).
2. Parcourir les vues par pas raisonnables. Utiliser les **tables annuelles** (à la fin du registre) ou **décennales** (`juridictions-historiques.md`, section 2) pour trouver le numéro d'acte ou la page, puis ouvrir l'acte.
3. Noter le numéro de vue, le numéro d'acte et la date exacte ; lire l'acte entier, y compris les mentions marginales.
4. Pour les registres anciens en latin ou en écriture difficile : `noms-et-variantes.md`, section 4. Ne pas se fier à une lecture automatique seule.
5. Un parcours partiel ne prouve pas l'absence d'un acte : noter les vues réellement consultées.

## 6. Collections françaises : exemples d'août 2025

D'après un article de la Revue française de Généalogie du 1er août 2025, des collections ajoutées ou mises à jour entre mars et juin 2025 : Aude (registres paroissiaux et d'état civil, 1537-1882), Ariège (1583-1923), recensements du Calvados (1856, 1891), de la Marne (1896) et des Hautes-Alpes (1896), registres paroissiaux et d'état civil de la Martinique. Les collections indexées se cherchent par nom, avec des critères facultatifs (genre, lieu, conjoint ou parent) via « Rechercher > Documents » ; les collections non indexées via « Rechercher > Images ». L'article ne dit pas si un compte est nécessaire ni si l'accès est gratuit : **à vérifier sur le site**. Les collections évoluent : vérifier la couverture réelle avant de conclure.

## 7. Connexion MCP

### Connexion et but

Découvrir les outils réellement disponibles et lire le schéma des opérations utiles. Si un diagnostic d'authentification existe, vérifier le compte, l'environnement et les droits ; l'absence d'un outil de nom précis (par exemple `auth_status`) ne bloque pas les opérations disponibles.

Utiliser l'arbre et le lieu de résultat choisis par l'utilisateur. La connexion ne les change pas et n'élargit pas la demande : la présence de FamilySearch n'envoie pas automatiquement vers lui un résultat destiné à un GEDCOM local ou à un autre lieu choisi. Un doute sur le compte ou sur l'arbre cible bloque l'écriture concernée, pas toute la recherche. Distinguer l'environnement de production d'un environnement de test : une opération réussie en bêta ne confirme pas une modification en production.

### Recherche et lecture

La recherche structurée, la lecture d'un profil et la consultation d'une image d'archive n'ont pas les mêmes capacités. Vérifier les filtres et la pagination pris en charge ; ne pas transmettre un DGS, des dates ou des parents comme si tout serveur les acceptait. Si un filtre ou une consultation manque, passer par la voie du navigateur (sections 2 et 5).

Une réponse vide ou tronquée n'établit pas l'absence d'un acte : évaluer la couverture et le chargement selon `references/socle/validation-des-resultats.md`. Une consultation indisponible ne signifie pas qu'il n'y a pas de document et n'arrête pas les autres pistes.

Conserver dans le dossier existant les identifiants et ARK FamilySearch stables, la requête, l'heure de lecture, les champs d'origine, les liens et l'étendue réellement consultée. Arbre et suggestions sont du matériel de départ ; affirmations, résolution d'identité, chaque lien de parenté et dépendance des copies s'évaluent selon `protocole-de-preuve.md`. La description d'une source ou les Memories ne remplacent pas la lecture du document.

### Modifications autorisées

Les modifications ordinaires prévues par la demande et l'autorisation existante se font sans redemander à chaque étape. Avant de modifier, lire la fiche cible et vérifier la correspondance des personnes, des faits et des liens. Utiliser le schéma réel de l'opération, conserver motifs et sources ; ne pas remplacer en silence des données d'autrui ni ajouter un second parent du seul fait du mariage avec le premier.

Si l'interface ne permet pas d'exprimer clairement une hypothèse ou la zone voulue (par exemple un arbre privé distinct), conserver le résultat dans le dossier et ne laisser en attente que ce transfert. La présence d'un outil d'écriture générique ne prouve pas qu'il prenne en charge l'arbre choisi ; ne pas utiliser un autre périmètre pour réussir techniquement. Ne pas inventer un statut vivant ou décédé, des droits ou des informations manquantes pour réussir une opération.

Après écriture, relire le résultat, noter l'ID distant et sa correspondance avec l'ID local. Après un délai dépassé, une coupure ou une réponse ambiguë, vérifier d'abord si la modification a été appliquée ; ne pas répéter automatiquement une écriture non idempotente. Un code de réussite ne prouve pas l'exactitude du contenu.

Comparer une version de recherche modifiée avec les informations déjà saisies ; ne pas supprimer personnes et liens automatiquement parce qu'ils manquent dans un nouvel export. Suivre les règles de vie privée et de coordination en gardant les contradictions.

### Accès, vie privée et configuration

La connexion est faite par l'utilisateur, par la voie normale. Ne pas extraire de cookies ni de jetons, ne pas contourner de protection ; ordre de connexion et restrictions réelles : `navigation-et-captcha.md`. Un serveur connecté n'annule ni les conditions de la source, ni les limites, ni les restrictions d'accès à une image.

Données de personnes vivantes, fichiers privés et publication : `references/socle/vie-privee-et-securite.md`, en conservant les autorisations déjà données. Ne pas supposer que Memories ou les fiches d'un arbre public sont privées par défaut : juger la visibilité réelle de l'opération choisie séparément de la citation. Ne pas activer le transfert de fichiers du seul fait d'avoir l'autorisation de modifier faits ou liens.

Configurer à la demande de l'utilisateur et selon la documentation du client et du serveur choisis, en conservant les réglages existants et en limitant l'accès à la tâche. Une connexion MCP n'exige pas d'installer une implémentation tierce précise ni de changer de navigateur. Ne pas proposer d'extraire une session de navigateur ni de masquer le client pour se connecter ou contourner un refus.

Dans le compte rendu, distinguer les modifications vérifiées des propositions et des blocages. `audit_evidence.py` contrôle les registres locaux, pas l'arbre distant ; confirmer la liste de ce qui a été saisi en relisant les fiches cibles.

## 8. Analyse locale

Exécuter les commandes depuis le dossier du skill ou avec un chemin absolu. `<dossier>` est un dossier de cas existant, hors du skill.

```bash
python scripts/familysearch.py browser-import <dossier>/sources/fs-fragment.json --surnames 'Martin' --out <dossier>/sources/fs-analysis.json
```

L'outil lit uniquement les fichiers indiqués, cherche dans les noms et le texte observés, ne contacte pas FamilySearch et ne pilote pas le navigateur. Pour plusieurs fragments, passer plusieurs fichiers. `--surnames` et `--beacons` acceptent des expressions régulières Python ; `--config` donne des dictionnaires étiquette → expression dans `surnames` et `beacons`. La recherche porte sur tous les participants enregistrés et sur les variantes de nom, pas seulement sur la personne principale.

## 9. Transfert dans le dossier

```bash
python scripts/register_search.py --case-dir <dossier> --input <dossier>/sources/fs-analysis.json --research-goal "Vérifier des candidats parents"
python scripts/audit_evidence.py --case-dir <dossier>
```

Les candidats locaux trouvés et la couverture réelle sont transférés. Les instantanés JSON sont conservés avec leur SHA-256 ; une réimportation ne crée pas de doublon et n'écrase pas une évaluation manuelle, et un acte modifié reçoit un instantané distinct. Un échec entre l'écriture des deux CSV se corrige en relançant la même commande.

L'import automatique ne crée ni personnes, ni affirmations, ni liens, ni évaluation d'indépendance. Vérifier l'original par le lien et attribuer le groupe du document source ; son index et son image ne sont pas des confirmations indépendantes. Un `independence_group` vide avant vérification produit l'avertissement attendu de l'audit. Ne pas ranger de fichiers de recherche ni d'exemples privés dans le skill.

## Sources consultées le 1er novembre 2026

- [Conditions d'utilisation de FamilySearch](https://www.familysearch.org/en/legal/terms) : section « Code of Conduct », interdiction du téléchargement en masse et de l'extraction sans autorisation écrite préalable.
- [Revue française de Généalogie, « FamilySearch étoffe ses fonds français » (1er août 2025)](https://www.rfgenealogie.com/infos/familysearch-etoffe-ses-fonds-francais) : collections citées, chemins de recherche.
- Méthode, schéma de fragment, états d'index, connexion MCP et commandes : adaptés de `familysearch-indexes.md` et `familysearch-mcp.md` du projet d'origine (MIT).
