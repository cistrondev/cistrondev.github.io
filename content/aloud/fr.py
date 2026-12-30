# Aloud in French ("vous", as in the app). Keys are explained in
# content/unfollowers/en.py; facts to keep true are in en.py. Button names are
# the app's French strings (Aloud/Localizable.xcstrings).
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "fr.py"))["L"]["ui"]

L = {
    "name": "Français",
    "path": "fr/",
    "og_locale": "fr_FR",
    "ui": {
        **_ui,
        "summary": "Ce qu'Aloud lit",
        "tips": "Bon à savoir",
        "appearance": "Apparence des captures",
        "light": "Clair",
        "dark": "Sombre",
        "what_people_say": "Ce qu'en disent les gens.",
    },
    "page": {
        "video": None,   # the film is in English; it stays on the English page
        "shots_dir": "fr",
        "tagline": "Tout ce qui se lit, lu à voix haute.",
        "pricing": "Essai gratuit · Achat unique",
        "platform": "iPhone et iPad · iOS 17 ou version ultérieure",
        "intro": (
            "Partagez un article, ouvrez un PDF, numérisez une page ou collez n'importe quel texte.",
            "Aloud vous le lit d'une voix naturelle créée sur votre iPhone, phrase après "
            "phrase, et retient toujours où vous en êtes.",
        ),
        "features": [
            ("Des voix naturelles, sur l'appareil",
             "Dix voix pour l'anglais, une pour le chinois et quatre qui lisent trente autres langues, dont le "
             "français. Aucun serveur ne parle à votre place, donc Aloud continue de lire en "
             "mode avion."),
            ("Articles, PDF, livres",
             "Partagez depuis n'importe quel navigateur, ouvrez des PDF et des livres EPUB "
             "depuis Fichiers, numérisez des pages imprimées avec l'appareil photo ou collez "
             "votre propre texte."),
            ("Pour suivre la lecture",
             "La phrase en cours est mise en évidence. Maintenez le doigt sur la barre de la "
             "marge pour parcourir tout le document."),
            ("Plus vite, si vous voulez",
             "De 0,5× à 3× sans voix de dessin animé, avec des pauses raccourcies à chaque "
             "point si vous le souhaitez."),
            ("Pour vos trajets",
             "Continue de lire écran verrouillé, avec les commandes de l'écran verrouillé et "
             "des AirPods, et un minuteur de veille qui baisse doucement le son."),
            ("Sur tous vos appareils",
             "La synchronisation iCloud est facultative et range votre étagère en simples "
             "fichiers texte dans votre propre iCloud Drive."),
        ],
        "privacy_title": "Vos documents restent chez vous.",
        "privacy": [
            "La voix est créée sur votre iPhone. Vos documents ne sont jamais envoyés "
            "pour être lus.",
            "Les voix se téléchargent une fois depuis un serveur public. Les articles que "
            "vous partagez sont récupérés sur leur propre site, comme le ferait un "
            "navigateur.",
            "Aucun compte, aucune statistique, aucune pub, aucun pistage.",
        ],
        "note": "",
        "reviews": [],
        "why": (
            "Sans serveur et sans abonnement.",
            "Beaucoup d'apps de synthèse vocale connues créent leurs voix sur leurs propres "
            "serveurs : les articles et documents que vous écoutez y sont donc envoyés "
            "d'abord, et leurs formules premium peuvent coûter 139 $ par an, ou 29 $ par "
            "mois, soit près de 350 $ par an. Aloud crée chaque voix directement sur votre "
            "iPhone : ce que vous lisez n'est jamais envoyé nulle part pour être lu. Et il "
            "n'y a pas d'abonnement : un seul achat facultatif, à vous pour toujours.",
        ),
        "access": (
            "Accessibilité",
            "La communauté aveugle fait confiance à Aloud.",
            "De nombreuses personnes aveugles ou malvoyantes écoutent avec Aloud. Si vous êtes aveugle ou malvoyant et souhaitez l'app complète gratuitement, écrivez-nous simplement à cistron.support@icloud.com.",
        ),
        "shots": [
            "Tout ce qui se lit, Aloud vous le lit. Articles, PDF et notes, lus d'une voix naturelle, phrase après phrase.",
            "Venez à bout de la liste de lecture. Écoutez dans les transports, en marchant ou en faisant la vaisselle.",
            "Lit hors ligne, même en avion. La voix se télécharge une fois. Ensuite, Aloud lit sans connexion internet.",
            "Sans abonnement, pub ni pistage. Il n'y a ni compte ni paiement récurrent, et rien de ce que vous lisez n'est collecté.",
            "Voix naturelles, plus de 30 langues. Dix voix pour l'anglais et quatre qui lisent trente autres langues, toutes créées sur votre iPhone.",
            "Mode lecteur : lisez à votre façon. Le mode lecteur masque le lecteur pour que vous lisiez la page vous-même, dans la police et la taille de votre choix.",
            "Écoutez jusqu'à 3× plus vite. De 0,5× à 3×, avec des silences plus courts entre les phrases si vous voulez. Un article de 30 minutes tient dans une marche de 15.",
            "Votre étagère, sur tous vos appareils. Activez la synchronisation iCloud et votre étagère vous suit. Chaque texte est aussi enregistré dans iCloud Drive en texte brut.",
            "Lisez-le dans votre langue. Traduisez n'importe quel texte sur votre iPhone et voyez chaque phrase à côté de sa traduction. Aloud lit l'une ou l'autre langue.",
        ],
        "duo": {
            "title": "Sur iPhone Duo",
            "sub": "L'écran extérieur sert de lecteur, et l'iPhone ouvert affiche deux pages.",
            "items": [
                ("cover", "cover", "Fermé", "La voix continue sur l'écran extérieur.",
                 "Aloud sur l'écran extérieur de l'iPhone Duo : la voix continue de lire, avec les commandes de lecture."),
                ("book", "spread", "À demi ouvert", "Deux pages face à face, à n'importe quel angle.",
                 "Aloud sur l'iPhone Duo à demi ouvert : deux pages face à face."),
                ("flat", "spread", "Ouvert", "Avec une traduction, l'original et la traduction s'affichent côte à côte.",
                 "Aloud sur l'iPhone Duo ouvert : l'original espagnol sur la page de gauche, la "
                 "traduction anglaise sur celle de droite, ligne à ligne."),
            ],
        },
    },
    "guide_link": "Comment écouter des articles, des PDF et des livres EPUB sur iPhone",
    "faq": [
        ("Quelle app de synthèse vocale pour iPhone sans abonnement ?", [
            "Aloud lit à voix haute les articles, les PDF, les livres EPUB et n'importe quel "
            "texte, d'une voix naturelle. L'app est gratuite, et un seul achat intégré lève "
            "la limite pour toujours. Il n'y a pas d'abonnement et rien ne se renouvelle.",
            "Les voix sont créées sur votre iPhone ou iPad : ce que vous lisez n'est jamais "
            "envoyé pour être lu, et Aloud continue de lire sans connexion. Aucun compte, "
            "aucune pub, aucun pistage.",
        ]),
        ("Comment écouter un article sur iPhone ?", [
            [
                "Ouvrez l'article dans Safari ou dans une autre app.",
                "Touchez **Partager**, puis **Aloud**.",
                "Ouvrez Aloud et lancez la lecture. La phrase en cours est mise en évidence "
                "sur la page.",
            ],
            "Quand vous partagez depuis Safari, Aloud lit la page telle que Safari "
            "l'affiche : les articles des sites où vous êtes connecté passent aussi. Les "
            "liens partagés depuis les apps Facebook, Messenger et Instagram fonctionnent "
            "également. [Guide pas à pas](guide).",
        ]),
        ("Aloud peut-il transformer un EPUB en livre audio ?", [
            "Oui. Dans l'app Fichiers, maintenez le doigt sur l'EPUB, puis touchez "
            "**Partager** et **Aloud**. À partir d'iOS 26, **Ouvrir avec** › **Aloud** "
            "fonctionne aussi. Dans Aloud, vous pouvez également toucher **+** › **Importer "
            "un fichier**. Aloud garde la couverture et les chapitres du livre. "
            "La liste **Chapitres** indique la durée d'écoute de chaque chapitre, et vous "
            "pouvez commencer par n'importe lequel. Votre position est retenue : un long "
            "livre s'écoute comme un livre audio.",
            "Les livres achetés avec une protection contre la copie ne s'ouvrent dans "
            "aucune autre app, Aloud compris. Les EPUB sans DRM, comme ceux de Project "
            "Gutenberg ou de Standard Ebooks, fonctionnent.",
        ]),
        ("Lit-il les PDF, même scannés ?", [
            "Oui. Partagez un PDF avec Aloud depuis l'app Fichiers, ou touchez **+** › "
            "**Importer un fichier** dans Aloud. Aloud lit le "
            "texte dans l'ordre, et pour un PDF scanné il reconnaît d'abord le texte sur "
            "l'appareil.",
        ]),
        ("Peut-il lire une page imprimée ou une photo ?", [
            "Oui. Dans Aloud, touchez **+** › **Numériser des pages** et placez l'appareil "
            "photo au-dessus de la page, ou touchez **+** › **Lire une photo** et choisissez "
            "des photos ou des captures d'écran. Aloud reconnaît le texte et vous le lit. "
            "Plusieurs pages forment un seul texte.",
            "Le texte est reconnu sur votre iPhone, et Aloud ne conserve pas les images. "
            "Quelques langues, comme le grec, ne peuvent pas encore être lues dans une image.",
        ]),
        ("Aloud fonctionne-t-il hors ligne ?", [
            "Oui. Chaque voix se télécharge une fois, à sa première utilisation. Ensuite la "
            "voix est créée sur votre iPhone : Aloud lit en mode avion, dans le métro ou en "
            "vol. Récupérer un nouvel article demande internet ; ce qui est déjà sur votre "
            "étagère, non.",
        ]),
        ("Quelles langues peut-il lire ?", [
            "Dix voix naturelles lisent l'anglais, une lit le chinois et quatre autres lisent trente langues "
            "de plus, dont le français, l'allemand, l'espagnol, l'italien et le portugais. "
            "L'app est en français, anglais, allemand, espagnol, italien, portugais et "
            "chinois simplifié.",
        ]),
        ("Peut-il traduire ce que je lis ?", [
            "Oui, à partir d'iOS 18. Touchez le bouton de traduction dans le lecteur et "
            "choisissez une langue sous **Traduire en**. Le traducteur d'Apple travaille sur "
            "votre iPhone : rien n'est envoyé. La page montre alors chaque phrase avec sa "
            "traduction, et **Lire la traduction à voix haute** fait lire l'autre langue.",
        ]),
        ("À quelle vitesse peut-il lire ?", [
            "De 0,5× à 3×, sans voix de dessin animé. **Raccourcir les pauses** coupe le "
            "silence entre les phrases : un article de 30 minutes tient dans une marche de "
            "15 minutes.",
        ]),
        ("Aloud est-il gratuit ?", [
            "Aloud est gratuit, avec toutes les voix et toutes les fonctions. L'étagère "
            "gratuite contient trois textes à la fois. Un achat unique, **Déverrouiller "
            "Aloud**, lève la limite. Il n'y a pas d'abonnement. [Voir sur l'App "
            "Store](store).",
        ]),
        ("Puis-je importer ma liste de lecture depuis Pocket ou Instapaper ?", [
            "Oui. Exportez vos liens depuis Instapaper, Raindrop ou les favoris de votre "
            "navigateur, puis dans Aloud ouvrez **Réglages** › **Importer depuis un "
            "fichier**. Un export que vous avez enregistré depuis Pocket avant sa fermeture "
            "en 2025 fonctionne aussi. Un fichier ZIP s'importe tel quel, sans le "
            "décompresser. Aloud met chaque lien en file d'attente et récupère "
            "les articles un par un. L'étagère gratuite contient trois textes, et les autres "
            "attendent que vous déverrouilliez Aloud ou que vous retiriez un texte.",
        ]),
        ("Aloud envoie-t-il mes documents ?", [
            "Non. La voix est créée sur votre iPhone. Le texte des pages numérisées et des "
            "photos y est aussi reconnu, et les images ne sont pas conservées. Aloud télécharge chaque voix une fois "
            "depuis un serveur public et récupère les articles que vous partagez sur leur "
            "propre site, comme un navigateur. **Synchroniser avec iCloud** est facultatif "
            "et range votre étagère en simples fichiers texte dans votre propre iCloud "
            "Drive. [Politique de confidentialité](privacy).",
        ]),
    ],
    "guide": {
        "slug": "ecouter-articles-et-livres",
        "title": "Comment écouter des articles, des PDF et des livres EPUB sur iPhone",
        "description": "Pas à pas : partagez un article depuis Safari, ouvrez un PDF ou un "
                       "EPUB, numérisez une page ou collez n'importe quel texte, et laissez Aloud vous le lire "
                       "d'une voix naturelle créée sur votre iPhone, à votre vitesse, hors "
                       "ligne.",
        "lead": "Aloud lit tout ce qui se lit : un article web, un PDF, un livre EPUB, une "
                "page imprimée ou un texte que vous collez. La voix est créée sur votre iPhone : elle fonctionne "
                "hors ligne et rien de ce que vous lisez n'est envoyé pour être lu. Voici "
                "comment ajouter chaque type de texte et comment l'écouter.",
        "choose": [
            ("Articles", "À partager depuis Safari ou une app"),
            ("PDF et EPUB", "À partager depuis Fichiers"),
            ("Pages imprimées", "À numériser avec l'appareil photo"),
            ("Tout texte", "À coller"),
        ],
        "steps": [
            ("Installez Aloud",
             "Téléchargez [Aloud sur l'App Store](store). L'app fonctionne sur iPhone et "
             "iPad avec iOS 17 ou version ultérieure. À la première lecture, la voix se "
             "télécharge une fois. Ensuite, elle fonctionne hors ligne."),
            ("Partagez un article",
             "Ouvrez l'article dans Safari ou une autre app, touchez **Partager**, puis "
             "**Aloud**. L'article arrive sur votre étagère sans menus, pubs ni "
             "commentaires. Depuis Safari, Aloud lit la page telle que vous la voyez : les "
             "articles des sites où vous êtes connecté fonctionnent."),
            ("Ouvrez un PDF ou un EPUB",
             "Dans l'app Fichiers, maintenez le doigt sur le PDF ou l'EPUB, puis touchez "
             "**Partager** et **Aloud**. Le fichier apparaît sur votre étagère à la prochaine "
             "ouverture d'Aloud. À partir d'iOS 26, **Ouvrir avec** › **Aloud** fonctionne "
             "aussi pour un EPUB. Dans Aloud, vous pouvez également toucher **+** › "
             "**Importer un fichier**. Les PDF scannés sont reconnus sur l'appareil, et les livres EPUB gardent "
             "leur couverture et leurs chapitres."),
            ("Numérisez une page imprimée",
             "Touchez **+** › **Numériser des pages** et placez l'appareil photo au-dessus de "
             "la page. Vous pouvez numériser plusieurs pages à la suite : elles forment un "
             "seul texte. **Lire une photo** sert pour les photos et les captures d'écran que "
             "vous avez déjà. Le texte est reconnu sur votre iPhone, et les images ne sont "
             "pas conservées."),
            ("Collez n'importe quel texte",
             "Touchez **+** › **Coller du texte** pour des notes, des e-mails ou tout ce que "
             "vous avez copié. **Coller un lien** accepte une adresse web."),
            ("Lancez la lecture",
             "Ouvrez un texte et lancez la lecture. La phrase lue est mise en évidence, le "
             "reste reste estompé. Maintenez le doigt sur la barre de la marge pour "
             "parcourir tout le texte. Dans un livre, touchez **Chapitres** dans le menu ••• "
             "pour commencer à n'importe quel chapitre."),
            ("Réglez la vitesse",
             "Touchez le bouton de vitesse et choisissez entre 0,5× et 3×. Activez "
             "**Raccourcir les pauses** pour réduire le silence entre les phrases."),
            ("Verrouillez votre iPhone",
             "Aloud continue de lire écran verrouillé. Utilisez les commandes de l'écran "
             "verrouillé ou des AirPods, et réglez le **Minuteur de veille** si vous écoutez "
             "au lit : à la fin, la voix baisse doucement."),
            ("Traduisez, si vous voulez",
             "À partir d'iOS 18, touchez le bouton de traduction et choisissez une langue "
             "sous **Traduire en**. Chaque phrase apparaît avec sa traduction, et **Lire la "
             "traduction à voix haute** fait passer la voix à l'autre langue."),
        ],
        "tips": [
            ("Votre position est retenue",
             "Chaque texte retient où vous vous êtes arrêté : passez d'un article à un livre "
             "et revenez à la même phrase."),
            ("Mode lecteur",
             "Touchez le bouton des lunettes pour masquer le lecteur audio et lire vous-même, "
             "avec la police, la taille et le papier de votre choix dans **Apparence**."),
            ("Votre liste de lecture",
             "Les liens d'Instapaper, de Raindrop, des favoris du navigateur ou d'un ancien "
             "export Pocket arrivent par **Réglages** › **Importer depuis un fichier**, "
             "même dans un fichier ZIP."),
            ("Essai gratuit",
             "L'étagère gratuite contient trois textes. Un seul achat lève la limite, et il "
             "n'y a pas d'abonnement."),
        ],
        "updated": "Rédigé pour Aloud 3.6, décembre 2026.",
        "cta_title": "Écoutez votre liste de lecture",
        "cta_text": "Aloud lit les articles, les PDF et les livres EPUB d'une voix naturelle "
                    "créée sur votre iPhone. Il fonctionne hors ligne, et vous payez une seule "
                    "fois, sans abonnement.",
    },
}
