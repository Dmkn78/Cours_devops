# Compte rendu — Winnie test 1

**Vérification (réponse exacte de verifier.py, code retour 0) :**

```
OK : 8 étapes, 76 secondes, image et voix présentes. Regarde maintenant controle/film-*.jpg.
```

**Étapes sautées ou en échec :**
- Version finale : aucune. Les huit étapes sont présentes, y compris 5-controles (facultative).
- Premier essai du script local : navigation `net::ERR_EMPTY_RESPONSE`, aucune page exploitable ; des étapes héritées sont aussi tombées en erreur faute d'URL.
- Deuxième essai : arrêté dès 1-depot avec `net::ERR_CERT_AUTHORITY_INVALID`. Le certificat n'a pas été ignoré. Le navigateur cloud géré a rendu le vrai GitHub publiquement, sans CAPTCHA, blocage ou limite de visites constatés. D'où l'adaptation des prises de vues à ce navigateur, pas une reconstitution HTML de GitHub.

**Sélecteurs changés (ancien -> nouveau) :**

| Étape | Ancien | Nouveau |
|---|---|---|
| 2 — Code | `nav a:has-text('Code')` | `nav a[href='/actions/checkout']:has-text('Code')` |
| 2 — Actions | `nav a:has-text('Actions')` | `nav a[href='/actions/checkout/actions']` |
| 3 — pull_request | `.react-file-line:has-text('pull_request:')` | `.react-file-line:has-text('pull_request:') span.pl-ent:text-is('pull_request')` |
| 3 — push | `.react-file-line:has-text('push:')` | `.react-file-line:has-text('push:') span.pl-ent:text-is('push')` |
| 4 — Merged | `[title='Status: Merged']` | `span:text-is('Merged')` |

Les autres sélecteurs sont inchangés. Pour la mention des douze checks, j'ai pointé la largeur du texte lui-même plutôt que le centre de toute la ligne. Les textes attendus, URL, textes de narration et fichiers WAV sont inchangés. Le vérificateur est strictement celui du ZIP.

**Ce qui ne va pas à l'image, étape par étape :**

Chaque capture finale `controle/film-*.jpg` a été ouverte séparément après OK.

| Étape | Contrôle de l'image finale et réserves |
|---|---|
| 1-depot | Dépôt public actions/checkout et nom en haut ; pointeur posé sur checkout. Pas de défaut bloquant. |
| 2-onglets | Code, Pull requests et Actions bien visés dans les captures intermédiaires ; image extraite en fin sur Actions. La souris peut recouvrir une partie du mot, mais le libellé et les repères sont visibles au cours du mouvement. |
| 3-robot | Fichier test.yml réel ; pull_request puis push et branche main visibles. Le petit texte sur le fichier de workflow est moins confortable dans la miniature 960×540 ; le MP4 est en 1080p. Pointeur au-dessus du mot push dans la dernière image. |
| 4-pr | Titre Bump actions/checkout from 6 to 7, badge violet Merged, dependabot marqué Bot et fusion par aiqiaoy visibles. Le pointeur est sur le badge. |
| 5-controles | Après défilement, ligne « 12 checks passed » visible sous la fusion ; pointeur dessus. Texte petit dans la miniature mais capturé sur le vrai site. |
| 6-lignes | Modifications rouges v6 et vertes v7 visibles dans le même diff. Pointeur vert v7 sur la dernière image, rouge v6 dans les captures intermédiaires. |
| 7-passages | Liste des workflows, événement et statut visibles. Les exécutions actuelles affichées sont « Action required », pas des succès : le film conserve ce statut réel. En fin de défilement, l'en-tête est hors écran, mais les lignes/leurs états restent visibles. |
| 8-fin | PR et onglet Files changed ; l'infobulle intermédiaire a été éliminée en refaisant le mouvement sans survoler le nom de branche. Le pointeur est sur Files changed, sans clic. |

**Ce que je n'ai pas pu faire, et pourquoi :**

- Faire fonctionner `tournage.py` de bout en bout avec le Chromium local : ses deux essais sont en échec réseau/TLS. Je n'ai pas désactivé TLS. À la place, j'ai suivi la même séquence de pages dans le navigateur cloud géré et capturé à deux reprises, d'abord l'essai puis le tournage.
- Utiliser la résolution native du script 1280×720 à facteur 1,5 : le navigateur cloud géré offre ici des captures 1363×936. Je les ai redimensionnées en conservant les proportions et centrées dans un cadre 1920×1080 ; bandes sombres latérales visibles.
- Capturer en vidéo native continue à 25 images/s : les prises de vues sont de vrais clichés de navigateur, cinq positions réelles de pointeur/défilement par geste, puis posées à 25 images/s avec les pauses. Les gestes sont donc un peu moins fluides. Aucune page fictive, aucun clic simulé ou réel sur le site.
- Affirmer avoir écouté subjectivement chaque phrase : vérification mécanique de l'audio, des huit débuts de voix et de l'identité de chaque WAV et de la piste PCM avant la normalisation prévue par ton script ; aucune autre voix générée.

En sortie : MP4 H.264 + AAC, 1920×1080, 25 i/s, 75,72 secondes, 3 584 021 octets. L'intégrité des huit fichiers WAV a été vérifiée contre le ZIP, et celle des huit phrases de la piste pré-normalisation comparée octet à octet aux sources. Pas de connexion, pas de compte, aucun clic sur un bouton, aucune publication. Les pages observées sont exclusivement celles prévues par etapes.json.
