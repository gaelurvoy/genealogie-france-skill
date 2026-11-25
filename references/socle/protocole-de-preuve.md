# Protocole de preuve

Lire ce fichier pour évaluer des sources, départager des homonymes, recouper des informations et préparer une conclusion. Il vaut pour tous les pays ; les particularités nationales (types d'actes, accès, langues) sont dans `references/pays/<code>/`.

## Termes

- **Artefact** : objet de recherche conservé, qu'il s'agisse d'un document, d'une page, d'un scan, d'un enregistrement de base, d'une photographie, d'une lettre, d'un entretien, d'un extrait ou d'un résultat de recherche.
- **Affirmation** : une proposition vérifiable, tirée d'un ou plusieurs artefacts.
- **Chaîne de preuve** : le chemin qui va de la source d'origine à l'affirmation. Les copies et les index d'un même original appartiennent à la même chaîne.
- **Indépendance** : absence de document d'origine commun, d'informateur commun ou de copie manifeste.
- **Candidat à l'identité** : un `person_id` distinct qu'on ne peut pas encore fusionner sans risque avec un autre.
- **Arête de parenté** : un lien précis entre deux `person_id`, avec son type et ses preuves.

## Principe de base

On n'évalue pas « la qualité d'un site » mais un enregistrement précis pour une affirmation précise. Une même source peut être solide pour la date d'établissement d'un document et faible pour une date de naissance déclarée des décennies plus tard.

## Évaluer un artefact

### 1. Provenance

Consignez ce qui est connu ; notez explicitement l'inconnu et précisez-le au fil de la recherche :

- l'institution ou le détenteur de l'original ;
- le fonds, la série, la cote, le registre, la page ou la vue, le numéro d'acte ;
- l'identifiant stable de l'enregistrement (ARK, URL pérenne) ;
- le chemin entre l'original et la copie consultée ;
- la date d'accès et l'empreinte SHA-256 si une copie locale est conservée.

Quand les numérotations diffèrent, indiquez séparément le folio et son recto ou verso, la page imprimée, la page du PDF, la vue de la visionneuse et le nom du fichier. La correspondance entre elles doit reposer sur une vérification : un fichier `0153.jpg` n'établit pas à lui seul le folio 153. Pour une partie de double page, indiquez le côté ou la zone ; le début d'un autre registre sur la moitié droite ne change pas l'appartenance de la moitié gauche.

Plusieurs vues peuvent être des photographies différentes d'une même page. Conservez la provenance de chaque fichier obtenu, mais n'ajoutez pas deux fois au périmètre de la recherche des actes photographiés deux fois. Des empreintes différentes signifient des octets différents, pas des actes historiques différents ; l'identité d'un acte s'établit par son contenu et sa cote. En cas de doute, laissez le doublon présumé non résolu.

Une provenance inconnue réduit fortement la valeur d'un artefact, même si l'image paraît convaincante.

### 2. Originalité

Utilisez les catégories :

- `original` : l'original physique ;
- `image-of-original` : scan ou photographie de l'original ;
- `official-extract` : extrait ou copie délivré par l'autorité compétente ;
- `index` : index, table ou fiche ;
- `transcription` : transcription ou relevé ;
- `derivative` : récit, arbre, article, forum ;
- `unknown` : provenance non établie.

Un index aide à trouver l'original, mais ne le remplace pas quand l'image est accessible. Les tables décennales et les tables annuelles sont des index contemporains de l'acte : précieux pour localiser et pour vérifier un négatif, mais ce sont des index.

**Le second exemplaire d'un acte.** Beaucoup d'actes existent en deux exemplaires écrits à la main : sous l'Ancien Régime, le registre du curé et son double déposé au greffe ; pour l'état civil, la collection communale et la collection du greffe, souvent versée aux archives départementales. Deux plumes copiant le même acte donnent deux chances de lire un mot douteux, et c'est souvent plus efficace que n'importe quel traitement d'image. Mais ce sont **deux exemplaires d'un même acte, issus du même informateur et de la même déclaration** : ils partagent le même `independence_group`. Ils améliorent la lecture, pas la corroboration. Les enregistrer comme **deux artefacts distincts** (un `artifact_id` par exemplaire, avec son lieu de conservation) rattachés au même `independence_group`, puis **comparer les deux textes** et noter chaque écart (graphie, date, nom, mention marginale) au lieu de se contenter de dire qu'ils concordent. Un écart entre exemplaires est une information : le consigner à côté de la lecture retenue.

**Matériaux de pages familiales.** Évaluez chacun séparément. Le récit et les dates d'une page sont un témoignage familial dont l'informateur est l'auteur de la page. Le scan d'un document publié sur la même page est une `image-of-original` de provenance « archives familiales, publié sur <site> » ; sa force probante dépend du document lui-même. Si la page ne fait que raconter un document que vous avez déjà, attribuez-leur le même `independence_group`.

### 3. Contemporanéité, informateur et qualité de l'information

Notez quand l'enregistrement a été établi et qui a fourni l'information. Classez ensuite l'information pour l'affirmation en cause :

- **primaire** : fournie par quelqu'un qui a été témoin direct de l'événement ou qui le connaissait de première main (le père qui déclare une naissance du jour) ;
- **secondaire** : rapportée par quelqu'un qui la tient d'un autre (l'âge d'un défunt déclaré par un voisin) ;
- **indéterminée** : on ne sait pas qui l'a fournie.

Un même acte mêle souvent les trois. Un acte de décès peut être primaire pour la date du décès et secondaire pour le lieu de naissance. Une autobiographie peut être directe pour l'identité que la personne se donne, mais intéressée et inexacte. Consignez cette qualification dans la colonne `information_quality` du registre des artefacts (`primary`, `secondary`, `indeterminate`, ou vide si elle n'est pas encore évaluée), et le détail par affirmation dans `reliability_notes`. L'audit signale une valeur inconnue et une qualification `primary` portée par une piste non vérifiée (`lead-only`). Un acte mêlant plusieurs qualités se note par la qualité de l'information qui sert à l'affirmation en cause, pas par une moyenne.

Quelques règles de lecture qui découlent de l'informateur :

- **Un âge déclaré par un tiers ne borne rien.** Quarante ans pour quarante-sept, soixante-neuf pour soixante-six : l'écart est courant. Un acte de mariage qui recopie la date d'un acte de naissance l'emporte sur un âge rapporté, mais il dépend alors de cet acte de naissance (voir « Indépendance »).
- **Le lieu d'un acte n'est pas le lieu d'une personne.** Un mariage se célèbre en général dans la paroisse ou la commune de la mariée ; un enfant naît où son père travaille ; un notaire de chef-lieu reçoit les clients de tout son canton. Le domicile se lit dans le corps de l'acte, jamais dans l'adresse de l'officier public qui l'a reçu. Pour l'origine d'une famille, ce sont souvent les actes des cadets, ou la mention « originaire de », qui renseignent.
- **Une borne n'est pas une date.** « Avant 1750 » ne veut pas dire 1750 : la personne peut être née vingt-cinq ans plus tôt. Comparer deux bornes comme deux dates fabrique des incohérences fictives, une mère de trois ans par exemple. Ne concluez à une contradiction que si la borne va dans le sens de la contradiction : « décédé après 1828 » n'interdit pas un enfant en 1840 ; « décédé avant 1913 » interdit un enfant en 1950.
- **Une date de rang n'est pas une date d'événement.** Dans les sources administratives et militaires, une ancienneté, un rang ou une date d'effet peuvent être reportés rétroactivement. Deux sources peuvent donner deux dates différentes sans qu'aucune se trompe ; chacune était vraie à sa date d'établissement.

### 4. Caractère direct

- `direct` : l'enregistrement nomme directement le lien ou l'événement à vérifier ;
- `indirect` : le lien se déduit d'un ensemble d'indices ;
- `negative` : l'enregistrement attendu est absent alors que la couverture complète est démontrée ;
- `lead-only` : le matériau ne fait qu'orienter la recherche.

### 5. Lisibilité

Utilisez `clear`, `partial`, `poor`, `unreadable`. Ne transformez pas une lecture douteuse en nom certain. Conservez le fragment, la page et les lectures alternatives. Marquez `[illisible]` ce qui ne se lit pas et `[présumé : ...]` une lecture supposée. Un nom propre qu'on n'a pas examiné à une résolution suffisante s'écrit `[non lu]` : combler un blanc avec ce qui est plausible est la mécanique qui fabrique un ancêtre.

**Ordre de confiance entre lectures divergentes d'un même mot** : l'image du registre lue par une personne, puis un indexeur qui a travaillé sur l'original, puis une lecture automatique (OCR, reconnaissance d'écriture, modèle). Consignez le désaccord et laissez la valeur au statut `hypothesis` tant qu'il n'est pas tranché.

#### Vérification visuelle de la lecture

À appliquer aux tableaux manuscrits et aux passages dont la lecture pèse sur une conclusion. Pour un acte clair, un contrôle ciblé suffit ; les relectures servent à lever un doute précis, pas à faire du nombre.

- **D'abord la structure.** Distinguez les lignes, colonnes, titres, limites de groupe familial et ajouts visibles. Si un titre est coupé, nommez provisoirement les colonnes par leur position ; ne supposez pas le type de document attendu. Au besoin, ouvrez la page entière ou les actes voisins, et notez ce qui vient de ce contexte.
- **Respecter la disposition.** Ne fusionnez pas des personnes de lignes différentes, des chiffres de colonnes voisines ni une mention tardive avec le texte principal. Distinguez la case vide, le texte illisible et le signe de répétition (« idem », guillemets). Si le destinataire d'une mention marginale est incertain, gardez-la à part sans l'attribuer.
- **Taille du fichier et conditions d'affichage.** Un grand original peut être affiché réduit par l'outil. Si les lettres sont trop petites, ouvrez une découpe de l'original et rapprochez-la de la ligne ou de la page entière. Gardez le lien entre la découpe et sa source : identifiant ou chemin, et coordonnées de la zone en pixels. Un simple agrandissement ne crée aucun détail, et la taille du fichier ne prouve pas la résolution réellement perçue. Arrivé à la résolution native, on s'arrête : le mot reste `[non lu]`. Des traits redessinés par un outil génératif ne peuvent pas servir de preuve de ce qui est écrit dans l'original.
- **Le second exemplaire avant le traitement d'image.** Avant de conclure à l'illisibilité, cherchez l'autre exemplaire de l'acte (voir « Originalité »).
- **Lecture humaine ciblée.** Si un passage illisible est décisif, on peut montrer à l'utilisateur le fragment avec la ligne entière et des exemples de l'écriture du même scribe, en poursuivant les autres vérifications. Conservez l'original : un traitement d'image peut créer des artefacts visuels, donc la lecture se confronte au fragment non retouché. Consignez le lecteur, la source, les coordonnées et les doutes. Une autre lecture du même document ne crée pas une chaîne indépendante. Un seul avis, même négatif, ne lève pas automatiquement une contradiction.
- **Une répétition assurée ne confirme pas une lecture.** Si une réponse ne correspond pas aux lignes, colonnes ou chiffres visibles, vérifiez l'image effectivement ouverte et la zone contestée. Une empreinte SHA-256 identique confirme le fichier, pas la justesse de la transcription. Conservez la lecture précédente, la correction et son fondement ; si le désaccord persiste, laissez le passage illisible ou contesté, sans relancer la question jusqu'à obtenir un accord de complaisance.
- **Contexte de la relecture.** Si un autre lecteur ou un autre modèle intervient, notez s'il a vu la transcription précédente, les noms supposés et les pages complémentaires. Une lecture sans la réponse antérieure peut aider sur un point contesté sans garantir l'exactitude ; une lecture avec indices est utile aussi, mais ne la présentez pas comme une lecture à l'aveugle.

### 6. Indépendance

Vérifiez la dépendance chaque fois que vous utilisez plusieurs enregistrements comme confirmations indépendantes d'une même affirmation. Partez du contenu et de la provenance des documents : d'où viennent les informations, qui les a fournies, y a-t-il eu report depuis un enregistrement antérieur. Une même paroisse, un même service d'archives ou un même scribe n'établissent pas à eux seuls une dépendance ; des institutions ou des formulaires différents ne garantissent pas l'indépendance. Si la provenance reste obscure, consignez-le et poursuivez, sans revendiquer une chaîne indépendante supplémentaire simplement parce qu'aucune copie n'a été repérée. Une recherche complémentaire sur l'origine d'une information se justifie quand elle peut changer une conclusion importante ; elle ne doit pas devenir un audit obligatoire de chaque document.

Par exemple, un acte de mariage peut reprendre la date de naissance de l'acte de naissance produit à l'appui, tout en attestant de façon autonome la célébration du mariage. La date reprise ne devient pas une seconde confirmation de la naissance ; l'origine de l'information sur le mariage s'examine à part. Un document mixte n'est ni entièrement indépendant ni entièrement sans valeur. Ne tenez pas non plus pour évidente la coïncidence des dates de naissance et de baptême : établissez d'abord de quel événement parle chaque mention.

Dans les CSV actuels, le groupe est attribué à l'artefact, et `audit_evidence.py` compte les étiquettes différentes des artefacts liés sans vérifier l'origine de chaque information. Pour un cas mixte, expliquez la dépendance dans `rationale` et gardez un statut prudent si une chaîne supplémentaire n'est pas justifiée. Un avertissement « plusieurs groupes mais `single-source` » s'examine sur le fond ; ne relevez pas un statut pour le faire disparaître et ne créez ni artefact ni groupe fictif. Un audit réussi ne prouve pas l'indépendance historique.

Attribuez `independence_group` selon la lignée d'origine, par exemple :

- `AD37-6NUM8-154-1842-N17` : l'acte de naissance n° 17 de 1842, ses deux exemplaires, son relevé et l'index qui le cite ;
- `FAMILLE-ORAL-P0003` : les récits qui remontent à un même informateur ;
- `MDH-FICHE-12345` : une fiche « Mort pour la France » et ses reprises sur d'autres sites ;
- `NOTAIRE-3E12-245-1789-CM` : un contrat de mariage, sa transcription et l'arbre en ligne qui l'a recopié.

Deux URL ne font pas deux chaînes indépendantes.

Plusieurs lectures d'une même image, par des personnes, des modèles ou un OCR, restent une seule chaîne documentaire. Vérifier une lecture peut préciser la transcription, mais ne crée pas un nouveau `independence_group` et n'élève pas à lui seul le statut à `corroborated`.

Pour comparer des `independence_group`, la casse et les espaces en bordure ne distinguent pas deux groupes ; une valeur vide ne forme pas une chaîne. Conservez la graphie d'origine.

`scripts/register_search.py` enregistre les index et fiches trouvés en `directness: lead-only`, `originality: index`. Tant que l'original n'est pas lu et sa provenance vérifiée, il laisse `independence_group` vide : l'avertissement de l'audit signale une évaluation inachevée, pas une raison de déclarer les fiches indépendantes. Avant de les utiliser dans des affirmations, attribuez le groupe du document d'origine ; son index, son scan, son miroir et un nouvel export appartiennent à la même chaîne. La clé technique `source_key` évite de réimporter un même instantané ; ce n'est pas un groupe d'indépendance. Un identifiant de personne dans un index n'est pas un `person_id` du dossier.

Pour les autres sources, le mode `manual` du même script conserve dans le dossier privé une piste décrite par le chercheur ; il n'interroge aucun site et ne vérifie pas l'observation. Type et originalité restent `unknown` et le statut `lead-only` tant que le chercheur n'a pas évalué le matériau. On peut aussi tenir les registres avec les moyens ordinaires de l'agent.

Pour `manual`, fournissez un JSON avec le nom de la ressource (`source_or_domain`), la description de la recherche (`query`) et la liste des trouvailles vues (`items`). `id` peut être une étiquette locale, pas forcément l'identifiant du site ; cotes, dates et autres champs inconnus peuvent être omis. Par exemple, `manual.json` :

```json
{
  "source": "manual",
  "source_or_domain": "Annuaire du commerce fictif, 1890",
  "query": "Lecture de la page 12 pour la question de recherche",
  "items": [{"id": "page-12-ligne-3", "source_title": "Annuaire fictif 1890, p. 12", "snapshot": {"ligne": "Ligne fictive de la source"}}]
}
```

Enregistrez-le avec `python scripts/register_search.py --case-dir <dossier> --input manual.json --research-goal "<question>"`. Une couverture non renseignée donne `partial` ; si le périmètre examiné est connu, décrivez-le dans `coverage` avec `complete: true` ou `false` et l'explication des limites. Ce n'est pas une déclaration d'exhaustivité sur toute la ressource. Une liste `items` vide avec une couverture inconnue ne signifie pas que l'acte n'existe pas.

## Statuts des affirmations

### `hypothesis`

Il existe une supposition de recherche, mais aucune preuve exploitable.

### `single-source`

Il existe une seule chaîne de preuve. Elle peut être solide et directe, mais n'est pas encore recoupée.

### `corroborated`

Conditions :

1. au moins deux chaînes indépendantes ;
2. les deux concernent bien la même personne et le même événement ;
3. aucune contradiction importante non résolue ;
4. le `rationale` explique pourquoi les sources sont indépendantes.

### `strongly-corroborated`

En plus de `corroborated` :

- au moins un enregistrement direct de provenance établie ;
- l'ensemble couvre les identifiants clés, au lieu de répéter un même nom ;
- les candidats alternatifs ont été examinés et raisonnablement écartés.

### `contradicted`

Une preuve solide est incompatible avec l'affirmation. Ne supprimez pas les éléments favorables ; expliquez pourquoi la preuve contraire pèse plus, ou pourquoi la question reste ouverte.

### `unresolved`

Données insuffisantes, sources dépendantes ou conflit impossible à trancher.

Le statut décrit le résultat d'une vérification, pas une autorisation de poursuivre. Conservez les trouvailles utiles et les conclusions intermédiaires en `single-source` ou `unresolved` pendant que vous cherchez des éléments discriminants et explorez d'autres branches.

## Champ confidence

N'utilisez que les valeurs qualitatives `low`, `moderate` ou `high`, toujours justifiées dans `rationale`. `confidence` ne remplace pas le statut et n'est pas une probabilité. Pas de pourcentage, et pas de hausse de confiance due au seul nombre de copies dépendantes.

## Résoudre une identité

Ne fusionnez pas des enregistrements sur un seul critère. Confrontez la grille :

| Critère | Contenu |
|---|---|
| Nom et variantes | Formes d'origine et normalisées |
| Date ou âge | Exact, approximatif, calculé, borne |
| Lieu | Localité et juridiction de l'époque |
| Parents | Noms, prénoms, professions, statut (vivant, décédé) |
| Conjoint et enfants | Noms et ordre des événements |
| Profession ou condition | Stabilité ou changement |
| Domicile | Maison, rue, hameau, voisins |
| Service militaire | Classe, matricule, unité, grade, lieu de recrutement |
| Témoins, parrains et marraines | Cercle social qui revient |
| Signature et écriture | Seulement comme indice complémentaire |

Si deux personnes restent possibles, gardez les deux `person_id` et vérifiez les candidats en parallèle par des enregistrements discriminants, sans attendre le choix définitif pour poursuivre les autres recherches. Pour départager des homonymes, la profession et les domiciles successifs tranchent souvent mieux que le prénom ; lire la fiche de chaque candidat coûte moins cher qu'un raisonnement.

L'appartenance d'un acte à une personne et la preuve d'une arête de parenté sont deux conclusions distinctes, avec leurs propres sources. Une identité établie ne rend pas tous ses liens `corroborated` ; une mention directe de parenté dans un document ne règle pas la question d'un homonyme. Un nom de famille identique ou une filiation plausible orientent vers un candidat, sans prouver la filiation. Gardez `single-source` ou `unresolved` tant que l'arête n'a pas reçu un appui suffisant selon les règles générales des statuts.

**Ne jamais créer une personne sur une déduction.** Une personne nommée par un acte primaire peut être créée : l'acte dit qu'elle a existé. Une personne déduite d'un souvenir, d'un homonyme, d'un âge plausible ou d'une transcription automatique ne se crée pas : on pose la question ou on garde l'hypothèse dans le plan, sans `person_id`. Un témoin qui porte le bon nom et a l'âge plausible n'est pas pour autant un parent.

## Vérifier les types de parenté

### Parent et enfant

Base solide : un acte de naissance, de baptême, de reconnaissance ou d'adoption qui nomme directement les deux parties. Pour recouper, cherchez un enregistrement indépendant : mariage (qui nomme les parents des époux), recensement, fiche matricule, acte notarié, succession, décès ou autre document familial.

### Conjoints

Base solide : l'acte de mariage. Complétez par les naissances des enfants, les recensements, les domiciles, les contrats de mariage et les décès. La vie commune ne prouve pas le mariage.

### Frères et sœurs

Établissez des parents communs pour chacun. Un même nom, un même foyer ou un même hameau ne suffisent pas.

### Grand-parent et petit-enfant

Pas de saut. Prouvez deux arêtes parent-enfant distinctes et montrez chacune dans le rapport.

### Liens adoptif, tutélaire, par alliance et de foyer

Gardez la catégorie exacte de la source. Ne renommez pas un lien juridique ou de foyer en lien biologique.

### ADN

N'utilisez que des données fournies et autorisées par l'utilisateur, et seulement après avoir vérifié le cadre légal applicable dans le pays concerné (voir `vie-privee-et-securite.md`). Une concordance ADN est une classe de preuve indépendante, mais elle n'établit généralement pas à elle seule le chemin exact de la parenté. Ne téléversez pas de données dans des bases tierces sans consentement distinct.

**Groupes d'indépendance.** Appliquez la section « Indépendance » à chaque affirmation. Réimporter le même test ou voir la même concordance sur une autre plateforme ne crée pas de confirmation indépendante. Ne regroupez pas pour autant tous les résultats d'un même testeur : évaluez concordances et segments selon leur origine et leur voie de transmission. Des concordances avec un parent et ses descendants peuvent dépendre d'un même segment hérité ; plusieurs concordances ne prouvent pas un segment commun ni un ancêtre précis. L'arbre d'une concordance n'est pas indépendant d'office : vérifiez qu'il ne reprend pas un document ou un autre arbre déjà comptés. Une étiquette comme `ADN-P0001-M0001` relie les copies d'une observation précise ; expliquez dans `rationale` les segments liés et les limites du regroupement.

**Observation et conclusion.** Conservez les identifiants disponibles du test et de la concordance, le service, la date, la version de l'analyse si elle est connue, et les mesures affichées : cM partagés, plus long segment, nombre et coordonnées des segments. Laissez l'inconnu inconnu. L'observation « le service indique telle concordance et tant de cM » peut être `single-source` ; elle n'établit pas le chemin de parenté. Un chemin proposé à partir de l'arbre d'un tiers reste une hypothèse tant qu'il n'est pas justifié. ADN et documents doivent soutenir précisément le lien examiné, avec évaluation de l'indépendance et des contradictions ; la coïncidence d'un nom ou de deux classes de sources ne suffit pas pour `corroborated`.

**Restreindre l'ancêtre commun.** Rapprochez les lignées utiles de la concordance, ses lieux et périodes, en notant les lacunes et l'origine de son arbre. Un lieu et un nom communs sont des pistes, pas une lignée prouvée. Les tests des parents et de proches établis peuvent aider à déterminer le côté de transmission. Les concordances partagées, leur géographie ou leur nom ne suffisent pas à attribuer une concordance lointaine au côté paternel ou maternel. L'absence de concordance chez un frère ou une sœur ne détermine pas le côté et ne réfute pas une parenté lointaine supposée : les germains héritent de segments différents. L'absence de segment X commun ne détermine pas non plus le côté. Les concordances partagées aident à choisir des candidats, mais ne remplacent pas la comparaison des segments et la vérification des généalogies ; le recouvrement de coordonnées ne prouve pas à lui seul une même voie de transmission. Les ADN-Y et mitochondrial ne concernent que les lignées strictement paternelle et maternelle ; un haplogroupe commun ne désigne pas un ancêtre récent.

**Estimations d'origines ethniques.** Elles dépendent des populations de référence et de la version de la méthode ; elles n'établissent aucun ancêtre précis. De nombreuses concordances courtes peuvent refléter une origine commune lointaine, l'endogamie ou le hasard. Examinez ensemble cM partagés, longueurs des segments, qualité des données et chemins multiples possibles, sans seuil universel ni hausse automatique de statut.

**Espaces des services ADN.** Agissez dans les limites de la tâche et des droits de connexion, sans modifier les données d'autrui. Pour les concordances vivantes, ne conservez dans le dossier privé que ce qui est nécessaire à la vérification, sous identifiant interne si possible ; ne copiez pas de profils étrangers à la question. Achats et changements de paramètres du compte : seulement dans les limites déjà autorisées par l'utilisateur. Demander à quelqu'un l'accès à un arbre privé est une correspondance externe soumise à `correspondance.md` ; l'accès au compte n'autorise pas à lui seul à écrire à des tiers.

**Description des artefacts.** Dans `source_type`, on peut utiliser `dna-match-list` (liste de concordances), `dna-analysis` (analyse d'un test), `dna-admixture` (estimation d'origines) et `user-tree` (arbre d'un autre utilisateur). L'originalité suit l'origine réelle : un commentaire d'analyse ou un arbre d'utilisateur est `derivative`. `directness` se rapporte à l'affirmation : une mesure affichée peut être directe pour le fait mesuré et indirecte pour le chemin de parenté.

## Traiter un conflit

1. Écrivez le conflit comme une affirmation distincte.
2. Vérifiez si les enregistrements ne concernent pas deux personnes différentes.
3. Comparez la date d'établissement, l'informateur, la provenance et le caractère direct.
4. Vérifiez le calendrier (julien, grégorien, républicain), l'arrondi des âges, les erreurs d'index, les changements de nom de lieu, et les bornes prises pour des dates.
5. Cherchez un enregistrement indépendant porteur d'un critère qui départage les hypothèses.
6. Ne faites pas la moyenne des dates et ne choisissez pas la version « la plus jolie ».

## Résultats négatifs

Une recherche négative ne devient probante qu'avec une attente claire et une couverture complète : fonds, période, territoire, état de conservation et méthode de recherche connus. Sinon, écrivez « non trouvé dans le périmètre examiné », en énumérant le périmètre et les limites.

Trois règles pour qu'un négatif serve :

- **Il ne porte que sur ce qui a été réellement regardé.** Une image produite par un script n'est pas une image lue. Comptez les vues effectivement ouvertes avant d'écrire qu'une plage est vide.
- **Il dit ce que la méthode ne voit pas.** Un balayage des mentions marginales ne voit pas les actes sans mention en marge (souvent les mariages, dont le texte part du bord gauche) ni ce que recouvre un timbre ou une tache ; il est négatif pour ce qu'il couvre et muet pour le reste. Une table annuelle ou décennale, quand elle existe, vérifie un négatif mieux qu'un balayage.
- **Il doit pouvoir être retrouvé.** Son intitulé dans `search-log.csv` porte le ou les noms et toutes les graphies essayées, le nom du fonds et de la cote, et la nature de la question (naissance, mariage, migration…). Un négatif qu'on ne retrouve pas sera refait. Avant de proposer une recherche, lisez le journal et les sources qui portent déjà ce nom.

## Grille minimale d'une conclusion

Pour chaque conclusion importante, indiquez :

- le texte de l'affirmation ;
- le statut ;
- les `artifact_id` qui l'appuient ;
- les groupes indépendants ;
- les artefacts contradictoires ;
- la justification de l'identification ;
- les alternatives ;
- la prochaine étape capable de changer la conclusion.
