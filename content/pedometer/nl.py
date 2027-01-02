# Pedometer in Dutch ("je", as in the app and the App Store text). Keys are
# explained in content/unfollowers/en.py; facts to keep true are in en.py.
# App words from Shared/Localizable.xcstrings (Verbind, Wandelen, Hardlopen,
# Wandeltocht, Workouts, Route, Opnemen, Sta toegang toe, Bewaar in Apple
# Gezondheid, Voeg toe aan Workouts, Bewaar als route, Van de route af,
# Dagdoelen, Steun Pedometer, Instellingen); iOS and watchOS words are Apple's
# Dutch (toegangsscherm, beginscherm, Pas aan, Wijzig, Gereed, Bestanden,
# complicaties, wijzerplaat; a hike is saved as a work-out van het type
# Wandeltocht). Activity nouns follow the 1.9 App Store text (wandeling,
# hardloopronde, wandeltocht).
# 1.10: Voeg toe aan foto of video, Cijfers, Deel, Verwijder de appnaam.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "nl.py"))["L"]["ui"]

L = {
    "name": "Nederlands",
    "path": "nl/",
    "og_locale": "nl_NL",
    "ui": {**_ui, "summary": "Widgets voor het toegangsscherm"},
    "page": {
        "shots_dir": "nl",
        "tagline": "Je stappen op je toegangsscherm.",
        "pricing": "Gratis",
        "intro": (
            "Stappen, afstand en traplopen, als duidelijke cijfers en grafieken.",
            "Pedometer leest Apple Gezondheid en zet de telling van vandaag op je "
            "toegangsscherm en beginscherm. Je iPhone telt je stappen zelf, en als je een "
            "Apple Watch draagt, tellen die stappen ook mee. Wandelingen, hardlooprondes en "
            "wandeltochten leg je vast met je iPhone of je Apple Watch.",
        ),
        "features": [
            ("Vandaag",
             "Je stappen naast je doel, met wat er nog over is. Afstand en traplopen naast "
             "hun doelen, met actieve energie en wandelsnelheid ernaast."),
            ("Wandelen, hardlopen en wandeltochten",
             "Leg een wandeling, hardloopronde of wandeltocht vast met gps: je route op de "
             "kaart, met snelheid of tempo, hoogte, stijging en calorieën. Elke tocht wordt "
             "met route in Apple Gezondheid bewaard."),
            ("Apple Watch",
             "Je stappen van vandaag naast je doel, met afstand, traplopen, actieve energie "
             "en je dag uur voor uur. Leg vanaf je pols een wandeling, hardloopronde of "
             "wandeltocht vast. Die wordt bewaard in Apple Gezondheid en staat op je iPhone "
             "in Workouts. Complicaties zetten je stappen, afstand of traplopen op de "
             "wijzerplaat."),
            ("Live hartslag",
             "Met AirPods Pro 3, Powerbeats Pro 2 of een Bluetooth-hartslagband zie je je "
             "hartslag live (iOS 26)."),
            ("Op het toegangsscherm",
             "Onderweg blijven tijd, afstand, snelheid, hartslag en calorieën op het "
             "toegangsscherm staan, met een pauzeknop."),
            ("Deel een wandeling",
             "Een plaatje van elke wandeling, hardloopronde of wandeltocht, met de kaart en "
             "je cijfers, voor elke app."),
            ("Je route op een foto of video",
             "Zet de route van een wandeling, hardloopronde of wandeltocht als lijn op je "
             "eigen foto of video, met je afstand en tijd. Bij een video tekent de lijn "
             "zichzelf terwijl de video speelt. Op alles wat je deelt, staat de naam van de "
             "app, en met een eenmalige aankoop haal je die naam weg."),
            ("GPX-bestanden en routes",
             "Voeg een GPX-bestand met tijden als wandeling, hardloopronde of wandeltocht toe "
             "aan Workouts, of bewaar elk GPX-bestand als route. Op je iPhone toont de kaart "
             "de route terwijl je vastlegt, met de resterende afstand zodra je op de route "
             "bent."),
            ("Workouts uit Apple Gezondheid",
             "In Workouts staan ook de wandelingen, hardlooprondes en wandeltochten die je "
             "Apple Watch en andere apps in Apple Gezondheid bewaren. Open er een om de "
             "cijfers en grafieken te zien, en de route als die er is."),
            ("Je eigen doelen",
             "Stel een dagdoel in voor stappen, afstand en traplopen. Ze beginnen bij 10.000 "
             "stappen, 8 km en 10 verdiepingen."),
            ("Geschiedenis",
             "Eén grafiek per cijfer voor de afgelopen week, maand of jaar, met het "
             "daggemiddelde en het verschil met de periode ervoor."),
            ("Widgets voor het toegangsscherm",
             "Stappen en afstand, elk in een ring die sluit bij je doel, en traplopen, met "
             "een poppetje dat een trap op loopt. Vier andere widgets passen ook op het "
             "toegangsscherm: Uurbalken, Stempels, Doeltijd en Laatste wandeling."),
            ("Widgets voor het beginscherm",
             "Je kunt kiezen uit acht widgets, elk licht, donker of automatisch. „Vandaag” is "
             "dezelfde kaart als in de app, klein, middelgroot of groot, en alleen met de "
             "stappen als je wilt. De andere zijn er in klein en middelgroot. „Stempels” en "
             "„Doeltijd” zijn er ook in groot."),
            ("Widgets voor je doel",
             "„Ring” sluit als je stappen je doel bereiken. „Niveau” toont je stappen als een "
             "niveau dat stijgt naar je doel. „Stempels” is een maandpagina met een stempel "
             "voor elke dag dat je je stappendoel haalt. „Doeltijd” toont wanneer je het "
             "waarschijnlijk haalt, als de rest van de dag verloopt als een gewone dag."),
            ("Widgets voor je dag",
             "„Uurbalken” toont de stappen van vandaag uur voor uur, met de rest van een gewone "
             "dag in grijs. „Sky Line” toont hoeveel stappen je vandaag nog te gaan hebt, onder "
             "een lucht die de zon volgt. „Laatste wandeling” toont de laatste wandeling, "
             "hardloopronde of wandeltocht die je met je iPhone hebt vastgelegd, met de route."),
            ("Per uur",
             "De stappen van vandaag uur voor uur, naast je gewone dag van de afgelopen vier "
             "weken."),
            ("Records",
             "Totalen per maand en jaar, en je beste dag, week en maand voor stappen, "
             "traplopen en wandelsnelheid."),
            ("Je kleur",
             "Grafiet, blauw, groen, oranje, roze of paars voor de doelbalken, de grafieken "
             "en de widgets op het beginscherm."),
        ],
        "privacy_title": "Niets wordt geüpload.",
        "privacy": [
            "Leest Apple Gezondheid en schrijft er alleen de wandelingen, hardlooprondes en "
            "wandeltochten in die je vastlegt, en de activiteiten die je importeert als je "
            "daarom vraagt.",
            "Je locatie wordt alleen gebruikt tijdens het vastleggen en blijft op je iPhone "
            "en Apple Watch.",
            "Alles wordt op je iPhone en Apple Watch geteld en bewaard, en GPX-bestanden "
            "worden op je iPhone gelezen.",
            "Foto’s en video’s met je route worden op je iPhone gemaakt en komen alleen "
            "terecht waar jij ze naartoe stuurt.",
            "Geen account, geen analyse, geen tracking.",
        ],
        "note": "Pedometer is geen medisch hulpmiddel en geeft geen medisch advies.",
        "shots": [
            "Je stappen op het toegangsscherm: een stappenteller-widget in drie vormen, met afstand en traplopen ernaast.",
            "Elke stap geteld: leest Apple Gezondheid, stappen van je Apple Watch tellen mee.",
            "Wandelen, lopen en wandeltochten: leg je route vast met gps of volg de route uit een GPX-bestand.",
            "Live volgen, daarna delen: live cijfers op het toegangsscherm en een plaatje van je route voor elke app.",
            "Je route op een video: de lijn tekent zichzelf terwijl de video speelt.",
            "Of op een foto: met je afstand, tempo en tijd.",
            "Ook op je beginscherm: acht widgets, waaronder een doelring, stappen per uur en je laatste wandeling.",
            "Je dag, uur voor uur: de stappen van vandaag naast een gewone dag.",
            "Doel gehaald, dag na dag: een kalender markeert elke dag dat je je stappendoel haalt.",
            "Kies je kleur: zes kleuren voor de doelbalken, de grafieken en de widgets.",
            "Je week in één oogopslag: dagelijkse balken, het gemiddelde en het verschil.",
            "Niets wordt geüpload: geen account, geen tracking.",
        ],
    },
    "guide_link": "Zo zet je een stappenteller op het toegangsscherm van je iPhone",
    "faq": [
        ("Is er een gratis stappenteller voor iPhone zonder abonnement?", [
            "Pedometer is gratis, zonder abonnement en zonder account. De app toont je "
            "stappen, afstand en traplopen als duidelijke cijfers en grafieken, en zet ze "
            "als widgets op je toegangsscherm en beginscherm. Ook legt hij wandelingen, "
            "hardlooprondes en wandeltochten vast met gps, en er is een app voor de Apple "
            "Watch. Een vrijwillige fooi ontgrendelt niets. [Bekijk in de App "
            "Store](store).",
        ]),
        ("Hoe zet ik mijn stappen op het toegangsscherm van mijn iPhone?", [
            [
                "Installeer Pedometer, open de app en tik op **Verbind** zodat hij Apple "
                "Gezondheid mag lezen.",
                "Houd je vinger op het toegangsscherm, tik op **Pas aan** en kies het "
                "toegangsscherm.",
                "Tik op het widgetvak onder de klok, kies **Pedometer** en voeg stappen, "
                "afstand of traplopen toe.",
                "Tik op **Gereed**.",
            ],
            "De widgets voor stappen en afstand staan in een ring die sluit bij je doel. Vier "
            "andere widgets passen ook op het toegangsscherm: Uurbalken, Stempels, Doeltijd en "
            "Laatste wandeling. [Stap-voor-stap-uitleg](guide).",
        ]),
        ("Heb ik een Apple Watch nodig?", [
            "Nee. Je iPhone telt je stappen zelf als je hem bij je draagt, en legt "
            "wandelingen, hardlooprondes en wandeltochten vast zonder horloge. Draag je ook "
            "een Apple Watch, dan leest Pedometer Apple Gezondheid, dat de stappen van "
            "allebei samenvoegt zonder ze dubbel te tellen.",
        ]),
        ("Heeft Pedometer een app voor de Apple Watch?", [
            "Ja. De app op je Apple Watch toont je stappen van vandaag naast je doel, met "
            "afstand, traplopen en actieve energie, en je dag uur voor uur. Hij gebruikt de "
            "doelen en de kleur die je op je iPhone hebt ingesteld. Om op je horloge een "
            "wandeling, hardloopronde of wandeltocht vast te leggen, scrol je naar "
            "**Opnemen** en tik je op **Wandelen**, **Hardlopen** of **Wandeltocht**. Elke "
            "opname wordt bewaard in Apple Gezondheid en staat op je iPhone in "
            "**Workouts**. Complicaties zetten je stappen, afstand of traplopen op de "
            "wijzerplaat.",
        ]),
        ("Kan de app wandelingen, hardlooprondes en wandeltochten vastleggen met gps?", [
            "Ja. Open **Workouts** en tik op **Wandelen**, **Hardlopen** of "
            "**Wandeltocht**. De kaart tekent je route en toont tijd, afstand, snelheid of "
            "tempo, calorieën, hoogte en stijging. Onderweg blijven de cijfers op het "
            "toegangsscherm, met een pauzeknop. Elke tocht wordt met route in Apple "
            "Gezondheid bewaard, een wandeltocht als work-out van het type Wandeltocht, en "
            "je kunt er een plaatje van delen of je route op een foto of video zetten.",
        ]),
        ("Hoe zet ik mijn route op een foto of video?", [
            [
                "Open in **Workouts** een wandeling, hardloopronde of wandeltocht met een "
                "route.",
                "Tik op **Voeg toe aan foto of video** en kies een foto of video.",
                "Sleep de lijn of de cijfers om ze te verplaatsen, verander de grootte met "
                "twee vingers en kies een kleur voor de lijn.",
                "Tik op **Deel** om het resultaat te bewaren of te versturen.",
            ],
            "Dit kan ook met workouts die je Apple Watch en andere apps in Apple Gezondheid "
            "bewaren, als er een route bij zit. Bij een video tekent de lijn zichzelf "
            "terwijl de video speelt. De cijfers zijn je afstand en tijd, met je tempo, "
            "stappen of stijging. Tik op **Cijfers** om ze weg te laten. Op het resultaat "
            "staat de naam van de app, en met een eenmalige aankoop haal je die naam weg.",
        ]),
        ("Toont Pedometer workouts uit Apple Gezondheid?", [
            "Ja. In **Workouts** staan ook de wandelingen, hardlooprondes en wandeltochten "
            "die je Apple Watch en andere apps in Apple Gezondheid bewaren. Vraagt Pedometer "
            "erom, tik dan op **Sta toegang toe** zodat de app ze mag lezen. Open er een om "
            "de cijfers en grafieken te zien, en de route als die er is.",
        ]),
        ("Kan ik een GPX-bestand importeren?", [
            "Ja. Open een GPX-bestand in Pedometer vanuit Bestanden, Mail, AirDrop of een "
            "andere app, of tik op de importeerknop bovenaan **Workouts**. Heeft het bestand "
            "tijden, kies dan **Wandelen**, **Hardlopen** of **Wandeltocht**, zet **Bewaar "
            "in Apple Gezondheid** aan als je het daar ook wilt hebben en tik op **Voeg toe "
            "aan Workouts**. Het wordt toegevoegd als een eerdere activiteit. Elk "
            "GPX-bestand kun je ook bewaren met **Bewaar als route**. Een bestand zonder "
            "tijden, of van een fietstocht of autorit, kan alleen als route worden bewaard.",
        ]),
        ("Kan ik met Pedometer een route volgen?", [
            "Ja, op je iPhone. Bewaar eerst een GPX-bestand als route. Tik in **Workouts** "
            "onder de startknoppen op **Route**, kies de route en tik dan op **Wandelen**, "
            "**Hardlopen** of **Wandeltocht**. De kaart toont de route terwijl je vastlegt. "
            "Een label toont de afstand tot de start, daarna de resterende afstand zodra je "
            "op de route bent, of **Van de route af** als je hem verlaat.",
        ]),
        ("Kan de app mijn hartslag tonen zonder Apple Watch?", [
            "Ja, met iOS 26. Met AirPods Pro 3, Powerbeats Pro 2 of een "
            "Bluetooth-hartslagband zie je je hartslag live tijdens een wandeling, "
            "hardloopronde of wandeltocht.",
        ]),
        ("Kan ik mijn dagelijkse stappendoel aanpassen?", [
            "Ja. Onder **Dagdoelen** stel je doelen in voor stappen, afstand en traplopen. "
            "Ze beginnen bij 10.000 stappen, 8 km en 10 verdiepingen. De ringen van de "
            "widgets sluiten bij je doelen.",
        ]),
        ("Is Pedometer echt gratis?", [
            "Ja. Alle functies zijn gratis en er is geen abonnement. Op foto’s, video’s en "
            "kaartafbeeldingen die je deelt, staat de naam van de app, en met een eenmalige "
            "aankoop onder **Instellingen** › **Verwijder de appnaam** haal je die naam "
            "weg. Onder **Instellingen** › **Steun Pedometer** kun je een fooi geven als je "
            "wilt. Die is vrijwillig en ontgrendelt niets.",
        ]),
        ("Uploadt Pedometer mijn gezondheidsgegevens?", [
            "Nee. Alles wordt op je iPhone en Apple Watch geteld en bewaard, en er wordt "
            "niets geüpload. Pedometer leest Apple Gezondheid en schrijft er alleen de "
            "wandelingen, hardlooprondes en wandeltochten in die je vastlegt, en de "
            "activiteiten die je importeert als je daarom vraagt. GPX-bestanden worden op "
            "je iPhone gelezen, en foto’s en video’s met je route worden daar gemaakt. Je "
            "locatie wordt alleen tijdens het vastleggen gebruikt. Geen account, geen "
            "analyse, geen tracking. [Privacybeleid (in het Engels)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "stappenteller-toegangsscherm",
        "title": "Zo zet je een stappenteller op het toegangsscherm van je iPhone",
        "description": "Stap voor stap: zet een gratis stappenteller-widget op het "
                       "toegangsscherm en beginscherm van je iPhone, met afstand en "
                       "traplopen ernaast. Zonder Apple Watch en zonder abonnement.",
        "lead": "Je iPhone telt je stappen al. Pedometer zet dat getal op je toegangsscherm, "
                "zodat je het ziet elke keer dat je je telefoon pakt. Het kost ongeveer een "
                "minuut, en je hebt geen Apple Watch nodig.",
        "choose": [
            ("Stappen", "In een ring die sluit bij je doel"),
            ("Afstand", "In een ring, in km of mijlen"),
            ("Traplopen", "Een poppetje loopt een trap op"),
        ],
        "steps": [
            ("Installeer Pedometer",
             "Download [Pedometer in de App Store](store). De app is gratis en vraagt geen "
             "account."),
            ("Verbind Apple Gezondheid",
             "Open Pedometer en tik op **Verbind**. Sta het lezen van stappen, afstand en "
             "traplopen toe. Je iPhone heeft die altijd al geteld, dus je geschiedenis staat "
             "er meteen."),
            ("Stel je doelen in",
             "Kies onder **Dagdoelen** een doel voor stappen, afstand en traplopen. De ringen "
             "van de widgets sluiten als je ze haalt."),
            ("Wijzig het toegangsscherm",
             "Vergrendel je iPhone, maak hem wakker en houd je vinger op het toegangsscherm. "
             "Tik op **Pas aan** en kies het toegangsscherm."),
            ("Voeg de widget toe",
             "Tik op het widgetvak onder de klok. Zoek **Pedometer** in de lijst en tik op "
             "stappen, afstand of traplopen. Je kunt er meer dan één toevoegen. Uurbalken, "
             "Stempels, Doeltijd en Laatste wandeling staan in dezelfde lijst."),
            ("Tik op Gereed",
             "Je stappen staan nu op het toegangsscherm en worden de hele dag bijgewerkt."),
            ("Ook op het beginscherm",
             "Houd je vinger op een lege plek van het beginscherm, tik op **Wijzig** en dan "
             "op **Voeg widget toe**. Zoek Pedometer en veeg naar de gewenste widget en het "
             "gewenste formaat. Er zijn acht widgets: Vandaag, Ring, Uurbalken, Sky Line, "
             "Niveau, Stempels, Doeltijd en Laatste wandeling. De grote widget „Vandaag” toont "
             "ook de dag uur voor uur."),
        ],
        "tips": [
            ("Licht, donker of alleen stappen",
             "Houd je vinger op een widget op het beginscherm en kies **Wijzig widget** om hem "
             "licht of donker te maken. De widget „Vandaag” kan ook alleen de stappen tonen."),
            ("Kies een kleur",
             "Grafiet, blauw, groen, oranje, roze of paars, voor de doelbalken, de grafieken "
             "en de widgets op het beginscherm."),
            ("Ga je wandelen?",
             "Open **Workouts** en tik op **Wandelen**, **Hardlopen** of **Wandeltocht** om "
             "je route met gps vast te leggen. De cijfers blijven onderweg op het "
             "toegangsscherm."),
            ("Ook op je Apple Watch",
             "De complicaties van Pedometer zetten je stappen, afstand of traplopen op de "
             "wijzerplaat. Voeg er een toe als je de wijzerplaat wijzigt."),
            ("Niets wordt geüpload",
             "Pedometer heeft geen account. De app leest Apple Gezondheid en bewaart alles op "
             "je iPhone en Apple Watch."),
        ],
        "updated": "Geschreven voor Pedometer 1.9 op iOS 26, december 2026.",
        "cta_title": "Je stappen in één oogopslag",
        "cta_text": "Een gratis stappenteller voor je toegangsscherm, beginscherm en Apple "
                    "Watch, met wandelingen, hardlooprondes en wandeltochten op de kaart. "
                    "Geen account, geen abonnement.",
    },
}
