# Rechercher des photographies d'une personne

Lire ce fichier à l'étape 6a. La recherche de photographies se fait dans le passage principal, avec les documents : c'est un point de la liste de couverture, pas une tâche séparée après le rapport. Les sources propres à un pays sont précisées dans `references/pays/<code>/`.

## 1. Où chercher

Commencer par les matériaux de la famille ; évaluer séparément la fiabilité de chaque cliché et de chaque légende (`protocole-de-preuve.md`).

1. **Documents et albums de l'utilisateur.** On trouve des photos dans les pièces d'identité, passeports, livrets militaires, cartes professionnelles, syndicales ou d'étudiant, permis, cartes de combattant. Examiner les clichés et les inscriptions au verso dans les matériaux déjà fournis ; découper des copies en conservant les originaux. Signaler les versos manquants en poursuivant la recherche.
2. **Pages et arbres tenus par la famille.** Arbres en ligne et sites mémoriaux selon le type de dossier (morts au combat, déportés, victimes). Les interroger par leur propre moteur de recherche (`references/pays/<code>/strategie-de-sources.md`).
3. **Photographies collectives.** Sites et musées d'écoles, d'entreprises, de paroisses, de communautés, d'associations ; photos de classe, de régiment, d'atelier ; livres d'anniversaire ou de mémoire d'une commune.
4. **Sépultures.** Beaucoup de monuments du XXe siècle portent un médaillon photographique. Bases de cimetières et projets de photographie de tombes ; les tombes voisines apparaissent parfois sur les photos d'autres familles.
5. **Presse locale et avis de décès.** Journaux locaux, bulletins municipaux, journaux d'entreprise, fonds photographiques des services d'archives.
6. **Dossiers susceptibles de contenir une photo.** Dossiers de naturalisation, d'étrangers, de passeport, de personnel, d'étudiant, de pension. La présence d'une photo dépend du pays, de l'époque, du type de dossier et de sa conservation. Si la tâche le justifie, examiner les inventaires et scans disponibles ; annoncer les trouvailles avec tact. Pour un dossier inaccessible, préparer une demande aux archives.
7. **Fonds photographiques d'archives.** Vérifier catalogues et collections numériques ; pour un cliché sans copie accessible, préparer une demande avec la cote trouvée.

## 2. Identification

- Fonder l'identification sur la **légende et la provenance** du cliché : légende de l'auteur de la page, inscription au verso, légende dans un livre ou un inventaire d'archives. Les confronter aux documents ; une légende peut être fausse.
- **Pas de reconnaissance faciale** ni de recherche d'image inversée sur des photographies de personnes vivantes. Une comparaison « ressemble / ne ressemble pas » n'est pas une preuve.
- **Une identification par un parent** (« c'est lui ») se conserve comme un témoignage oral : qui, quand et sur quelle base (connaissance personnelle, légende ou comparaison avec des photos de famille). Évaluer provenance et dépendance selon `protocole-de-preuve.md`, section 6 ; un récit ou un intervenant de plus ne crée pas d'office une chaîne indépendante. Une ressemblance n'établit ni identité ni parenté.
- Sur une photo de groupe, noter qui est nommé dans la légende et d'où vient la légende (« d'après la légende familiale, deuxième à gauche au premier rang »).
- Si la légende contredit les documents (lieu, année), garder les deux versions et signaler l'écart. Exemple : au verso « Lyon, 1930 », alors que d'après les documents la famille s'est installée à Lyon en 1934.

## 3. Datation

Consigner la datation comme une hypothèse avec son fondement.

### Indices généraux

- **Atelier du photographe.** Le cachet ou l'estampille de l'atelier sur le carton ou au verso donne une ville et un nom, à rapprocher des annuaires du commerce qui indiquent les années d'activité.
- **Format et présentation.** Comparer support, carton et bords à des exemples datés du même pays ; un seul indice ne fixe pas une date stricte.
- **Vêtements, coiffures, intérieur** : repère grossier, à manier avec prudence.
- **Photo d'un document.** S'il est établi que le cliché a été collé à la délivrance, il est au plus tard de cette date ; la date de délivrance n'est pas la date de prise de vue. Vérifier à part un remplacement tardif de photo ou une copie.

### Uniformes (si la personne a servi)

- Les changements de tenue réglementaire donnent des bornes, à vérifier dans un guide d'uniformologie du pays et de l'arme concernés. Une borne tirée d'un uniforme ne vaut que pour un militaire photographié dans la tenue de son époque ; elle ne s'applique ni à un costume, ni à une reconstitution, ni à l'uniforme d'une autre armée.
- Les transitions entre tenues ne sont jamais instantanées : un seul indice ne fixe pas une date précise.
- Les galons et insignes de grade se rapprochent des dates de promotion connues par les documents (fiche matricule, état des services).

## 4. Téléchargement et conservation

- Conserver les photographies et fragments historiques utiles dans le cadre de la recherche si la source le permet. Pas d'autorisation séparée pour chaque fichier.
- Prendre la résolution maximale disponible dans la visionneuse ou par le lien vers l'original ; un agrandissement artificiel n'ajoute aucun détail.
- Ranger dans `photos/` du dossier, sous des noms explicites décrivant le cliché ou la période.
- À côté, un `README.md` d'après `assets/photos-readme.template.md` : fichier, sujet, datation et fondement, source (URL ou document), taille, remarques sur la légende et les écarts.
- Chaque cliché est un artefact distinct dans `artifact-register.csv` : `source_type: photograph`, SHA-256 ; choisir `originality` selon la provenance établie (`protocole-de-preuve.md`), sans considérer d'office tout fichier comme l'image d'un original.
- Les scans de documents trouvés avec les photos (extraits, attestations, cartes) peuvent aller dans `photos/`, mais le README le dit clairement : « document, pas photographie ».

## 5. Vie privée et droits

- Ne recueillir et n'inclure dans le rapport des photographies supplémentaires de personnes vivantes que dans la mesure nécessaire et avec l'accord de l'utilisateur. Traiter en local, sans redemander, les matériaux familiaux fournis.
- Ne pas téléverser de photos de famille vers des services tiers (amélioration, colorisation, reconnaissance) sans autorisation explicite.
- Vérifier les droits sur le cliché et les conditions de la source : l'auteur d'une page n'est pas forcément titulaire des droits, et la présence en ligne ne vaut pas autorisation de reproduire ou de publier, y compris dans un rapport familial.

## 6. Si rien n'est trouvé

- Une photo a pu disparaître ou rester inaccessible. Le résultat `not-found` signifie « non trouvé dans les sources examinées », pas « aucune photographie n'a existé » ; une fois les sources adaptées épuisées, clore ce point et poursuivre les autres branches.
- Noter les sources examinées. Laisser les matériaux familiaux manquants dans la liste générale des questions, sans répéter la demande ni l'attendre pour continuer.
