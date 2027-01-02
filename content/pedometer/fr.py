# Pedometer in French ("vous", as in the app and the App Store text). Keys are
# explained in content/unfollowers/en.py; facts to keep true are in en.py.
# App words from Shared/Localizable.xcstrings (Connecter, Marche, Course,
# Randonnée, Entraînements, Parcours, Enregistrer, Autoriser l'accès, Enregistrer
# dans Apple Santé, Ajouter aux entraînements, Enregistrer comme parcours, Hors
# parcours, Objectifs quotidiens, Soutenir Pedometer); iOS and watchOS words are
# Apple's (Fichiers, complications, cadran; Health's word for a workout is
# "exercice").
# French spacing: a no-break space before ":" and a narrow one before "?" and "!".
# 1.10: Ajouter à une photo ou une vidéo, Stats, Partager, Retirer le nom de l'app.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "fr.py"))["L"]["ui"]

L = {
    "name": "Français",
    "path": "fr/",
    "og_locale": "fr_FR",
    "ui": {**_ui, "summary": "Widgets de l'écran verrouillé", "cta_more": "À propos de {name}"},
    "page": {
        "shots_dir": "fr",
        "tagline": "Vos pas sur l'écran verrouillé.",
        "pricing": "Gratuit",
        "intro": (
            "Les pas, la distance et les étages montés, en chiffres et en graphiques clairs.",
            "Pedometer lit Apple Santé et affiche le compte du jour sur votre écran "
            "verrouillé et votre écran d'accueil. Votre iPhone compte vos pas tout seul, et "
            "les pas de l'Apple Watch sont inclus si vous en portez une. Il enregistre aussi "
            "vos marches, courses et randonnées sur votre iPhone ou votre Apple Watch.",
        ),
        "features": [
            ("Aujourd'hui",
             "Vos pas face à votre objectif, avec ce qu'il reste à faire. La distance et les "
             "étages face à leurs objectifs, avec l'énergie en activité et la vitesse de "
             "marche."),
            ("Marche, course et randonnée",
             "Enregistrez une marche, une course ou une randonnée en GPS : votre parcours "
             "sur la carte, avec la vitesse ou l'allure, l'altitude, le dénivelé et les "
             "calories. Chaque sortie est enregistrée dans Apple Santé avec son parcours."),
            ("Apple Watch",
             "Vos pas du jour face à votre objectif, avec la distance, les étages montés, "
             "l'énergie en activité et votre journée heure par heure. Enregistrez une "
             "marche, une course ou une randonnée depuis votre poignet. Chaque sortie est "
             "enregistrée dans Apple Santé et s'affiche dans l'onglet Entraînements de votre "
             "iPhone. Les complications affichent vos pas, votre distance ou vos étages "
             "montés sur le cadran."),
            ("Fréquence cardiaque en direct",
             "Avec des AirPods Pro 3, des Powerbeats Pro 2 ou une ceinture cardio "
             "Bluetooth, votre fréquence cardiaque s'affiche en direct (iOS 26)."),
            ("Sur l'écran verrouillé",
             "En chemin, la durée, la distance, la vitesse, le pouls et les calories "
             "restent sur l'écran verrouillé, avec un bouton pause."),
            ("Partager une sortie",
             "Une image de chaque marche, course ou randonnée, avec la carte et vos "
             "chiffres, pour l'app de votre choix."),
            ("Votre parcours sur une photo ou une vidéo",
             "Placez le tracé d'une marche, d'une course ou d'une randonnée sur l'une de "
             "vos photos ou vidéos, avec la distance et la durée. Sur une vidéo, le tracé "
             "se dessine pendant la lecture. Ce que vous partagez affiche le nom de l'app, "
             "qu'un achat unique permet de retirer."),
            ("Fichiers GPX et parcours",
             "Ajoutez un fichier GPX avec des heures aux entraînements, comme marche, course "
             "ou randonnée, ou enregistrez n'importe quel fichier GPX comme parcours. Sur "
             "l'iPhone, la carte affiche le parcours pendant l'enregistrement, avec la "
             "distance restante une fois que vous êtes sur le parcours."),
            ("Entraînements d'Apple Santé",
             "L'onglet Entraînements affiche aussi les marches, courses et randonnées que "
             "votre Apple Watch et d'autres apps enregistrent dans Apple Santé. Ouvrez-en "
             "une pour voir ses chiffres et ses graphiques, et son parcours s'il y en a un."),
            ("Vos objectifs",
             "Fixez un objectif quotidien pour les pas, la distance et les étages. Ils "
             "commencent à 10 000 pas, 8 km et 10 étages."),
            ("Historique",
             "Un graphique par chiffre, pour la dernière semaine, le dernier mois ou la "
             "dernière année, avec la moyenne par jour et l'écart avec la période précédente."),
            ("Widgets de l'écran verrouillé",
             "Les pas et la distance, chacun dans un anneau qui se ferme à votre objectif, "
             "et les étages, avec un personnage qui monte un escalier. Quatre autres widgets "
             "peuvent aussi être ajoutés à l'écran verrouillé : Barres par heure, Tampons, "
             "Heure de l'objectif et Dernière marche."),
            ("Widgets de l'écran d'accueil",
             "Huit widgets au choix, chacun en clair, en sombre ou en automatique. "
             "« Aujourd'hui » reprend la carte de l'app, en petit, moyen ou grand, avec les pas "
             "seuls si vous préférez. Les autres existent en petit et en moyen. « Tampons » et "
             "« Heure de l'objectif » existent aussi en grand."),
            ("Widgets pour votre objectif",
             "« Anneau » se ferme quand vos pas atteignent votre objectif. « Niveau » montre vos "
             "pas sous forme de niveau qui monte vers cet objectif. « Tampons » est une page du "
             "mois avec un tampon pour chaque jour où vous atteignez votre objectif de pas. "
             "« Heure de l'objectif » indique quand vous l'atteindrez probablement, si le reste "
             "de la journée ressemble à une journée habituelle."),
            ("Widgets pour votre journée",
             "« Barres par heure » montre les pas du jour heure par heure, avec la suite d'une "
             "journée habituelle en gris. « Sky Line » indique combien de pas il vous reste "
             "aujourd'hui, sous un ciel qui suit le soleil. « Dernière marche » affiche la "
             "dernière marche, course ou randonnée enregistrée avec votre iPhone, et son "
             "parcours."),
            ("Par heure",
             "Les pas du jour heure par heure, à côté de votre journée habituelle des "
             "quatre dernières semaines."),
            ("Records",
             "Les totaux de chaque mois et de chaque année, et vos meilleurs jour, semaine "
             "et mois pour les pas, les étages et la vitesse de marche."),
            ("Votre couleur",
             "Graphite, bleu, vert, orange, rose ou violet pour les barres d'objectif, les "
             "graphiques et les widgets de l'écran d'accueil."),
        ],
        "privacy_title": "Rien n'est envoyé.",
        "privacy": [
            "Lit Apple Santé et n'y écrit que les marches, courses et randonnées que vous "
            "enregistrez, et les activités que vous importez si vous le demandez.",
            "Votre position n'est utilisée que pendant un enregistrement et reste sur "
            "votre iPhone et votre Apple Watch.",
            "Tout est compté et stocké sur votre iPhone et votre Apple Watch, et les "
            "fichiers GPX sont lus sur votre iPhone.",
            "Les photos et les vidéos avec votre parcours sont créées sur votre iPhone et "
            "ne vont que là où vous les envoyez.",
            "Sans compte, sans analyse, sans suivi.",
        ],
        "note": "Pedometer n'est pas un dispositif médical et ne donne pas de conseils médicaux.",
        "shots": [
            "Vos pas sur l'écran verrouillé : un widget podomètre en trois formats, avec la distance et les étages à côté.",
            "Chaque pas compte : lit Apple Santé, pas de l'Apple Watch inclus.",
            "Marche, course et randonnée : enregistrez votre parcours en GPS ou suivez celui d'un fichier GPX.",
            "En direct, puis à partager : vos chiffres en direct sur l'écran verrouillé, puis une image de votre parcours.",
            "Votre parcours sur une vidéo : le tracé se dessine pendant la lecture de la vidéo.",
            "Ou sur une photo : avec la distance, l'allure et la durée.",
            "Aussi sur votre écran d'accueil : huit widgets, dont un anneau d'objectif, les pas par heure et votre dernière marche.",
            "Votre journée, heure par heure : les pas du jour à côté d'une journée habituelle.",
            "Objectif atteint, jour après jour : un calendrier marque chaque jour où vous atteignez votre objectif de pas.",
            "Choisissez votre couleur : six couleurs pour les barres, les graphiques et les widgets.",
            "Votre semaine en un coup d'œil : les barres du jour, la moyenne et l'évolution.",
            "Rien n'est envoyé : sans compte, sans suivi.",
        ],
    },
    "guide_link": "Comment afficher un podomètre sur l'écran verrouillé de l'iPhone",
    "faq": [
        ("Existe-t-il un podomètre gratuit pour iPhone, sans abonnement ?", [
            "Pedometer est gratuit, sans abonnement et sans compte. Il affiche vos pas, la "
            "distance et les étages montés en chiffres et en graphiques clairs, et les "
            "place en widgets sur l'écran verrouillé et l'écran d'accueil. Il enregistre "
            "aussi les marches, les courses et les randonnées en GPS, et il a une app pour "
            "Apple Watch. Une cagnotte de pourboires facultative ne débloque rien. [Voir "
            "sur l'App Store](store).",
        ]),
        ("Comment afficher mes pas sur l'écran verrouillé de l'iPhone ?", [
            [
                "Installez Pedometer, ouvrez-le et touchez **Connecter** pour qu'il puisse "
                "lire Apple Santé.",
                "Maintenez le doigt sur l'écran verrouillé, touchez **Personnaliser**, puis "
                "choisissez l'écran verrouillé.",
                "Touchez la zone des widgets sous l'heure, choisissez **Pedometer** et "
                "ajoutez les pas, la distance ou les étages montés.",
                "Touchez **OK**.",
            ],
            "Les widgets des pas et de la distance sont dans un anneau qui se ferme à votre "
            "objectif. Quatre autres widgets peuvent aussi être ajoutés à l'écran verrouillé : "
            "Barres par heure, Tampons, Heure de l'objectif et Dernière marche. [Le guide pas à "
            "pas](guide).",
        ]),
        ("Faut-il une Apple Watch ?", [
            "Non. Votre iPhone compte vos pas tout seul quand vous le portez sur vous, et il "
            "enregistre les marches, les courses et les randonnées sans montre. Si vous "
            "portez aussi une Apple Watch, Pedometer lit Apple Santé, qui réunit les pas des "
            "deux sans les compter deux fois.",
        ]),
        ("Pedometer a-t-il une app pour Apple Watch ?", [
            "Oui. Elle affiche vos pas du jour face à votre objectif, avec la distance, les "
            "étages montés et l'énergie en activité, ainsi que votre journée heure par "
            "heure. Elle utilise les objectifs et la couleur choisis sur votre iPhone. Pour "
            "enregistrer une marche, une course ou une randonnée sur la montre, faites "
            "défiler jusqu'à **Enregistrer** et touchez **Marche**, **Course** ou "
            "**Randonnée**. Chaque sortie est enregistrée dans Apple Santé et s'affiche dans "
            "**Entraînements** sur votre iPhone. Les complications affichent vos pas, votre "
            "distance ou vos étages montés sur le cadran.",
        ]),
        ("Peut-il enregistrer les marches, les courses et les randonnées en GPS ?", [
            "Oui. Ouvrez **Entraînements** et touchez **Marche**, **Course** ou "
            "**Randonnée**. La carte trace votre parcours et affiche la durée, la distance, "
            "la vitesse ou l'allure, les calories, l'altitude et le dénivelé. En chemin, "
            "les chiffres restent sur l'écran verrouillé avec un bouton pause. Chaque "
            "sortie est enregistrée dans Apple Santé avec son parcours, une randonnée comme "
            "exercice de randonnée, et vous pouvez en partager une image ou mettre votre "
            "parcours sur une photo ou une vidéo.",
        ]),
        ("Comment mettre mon parcours sur une photo ou une vidéo ?", [
            [
                "Dans **Entraînements**, ouvrez une marche, une course ou une randonnée "
                "avec un parcours.",
                "Touchez **Ajouter à une photo ou une vidéo** et choisissez une photo ou "
                "une vidéo.",
                "Faites glisser le tracé ou les chiffres pour les déplacer, pincez pour "
                "changer leur taille et choisissez une couleur pour le tracé.",
                "Touchez **Partager** pour enregistrer ou envoyer le résultat.",
            ],
            "Cela fonctionne aussi avec les entraînements que votre Apple Watch et d'autres "
            "apps enregistrent dans Apple Santé avec leur parcours. Sur une vidéo, le tracé "
            "se dessine pendant la lecture. Les chiffres affichés sont la distance et la "
            "durée, avec l'allure, les pas ou le dénivelé. Touchez **Stats** pour les "
            "masquer. Le résultat affiche le nom de l'app, qu'un achat unique permet de "
            "retirer.",
        ]),
        ("Pedometer affiche-t-il les entraînements d'Apple Santé ?", [
            "Oui. **Entraînements** affiche aussi les marches, courses et randonnées que "
            "votre Apple Watch et d'autres apps enregistrent dans Apple Santé. Si Pedometer "
            "le demande, touchez **Autoriser l'accès** pour qu'il puisse les lire. "
            "Ouvrez-en une pour voir ses chiffres et ses graphiques, et son parcours s'il y "
            "en a un.",
        ]),
        ("Puis-je importer un fichier GPX ?", [
            "Oui. Ouvrez un fichier GPX dans Pedometer depuis Fichiers, Mail, AirDrop ou une "
            "autre app, ou touchez le bouton d'importation en haut d'**Entraînements**. Si "
            "le fichier contient des heures, choisissez **Marche**, **Course** ou "
            "**Randonnée**, activez **Enregistrer dans Apple Santé** si vous le souhaitez, "
            "puis touchez **Ajouter aux entraînements**. Il est ajouté comme activité "
            "passée. Tout fichier GPX peut aussi être gardé avec **Enregistrer comme "
            "parcours**. Un fichier sans heures, ou celui d'un trajet à vélo ou en voiture, "
            "ne peut être enregistré que comme parcours.",
        ]),
        ("Puis-je suivre un parcours avec Pedometer ?", [
            "Oui, sur l'iPhone. Enregistrez d'abord un fichier GPX comme parcours. Dans "
            "**Entraînements**, touchez **Parcours** sous les boutons Marche, Course et "
            "Randonnée, choisissez le parcours, puis démarrez une marche, une course ou une "
            "randonnée. La carte affiche le parcours pendant l'enregistrement. Une étiquette "
            "indique la distance jusqu'au départ, puis la distance restante une fois que "
            "vous êtes sur le parcours, ou **Hors parcours** si vous le quittez.",
        ]),
        ("Pedometer peut-il afficher ma fréquence cardiaque sans Apple Watch ?", [
            "Oui, sous iOS 26. Avec des AirPods Pro 3, des Powerbeats Pro 2 ou une ceinture "
            "cardio Bluetooth, votre fréquence cardiaque s'affiche en direct pendant une "
            "marche, une course ou une randonnée.",
        ]),
        ("Puis-je changer mon objectif de pas quotidien ?", [
            "Oui. Sous **Objectifs quotidiens**, fixez un objectif pour les pas, la distance "
            "et les étages. Ils commencent à 10 000 pas, 8 km et 10 étages. Les anneaux des "
            "widgets se ferment à vos objectifs.",
        ]),
        ("Pedometer est-il vraiment gratuit ?", [
            "Oui. Toutes les fonctions sont gratuites et il n'y a pas d'abonnement. Les "
            "photos, les vidéos et les images avec carte que vous partagez affichent le nom "
            "de l'app, et un achat unique dans **Réglages** › **Retirer le nom de l'app** "
            "permet de l'enlever. Dans **Réglages** › **Soutenir Pedometer**, vous pouvez "
            "laisser un pourboire si vous le souhaitez. Il est facultatif et ne débloque "
            "rien.",
        ]),
        ("Pedometer envoie-t-il mes données de santé ?", [
            "Non. Tout est compté et stocké sur votre iPhone et votre Apple Watch, et rien "
            "n'est envoyé. Pedometer lit Apple Santé et n'y écrit que les marches, courses "
            "et randonnées que vous enregistrez, et les activités que vous importez si vous "
            "le demandez. Les fichiers GPX sont lus sur votre iPhone, et les photos et les "
            "vidéos avec votre parcours y sont créées. Votre position n'est utilisée que "
            "pendant un enregistrement. Sans compte, sans analyse, sans suivi. [Politique "
            "de confidentialité (en anglais)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "podometre-ecran-verrouille",
        "title": "Comment afficher un podomètre sur l'écran verrouillé de l'iPhone",
        "description": "Pas à pas : ajouter un widget podomètre gratuit sur l'écran "
                       "verrouillé et l'écran d'accueil de l'iPhone, avec la distance et "
                       "les étages à côté. Sans Apple Watch ni abonnement.",
        "lead": "Votre iPhone compte déjà vos pas. Pedometer affiche ce chiffre sur l'écran "
                "verrouillé, pour que vous le voyiez chaque fois que vous prenez le "
                "téléphone. Cela prend une minute environ, sans Apple Watch.",
        "choose": [
            ("Pas", "Dans un anneau qui se ferme à l'objectif"),
            ("Distance", "Dans un anneau, en km ou en miles"),
            ("Étages montés", "Un personnage monte un escalier"),
        ],
        "steps": [
            ("Installer Pedometer",
             "Téléchargez [Pedometer sur l'App Store](store). Il est gratuit, sans compte."),
            ("Connecter Apple Santé",
             "Ouvrez Pedometer et touchez **Connecter**. Autorisez la lecture des pas, de la "
             "distance et des étages montés. Votre iPhone les compte depuis toujours, donc "
             "votre historique apparaît tout de suite."),
            ("Fixer vos objectifs",
             "Choisissez un objectif quotidien pour les pas, la distance et les étages sous "
             "**Objectifs quotidiens**. Les anneaux des widgets se ferment quand vous les "
             "atteignez."),
            ("Modifier l'écran verrouillé",
             "Verrouillez votre iPhone, réveillez-le, puis maintenez le doigt sur l'écran "
             "verrouillé. Touchez **Personnaliser** et choisissez l'écran verrouillé."),
            ("Ajouter le widget",
             "Touchez la zone des widgets sous l'heure. Trouvez **Pedometer** dans la liste "
             "et touchez les pas, la distance ou les étages montés. Vous pouvez en ajouter "
             "plusieurs. Barres par heure, Tampons, Heure de l'objectif et Dernière marche "
             "sont dans la même liste."),
            ("Toucher OK",
             "Vos pas sont maintenant sur l'écran verrouillé et se mettent à jour pendant la "
             "journée."),
            ("Sur l'écran d'accueil aussi",
             "Maintenez le doigt sur un espace libre de l'écran d'accueil, touchez "
             "**Modifier**, puis **Ajouter un widget**. Cherchez Pedometer et balayez jusqu'au "
             "widget et à la taille de votre choix. Il y a huit widgets : Aujourd'hui, Anneau, "
             "Barres par heure, Sky Line, Niveau, Tampons, Heure de l'objectif et Dernière "
             "marche. Le grand widget « Aujourd'hui » ajoute la journée heure par heure."),
        ],
        "tips": [
            ("Clair, sombre ou les pas seuls",
             "Maintenez le doigt sur un widget de l'écran d'accueil et choisissez **Modifier "
             "le widget** pour l'afficher en clair ou en sombre. Le widget « Aujourd'hui » peut "
             "aussi n'afficher que les pas."),
            ("Choisir une couleur",
             "Graphite, bleu, vert, orange, rose ou violet, pour les barres d'objectif, les "
             "graphiques et les widgets de l'écran d'accueil."),
            ("Vous partez marcher ?",
             "Ouvrez **Entraînements** et touchez **Marche**, **Course** ou **Randonnée** "
             "pour enregistrer votre parcours en GPS. Les chiffres restent sur l'écran "
             "verrouillé en chemin."),
            ("Sur votre Apple Watch aussi",
             "Les complications de Pedometer affichent vos pas, votre distance ou vos étages "
             "montés sur le cadran. Ajoutez-en une quand vous modifiez le cadran."),
            ("Rien n'est envoyé",
             "Pedometer n'a pas de compte. Il lit Apple Santé et garde tout sur votre iPhone "
             "et votre Apple Watch."),
        ],
        "updated": "Rédigé pour Pedometer 1.9 sous iOS 26, décembre 2026.",
        "cta_title": "Vos pas, d'un coup d'œil",
        "cta_text": "Un podomètre gratuit pour l'écran verrouillé, l'écran d'accueil et "
                    "l'Apple Watch, avec les marches, les courses et les randonnées sur la "
                    "carte. Sans compte, sans abonnement.",
    },
}
