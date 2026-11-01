# Navigation, sites dynamiques et CAPTCHA

Lire ce fichier pour l'usage du navigateur interne, les téléchargements, les blocages, les CAPTCHA, les connexions et les limites de débit.

## 1. Déterminer les moyens disponibles

Choisir selon la tâche la recherche, la consultation de pages, les API, les requêtes HTTP et les outils locaux disponibles. L'absence d'un navigateur ou d'une fonction n'arrête pas le travail sur les autres sources et sur les matériaux déjà obtenus. Ne pas annoncer une action que l'outil n'a pas faite.

## 2. L'ordre d'accès à une source : le HTML en dernier

Avant de piloter un navigateur sur une interface, vérifier s'il existe une voie plus stable. Une API, une norme ou un export sont des contrats ; une page HTML change sans prévenir. Essayer dans cet ordre :

| Rang | Voie | Comment la repérer |
|---|---|---|
| 1 | **API officielle** | page « développeurs » ou « open data » du service ; une API de recherche interrogée sans filtre décrit souvent elle-même ses champs et ses tris |
| 2 | **Export fourni** | bouton de téléchargement, export CSV ou PDF de l'interface |
| 3 | **Jeu de données ouvert** | portail national de données ouvertes, page open data du service |
| 4 | **IIIF** (les images) | manifeste IIIF ; l'adresse figure souvent dans la réponse JSON de la visionneuse |
| 5 | **OAI-PMH ou SRU** (le catalogue) | point d'accès OAI-PMH qui livre l'inventaire, souvent en EAD ; SRU pour une recherche normalisée |
| 6 | **Autorisation écrite** | courriel au service, selon `correspondance.md` |
| 7 | **HTML, avec prudence** | navigateur à fenêtre, consultation séquentielle |

Ce que chaque norme apporte :

- **IIIF** donne les images d'un registre, dans l'ordre, par une requête. C'est une norme commune à de nombreux portails, pas une API propre à un service.
- **EAD** donne l'inventaire : fonds, série, cote, dates couvertes. C'est ce qu'on reconstitue à grand-peine en naviguant pour savoir quel registre couvre quelles années.
- **OAI-PMH** livre un catalogue entier par pages ; c'est par là qu'arrive l'EAD.
- **SRU** offre une recherche normalisée dans un catalogue.

La présence de ces normes se vérifie portail par portail : deux portails bâtis sur le même logiciel ne les exposent pas forcément tous les deux. Ne pas déduire du voisin.

Le respect des conditions d'utilisation reste la règle à tous les rangs : un point d'accès non documenté n'est pas une autorisation, et une API publique n'autorise pas la collecte massive.

## 3. Cycle normal de consultation

1. Ouvrir la page d'origine.
2. Vérifier le propriétaire, le titre, la date et l'identifiant stable.
3. Remonter à la source primaire si le résultat est un extrait ou un index.
4. Consigner la requête et l'URL.
5. Conserver le fragment minimal nécessaire et sa provenance.
6. Respecter pauses, limites et règles du site ; ne pas faire de collecte massive.

Lire la réponse en entier avant de deviner une URL. Une réponse JSON de visionneuse contient souvent l'adresse cherchée (manifeste, liste des vues) ; essayer des chemins au hasard fait perdre du temps et sollicite inutilement le serveur.

## 4. Documents et scans

- Pour un PDF de scans, regarder visuellement les pages concernées.
- N'utiliser l'OCR que comme couche d'appoint.
- Conserver dans le dossier, avec leur SHA-256, les copies et fragments probants que la source permet de garder ; pas de question séparée pour chaque fichier.
- Si la copie est impossible ou interdite par la source, poursuivre la consultation et noter l'URL, la vue ou la page et la cote.
- Quand une source livre un document entier sous forme d'un gros PDF et que la consultation page à page est lente, on peut télécharger le fichier entier dans le respect des règles de la source et en extraire les images intégrées en conservant leur encodage d'origine quand c'est possible (par exemple `pdfimages -j` ou `pdfimages -all` de poppler). Relier les images extraites au PDF source et à son SHA-256, et garder la correspondance entre pages et images (`pdfimages -list`, ou numéros de page dans les noms avec `pdfimages -p`).
- Découpe, agrandissement, OCR et traduction en local font partie de la recherche. La transmission de matériaux privés à des services externes suit `vie-privee-et-securite.md`, section 4.
- **Nettoyer en fin de séance.** Un balayage produit surtout des images qu'on ne garde pas : demi-pages, agrandissements, planches d'essai. Ce qui mérite d'être gardé va dans le dossier du cas ; le reste se supprime avant de rendre la main, et cela se dit en une ligne. Les profils de navigateur temporaires ne se gardent pas d'une séance à l'autre.

## 5. Connexion

Il est permis d'utiliser une session légitime de l'utilisateur déjà ouverte, dans les limites de la tâche. Il est interdit :

- de deviner ou d'essayer des mots de passe ;
- d'utiliser les cookies ou jetons d'autrui ;
- de créer une fausse identité pour obtenir un accès ;
- de contourner une invitation ou un groupe fermé ;
- d'accepter des conditions juridiquement engageantes au nom de l'utilisateur sans autorisation explicite ;
- d'extraire des données au-delà du but d'histoire familiale.

## 6. CAPTCHA et protections anti-robots

Vérifier la réponse réelle de la page : ne pas renvoyer à l'utilisateur une recherche ordinaire au seul motif qu'un CAPTCHA a déjà été vu sur ce site.

Certains portails se protègent par une épreuve de calcul exécutée par le navigateur (« preuve de travail ») ou par un écran d'attente. Un vrai navigateur à fenêtre la résout seul en quelques secondes : il faut lui laisser ce temps avant de lire la page. Ce n'est pas un contournement, à condition de ne rien masquer : pas d'usurpation d'empreinte de navigateur ni de User-Agent. Un client HTTP brut (`curl`, script) recevra souvent un refus ; ce refus n'est pas un problème du site et ne justifie pas de déguiser le client.

1. Face à un véritable CAPTCHA, faire **une seule tentative** par les éléments visibles ordinaires de la page, dans le navigateur interne de l'agent, si celui-ci est disponible et si les outils et les règles du site le permettent. Cette tentative ne demande pas d'autorisation supplémentaire dans le cadre de la recherche. La noter dans le journal et vérifier le résultat ; si l'accès est obtenu, poursuivre dans cette session.
2. Si la tentative échoue, si un nouveau CAPTCHA apparaît ou si aucun moyen adapté n'existe, transmettre cette étape à l'utilisateur. Ne pas relancer un cycle de tentatives après rafraîchissement ou changement d'onglet. Téléphone, pièce d'identité, biométrie et paiement relèvent immédiatement de l'utilisateur.
3. Si l'utilisateur doit intervenir, ouvrir ou lui montrer l'onglet bloqué dans le navigateur interne si l'environnement le permet. Conserver la page et la requête ; ne pas ouvrir de copies du même onglet. Sans navigateur ou sans onglet accessible à l'utilisateur, transmettre l'URL en signalant cette limite ; ne pas prétendre qu'un onglet est ouvert.
4. Communiquer une seule fois l'URL, la requête prête et l'action exacte attendue, noter la piste `blocked` et poursuivre les autres sources et l'analyse des matériaux sans attendre. Après le passage du contrôle par l'utilisateur, revenir à cette étape dans la session légitime disponible.
5. Ne pas utiliser de services ou logiciels de résolution, d'extraction ou de substitution de jetons, d'usurpation d'empreinte ou de User-Agent, de rotation de proxys, de session d'autrui ni de contournement de limite de débit. La tentative unique par l'interface ordinaire n'autorise aucun contournement du mécanisme de contrôle ni des autres restrictions.

## 7. Compte utilisateur

Utiliser la session légitime déjà ouverte dans les limites de la tâche, sans se reconnecter. Si une source exige réellement une connexion, ouvrir ou montrer à l'utilisateur la page de connexion ou l'onglet de la source dans le navigateur interne si l'environnement le permet. Pour plusieurs sources bloquées, montrer les onglets correspondants ; réutiliser l'onglet déjà ouvert. Sans navigateur ou sans onglet accessible, transmettre l'URL exacte en signalant la limite.

Dire une fois où et pourquoi une connexion est nécessaire ; l'utilisateur se connecte lui-même. Ne pas saisir de mot de passe, ne pas créer de compte, ne pas extraire de jetons pour un usage hors navigateur. En attendant, noter seulement cette piste `blocked` et poursuivre ailleurs. Après connexion, revenir à l'étape dans la session et dans les limites de la tâche.

Pour un MCP déjà connecté par l'utilisateur, l'authentification relève du connecteur. Cela n'autorise pas l'agent à extraire, copier ou transmettre cookies et jetons ; aucun secret dans les requêtes, registres et rapports. Pour FamilySearch, vérifier l'environnement et le compte selon `references/pays/fr/familysearch.md`. Une connexion réussie ou une réponse du MCP ne prouve ni l'accès à une vue précise ni l'absence de son index ; un état ambigu reste non établi.

## 8. « Numérisé » ne veut pas dire « consultable en ligne »

La mention « numérisé » dans un inventaire ne prouve ni un accès libre ni un accès payant à distance. Vérifier pour le document précis la présence des images, le mode de consultation et les conditions actuelles du service. Tant que l'accès n'est pas obtenu, conserver la cote et poursuivre catalogues ouverts, copies de bibliothèque autorisées et autres sources.

Si la consultation exige une inscription ou un abonnement, préparer la liste des documents utiles et laisser l'étape à l'utilisateur selon les sections 5 à 7. Pour une demande aux archives, vérifier les prestations proposées par le service ; ne pas ériger la limite d'un service en règle générale.

## 9. Restrictions géographiques

Ne pas utiliser de VPN ni de proxy pour contourner une restriction. Chercher :

- un domaine officiel alternatif ;
- un catalogue ouvert du même service ;
- une copie en bibliothèque ;
- une archive du web autorisée ;
- une demande officielle.

En cas de problème de route, tenir compte d'un VPN ou tunnel déjà actif : le navigateur et un outil en ligne de commande peuvent emprunter des connexions différentes. Ne pas modifier automatiquement les réglages et ne pas solliciter de service de géolocalisation externe sans nécessité. N'inscrire la cause d'un blocage comme établie que si elle est confirmée ; sinon la laisser inconnue. Un échec ou un délai dépassé ne prouve pas une restriction géographique. Si l'accès depuis le lieu réel de l'utilisateur est autorisé, on peut lui indiquer comment rétablir, dans son propre client, une connexion directe pour le site concerné ; c'est lui qui change ses réglages. Cela n'autorise jamais à masquer sa localisation.

## 10. Certificats et erreurs TLS

Une erreur de vérification de certificat vient souvent du poste (magasin de certificats racine périmé, bibliothèque de certificats figée) et non du site. Vérifier d'abord avec plusieurs sites témoins et mettre à jour les certificats du poste ; **ne jamais désactiver la vérification TLS**, même pour une simple lecture sur un site public. Ne pas accuser le site tant que la cause n'est pas établie.

## 11. Limite de débit et blocage

En cas de `429`, de blocage temporaire ou de CAPTCHA répété :

1. cesser les requêtes répétées ;
2. consigner dans le journal de recherche existant la requête, la date, l'erreur et le résultat réel, et dans le plan l'alternative adaptée et le motif d'une nouvelle tentative s'ils sont connus. Garder l'historique de l'échec après le retour de l'accès, pour ne pas le répéter sans élément nouveau. Transmettre un CAPTCHA répété à l'utilisateur selon la section 6, sans nouvelle tentative de l'agent ;
3. après le retour d'un accès normal, reprendre une recherche ciblée à volume réduit ;
4. utiliser une autre source officielle ;
5. ne pas répartir les requêtes entre adresses IP ou comptes.

Certains portails bannissent une adresse après des requêtes en rafale, au point que l'utilisateur ne peut plus les consulter lui-même. Une règle écrite ne suffit pas toujours à l'empêcher : si l'environnement le permet (par exemple un hook de l'outil qui refuse les clients HTTP bruts vers un domaine donné), c'est un garde-fou plus sûr.

## 12. Un accès raté n'est pas un résultat négatif

Une page inaccessible, un CAPTCHA, une erreur de catalogue ou l'absence de recherche en texte intégral ne signifie pas que l'acte n'existe pas. Dans le rapport, distinguer :

- `not found in searched scope` : non trouvé dans le périmètre examiné ;
- `source unavailable` : source indisponible ;
- `search incomplete` : recherche incomplète ;
- `record set not preserved/unknown` : série non conservée ou conservation inconnue.
