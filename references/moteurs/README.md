# Moteurs de portails et normes transnationales

Ce dossier accueillera une fiche par **moteur de portail** (logiciel utilisé par plusieurs services d'archives) et par **norme d'échange** (par exemple IIIF, OAI-PMH), quand plusieurs pays ou plusieurs services les partagent. Il est vide : aucune fiche n'a encore été écrite.

## Règles

- **Une fiche n'est écrite qu'après lecture d'une documentation officielle ou d'un portail réel** consulté pendant la session. Pas de description faite de mémoire (URL, paramètres, formats de réponse).
- **Chaque fiche porte une date de vérification** et une section « Sources consultées » avec ce qui n'a pas pu être lu.
- **Pas de copie de code sous licence GPL** (par exemple GeneaGrab, geneweb). Les dépôts sous licence MIT peuvent inspirer une fiche avec attribution dans `THIRD-PARTY-NOTICES.md` ; les dépôts sans licence ne fournissent que des idées.
- **Pas de moissonnage massif** ni de contournement de restrictions d'accès, de protections anti-robots ou de CAPTCHA (`references/socle/navigation-et-captcha.md`).
- La fiche décrit **ce que le moteur permet et comment citer ses résultats** (cote, identifiant d'image, URL pérenne), pas un script d'extraction.

## Contenu type d'une fiche

1. Nom du moteur, éditeur, pays et services connus pour l'utiliser (seulement ceux vérifiés).
2. Ce qu'il indexe (index nominatifs, images, inventaires) et ce qu'il n'indexe pas.
3. Comment une recherche s'exprime (champs, correspondance exacte ou approchée), sans présumer d'URL de recherche non vérifiée.
4. Comment citer un résultat de façon stable.
5. Limites connues, conditions d'accès (compte, abonnement, gratuité) et ce qui reste à vérifier.

Le dossier d'un pays (`references/pays/<code>/`) renvoie à la fiche du moteur au lieu de la répéter.
