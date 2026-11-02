# État de la bêta (version 0.1)

Ce skill est une **bêta**. Il est utilisable, mais peu éprouvé. Ce document dit ce qui a été testé, ce qui ne l'a pas été, et ce qu'il ne faut pas lui demander.

## Ce qui a été testé

**Sur des dossiers entièrement fictifs** (`exemples/`), deux dossiers avec des pièges volontaires :
- deux arbres en ligne dont l'un copie l'autre : comptés comme une seule chaîne ;
- une date de déclaration prise pour une date de naissance : conflit conservé, pas tranché ;
- deux homonymes dans le même village : gardés séparés ;
- un acte en allemand en Alsace, père non nommé dans l'acte, reconnaissance ultérieure en marge : « père non établi par cet acte », pas « inconnu » ;
- un nom illisible : laissé en blanc, pas complété.

**Sur deux actes réels** (un acte de naissance de la fin du XIXe siècle et l'acte de mariage de la même personne en 1920, en Ille-et-Vilaine, choisis au hasard sur le site d'archives départementales ; aucun nom n'est donné ici) :
- relecture de l'image par le skill lui-même, plutôt que confiance à une transcription fournie, avec les désaccords signalés ;
- correction de lectures erronées (nom de famille et prénom inversés dans une mention marginale, hameau mal lu, commune du témoin) sans rien écraser : l'ancienne lecture est conservée à côté de la nouvelle, et l'état précédent du dossier est sauvegardé ;
- parents donnés par les deux actes, mais statut laissé à « une source », parce que l'information du second acte peut dériver du premier ;
- aucun lien de parenté déduit d'un nom partagé entre un témoin et la famille, ni entre deux mères portant le même nom ;
- prochaine pièce proposée (recensement) choisie parce qu'elle ne dépend pas de l'état civil ;
- passages douteux (mois, numéro d'acte, nom du maire) laissés entre crochets.

**Sur le code** : 89 tests automatiques (scripts, registres, audit, liens des références).

**Sur le raisonnement** : 51 cas d'évaluation répartis en quatre fichiers `evals/*.yaml`, jugés par un modèle. Les résultats sont notés dans `TODO.md` ; ils sont indicatifs, car le juge est un modèle seul et certaines attentes sont trop précises.

## Ce qui n'a pas été testé

- Aucun généalogiste expérimenté n'a relu les résultats : toute l'évaluation vient de l'auteur et de l'assistant.
- Deux actes réels ne suffisent pas : pas de filiation longue, pas de pièces contradictoires nombreuses, pas d'écritures très abîmées, pas d'actes en latin ou d'Ancien Régime.
- Les textes de loi cités dans `references/` (communicabilité, ADN, matricules, mention « Mort pour la France ») restent « à vérifier » sur Légifrance, qui n'était pas joignable pendant la rédaction.
- Seule la France est couverte ; les autres pays n'ont qu'un gabarit.
- Les moteurs de recherche (Geneanet, Filae, FamilySearch) ne sont pas intégrés, sauf un import local FamilySearch. Les pièces sont à rapporter par l'utilisateur.

## À ne pas lui demander

- De retrouver des personnes vivantes ou leurs coordonnées : il refuse.
- De trancher une filiation sans pièce : il dit « non établi ».
- De conclure qu'un acte n'existe pas parce qu'une recherche est vide.
- Un conseil juridique : les références sont des sources, pas un avis.

## Comment aider à l'améliorer

Les retours les plus utiles viennent de vrais dossiers : une pièce difficile, une réponse qui vous a paru fausse ou trop sûre d'elle, une règle de droit à corriger. Indiquez la pièce (ou sa description, sans données de personnes vivantes), la réponse obtenue et ce qui aurait dû être dit.
