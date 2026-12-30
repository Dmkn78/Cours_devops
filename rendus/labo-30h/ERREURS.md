# Erreurs et réparations

Aucune erreur du nouveau programme encore testée. Les traces seront ajoutées au moment des essais.

## 30 décembre — machine
- `lscpu` : « failed to determine number of CPUs » (fichier sysfs absent). Réparation du diagnostic : nproc et /proc/cpuinfo. Ne pas déduire zéro CPU.
- `chromium --version` : « exec: /usr/lib/chromium/chromium: not found ». Le lanceur n'est pas le navigateur. Réutilisation du Chromium headless extrait d'un paquet Debian officiel, test local et localhost réussi.
- Xvfb : « Cannot establish any listening sockets - Make sure an X server isn't already running ». Binaire sans dépendance manquante, mais création du listener local/unix échouée. Cause probable : restriction de l'environnement. Aucun contournement ni nouvelle installation. Obsidian desktop non vérifié.
- Le processus de heartbeat lancé via nohup n'existe plus après le shell ; ne pas supposer qu'un serveur reste en cours entre les reprises. Persister les preuves et relancer.

## 30 décembre — Obsidian
- /usr/bin/time absent : rc=127. Relance avec le builtin bash `time -p`, Quartz build rc=0.
- Markdown renommé hors application : sept liens vers conteneur cassés, une note orpheline ; contrôle rc=1. Restaurer le nom ou réécrire tous les liens, recommencer le contrôle.
- État JSON boîte 0 : ValueError, rc=1. Ne pas traiter des dates invalides comme une révision réussie.
- Titre comportant # ou chemin : ambiguïté avec les fragments de lien. Refus explicite ou renommer sans caractère réservé.
- Conflits Git dans Markdown et Canvas : « CONFLICT (content): Merge conflict », merge rc=1. Lire les deux versions, écrire un état cohérent, valider le JSON pour Canvas, add puis commit. Le conflit n'est pas résolu par suppression arbitraire d'une branche.
- Quartz standard, coffre artificiel 10000 : timeout 180, rc=124, temps réel 181,80 s. Les fichiers émis ne prouvent pas un build terminé. Hypothèse suivante : désactiver les images sociales, mesurer à nouveau, puis restaurer la configuration. Résultat séparé du temps standard.
- Second essai Quartz 10000 : images sociales désactivées, délai 240 s, rc=124 malgré message « Emitted 20153 files ». Aucun « Done processing » : ne pas considérer la génération comme terminée. Configuration restaurée.
- Capture B : fonction navigateur réutilisée conservait le premier dossier de travail ; b/01.jpg absent, FileNotFoundError lors de conversion. Deux JPEG de B présents dans le dossier scratch A, identifiés via images et horodatages ; copiés dans B. Les PNG A déjà vérifiés et publiés n'ont pas changé. Pour la suite passer le chemin de destination explicitement dans la fonction plutôt que capturer une variable extérieure.
- Vérificateur PNG initial : un PNG volontairement tronqué aux 24 octets d'en-tête (copie temporaire A) a obtenu rc=0, alors que Pillow a répondu « OSError Truncated File Read ». Le contrôle de taille n'était pas un contrôle de décodage. Ajout de verify() puis load() ; le fichier tronqué est maintenant refusé rc=1, les six dossiers réels passent. Les captures déjà publiées n'ont pas été altérées.
- Chantier 3 : `local-real.sh` sans poids : rc=2, prérequis manquants. L'inférence réelle de ce nouveau clone reste non validée.
- Chromium système : rc=1 (binaire /usr/lib/chromium/chromium absent). Reprise avec headless-shell déjà extrait, succès sur localhost. Test négatif de sommaire à 15 chapitres refusé.
- 30/12 : le message original complet du programme, pourtant retrouvé par son titre et sommaire, ne se lit pas (outil : « Message context is temporarily unavailable »). Ne pas confondre contenu attesté et sous-exigences non récupérées. Travail partiel publié ; nouvelle lecture à la reprise.
- Supplément Git bisect : sortie différente avec guillemets autour de bad ; hypothèse de texte trop rigide, malgré rc=0 et HEAD correct. Accepter les deux formes observées, vérifier aussi le SHA contre l'historique, puis rejouer deux resets et solutions.
- Compléments finance : Matplotlib tentait un cache non inscriptible ; cache temporaire, séparation import graphique/calcul, graphique et CSV générés et testés. Fontconfig avertit encore (pas d'échec). TeX : trois essais bornés, format pdflatex absent puis timeout de téléchargement tectonic ; source .tex livrée, compilation non validée.
- Réserve Git Factory : dossier reserve absent dans le clone (Git ne conserve pas un répertoire vide), créé explicitement puis fichiers déplacés dans le périmètre. Headless manquait ICU data sans chromium-common ; extraction officielle de common résout. Contrôle UI : text-transform uppercase modifie inner_text, test corrigé par casefold, rejeu aux deux tailles.
