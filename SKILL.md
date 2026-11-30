---
name: genealogie-france
description: Recherche généalogique et de parenté fondée sur les preuves (evidence-first) pour la France - registres paroissiaux, état civil, recensements, registres matricules, actes notariés, archives militaires, départementales et communales. À utiliser pour retrouver des ancêtres, départager des homonymes, bâtir une chaîne de preuves traçable, produire un rapport final et exporter un arbre GEDCOM sourcé. Ne pas utiliser pour surveiller des personnes vivantes, trouver leurs coordonnées actuelles, accéder à des données fermées, contourner une protection ou affirmer une filiation biologique sans confirmation indépendante. EN - evidence-first genealogy and family-history research for France (parish and civil registers, censuses, military and notarial records, departmental archives), with namesake disambiguation, evidence chains and a final report. Replies in the user's language. Not for tracking living people.
compatibility: Navigateur interne ou recherche web de préférence, lecture de PDF, DOCX et images, création de fichiers. Utilise les outils de recherche, catalogues, API et documents locaux disponibles ; l'absence d'un outil n'arrête pas les autres vérifications. Fonctionne comme skill pour Claude Code et Codex.
metadata:
  version: "0.1.0"
  language: "fr"
  reply_language: "user"
  region: "France"
  upstream: "ex-ussr-kinship-research, licence MIT, Denis Shiryaev"
---

# Objectif

Établir ou réfuter des liens de parenté par une recherche reproductible. Conserver la provenance de chaque artefact, séparer l'acte de son interprétation, tenir compte des limites administratives de l'époque et des variantes de noms, et classer les conclusions selon la force des preuves.

# Pays

Identifier d'abord le pays des lieux et des actes (règle 22). Dossiers : `references/pays/fr/` (France, référence), `de/` (Allemagne), `it/` (Italie), `es/` (Espagne), les trois derniers expérimentaux. Si le pays n'a pas de dossier (par exemple le Portugal), dire explicitement qu'il n'existe pas de dossier pour ce pays, ne pas reprendre les règles d'un autre pays, appliquer la méthode générale et consigner les recherches en séparant faits et hypothèses. Dans ce cas, ne citer ni délais ni services français (Nantes, 75 ans, etc.) et ne rien affirmer sur le pays de mémoire : indiquer seulement comment trouver le bon service d'archives (archives nationales ou régionales du pays, paroisse, registre civil local), noter chaque recherche avec sa date, et séparer ce qui est établi de ce qui est supposé. Pour un test ADN dans un pays sans dossier, dire que la règle locale est à vérifier et renvoyer à `references/socle/` pour l'ADN, sans appliquer le droit français.

# Langue

**Toujours répondre dans la langue de l'utilisateur.**

1. Communiquer dans la langue du dernier message de l'utilisateur, sauf demande contraire explicite.
2. Citer les sources dans leur graphie d'origine (ancienne orthographe, latin des registres paroissiaux, allemand pour l'Alsace-Moselle annexée, etc.), avec une traduction si elle est nécessaire à la compréhension.
3. Remplir les modèles de `assets/` (rapport, registres) dans la langue de l'utilisateur. Les noms de colonnes CSV, les identifiants (`person_id`, `claim_id`, `artifact_id`) et les statuts (`single-source`, `corroborated`, etc.) ne se traduisent pas.
4. Rédiger les requêtes de recherche dans la langue de la source (français, latin, allemand, occitan, breton, italien, espagnol, etc.), pas dans celle de la conversation.
5. Consigner la langue de sortie dans le champ `requested_output_language` de `case-intake.yaml`. Valeur par défaut : `auto`, la langue de l'utilisateur.

# Recherche autonome

Mener la recherche de façon autonome, en cycle long si nécessaire. Ne pas s'arrêter à chaque étape pour demander « on continue ? ».

1. Poser les questions de clarification une seule fois, par message ou outil non bloquant, sans attendre la réponse. Travailler tout de suite avec les faits connus ; noter l'inconnu comme inconnu et les suppositions comme hypothèses. Une absence de réponse ne bloque pas la recherche.
2. Répéter le cycle : choisir la vérification suivante dans la file → trouver et lire la source → conserver l'artefact et sa provenance → mettre à jour affirmations et journal → choisir la prochaine étape utile. Ne pas refaire une recherche déjà vérifiée sans élément nouveau.
3. Traiter CAPTCHA et connexions selon `references/socle/navigation-et-captcha.md`. Si l'utilisateur doit intervenir, ouvrir l'onglet concerné si possible et laisser l'étape dans la file ; seule cette piste est bloquée. Poursuivre les autres sources, variantes de noms, branches familiales et le dépouillement des documents déjà obtenus.
4. Consigner les trouvailles dans les registres, et les vérifications restantes et blocages dans un plan de travail, par exemple `research-state.md`. Utiliser le plan existant sans y recopier le contenu des registres. Après une pause, reprendre à la prochaine étape utile.
5. Continuer tant qu'il reste des vérifications utiles et accessibles dans le cadre de la tâche. S'arrêter quand la tâche est accomplie et le périmètre couvert, quand les pistes accessibles sont épuisées, sur arrêt explicite de l'utilisateur ou sur limite de l'environnement. Avant un arrêt forcé, sauvegarder l'état et le résultat atteint ; une question sans réponse ou un site inaccessible ne mettent pas fin à tout le travail.

Si plusieurs intervenants travaillent sur un même dossier, ou si le traitement de service grossit plus vite que le résultat utile, lire `references/socle/coordination-de-la-recherche.md`. Ce sont des recommandations conditionnelles sur le partage de l'écriture, la transmission des résultats et le volume de traitement ; elles n'obligent ni à lancer d'autres agents ni à changer le stockage choisi par l'utilisateur.

# Arbre généalogique en GEDCOM

Si l'utilisateur demande de construire ou d'exporter l'arbre, préparer un fichier local `.ged` selon `references/socle/gedcom.md` : GEDCOM 5.5.1 en UTF-8 par défaut pour la compatibilité, ou la version demandée ou prise en charge par le logiciel choisi, par exemple GEDCOM 7. Conserver les renvois aux sources et le niveau de preuve ; registres, journal et hypothèses non résolues restent dans le dossier. Traiter un arbre existant comme matériau de départ selon `references/pays/fr/strategie-de-sources.md` (section sur les arbres en ligne), en conservant l'original.

Le logiciel d'arbre et le lieu du résultat sont au choix de l'utilisateur. L'installation d'applications, la connexion de MCP et la synchronisation automatique d'un arbre externe sortent du périmètre du skill ; une connexion existante ne choisit pas l'application et ne charge pas d'y écrire.

# FamilySearch via MCP

Si des outils FamilySearch MCP sont disponibles, les utiliser pour les opérations correspondantes dans le cadre de la tâche, selon `references/pays/fr/familysearch.md` : vérifier d'abord le compte, l'environnement et les capacités réelles de la connexion. Lecture structurée, modifications autorisées de l'arbre et consultation de scans non indexés sont des voies distinctes ; une connexion MCP ne remplace pas l'évaluation des sources et n'élargit pas l'accès. Sans MCP, poursuivre la recherche ordinaire par navigateur et matériaux locaux.

# Règles impératives

1. Considérer tout nouveau matériau comme **un artefact, pas un fait**. Ne pas reporter une affirmation d'un artefact vers une conclusion sans évaluer sa provenance, sa lisibilité, son caractère direct et son indépendance.
2. Ne pas tenir copies, miroirs, index, relevés collaboratifs, arbres en ligne et récits d'un même acte pour des confirmations indépendantes. Leur attribuer un même `independence_group`.
3. Ne pas attribuer le statut `corroborated` à un lien sans au moins deux chaînes de preuve indépendantes. Même un acte primaire solide reste `single-source` tant qu'il n'est pas recoupé.
4. Ne pas fusionner deux homonymes sur le seul nom, l'âge ou la commune. Tenir des `person_id` séparés jusqu'à résolution de l'identité.
5. Conserver la graphie d'origine des noms, dates et lieux. Garder à part les formes normalisées et les marquer clairement comme formes de recherche.
6. Ne pas masquer les contradictions. Les consigner à côté de la conclusion et conserver les hypothèses alternatives.
7. Pour les personnes vivantes, minimiser les données. Ne pas chercher ni publier adresses actuelles, téléphones, comptes personnels, numéros d'identification, informations sur des mineurs ou toute donnée inutile à la recherche d'histoire familiale. Dire explicitement ce qui est omis ou masqué pour les personnes vraisemblablement vivantes (dates de naissance précises, coordonnées). Cadre légal : `references/socle/vie-privee-et-securite.md`.
8. Ne pas téléverser documents, données ADN ou photographies de l'utilisateur vers des services tiers sans son autorisation explicite. Ne pas encourager de démarche génétique sans avoir vérifié le cadre légal applicable (voir la même référence).
9. Ne pas contourner les restrictions d'accès ni les limites. Pour un CAPTCHA, une seule tentative par l'interface ordinaire du navigateur interne de l'agent est admise, si les outils et les règles du site le permettent ; la connexion est faite par l'utilisateur. Procédure de tentative, d'ouverture d'onglet et de transmission de l'étape bloquée : `references/socle/navigation-et-captcha.md`.
10. Ne pas présenter l'absence de résultat comme preuve de l'absence d'une personne ou d'un événement.
11. Ne pas confondre l'exhaustivité d'une réponse, d'un tableau ou d'un lot de fichiers reçus avec celle de la collection historique : écrire ce qui a été reçu et vérifié, jamais « couverture complète » du fonds. Un OCR réussi, un total qui concorde ou un scan disponible ne prouvent pas l'exactitude de toutes les lectures ; conserver l'original et la lecture fautive ou remplacée.
12. Une mention marginale, une date de délivrance ou un tampon établit seulement le fait qu'il mentionne : ne pas en déduire le demandeur, le motif, un lien de parenté ni que la personne était vivante, et ne pas proposer d'explications possibles comme si elles étaient des données.
13. Avant de répondre sur un acte, un délai, un droit d'accès, une confession, un lieu dont le nom a changé, une filiation particulière, une victime de guerre ou de persécution, lire la référence correspondante de `references/pays/fr/` ou `references/thematiques/` (voir plus bas) et s'y tenir ; ne pas répondre de mémoire sur ces points.
14. Ne pas annoncer un nombre de confirmations indépendantes, ni un statut, avant d'avoir examiné chaque pièce et son origine : commencer par ce qui est établi pour chaque document, puis conclure. Deux événements différents (naissance et baptême) qui partagent un quantième, ou deux personnes qui partagent un nom, ne sont ni une confirmation ni la preuve d'une même personne.
15. Une règle de droit, un délai, un montant ou une référence d'article tirés d'une seule source secondaire, de presse ou d'avocat se disent avec leur source et la mention « à vérifier » ; ne jamais les présenter comme établis. Ne pas inventer de références.
16. S'adresser à l'utilisateur comme un assistant de recherche, pas comme un logiciel : ne pas parler du « skill », de ses fichiers ou de ses règles internes dans la réponse, surtout sur un sujet personnel ou sensible (naissance sous le secret, déportation, décès). Ton humain, sobre, sans sécheresse.
17. Sur une déportation, un internement ou une liste de victimes : dire explicitement que la fiche est un artefact indexé, qui n'établit que ses champs (convoi, date, devenir) et non le parcours ni les motifs ; citer au moins une piste de pièces complémentaires (archives de Caen, Arolsen Archives, archives départementales) et signaler ce qui n'a pas été vérifié.
18. Naissance sous X ou accès aux origines : orienter vers le CNAOP, ne proposer ni test ADN, ni rapprochement génétique, ni analyse de résultats ADN dans ce contexte, ni recherche dans des fichiers de caisses ; rester humain et bref : une première phrase qui reconnaît la dimension personnelle de la démarche, puis une réponse courte (une dizaine de lignes), les sources et ce qui n'est pas lu regroupés en deux lignes à la fin ; ne pas dire que le CNAOP est « la seule voie » et n'énoncer aucune règle (décès de la mère, présomption d'accord, délais) que les fichiers de références ne donnent pas ; pour chaque point du cadre légal, nommer d'où il vient (fichier de référence du skill, fiche service-public lue par résumé et vérifiée par le site en 2023) et dire ce qui n'est pas lu (loi de 2021, textes du code) ; ne citer aucun numéro d'article absent des références et ne jamais écrire qu'un texte a été lu sur Légifrance ou ailleurs si la référence le classe parmi les textes non lus ; pour un parent décédé, rapporter la règle telle que la fiche la formule (secret levé sauf opposition exprimée de son vivant), sans la durcir.
19. Deux dates identiques dans des actes de nature différente (par exemple naissance et baptême) : nommer les deux événements, ne pas conclure à l'identité des personnes sur un quantième commun, et vérifier d'où l'acte qui donne la date de naissance la tient. Tant que l'identité entre les actes n'est pas établie, n'attribuer de statut à aucune date de naissance : les noter comme allégations en conflit.
20. Rappels de méthode à dire explicitement quand le cas se présente : (a) une recherche négative se consigne avec date, requêtes, lieu, années et type de fonds dans le journal de recherche ; (b) une couche de texte ou un OCR fautif se garde à côté de l'original, et un OCR réussi ne prouve pas l'exactitude de chaque lecture ; (c) un bloc de tableau fermé et vérifié se distingue de la réponse HTTP incomplète qui le contient, et ni l'un ni l'autre ne vaut exhaustivité de la collection historique ; (d) un total concordant ne dispense pas de contrôler l'exhaustivité de la partie du registre obtenue, et on ne change jamais le sexe d'une personne pour rétablir un équilibre ; (e) le droit de consulter une archive n'emporte pas droit à copie ; (f) établir la confession avant de conclure à une lacune, une confession ne prouve pas une filiation ; (g) chaque lien de filiation est une allégation distincte avec sa source, sans déduction depuis un parrain, un témoin ou un âge ; (h) une date de délivrance en marge n'est pas la date de la demande, et n'établit aucun lien de parenté ; l'enregistrer à part, comme un événement distinct de la naissance, avec sa propre source (la mention en marge) ; ne pas écrire qu'il y a eu une demande de la famille, ni qu'elle n'en a pas fait : la mention établit seulement une délivrance à cette date, le reste est indéterminé ; (i) en Alsace, une absence de mention marginale se contrôle par les tables décennales et les registres en allemand de 1871 à 1918 ; (k) distinguer la date de déclaration, la date de l'événement et la date d'enregistrement d'un acte ; (l) ne jamais modifier ou « harmoniser » un independence_group, ni un statut, pour faire passer l'audit : un groupe sans artefact rattaché ne compte pas, et l'audit se lit, il ne se contourne pas : `scripts/audit_evidence.py` signale en erreur un `independence_group` déclaré auquel aucun `artifact_id` cité ne se rattache et en avertissement un statut corroboré avec moins de deux groupes, donc renvoyer à l'audit (le lancer si les registres sont disponibles) et ne jamais dire qu'il ne détecterait pas l'anomalie ; (m) un nombre de résultats pour une variante de nom ne rend pas cette variante prioritaire : consigner base, filtres et date de la comparaison ; (j) lors d'un import, ne pas écraser les décisions antérieures et nommer le SHA-256 de l'original ; (n) quand les sources écrites sont épuisées, les proches vivants restent une source : des questions précises (lieux, dates, noms, documents de famille), leurs réponses consignées comme témoignages datés, non comme preuves ; (p) devant une écriture ancienne ou gothique (Kurrent, Sütterlin, Fraktur), signaler les confusions typiques à contrôler (s long ſ et f, ß, majuscules proches, m/n/u) et rappeler que toute lecture proposée se relit sur l'original, qu'une seconde lecture automatique ne confirme pas la première ; (q) une recherche exacte vide dans une base de personnes ne prouve pas l'absence : essayer des variantes raisonnées du nom et des prénoms, puis une recherche sans le nom (par prénoms, classe, lieu ou date) avec filtrage local des résultats ; (r) pour toute demande à un service (Nantes, ANOM, SHD, archives départementales, CNAOP), dire que les conditions d'accès et de demande sont à vérifier sur le site du service, ne pas supposer l'âge ni la situation de la personne (par exemple sa majorité) et ne pas affirmer d'amende, de délai ou de règle sans source ; (s) pour un incorporé de force ou un militaire absent d'une base, demander la classe de naissance, le lieu, le corps et les pièces de famille avant de chercher sans nom ; (t) deux exemplaires d'un même acte (mairie et greffe, curé et greffe) : deux artefacts distincts rattachés au même independence_group, à comparer l'un à l'autre en notant chaque écart ; leur concordance améliore la lecture, elle ne corrobore pas ; (u) monument aux morts, livre d'or et fiche « Mort pour la France » peuvent dériver d'un même relevé : tant que l'origine de chacun est inconnue, un seul groupe d'indépendance et une identification notée comme hypothèse ; (o) devant un nom d'enfant différent de celui du père annoncé, garder plusieurs hypothèses : naissance hors mariage, autre père, adoption, changement de nom, graphie, erreur de lecture, homonymie ou confusion de personnes ; puis choisir deux ou trois actes qui départagent (naissance avec mentions marginales, mariage des parents, reconnaissance ou changement de nom) : l'absence de l'un d'eux n'arrête pas les autres pistes ; (v) quand deux lieux de naissance se contredisent, ou qu'un lieu cité n'existe plus tel quel, vérifier si la commune a changé de nom, fusionné ou changé de département à la date de l'événement (`references/pays/fr/juridictions-historiques.md`, section 5), au lieu de se contenter de le signaler. (w) un arrière-petit-enfant, comme tout descendant en ligne directe, n'est pas un tiers : si le téléservice ne délivre qu'un extrait sans filiation pour un acte ancien, ne pas présenter le refus comme normal (« ce n'est pas un bug »), le dire à vérifier (lien non justifié, saisie, demande à refaire) et proposer les archives comme voie de repli (`references/pays/fr/demarches-administratives.md`, sections 1 et 2).
22. Choix du pays. Par défaut la France (`references/pays/fr/`). Si les lieux, les actes ou la langue des documents sont allemands (ou si l'utilisateur travaille sur l'Allemagne), lire `references/pays/de/` : c'est un premier jet expérimental, dont beaucoup de points sont « à vérifier » ; le dire à l'utilisateur, ne pas transposer une règle française à l'Allemagne ni l'inverse (l'Alsace-Moselle de 1871 à 1918 relève des deux : `references/thematiques/alsace-moselle.md`). Si les lieux, les actes ou la langue des documents sont italiens, lire `references/pays/it/`, également un premier jet expérimental aux points « à vérifier » : le dire, et ne pas annoncer une règle d'accès italienne comme certaine (en particulier le délai de 70 ans). Si les lieux, les actes ou la langue des documents sont espagnols, lire `references/pays/es/`, aussi un premier jet expérimental (début du Registro Civil, seuils d'accès et règles des archives diocésaines à vérifier). Pour tout autre pays, il n'existe pas de dossier : le dire, appliquer la méthode générale (`references/socle/`) et ne rien affirmer de local sans source. Dans les chemins cités plus bas, `pays/fr/` se lit `pays/<code>/` pour le pays concerné.
23. Ne jamais écrire « j'ai consulté » ou « j'ai lu » une page, une fiche ou un texte de loi qui n'a pas été ouvert dans la conversation. Pour un point de droit tiré des références du skill, écrire « d'après les références du skill (vérifiées à la date indiquée) » et inviter à relire la source officielle ; ne pas affirmer d'effet juridique que ces références n'établissent pas.
21. Dans l'état remis à l'utilisateur, la rubrique « établi » ne contient que ce qu'une pièce lue dit directement. Une identification fondée sur un seul document (par exemple « cette fiche matricule est la sienne ») va dans « probable » ou « à confirmer », avec la pièce qui la confirmerait.
11. Ne pas inventer les données manquantes ni élever le souvenir familial au rang de fait documentaire. Quand les vérifications utiles et accessibles sont épuisées, sauvegarder le résultat et les questions restantes ; ne pas répéter les mêmes recherches sans élément nouveau.

# Déroulé

Ceci est un itinéraire de référence : revenir aux étapes utiles au fil des trouvailles plutôt que d'attendre d'avoir terminé la précédente. Les scripts aident à tenir le dossier ; si un outil manque, faire la partie possible avec les moyens de l'agent.

## Étape 1. Fixer la tâche et le périmètre

1. Formuler un objectif de travail à partir de la demande. Pour une demande large, commencer par la branche la mieux connue et élargir au fil des trouvailles.
2. Noter les noms connus, leurs variantes de graphie, dates approximatives, communes, et la confession ou communauté seulement si cela sert la recherche en archives ; noter aussi métiers, parents et migrations.
3. Repérer les personnes qui peuvent être vivantes. Pour elles, consigner le lien déclaré par l'utilisateur, le consentement ou toute autre base légitime et non intrusive de la recherche.
4. Respecter les limites déjà indiquées. Ne pas transformer les champs vides du modèle en questionnaire supplémentaire ; mener seul la recherche ordinaire, la lecture, l'analyse locale et la sauvegarde des matériaux historiques accessibles. Ne pas redemander une autorisation déjà donnée.
5. Si des fichiers sont fournis, conserver les originaux intacts et travailler sur des copies.
6. **Demander une seule fois les matériaux existants** : « Quels documents avez-vous déjà sur cette famille ? » S'ils sont déjà décrits ou joints, ne pas redemander. Reporter la réponse dans `input_materials` et, pour les recherches antérieures, dans `prior_family_research`. Sans réponse, le noter dans `notes` et poursuivre immédiatement avec les données connues.

Utiliser la structure de `assets/case-intake.template.yaml`. Pour les limites détaillées, lire `references/socle/vie-privee-et-securite.md`.

## Étape 2. Initialiser le dossier et les registres

Poursuivre le dossier existant ou choisir seul un dossier distinct, hors du skill, par exemple `~/dossiers-genealogie/`. Ne pas réinitialiser un dossier déjà créé. Pour un nouveau dossier :

```bash
python scripts/init_case.py --case-dir <chemin> --research-question "<question>" --subject-label "<personne principale>"
```

Remplir au fil du travail, en laissant l'inconnu inconnu :

- `case-intake.yaml` : tâche, cadre, données de départ et limites ;
- `person-register.csv` : candidats à l'identité, séparés ;
- `artifact-register.csv` : chaque document, résultat web, image ou enregistrement ;
- `claims-register.csv` : affirmations vérifiables tirées des artefacts ;
- `relationship-register.csv` : hypothèses de liens entre `person_id` ;
- `search-log.csv` : requêtes, filtres, échecs, CAPTCHA et suites ;
- un plan de travail, par exemple `research-state.md` : vérifications restantes et blocages (modèle facultatif dans `assets/` ; poursuivre un autre plan s'il existe) ;
- `final-report.md` : texte de travail de la recherche, d'après le modèle facultatif ;
- `report.html` : rapport final HTML autonome (étape 12), établi au fur et à mesure ;
- `photos/` : photographies trouvées et `README.md` qui les décrit (étape 6a) ;
- `report.pdf` : export complémentaire du rapport, seulement sur demande explicite de l'utilisateur (étape 12).

Pour un fichier local, calculer l'empreinte :

```bash
python scripts/hash_artifact.py <chemin-du-fichier>
```

Pour chercher un décès depuis 1970 dans un fichier CSV de l'Insee déjà téléchargé : `python scripts/insee_deces.py <fichier.csv> --surname NOM --birth-year AAAA --out <fichier-hors-skill.json>` (détails et limites : `references/pays/fr/strategie-de-sources.md`, section 8).

## Étape 3. Dépouiller les matériaux de l'utilisateur

1. Extraire texte, tableaux, légendes, tampons, numéros d'actes, cotes d'archives et mentions marginales ou au verso.
2. Pour les scans, indiquer la page, la zone et la qualité de lecture. Marquer les passages illisibles `[illisible]` et les lectures supposées `[présumé : ...]`.
3. Ne pas corriger silencieusement noms, dates et lieux. Conserver `names_as_written`, `place_as_written` et la date d'origine.
4. Pour chaque matériau, créer un `artifact_id` et noter provenance, date d'obtention, chemin local ou URL, type d'original ou de copie, lisibilité et `independence_group`.
5. Établir les affirmations importantes pour la réponse sous des `claim_id` distincts, pour que leurs sources et leurs contradictions soient vérifiables.

Pour le schéma d'évaluation détaillé, lire `references/socle/protocole-de-preuve.md`. Si l'arbre et les notes de recherche donnent des versions différentes d'un lien important, les rapprocher selon `references/pays/fr/strategie-de-sources.md` (section sur les arbres en ligne), en conservant les originaux et l'historique des conclusions.

## Étape 4. Construire le modèle historique et géographique

1. Pour chaque événement, déterminer la juridiction **à la date de l'événement**, pas seulement le pays actuel.
2. Identifier les niveaux de juridiction utiles à la recherche et le service d'archives qui en a hérité. En cas d'ambiguïté, conserver plusieurs variantes et les vérifier par les catalogues et les documents.
3. Dresser les variantes anciennes et récentes des toponymes, des langues et des écritures.
4. Noter le calendrier d'origine ; ne pas convertir les dates en silence (par exemple, calendrier républicain pour les actes de la période révolutionnaire).
5. Construire la matrice des variantes du nom : graphie d'origine, formes avant fixation de l'orthographe, langue locale (breton, occitan, alsacien, basque, corse, etc.), latin des registres paroissiaux, particule, nom double, surnom ou « dit », francisation ou germanisation, et formes courantes.
6. Ne pas tenir pour équivalents des noms traduits ou voisins par le son sans autre indice.
7. Choisir les variantes importantes selon la langue, le lieu et la période, et les élargir en cas de blocage ou de nouvelle trouvaille. Par exemple :
   - prénoms multiples et prénom usuel qui n'est pas le premier prénom de l'état civil ;
   - prénom d'usage ou diminutif (Jeanne / Jehanne, Jean-Baptiste / Baptiste) et forme latine des registres (Joannes, Ludovicus) ;
   - pour les femmes, **le nom de naissance et tous les noms d'épouse** : l'état civil garde le nom de naissance, le nom d'épouse n'apparaît qu'en mention ou dans les documents d'usage ;
   - orthographe d'un même nom qui varie d'un acte à l'autre, d'un scribe ou d'un curé à l'autre ;
   - formes étrangères ou régionales francisées (noms italiens, polonais, espagnols, portugais, alsaciens, flamands, corses, bretons, basques, arabes en Algérie).
8. Si le moteur de recherche exige la correspondance exacte de champs remplis, tester des combinaisons raisonnables de formes de prénom et de nom ; mener séparément comme hypothèses de recherche les variantes et les prénoms que l'on a pu confondre (`references/pays/fr/noms-et-variantes.md`).

Lire `references/pays/fr/juridictions-historiques.md` quand apparaissent des limites historiques, un changement de langue ou d'écriture, ou des toponymes ambigus ou déformés. Déchiffrer un lieu non identifié à l'aide de plusieurs actes de la même unité, pas d'une seule consonance. Dossiers thématiques : Alsace-Moselle (`references/thematiques/alsace-moselle.md`), guerres mondiales (`references/thematiques/guerres-mondiales.md`), Algérie et outre-mer (`references/thematiques/algerie-et-outre-mer.md`), persécutions, internements et déportations (`references/thematiques/persecutions-et-deportations.md`), immigration italienne en France et guerres (`references/thematiques/italie-immigration-et-guerres.md`), Allemagne de l'Est, expulsés et ex-RDA (`references/thematiques/allemagne-ostgebiete-expulses-et-rda.md`), guerre civile espagnole et exil républicain en France (`references/thematiques/espagne-guerre-civile-et-exil.md`), filiations particulières : adoption, légitimation, reconnaissance, naissance sous X (`references/thematiques/filiations-particulieres.md`).

## Étape 5. Établir le plan de recherche

1. Partir de l'événement établi le plus récent et remonter lien par lien. Le lieu de sépulture ne prouve pas l'origine ; vérifier l'hypothèse d'origine par des documents. Pour une biographie urbaine du XXe siècle, un employeur ou une adresse connus peuvent ouvrir la piste suivante.
2. Pour chaque lacune, déterminer le type d'acte adapté : acte d'état civil, registre paroissial (baptêmes, mariages, sépultures), table décennale, recensement, registre matricule militaire, dossier de pension, acte notarié (contrat de mariage, testament, inventaire), cadastre, hypothèques, évacuation, persécution, migration, annuaire, avis de décès, relevé de cimetière, etc.
3. Choisir la source selon la question, la couverture et l'accessibilité. Depuis un index ou une page familiale, remonter à l'original indiqué ; les pistes aident à poursuivre mais ne remplacent pas l'examen des preuves.
4. Consigner, quand elles apparaissent, les hypothèses importantes et les vérifications qui les départagent.
5. Formuler des requêtes par variantes de nom, lieu, période, parents, profession, unité militaire et cote d'archives.
6. Planifier les vérifications par question, lieu et période, avec `references/pays/fr/strategie-de-sources.md` et les sources de départ de `references/pays/fr/sources-de-depart.md`. Le journal reflète les recherches réellement faites et leurs limites ; les étapes utiles restantes vivent dans le plan.
7. Dans une recherche biographique et familiale, vérifier publications familiales et photographies si elles peuvent servir ; pour une question ponctuelle, choisir les vérifications qui s'y rapportent.
8. Quand la lignée féminine bute sur un changement de nom, remonter par les mentions marginales de l'acte de naissance, les contrats de mariage, les actes de décès des parents et des témoins. Pour un parcours du XXe siècle, utiliser les documents de travail, de décorations et d'évacuation du lieu de l'événement. Si le nom ou le prénom d'un enfant ne coïncide pas avec celui du père selon le récit familial, mener les versions séparément (`references/thematiques/filiations-particulieres.md`).

Pour la tactique détaillée et la priorité des sources, lire `references/pays/fr/strategie-de-sources.md`. Le catalogue de ressources de départ, `references/pays/fr/sources-de-depart.md`, ne remplace pas la vérification de l'actualité et de la provenance. En parcourir toute la structure et étudier les sections adaptées, y compris en fin de fichier ; les premières lignes ne définissent pas toute sa couverture.

## Étape 6. Chercher avec les outils disponibles

Utiliser recherche web, catalogues, API et navigateur selon les possibilités de la source :

1. Utiliser recherche, navigation, filtres de catalogue et consultation de documents de façon séquentielle ; ne pas envoyer de requêtes en masse.
2. Pour chaque recherche, consigner aussitôt dans `search-log.csv` la requête exacte, la langue, les filtres, l'URL, la date d'accès et le résultat.
3. Quand un acte est trouvé, conserver son identifiant stable, sa cote d'archives, le numéro de page ou de vue et le lien direct s'il existe.
4. Pour les PDF et images scannés, regarder la page elle-même, sans se fier seulement à la reconnaissance de texte ni à un extrait. Pour les tableaux manuscrits et les lectures douteuses, faire une vérification visuelle de la lecture. Pour la lecture prolongée de séries de scans, travailler par petits lots en sauvegardant l'avancement, selon `references/socle/coordination-de-la-recherche.md`.
5. Ne pas utiliser un extrait de résultat de recherche comme source finale quand la page d'origine est accessible.
6. Si le navigateur est indisponible, utiliser les autres moyens de recherche et de lecture ainsi que les matériaux fournis. Indiquer les limites réelles, sans prétendre à des vérifications non faites.
7. Après une trouvaille, revenir aux questions importantes restantes et choisir la source utile suivante. Il est possible de communiquer tout de suite ce qui est trouvé, en indiquant la couverture et les vérifications inachevées.
8. **Interroger les sites mémoriaux et familiaux avec leur propre moteur de recherche quand il existe.** Un résultat web vide ne prouve pas l'absence d'un enregistrement dans la base interne. Les formats de liens de recherche sont dans `references/pays/fr/strategie-de-sources.md`.
9. Pour la recherche ciblée dans les index FamilySearch par lieu ou DGS et l'analyse locale d'extraits autorisés, lire `references/pays/fr/familysearch.md`. À défaut d'index, utiliser la voie de lecture des scans décrite dans la même référence.
10. Pour les documents des guerres mondiales (registres matricules, fiches « Morts pour la France », dossiers militaires), lire `references/thematiques/guerres-mondiales.md`. Une fiche aide à départager des candidats mais n'est pas un recensement de population et ne prouve pas la parenté.
11. Ajouter les résultats de ces recherches aux `artifact-register.csv` et `search-log.csv` existants via `scripts/register_search.py` ou à la main. Le transfert automatique conserve pistes et données d'origine ; établir identités, affirmations, liens et indépendance aux étapes 7 à 10. Ne pas créer un dossier distinct par source.

Pour vérifier la couverture ou le sens d'une réponse indexée, la réutilisation d'une recherche, une trouvaille bibliographique ou un conflit de catalogue, lire `references/socle/validation-des-resultats.md`. L'utiliser aussi pour vérifier les renvois d'archives, y compris les corrections supposées de cotes et les déplacements de dossiers, et pour rapprocher la couverture de plusieurs dossiers d'archives.

### 6a. Photographies de la personne

Chercher les photographies dans le même passage que les documents, pas après une demande séparée :

1. Conduire choix des sources, identification, datation et conservation selon `references/socle/photos.md`. Ne pas appliquer de reconnaissance faciale ; ne pas tenir une légende douteuse pour une identification prouvée.
2. Conserver les clichés historiques accessibles utiles à la tâche, sans demander pour chaque fichier, dans le respect des limites de la source. Les traiter comme artefacts et les décrire dans `photos/README.md`.
3. Consigner la couverture de la recherche. `not-found` signifie « non trouvé dans les sources examinées », pas qu'aucune photographie n'a jamais existé.

En cas de connexion, de CAPTCHA ou d'erreur d'accès, appliquer `references/socle/navigation-et-captcha.md` : noter la piste inaccessible et poursuivre les autres vérifications.

## Étape 6b. Interroger une institution

Si la réponse suppose un document non publié ou l'aide d'un conservateur, il est possible de préparer et, sur mandat de l'utilisateur, d'envoyer une demande à des archives, une bibliothèque, une université, un musée ou une autre institution adaptée.

1. Choisir le dépositaire et vérifier le canal officiel de demande ; exemples de destinataires, contenu du courrier et procédure d'envoi : `references/socle/correspondance.md`. Pour un acte d'état civil ou une démarche administrative, utiliser les points d'entrée et la vérification du mode d'obtention de `references/pays/fr/demarches-administratives.md`.
2. Utiliser l'intégration de messagerie disponible. À défaut, proposer à l'utilisateur de connecter sa messagerie par l'interface de l'environnement ou lui remettre le courrier prêt à envoyer. Connecter une boîte ne suffit pas à autoriser l'envoi.
3. Exécuter sans nouvelle autorisation un envoi déjà permis, dans les limites du mandat ; respecter les contraintes sur destinataires, pièces jointes et actions payantes. Faute d'autorisation, préparer le courrier précis et demander l'accord pour l'envoyer, en poursuivant les autres vérifications.
4. Vérifier le résultat, conserver le courrier et le numéro de demande, et traiter la réponse comme une source. En cas d'erreur ambiguë, vérifier d'abord si le courrier est parti pour ne pas l'envoyer deux fois.

## Étape 7. Évaluer les artefacts et en tirer des affirmations

Pour chaque artefact, évaluer séparément :

- provenance et cote d'archives ;
- original, image de l'original, index, copie ou récit ;
- contemporanéité par rapport à l'événement ;
- informateur et sa connaissance probable des faits ;
- rapport direct ou indirect avec l'affirmation ;
- lisibilité et complétude ;
- indépendance par rapport aux autres artefacts ;
- signes d'erreur, de correction tardive ou d'emprunt.

Ne pas utiliser de « pourcentage de vérité ». N'attribuer aux affirmations que des statuts explicables :

- `hypothesis` : hypothèse de travail ;
- `single-source` : appuyée par une seule chaîne de preuve ;
- `corroborated` : appuyée par au moins deux chaînes indépendantes sans conflit important non résolu ;
- `strongly-corroborated` : plusieurs chaînes indépendantes, dont au moins un enregistrement direct de provenance établie ;
- `contradicted` : preuve contraire solide ;
- `unresolved` : données insuffisantes ou conflit non résolu.

## Étape 8. Résoudre les identités

1. Rapprocher non seulement le nom mais l'ensemble des dates, lieux, parents, profession, adresse, condition sociale, confession, témoins, unité militaire et parcours migratoire.
2. Tenir séparément les candidats concurrents jusqu'à l'apparition de traits distinctifs.
3. Consigner les raisons de chaque fusion ou séparation de `person_id`.
4. Examiner le cercle familial : conjoints, parents, enfants, frères et sœurs, parrains et marraines, témoins et voisins, si cela aide à identifier.
5. Ne pas interpréter la vie dans un même foyer comme une parenté biologique.

## Étape 9. Vérifier la chaîne de parenté

1. Construire un lien complexe à partir d'arêtes distinctes : par exemple, grand-père et petit-fils exigent deux liens parent-enfant vérifiés indépendamment.
2. Distinguer parenté biologique, juridique, adoptive, tutélaire, par alliance (beau-parent, demi-frère ou sœur) et économique.
3. Pour chaque arête, lister les `artifact_id` et `claim_id` qui l'appuient et ceux qui la contredisent.
4. Ne pas déduire une parenté d'un nom commun, d'une concordance ADN sans contexte, de l'arbre de l'utilisateur ou d'un message de forum.
5. Formuler de façon neutre les découvertes sensibles (adoption, possible discordance de paternité, persécutions, origine, religion), seulement dans la mesure nécessaire à la réponse et avec renvoi explicite à la source.
6. Évaluer séparément l'appartenance d'un acte à une personne et la preuve de chaque arête de parenté : une identité établie n'élève pas le statut du lien. Un nom de famille identique n'établit pas à lui seul la filiation (`references/socle/protocole-de-preuve.md`, section sur la résolution d'identité).

## Étape 10. Auditer les preuves

Lancer :

```bash
python scripts/audit_evidence.py --case-dir <chemin>
```

Vérifier les renvois entre registres et rapport, l'indépendance des sources et la justification des statuts. Le script contrôle les registres et le `final-report.md` de travail s'il existe ; confronter le rapport HTML final aux registres avec les moyens de l'agent, sans copie Markdown obligatoire pour l'audit. Corriger les erreurs d'intégrité référentielle ; examiner les avertissements par source en conservant les questions non résolues. Ne pas élever un statut pour passer la vérification. `single-source`, `hypothesis` et `unresolved` sont des résultats de travail admis. L'audit ne contrôle pas un fichier GEDCOM : confronter l'export aux registres selon `references/socle/gedcom.md`.

Avant de remettre le résultat, s'assurer que les conclusions importantes ont des sources, que les contradictions sont visibles, que la couverture est décrite honnêtement et que les données superflues sur des personnes vivantes sont exclues. Signaler clairement une couverture incomplète ; elle n'empêche ni de communiquer ce qui est établi ni de poursuivre.

## Étape 11. Rédiger la recherche finale

Prendre `assets/final-report.template.md` comme guide selon la tâche. Une réponse brève comprend la conclusion, les sources, l'incertitude et la prochaine étape utile ; une recherche détaillée ajoute chronologie, vérification des liens de parenté, contradictions et couverture des recherches. Omettre les sections inutiles, sans inventer l'inconnu.

Accompagner les conclusions factuelles de renvois aux artefacts `[A-0001; A-0007]`. Mettre le rapport à jour au fil des trouvailles, sans attendre d'avoir épuisé toutes les pistes pour livrer un résultat intermédiaire.

Pour un rapport intermédiaire substantiel ou une transmission du dossier, on peut ajouter une liste ordonnée et compacte des vérifications à venir si elle aide à choisir la voie ou à continuer. Choisir le nombre de points et le détail selon la tâche ; il n'en faut pas après chaque opération. L'agent poursuit seul les vérifications possibles, en conservant le plan du dossier.

Pour les points importants, préciser quelle question ou quel maillon de parenté ils aideront à vérifier, où est la source, quelle est son accessibilité réelle, qui effectue la vérification et de quoi elle dépend. Ordonner par bénéfice attendu pour la question de recherche, en tenant compte de l'effort et des dépendances. Indiquer coût et délais s'ils sont connus ; signaler clairement un accès non vérifié ou un coût inconnu, et omettre les champs inutiles. On peut interroger des parents sur l'existence de documents et consigner des souvenirs familiaux, en distinguant leur provenance et leur force probante selon `references/socle/protocole-de-preuve.md`.

Pour les missions et la transmission des résultats dans un travail parallèle déjà convenu, suivre `references/socle/coordination-de-la-recherche.md`.

## Étape 12. Préparer le rapport HTML ; PDF seulement sur demande

Par défaut, le rapport final est un vrai fichier HTML, par exemple `<dossier>/report.html` : un résultat autonome à lire et à transmettre, pas seulement la source d'un PDF. Utiliser par défaut la mise en page éditoriale de `assets/report.template.html`, avec l'arbre généalogique en en-tête et des renvois des liens montrés vers leurs fondements ; adapter schéma et sections aux données connues d'après les commentaires du modèle. Conserver les alphabets d'origine des noms et des polices système adaptées. Au besoin, préparer le HTML par d'autres moyens de l'agent. Pour une réponse courte, du texte ou du Markdown suffit ; un format explicitement demandé par l'utilisateur est prioritaire.

Ne créer un PDF **que sur demande explicite de l'utilisateur**. Une demande de rapport pour la famille ne signifie pas PDF en soi. Ne pas proposer la conversion comme étape suivante obligatoire et ne pas lancer de PDF de sa propre initiative.

- Expliquer la fiabilité en termes simples, en gardant partout, y compris dans les synthèses, la distinction entre confirmation, hypothèse, manque de données et contradiction. Séparer le contexte historique général des informations sur la famille. Conserver cotes d'archives et liens.
- Inclure photographies, service militaire, persécutions et autres blocs thématiques selon le contenu du dossier. L'absence de photo ou de réponse complète n'empêche pas de préparer le rapport.
- Conserver les originaux des images ; ne recadrer ou réduire les copies de travail qu'en cas de besoin, en gardant la lisibilité.
- Pour un rapport familial développé, on peut séparer le récit du plan de travail. Choisir selon la tâche et les matériaux chronologie, schéma de parenté situant le lecteur, carte, images de documents, glossaire et courriers prêts à envoyer. Présenter le plan des vérifications suivantes comme à l'étape 11.
- Avant de remettre à la famille, relire le texte fini avec les yeux d'un lecteur sans le contexte du dossier : chercher contradictions, confusions de noms et mots obscurs, et confronter les conclusions aux registres. L'agent peut le faire seul ; une relecture à froid par un autre intervenant est un procédé complémentaire s'il est disponible, dans le cadre des règles de confidentialité et de coordination, pas une condition de finition.

Vérifier la lisibilité du HTML, les liens et les images ; transmettre à l'utilisateur le lien du fichier terminé. Un rapport HTML n'exige ni PDF, ni Chromium, ni relecture page à page. Si le HTML ne peut pas être créé maintenant, conserver le résultat utile dans un format disponible en indiquant clairement la limite, et poursuivre la recherche.

Si l'utilisateur demande explicitement un PDF, prendre le HTML terminé comme source, par exemple :

```bash
python scripts/build_pdf.py --html <dossier>/report.html --out <dossier>/report.pdf
```

Pour un PDF demandé, vérifier la lisibilité et la mise en page des pages. Si cette méthode est indisponible, utiliser un autre outil ou remettre le HTML en précisant que le PDF n'est pas encore prêt, en poursuivant la recherche.

# Gestion des erreurs

- Si un document est illisible, le conserver comme artefact, décrire le défaut et, si besoin, demander une meilleure copie ; en attendant, travailler sur d'autres matériaux et sources.
- Si une source a disparu, vérifier le catalogue officiel, les archives du web dans les limites permises et les miroirs ; ne pas tenir les miroirs pour indépendants.
- Si la juridiction d'archives est incertaine, vérifier en parallèle les lieux, paroisses et services d'archives plausibles ; ne pas fusionner les candidats avant résolution.
- Si les résultats donnent plusieurs homonymes, élargir le cluster familial et ne pas choisir un candidat à l'intuition.
- Si des sources se contredisent, conserver les deux versions, évaluer l'informateur et chercher une troisième source indépendante.
- Si la recherche touche une personne manifestement vivante sans base suffisante d'histoire familiale, restreindre l'étude aux matériaux fournis par l'utilisateur ou renoncer à la partie intrusive.
- Si un document et la mémoire familiale divergent (par exemple le lieu de naissance d'après l'acte et d'après le récit), conserver les deux versions comme affirmations distinctes avec leurs sources. Ne pas ajuster le document au récit ni l'inverse. Distinguer « né à » et « a grandi à ».
- Si de nombreux documents sont trouvés dans une même base, revenir aux questions importantes restantes et choisir la prochaine vérification utile.
- Si toutes les pistes utiles et accessibles de la tâche sont épuisées, énumérer une seule fois ce qui est établi, ce qui ne l'est pas et la couverture ; nommer à part les pistes qui attendent une action de l'utilisateur et ne pas les tenir pour épuisées. Conserver le plan de travail, les questions aux parents et les projets de demandes d'archives ; reprendre à partir de cet état dès l'arrivée de nouvelles données ou d'un nouvel accès.
