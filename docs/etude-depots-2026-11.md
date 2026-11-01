# Étude de dépôts voisins (1er novembre 2026)

Huit dépôts lus sur leur contenu réel (clone, lecture des fichiers clés, licence, date du dernier commit). Aucun code n'a été exécuté. Ce document dit ce qu'on en reprend, sous quelle forme, et ce qu'on laisse.

## Vue d'ensemble

| Dépôt | Licence | Réalité constatée | Verdict |
|---|---|---|---|
| pascalpediroda-maker/genealog-ia | MIT | Plugin Claude Code (3 skills, hooks, evals). Registre de 64 fonds en JSON, carnet de 256 Ko de fiches de portails, modules par moteur de portail (Boscop/Ligeo, Arkothèque, Naoned/Mnesys, Archinoë, GAIA, Prismia…), lecture d'images, INSEE. Très proche de notre projet, et en avance sur l'accès aux portails. | **Source principale d'idées.** Reprendre la méthode avec attribution ; ne pas copier les modules de portails |
| sliday/genealogy-research | MIT | Skill générique fondé sur le GPS, catalogue mondial par pays (52 Ko), conventions de noms par langue, pièges courants, evals. Déjà repris par genealog-ia (`monde.md`). | **Base pour la couche européenne.** Catalogue par pays et formule de requête |
| 06Games/GeneaGrab | GPL-3.0 | Outil de bureau de téléchargement de vues. La v4 ne prend en charge que l'AD06 et Geneanet ; le reste est « legacy ». | À citer comme outil pour l'utilisateur ; code non intégrable (GPL dans un dépôt MIT) |
| sosoj92/arbre-local | aucune | Un seul fichier : un README-guide pour bâtir une recherche locale sur le fichier des décès INSEE et l'annuaire FranceArchives. | Idée et sources de données à reprendre (données en Licence Ouverte 2.0) ; texte non réutilisable sans licence |
| FlorianCassayre/insee-db | aucune | Indexation des fichiers de décès INSEE ; dernier commit en 2023. | Idée seulement |
| PlathC/VitalRecordAnalyser | aucune | Code d'un article de recherche (2021) sur la reconnaissance d'écriture dans l'état civil ; dernier commit en 2023. | Rien à reprendre ; citer l'article en bibliographie éventuelle |
| geneweb/geneweb | GPL-2.0 | Logiciel d'arbre en OCaml, actif. | Cible d'export possible (format `.gw`), plus tard |
| Relais4x100a2/toldot | MIT | Parser GeneWeb testé, modèle Person/Family/Event + **Organization** avec liens datés, enrichissement LLM. Actif. | Idée de modèle ; utile si un utilisateur arrive avec une base GeneWeb |

Remarques sur la liste de départ : GeneaGrab couvre aujourd'hui bien moins de sites que décrit, et arbre-local n'est pas un outil mais un guide. genealog-ia annonce « plus de 130 fonds » ; son registre JSON en compte 64.

## Ce qui compte le plus : genealog-ia fait déjà la moitié du travail, l'autre moitié

genealog-ia est fort là où nous sommes vides : **accéder aux portails français** et **lire les images**. Il est faible là où nous sommes forts : il n'a ni registres d'affirmations, ni groupes d'indépendance, ni audit, ni statuts de preuve formalisés (il porte une « source » et une « confiance » par valeur). Il est aussi très lié à l'installation de son auteur (chemins Windows, Hérédis, publication de son corpus).

**Décision proposée** : ne pas refaire l'automatisation des portails. Notre skill reste la couche de méthode et de preuve, avec une architecture prête pour l'Europe ; il reprend avec attribution les règles de terrain de genealog-ia et renvoie à son outillage pour l'accès aux portails. Prendre contact avec son auteur une fois notre socle publiable : les deux projets se complètent.

## Idées à reprendre, par priorité

### Priorité 1 : règles de terrain (texte, MIT, attribution dans THIRD-PARTY-NOTICES)

À intégrer dans les références correspondantes, reformulées et citées :

1. **Échelle d'accès à une source** : API officielle → export fourni → données ouvertes → IIIF (images) → OAI-PMH / SRU avec EAD (inventaire) → autorisation écrite → HTML en dernier. Va dans `socle/navigation-et-captcha.md` et `france/strategie-de-sources.md`.
2. **Un filtre ignoré en silence** : un paramètre mal nommé (casse comprise) est ignoré et la page rend tout le fonds en ayant l'air filtrée. Contrôle : comparer le total filtré au total sans filtre. Va dans `socle/validation-des-resultats.md`.
3. **Un négatif doit être retrouvable** : son titre porte les patronymes et toutes les graphies essayées, le nom du fonds et la nature de la question. Un négatif ne porte que sur les images réellement regardées, comptées une à une. Convention à ajouter à `search-log.csv`.
4. **Les angles morts du balayage des marges** : il ne voit pas les mariages (texte au bord gauche) ni ce que couvre le timbre fiscal des registres d'Empire. Chercher d'abord la table annuelle. Va dans `france/strategie-de-sources.md`.
5. **Le second exemplaire** (registre du curé et double du greffe ; collection communale et départementale) aide à lire un mot douteux. **Attention, ajustement pour notre protocole** : ce sont deux copies du même acte, donc **même `independence_group`**. Elles améliorent la lecture, pas la corroboration. Va dans `socle/protocole-de-preuve.md`.
6. **Lire un acte sans conclure trop vite** : le lieu de l'acte n'est pas le lieu de la personne (mariage chez la mariée, notaire de chef-lieu qui reçoit tout le canton) ; un mariage vaut trois baptêmes ; un âge déclaré par un tiers ne borne rien ; **une borne n'est pas une date** (« avant 1750 » n'est pas 1750) ; un nom non zoomé s'écrit `[non lu]`.
7. **Registre matricule** : la classe est l'année des 20 ans, chercher sur cinq classes ; profession et domiciles départagent les homonymes, pas le prénom ; la fiche ne nomme presque jamais l'épouse.
8. **Accès aux actes** (à **vérifier sur Légifrance avant d'écrire**) : copie intégrale au guichet réservée à l'intéressé et à sa famille proche (décret n° 2017-890, art. 30) ; communication de l'archive libre 75 ans après la clôture du registre (Code du patrimoine, L213-2). Conséquence pratique : un descendant direct obtient ce qu'un tiers n'obtient pas. Délivrance gratuite ; méfiance envers les sites intermédiaires payants ; actes de Français nés à l'étranger au service central d'état civil (Nantes). Va dans `france/demarches-administratives.md`.

### Priorité 2 : process et outillage (à réécrire nous-mêmes)

9. **Evals** : nous avons laissé de côté les `evals/` du projet d'origine (10 fichiers YAML). genealog-ia et sliday montrent la forme utile : chaque cas tourné avec et sans le skill, on mesure l'écart. Cas à écrire : négatif partiel qui ne conclut pas, refus de créer une personne par déduction, homonymes, tentation de moissonner un portail, recherche dans la langue locale, déclenchement du skill sur une demande naturelle.
10. **Registre factuel en JSON plus carnet en prose, avec un test qui échoue s'ils divergent** (idée de `portails_coherence.py`). Pour nous : `sources.json` (machine) et `sources-de-depart.md` (méthode), contrôlés par un test.
11. **Garde-fou par hook** contre les requêtes en rafale vers un portail qui bannit : c'est le harnais qui refuse, pas une règle écrite. À proposer comme hook optionnel dans une version plugin.
12. **Nettoyage en fin de séance** : les images de travail non conservées se suppriment avant de rendre la main, et cela se dit en une ligne.
13. **Fichier des décès INSEE** (depuis 1970, Licence Ouverte 2.0) : les fichiers bruts permettent de chercher **sans connaître le nom** (date, lieu, sexe, département), ce qui débloque une femme connue sous son nom d'épouse. Écrire notre propre script ; les deux dépôts INSEE n'ont pas de licence.
14. **Annuaire des services d'archives FranceArchives** (data.gouv.fr, Licence Ouverte 2.0) : table de routage commune → service d'archives.

### Priorité 3 : modèle de données

15. **Classification GPS en trois axes** (sliday) : source (originale / dérivée / récit), information (primaire / secondaire / indéterminée), preuve (directe / indirecte / négative). Notre registre a déjà `originality` et `directness` ; il manque la qualité de l'**information** (qui l'a fournie, de première main ou non). Ajouter une colonne `information_quality` au registre des artefacts, avec mise à jour de l'audit et des tests.
16. **Forme littérale, translittérée, normalisée** avec un statut de normalisation, et la formule de requête `[type d'acte] + [variante de nom] + [lieu] + [années] + [terme d'archives]` (sliday).
17. **Organisations** (toldot) : employeurs, régiments, paroisses, études notariales comme entités datées. À garder pour plus tard.

## Pour l'Europe

Deux constats tirés de ces dépôts :

- **La méthode ne dépend pas du pays.** genealog-ia a ouvert le portail italien Antenati sans réécrire une seule règle. Notre `socle/` est donc le bon niveau commun.
- **L'accès dépend du moteur, pas du territoire.** Une centaine de départements tournent sur une dizaine de moteurs ; des moteurs et des normes (IIIF, OAI-PMH, Matricula pour l'Europe centrale, Arolsen) traversent les frontières.

Architecture visée :

```
references/
  socle/            méthode, preuve, vie privée, navigation, GEDCOM (tous pays)
  pays/fr/          juridictions, noms, droit d'accès, démarches, sources.json
  pays/it/, pays/de/ ...   même gabarit, ajoutés un par un
  moteurs/          fiches par moteur de portail et par norme (IIIF, OAI-PMH)
  thematiques/      transnational : guerres, persécutions, migrations
```

Le passage de `france/` à `pays/fr/` est un simple renommage tant que les références ne sont pas écrites ; c'est le bon moment pour le faire. Le catalogue par pays de sliday (MIT) fournit le point de départ des autres pays.

## Licences : ce qu'on a le droit de faire

- MIT (genealog-ia, sliday, toldot) : reprise autorisée avec la notice de copyright. À consigner dans un `THIRD-PARTY-NOTICES.md`.
- GPL (GeneaGrab, geneweb) : ne pas copier de code dans notre dépôt MIT ; les citer est libre.
- Sans licence (arbre-local, insee-db, VitalRecordAnalyser) : tous droits réservés. Seules les idées et les sources de données publiques sont utilisables.
