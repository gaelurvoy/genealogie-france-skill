# Demandes aux archives, bibliothèques et autres institutions

Lire ce fichier pour préparer ou envoyer une demande d'histoire familiale, connecter une messagerie et traiter une réponse. L'envoi est possible sur mandat de l'utilisateur, par un outil disponible ; connecter une boîte ne vaut pas autorisation d'écrire.

Les points d'entrée officiels propres à un pays (formulaires, services, droits d'accès) sont dans `references/pays/<code>/demarches-administratives.md`.

## 1. Choisir le destinataire et le canal

Choisir le détenteur actuel de l'acte voulu selon le lieu, l'époque et le type de document. Vérifier d'abord son site officiel : accepte-t-il ce type de demande, quel service répond, faut-il un formulaire, un compte ou une preuve de lien de parenté. Noter l'URL et la date de vérification. Ne pas deviner une adresse électronique d'après le domaine. Noter le canal de réception : courriel, espace personnel d'un portail, téléservice, formulaire web ou courrier postal. Ne préparer un brouillon dans une messagerie que là où les demandes se reçoivent par courriel ; pour les autres canaux, garder le texte à coller dans le formulaire.

| Destinataire | Ce qu'on peut demander | Ce qu'il faut indiquer |
|---|---|---|
| Service d'archives national, régional, départemental ou municipal | Existence d'un acte, d'un registre ou d'un recensement ; copie d'une page précise ; lieu de conservation d'un fonds | Noms historiques du lieu, paroisse ou commune, années, variantes du nom, cote si connue |
| Service d'état civil (mairie ou service central) | Procédure de délivrance d'un acte de naissance, de mariage ou de décès ; copie ou extrait si le demandeur y a droit | Type et lieu de l'événement, date ou fourchette ; droits d'accès et pièces à vérifier selon la procédure officielle |
| Bibliothèque, service de reproduction, département presse | Renseignement bibliographique, fragment autorisé d'un ouvrage, recherche d'un avis ou d'un article dans un journal précis | Référence de catalogue et cote, auteur, titre, année, pages ; pour un journal, lieu, période et type d'annonce |
| Archives d'une université, d'une entreprise ou de son successeur | Lieu de conservation d'un dossier de personnel ou d'étudiant, décisions d'inscription ou d'emploi, thèse | Nom de l'établissement à l'époque, années, faculté ou service ; ne pas affirmer une fonction inconnue |
| Musée local, société savante, bibliothèque municipale | Collections familiales, photographies anciennes, presse locale, souvenirs déposés | Localité, période, métier de la personne, événement ; demander la cote et la provenance du matériau trouvé |
| Service des cimetières de la commune | Informations du registre historique des inhumations et procédure pour en obtenir un extrait | Nom, date approximative du décès, cimetière ; ne pas demander les coordonnées actuelles des concessionnaires vivants |
| Archives militaires ou d'une administration | Existence et conditions d'accès d'états de services, dossiers de décorations, de pension, de persécution ou d'internement | Dates connues, unités ou services, lieu de l'événement et numéro de dossier ; respecter les interdictions de contact posées par l'utilisateur |

Ce sont des pistes, pas une promesse que l'acte existe ou sera délivré. Ne pas envoyer la même demande à toutes les institutions : chaque destinataire doit avoir une raison d'être le détenteur ou un service de renseignement compétent. Ne pas transposer d'un pays à l'autre les règles de délivrance ou les délais.

**Méfiance envers les intermédiaires payants.** Dans plusieurs pays, des sites commerciaux se présentent comme des services officiels de délivrance d'actes et facturent une démarche gratuite. Vérifier le domaine (site de la commune ou domaine gouvernemental), le bénéficiaire d'un éventuel paiement et la mention « site distinct de l'administration ». Un paiement légitime existe surtout pour la reproduction de documents dans un service d'archives, annoncée comme un devis.

## 2. Utiliser ou connecter une messagerie

Pour les démarches administratives et les actes d'état civil, le choix du service, du demandeur et du mode de réception est décrit dans `references/pays/<code>/demarches-administratives.md`. La préparation et le suivi restent régis par les sections 3 et 4.

1. Vérifier les intégrations disponibles : boîte connectée, possibilité de créer un brouillon, d'envoyer et de lire le résultat. Utiliser l'intégration adaptée déjà disponible, sans exiger un fournisseur particulier. Avec plusieurs boîtes, préciser l'expéditeur si le contexte ne le fixe pas.
2. Sans messagerie, proposer une fois la connexion par l'interface de l'environnement, en ne citant que des intégrations réellement prises en charge ; sinon, proposer le canal web officiel ou le courrier prêt à envoyer.
3. L'utilisateur s'authentifie lui-même. Ne pas lui demander dans la conversation de mot de passe, de code d'authentification, de mot de passe d'application ni de jeton ; ne stocker aucun secret dans le dossier. Installer une intégration n'autorise pas à envoyer n'importe quel message.
4. Si la connexion est impossible ou refusée, conserver le texte, le destinataire, le lien officiel et la liste des pièces jointes. Pour un formulaire officiel, on peut utiliser le navigateur disponible dans les limites de l'envoi autorisé ; connexion et signature restent à l'utilisateur ; pour la connexion, ouvrir l'onglet voulu, et traiter un CAPTCHA selon `navigation-et-captcha.md`. Poursuivre les autres vérifications.

## 3. Préparer et envoyer

- Formuler une question étroite et le résultat attendu. Indiquer les variantes du nom, la période, le lieu, les cotes et les sources connues. Séparer le récit familial et l'hypothèse de ce qui est établi par document. Ne pas inventer au nom de l'utilisateur un degré de parenté, une qualité de représentant, une adresse ou une signature.
- Vérifier le mandat déjà donné et les limites du dossier : destinataires ou catégories autorisés, expéditeur, objet, pièces jointes, actions payantes. Consigner le fondement dans `case-intake.yaml` (`user_authorization.notes`, contraintes dans `known_constraints`). Un champ vide ou ancien du modèle n'annule pas une autorisation explicite donnée dans la conversation ; mettre à jour l'enregistrement en conséquence.
- Si l'utilisateur a déjà demandé d'envoyer une demande précise ou un groupe de demandes, agir dans ces limites sans faire valider chaque message. Une demande de recherche ou de brouillon n'autorise pas l'envoi. Sans autorisation, préparer d'abord destinataire, texte et pièces jointes, puis demander l'accord pour ce résultat précis.
- Ne joindre que les documents nécessaires dont l'utilisateur a autorisé la transmission à ce destinataire. Pas d'archives familiales entières, de pièces d'identité, de signatures ni de données sur des parents vivants par défaut. Une interdiction de contacter une administration vaut pour ses services ; ne pas la contourner par un autre canal.
- Si une prestation payante n'est pas autorisée, demander conditions et coût en précisant : « Merci de ne pas engager de prestation payante sans mon accord préalable. » Ne pas accepter automatiquement de contrat, de commande payante ou de paiement.
- Avant l'envoi, vérifier l'historique du dossier et les messages envoyés : la même demande est-elle déjà partie ? Un brouillon n'est pas un envoi. N'utiliser que les destinataires nécessaires, sans copies inutiles.

Exemple de structure de courrier (à compléter avec les données connues) :

> Objet : Demande concernant l'acte de [événement] de [nom], [période], [lieu]
>
> Madame, Monsieur,
>
> Je mène une recherche sur l'histoire de ma famille ([nom et variantes]). D'après [source], [informations connues] ; [point incertain] reste à vérifier.
>
> Pourriez-vous m'indiquer si vous conservez [acte ou dossier précis], et s'il est possible d'en obtenir [une copie de la page, un extrait, la cote] ? Cote connue : [le cas échéant]. Si ces documents ont été versés à un autre service, pourriez-vous m'indiquer lequel ?
>
> Je vous remercie de bien vouloir me préciser les modalités d'accès, les pièces nécessaires, le coût éventuel et les délais. Merci de ne pas engager de prestation payante sans mon accord préalable.
>
> [Nom du demandeur et adresse de réponse choisie]

### Adapter la demande à la tâche

Ces exemples servent de base au brouillon ; ils ne remplacent pas le formulaire en vigueur du service. Laisser l'inconnu inconnu ; vérifier auprès du détenteur la période de recherche, les pièces, les copies et le coût.

- **Recherche d'un acte.** « Je vous remercie de rechercher l'acte de [naissance, mariage ou décès] de [nom et variantes] à [lieu, nom ancien et actuel] entre [fourchette justifiée]. Sont connus [parents ou conjoint, source]. Paroisse présumée : [si connue]. Merci de m'indiquer le résultat et, si possible, de m'adresser une copie de l'acte. » Mentionner les demandes antérieures et le mode de réponse souhaité. Choisir la fourchette selon les indices et les règles du service.
- **Enfants d'un couple, prénoms inconnus.** Ne pas inventer un prénom pour remplir un champ obligatoire : la recherche pourrait se limiter à ce prénom. Indiquer les parents connus, le lieu et la période justifiée, et demander si une recherche des actes de leurs enfants est possible, avec quel volume, quelles pièces et quel coût. Si le formulaire exige un prénom, demander la procédure adaptée au service ; ne pas contourner les restrictions d'accès. Une réponse négative sur un prénom n'exclut pas d'autres enfants.
- **Copie d'un dossier connu.** « Pourriez-vous m'indiquer s'il est possible d'obtenir une copie de [fonds, cote, pages ou fragment voulu], et m'en préciser le coût et la procédure ? » Si l'on ignore si le dossier est numérisé, demander séparément la fourniture des images existantes et la réalisation de nouvelles reproductions ; ce ne sont pas forcément la même prestation.
- **Composition d'un foyer par recensement.** « Je vous remercie de vérifier dans [type de document, lieu, période] la présence du foyer de [nom du chef de ménage et variantes], et de m'indiquer si une copie de cette page est possible. » Si le chef de ménage est inconnu, demander la possibilité et les conditions d'une recherche par nom dans la commune.
- **Dossier d'une administration.** Pour un dossier militaire, médical, de personnel ou d'étudiant, indiquer les années, l'établissement ou l'unité, les éléments d'identification et la cote du catalogue ; demander l'existence du dossier et les conditions d'une copie. Transmettre la preuve du lien de parenté ou du mandat selon la règle des pièces jointes ci-dessus et le mandat déjà donné.

Avant une commande payante, il est utile de consulter les catalogues, index et copies légalement accessibles, y compris les relevés d'associations, si cela précise la demande ou évite une dépense. Il n'est pas nécessaire d'épuiser toutes les sources en ligne avant d'écrire.

### Si la recherche doit continuer

Si l'étendue d'une réponse négative est floue, la faire préciser par le canal autorisé. Limites de la conclusion : `protocole-de-preuve.md`, section « Résultats négatifs ». Homonymes : `protocole-de-preuve.md`, section « Résoudre une identité ». Variantes et noms doubles : `references/pays/<code>/noms-et-variantes.md`.

## 4. Consigner le résultat et traiter la réponse

- Conserver la correspondance dans le dossier du cas, hors du skill, par exemple `requests/`. Pour chaque demande, noter le destinataire et la source officielle du contact, l'objet et les `person_id` liés, l'autorisation de l'utilisateur, le texte exact envoyé et la liste des pièces jointes, la date, le canal, l'identifiant du message ou le numéro de demande et l'état réellement confirmé. Utiliser le journal existant ou un petit fichier d'état, sans dupliquer les registres.
- Après l'envoi, ouvrir le message dans les « Envoyés » et vérifier destinataires, objet, texte et pièces jointes ; pour un formulaire web, garder la confirmation ou le numéro. Si l'outil ne le permet pas, préciser que seule l'acceptation de l'opération par le service est confirmée. « Envoyé » ne prouve ni la remise ni la lecture. Noter à part le rejet de remise, la réponse automatique, l'enregistrement et la réponse sur le fond.
- En cas de délai dépassé ou d'erreur ambiguë, vérifier d'abord les « Envoyés » ou l'état de la demande. Ne pas renvoyer automatiquement : le message a pu partir, y compris partiellement à plusieurs destinataires. Si le résultat ne peut être établi, garder l'état « envoi non confirmé » et expliquer l'incertitude.
- Traiter la réponse et ses pièces comme des artefacts avec provenance et cotes. Ne mettre à jour les affirmations qu'après lecture ; un courrier qui résume un acte et la copie jointe de ce même acte ne sont pas des preuves indépendantes. Une réponse négative ne vaut que pour le périmètre de recherche indiqué par le service.
- Fixer la prochaine vérification d'après l'accusé de réception du service ou l'accord avec l'utilisateur ; pas de délai universel. Une surveillance automatique de la messagerie et des relances exigent un mandat correspondant. Ne consulter que les échanges liés au dossier.
