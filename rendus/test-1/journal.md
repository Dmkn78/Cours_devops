# Journal de tournage — Winnie test 1

- 30 décembre 2026 : archive extraite dans un nouveau dossier cloud, CRC ZIP vérifié. Lecture intégrale de CONSIGNES.md, etapes.json, tournage.py et verifier.py. Aucun compte, clic, publication ni accès à l'ordinateur de l'utilisateur.
- Empreintes du JSON et des huit WAV enregistrées avant toute modification. Texte et fichiers son conservés.
- Vérification préliminaire : le script d'origine continue après une erreur HTTP en mode essai, contrairement à la règle d'arrêt immédiat. Ajout d'un arrêt global strict pour les blocages HTTP, vérifications et pages non prévues, sans modifier les textes, les sons, les gestes ni verifier.py.

- Python 3.12.16 ; FFmpeg 7.1.6 ; Playwright importé ; Chromium headless shell local retrouvé. Lancement de l’essai sur les URL de etapes.json exclusivement.

ÉCHEC  1-depot : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout
       1-depot : pas d'image possible, la page n'est pas affichée
ÉCHEC  2-onglets : 'NoneType' object has no attribute 'rstrip'
ÉCHEC  3-robot : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/blob/main/.github/workflows/test.yml
ÉCHEC  4-pr : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488
SAUTÉE 5-controles : 'NoneType' object has no attribute 'rstrip'
ÉCHEC  6-lignes : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488/files
       6-lignes : pas d'image possible, la page n'est pas affichée
ÉCHEC  7-passages : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/actions
ÉCHEC  8-fin : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488
       8-fin : pas d'image possible, la page n'est pas affichée
ARRÊT : 1-depot : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout | 2-onglets : 'NoneType' object has no attribute 'rstrip' | 3-robot : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/blob/main/.github/workflows/test.yml | 4-pr : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488 | 6-lignes : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488/files | 7-passages : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/actions | 8-fin : Page.goto: net::ERR_EMPTY_RESPONSE at https://github.com/actions/checkout/pull/2488

Code retour : 1

- Premier essai : Chromium local ne reçoit aucune réponse réseau (ERR_EMPTY_RESPONSE). Le script a continué sur les URL prévues pendant cet essai ; il n'a affiché aucun contrôle anti-robot ni HTTP 403/429. Les étapes sans URL héritée ont aussi échoué faute de page. Correction supplémentaire : toute erreur de navigation stoppe maintenant l'essai immédiatement et `garde` vérifie l'URL non nulle. Aucune autre URL utilisée.
- Diagnostic de l'accès : le navigateur cloud géré a d'abord indiqué un délai d'attente dépassé sur l'ouverture de https://github.com/actions/checkout, puis l'onglet déjà ouvert a montré le dépôt public (nom, Code/Pull requests/Actions visibles, Sign in/Sign up, aucune vérification anti-robot). Capture réelle conservée. Ce n'est pas un blocage de GitHub constaté, mais un problème de navigation du Chromium local. Le processus dispose déjà d'une configuration de proxy HTTP/HTTPS ; je la transmets comme configuration réseau normale à Playwright, sans modifier l'identité, les restrictions, ni utiliser d'autre adresse. Un seul nouvel essai ; arrêt immédiat sur erreur de navigation ou vérification.
ÉCHEC  1-depot : Page.goto: net::ERR_CERT_AUTHORITY_INVALID at https://github.com/actions/checkout
PAGE OBSERVÉE :  
ARRÊT : 1-depot : Page.goto: net::ERR_CERT_AUTHORITY_INVALID at https://github.com/actions/checkout

Code retour : 1

- Deuxième essai avec la configuration HTTP/HTTPS déjà fournie : arrêt dès l'étape 1, `ERR_CERT_AUTHORITY_INVALID`. Aucune désactivation de TLS, aucune modification du trust store, aucun autre proxy. Pas de CAPTCHA, 403 ou limite de visites constatés. Visite directe de la page autorisée dans Chrome cloud géré : succès, donc le site n'est pas observé en refus anti-robot. Le script local ne peut toutefois pas filmer ces pages.
- Essai de prise de vues à l'aide du navigateur cloud géré : toutes les URL de etapes.json ont été affichées en lecture, sans aucun clic et sans connexion, puis screenshots réels. La PR a mis du temps à charger ; lecture de l'onglet existant sans nouvelle navigation. Vérification graphique des 13 cibles sur quatre planches (annotées uniquement pour le contrôle) ; toutes sont sur les repères voulus.
- Sélecteurs resserrés sur des éléments visibles : `nav a:has-text('Code')` -> `nav a[href='/actions/checkout']:has-text('Code')` ; `nav a:has-text('Actions')` -> `nav a[href='/actions/checkout/actions']` (les anciens pouvaient sélectionner le menu global caché). Pour le workflow, `.react-file-line:has-text('pull_request:')` -> `.react-file-line:has-text('pull_request:') span.pl-ent:text-is('pull_request')` et pareil pour push (évite de pointer une ligne vide à droite). PR : `[title='Status: Merged']` -> `span:text-is('Merged')` pour le badge du haut plutôt que des badges hors écran. Le diff v6/v7 utilise les sélecteurs td d'origine, la variante span testée ne correspondait pas. Aucun texte attendu supprimé.
- Étape 5 facultative : la mention exacte « 12 checks passed » est présente au-dessous de la fusion ; on l'affiche par défilement, sans clic. Étape 7 : les premières exécutions actuelles portent « Action required » ; ce statut réel est conservé, pas présenté comme un succès. Le texte général fourni dit qu'on peut voir le statut.
- Étape 8 : restauration du défilement lors du retour à la PR, corrigée par défilement vers le haut. Pointeur natif testé sur Files changed : visible dans la capture et sans clic.
- Adaptation annoncée : le tournage doit utiliser des captures directes du navigateur cloud géré (pointeur réel), échantillonnées image par image. Cadre 1363x936 placé sans étirement dans 1920x1080 ; ce n'est pas un enregistrement continu à 25 images/s ni un faux GitHub. Les pauses et gestes prévus sont reproduits par poses successives de captures réelles. Montage avec la même piste WAV (fichiers intacts), la même normalisation fournie et le verifier.py d'origine, sans modifier les contrôles.

- Tournage (seconde visite réelle, après essai) : captures d'écran prises lors de mouvements natifs du curseur, cinq positions par geste, et cinq positions par défilement. Toutes les assertions de texte et d'URL obligatoires vérifiées à nouveau sur Chrome cloud. Les images des 13 cibles ont été regardées : sur Code/Pull requests/Actions, mots du YAML, titre et badge, mention des douze checks, diff rouge/vert, ligne de runs et Files changed, le curseur natif est bien placé. 7-passages repris après restauration de scroll pour montrer l'en-tête. 8-fin repris au même onglet pour éliminer une infobulle de branche qui masquait Files changed. Pas de clic ni connexion. Les huit étapes sont capturées, y compris la facultative. 83 captures de tournage, poses à 25 i/s avec format préservé et bandes latérales. Ce n'est pas une capture de bureau ni une vidéo en temps réel ; l'image du site est bien réelle.
- Montage : montage_cloud.py réutilise sans modification les fonctions `duree` et `monte` de tournage.original.py (WAV fournis, normalisation et encodage AAC originaux). Le journal final indique les étapes réellement capturées. Verification avec verifier.py non modifié.
Monté 1-depot {'cle': '1-depot', 'voix_a': 0.3, 'fin': 11.68, 'titre': 'GitHub - actions/checkout: Action for checking out a repo · GitHub'}
Monté 2-onglets {'cle': '2-onglets', 'voix_a': 11.98, 'fin': 18.72, 'titre': 'GitHub - actions/checkout: Action for checking out a repo · GitHub'}
Monté 3-robot {'cle': '3-robot', 'voix_a': 19.02, 'fin': 28.4, 'titre': 'checkout/.github/workflows/test.yml at main · actions/checkout · GitHub'}
Monté 4-pr {'cle': '4-pr', 'voix_a': 28.7, 'fin': 39.44, 'titre': 'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout'}
Monté 5-controles {'cle': '5-controles', 'voix_a': 39.74, 'fin': 43.44, 'titre': 'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout'}
Monté 6-lignes {'cle': '6-lignes', 'voix_a': 43.74, 'fin': 53.92, 'titre': 'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout · GitHub'}
Monté 7-passages {'cle': '7-passages', 'voix_a': 54.22, 'fin': 61.92, 'titre': 'All Workflow Runs · GitHub'}
Monté 8-fin {'cle': '8-fin', 'voix_a': 62.22, 'fin': 75.12, 'titre': 'Bump actions/checkout from 6 to 7 by dependabot[bot] · Pull Request #2488 · actions/checkout'}
Montage terminé 75.72 secondes

Code retour montage : 0
OK : 8 étapes, 76 secondes, image et voix présentes. Regarde maintenant controle/film-*.jpg.

Code retour verifier : 0

- Après verifier.py (code retour 0), ouverture séparée des huit images film-*.jpg : checkout ; Actions (Code/Pull requests contrôlés durant le geste) ; YAML push/pull_request ; PR Merged ; 12 checks passed ; diff vert/rouge ; liste des runs Action required ; onglet Files changed. Pas de zone bloquée ni infobulle masquante au dernier plan. Les textes de code et checks sont petits sur la miniature 960x540, pointeur recouvrant parfois une partie du mot ; le format vidéo conserve toute la page et 1920x1080.
- Contrôles supplémentaires : texte, URL et attendus de chaque étape identiques ; huit WAV et verifier.py identiques octet pour octet au ZIP ; les huit plages PCM dans piste.wav avant normalisation identiques aux WAV. FFprobe : H.264 + AAC, 1920x1080, 25 i/s, 75,72 s, 3 584 021 octets.
- Compte rendu rempli : compte-rendu.md.

- Décodage intégral avec FFmpeg : code retour 0. SHA-256 final : d493693c5c6becd1879cfd853dfdbc3367ba71ba680c98be990d513bdc356f27.
