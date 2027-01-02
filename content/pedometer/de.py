# Pedometer in German ("du", as in the app and the App Store text). Keys are
# explained in content/unfollowers/en.py; facts to keep true are in en.py.
# App words from Shared/Localizable.xcstrings (Verbinden, Gehen, Laufen, Wandern,
# Trainings, Route, Aufzeichnen, Zugriff erlauben, In Apple Health sichern, Zu
# Trainings hinzufügen, Als Route sichern, Abseits der Route, Tagesziele,
# Pedometer unterstützen); iOS and watchOS words are Apple's German (Dateien,
# Komplikationen, Zifferblatt; a hike is saved as Training „Wandern“).
# 1.10: Zu Foto oder Video hinzufügen, Werte, Teilen, App-Namen entfernen.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "de.py"))["L"]["ui"]

L = {
    "name": "Deutsch",
    "path": "de/",
    "og_locale": "de_DE",
    "ui": {**_ui, "summary": "Widgets für den Sperrbildschirm"},
    "page": {
        "shots_dir": "de",
        "tagline": "Deine Schritte auf dem Sperrbildschirm.",
        "pricing": "Kostenlos",
        "intro": (
            "Schritte, Strecke und Stockwerke, als klare Zahlen und Diagramme.",
            "Pedometer liest Apple Health und zeigt die heutigen Werte auf deinem "
            "Sperrbildschirm und Home-Bildschirm. Dein iPhone zählt deine Schritte selbst, "
            "und wenn du eine Apple Watch trägst, zählen ihre Schritte mit. Spaziergänge, "
            "Läufe und Wanderungen zeichnest du mit dem iPhone oder der Apple Watch auf.",
        ),
        "features": [
            ("Heute",
             "Deine Schritte neben deinem Ziel, mit dem, was noch fehlt. Strecke und "
             "Stockwerke neben ihren Zielen, dazu Aktivitätsenergie und Gehtempo."),
            ("Gehen, Laufen und Wandern",
             "Zeichne einen Spaziergang, einen Lauf oder eine Wanderung per GPS auf: deine "
             "Route auf der Karte, mit Tempo oder Pace, Höhe, Anstieg und Kalorien. Jede "
             "Aufzeichnung wird mit Route in Apple Health gesichert."),
            ("Apple Watch",
             "Deine heutigen Schritte neben deinem Ziel, mit Strecke, Stockwerken, "
             "Aktivitätsenergie und deinem Tag Stunde für Stunde. Zeichne am Handgelenk "
             "einen Spaziergang, einen Lauf oder eine Wanderung auf. Die Aufzeichnung wird "
             "in Apple Health gesichert und erscheint auf deinem iPhone unter „Trainings“. "
             "Komplikationen bringen deine Schritte, Strecke oder Stockwerke auf das "
             "Zifferblatt."),
            ("Herzfrequenz live",
             "Mit AirPods Pro 3, Powerbeats Pro 2 oder einem Bluetooth-Brustgurt siehst du "
             "deine Herzfrequenz live beim Gehen, Laufen und Wandern (iOS 26)."),
            ("Auf dem Sperrbildschirm",
             "Unterwegs bleiben Zeit, Strecke, Tempo, Herzfrequenz und Kalorien auf dem "
             "Sperrbildschirm, mit einer Pausetaste."),
            ("Einen Spaziergang teilen",
             "Ein Bild von jedem Spaziergang, Lauf oder jeder Wanderung, mit der Karte und "
             "deinen Werten, für jede App."),
            ("Deine Route auf Foto oder Video",
             "Lege die Route eines Spaziergangs, eines Laufs oder einer Wanderung als Linie "
             "auf dein eigenes Foto oder Video, mit deiner Strecke und Zeit. Bei einem "
             "Video zeichnet sich die Linie selbst, während es läuft. Auf allem, was du "
             "teilst, steht der Name der App, und ein einmaliger Kauf entfernt ihn."),
            ("GPX-Dateien und Routen",
             "Füge eine GPX-Datei mit Zeitangaben als Spaziergang, Lauf oder Wanderung zu "
             "„Trainings“ hinzu, oder sichere eine beliebige GPX-Datei als Route. Auf dem "
             "iPhone zeigt die Karte die Route beim Aufzeichnen, mit der verbleibenden "
             "Strecke, sobald du auf der Route bist."),
            ("Trainings aus Apple Health",
             "Unter „Trainings“ siehst du auch die Spaziergänge, Läufe und Wanderungen, die "
             "deine Apple Watch und andere Apps in Apple Health sichern. Öffne ein Training, "
             "um seine Werte, Diagramme und, falls vorhanden, seine Route zu sehen."),
            ("Deine eigenen Ziele",
             "Lege ein Tagesziel für Schritte, Strecke und Stockwerke fest. Sie beginnen "
             "bei 10.000 Schritten, 8 km und 10 Stockwerken."),
            ("Verlauf",
             "Ein Diagramm pro Wert für die letzte Woche, den letzten Monat oder das letzte "
             "Jahr, mit Tagesdurchschnitt und Vergleich zum Zeitraum davor."),
            ("Widgets für den Sperrbildschirm",
             "Schritte und Strecke, jeweils in einem Ring, der sich bei deinem Ziel "
             "schließt, und Stockwerke mit einer Figur, die eine Treppe hinaufsteigt. Vier "
             "weitere passen auch auf den Sperrbildschirm: Stundenbalken, Stempel, Zielzeit "
             "und Letzter Spaziergang."),
            ("Widgets für den Home-Bildschirm",
             "Acht Widgets stehen zur Wahl, jedes hell, dunkel oder automatisch. „Heute“ ist "
             "dieselbe Karte wie in der App, klein, mittelgroß oder groß, auf Wunsch nur mit "
             "den Schritten. Die anderen gibt es klein und mittelgroß, „Stempel“ und "
             "„Zielzeit“ auch groß."),
            ("Widgets für dein Ziel",
             "„Ring“ schließt sich, wenn deine Schritte dein Ziel erreichen. „Füllstand“ zeigt "
             "deine Schritte als Pegel, der zu deinem Ziel hin steigt. „Stempel“ ist eine "
             "Monatsseite mit einem Stempel für jeden Tag, an dem du dein Schrittziel "
             "erreichst. „Zielzeit“ zeigt, wann du es wahrscheinlich erreichst, wenn der Rest "
             "des Tages wie ein üblicher Tag verläuft."),
            ("Widgets für deinen Tag",
             "„Stundenbalken“ zeigt die heutigen Schritte Stunde für Stunde und den Rest eines "
             "üblichen Tages in Grau. „Sky Line“ zeigt, wie viele Schritte heute noch fehlen, "
             "unter einem Himmel, der der Sonne folgt. „Letzter Spaziergang“ zeigt, was du "
             "zuletzt mit deinem iPhone aufgezeichnet hast, ob Spaziergang, Lauf oder "
             "Wanderung, mit der Route."),
            ("Pro Stunde",
             "Die heutigen Schritte Stunde für Stunde, neben deinem üblichen Tag der "
             "letzten vier Wochen."),
            ("Rekorde",
             "Summen für jeden Monat und jedes Jahr, und deine besten Tage, Wochen und "
             "Monate für Schritte, Stockwerke und Gehtempo."),
            ("Deine Farbe",
             "Graphit, Blau, Grün, Orange, Pink oder Lila für die Zielbalken, die "
             "Diagramme und die Widgets auf dem Home-Bildschirm."),
        ],
        "privacy_title": "Nichts wird hochgeladen.",
        "privacy": [
            "Liest Apple Health und schreibt nur die Spaziergänge, Läufe und Wanderungen "
            "hinein, die du aufzeichnest, und auf Wunsch die Aktivitäten, die du importierst.",
            "Dein Standort wird nur während einer Aufzeichnung verwendet und bleibt auf "
            "deinem iPhone und deiner Apple Watch.",
            "Alles wird auf deinem iPhone und deiner Apple Watch gezählt und gespeichert, "
            "und GPX-Dateien werden auf deinem iPhone gelesen.",
            "Fotos und Videos mit deiner Route entstehen auf deinem iPhone und gehen nur "
            "dorthin, wohin du sie schickst.",
            "Kein Konto, keine Analyse, kein Tracking.",
        ],
        "note": "Pedometer ist kein Medizinprodukt und gibt keine medizinischen Ratschläge.",
        "shots": [
            "Schritte auf dem Sperrbildschirm: ein Schrittzähler-Widget in drei Formen, daneben Strecke und Treppen.",
            "Jeder Schritt zählt: liest Apple Health, Schritte der Apple Watch zählen mit.",
            "Gehen, Laufen und Wandern: Zeichne deine Route per GPS auf oder folge der Route einer GPX-Datei.",
            "Live verfolgen, danach teilen: Live-Werte auf dem Sperrbildschirm und ein Bild deiner Route für jede App.",
            "Deine Route auf einem Video: Die Linie zeichnet sich selbst, während das Video läuft.",
            "Oder auf einem Foto: mit deiner Strecke, Pace und Zeit.",
            "Auch auf dem Home-Bildschirm: acht Widgets, darunter ein Zielring, Schritte pro Stunde und dein letzter Spaziergang.",
            "Dein Tag, Stunde für Stunde: die heutigen Schritte neben einem üblichen Tag.",
            "Ziel erreicht, Tag für Tag: Ein Kalender markiert jeden Tag, an dem du dein Schrittziel erreichst.",
            "Wähle deine Farbe: sechs Farben für Zielbalken, Diagramme und Widgets.",
            "Deine Woche auf einen Blick: Tagesbalken, Durchschnitt und Veränderung.",
            "Nichts wird hochgeladen: kein Konto, kein Tracking.",
        ],
    },
    "guide_link": "So bringst du einen Schrittzähler auf den Sperrbildschirm deines iPhones",
    "faq": [
        ("Gibt es einen kostenlosen Schrittzähler fürs iPhone ohne Abo?", [
            "Pedometer ist kostenlos, ohne Abo und ohne Konto. Die App zeigt Schritte, "
            "Strecke und Stockwerke als klare Zahlen und Diagramme und legt sie als Widgets "
            "auf den Sperrbildschirm und den Home-Bildschirm. Sie zeichnet auch Spaziergänge, "
            "Läufe und Wanderungen per GPS auf und hat eine App für die Apple Watch. Eine "
            "optionale Trinkgeldkasse schaltet nichts frei. "
            "[Im App Store ansehen](store).",
        ]),
        ("Wie zeige ich meine Schritte auf dem Sperrbildschirm des iPhones?", [
            [
                "Lade Pedometer, öffne die App und tippe auf **Verbinden**, damit sie Apple "
                "Health lesen darf.",
                "Halte den Sperrbildschirm gedrückt, tippe auf **Anpassen** und wähle den "
                "Sperrbildschirm.",
                "Tippe auf den Bereich für Widgets unter der Uhr, wähle **Pedometer** und "
                "füge Schritte, Strecke oder Treppensteigen hinzu.",
                "Tippe auf **Fertig**.",
            ],
            "Die Widgets für Schritte und Strecke stehen in einem Ring, der sich bei deinem "
            "Ziel schließt. Vier weitere Widgets passen auch auf den Sperrbildschirm: "
            "Stundenbalken, Stempel, Zielzeit und Letzter Spaziergang. "
            "[Schritt-für-Schritt-Anleitung](guide).",
        ]),
        ("Brauche ich eine Apple Watch?", [
            "Nein. Dein iPhone zählt deine Schritte selbst, wenn du es bei dir trägst, und "
            "zeichnet Spaziergänge, Läufe und Wanderungen ohne Uhr auf. Wenn du auch eine "
            "Apple Watch trägst, liest Pedometer Apple Health, das die Schritte beider "
            "Geräte zusammenführt, ohne sie doppelt zu zählen.",
        ]),
        ("Gibt es Pedometer auch für die Apple Watch?", [
            "Ja. Die App auf der Apple Watch zeigt deine heutigen Schritte neben deinem "
            "Ziel, mit Strecke, Stockwerken und Aktivitätsenergie, und deinen Tag Stunde für "
            "Stunde. Sie verwendet die Ziele und die Farbe, die du auf deinem iPhone "
            "festgelegt hast. Um auf der Uhr einen Spaziergang, einen Lauf oder eine "
            "Wanderung aufzuzeichnen, scrolle zu **Aufzeichnen** und tippe auf **Gehen**, "
            "**Laufen** oder **Wandern**. Jede Aufzeichnung wird in Apple Health gesichert "
            "und erscheint auf deinem iPhone unter **Trainings**. Komplikationen bringen "
            "deine Schritte, Strecke oder Stockwerke auf das Zifferblatt.",
        ]),
        ("Kann die App Spaziergänge, Läufe und Wanderungen per GPS aufzeichnen?", [
            "Ja. Öffne **Trainings** und tippe auf **Gehen**, **Laufen** oder **Wandern**. "
            "Die Karte zeichnet deine Route und zeigt Zeit, Strecke, Tempo oder Pace, "
            "Kalorien, Höhe und Anstieg. Unterwegs bleiben die Werte auf dem "
            "Sperrbildschirm, mit einer Pausetaste. Jede Aufzeichnung wird mit Route in "
            "Apple Health gesichert, eine Wanderung als Training „Wandern“, und du kannst "
            "ein Bild davon teilen oder deine Route auf ein Foto oder Video legen.",
        ]),
        ("Wie lege ich meine Route auf ein Foto oder Video?", [
            [
                "Öffne unter **Trainings** einen Spaziergang, einen Lauf oder eine "
                "Wanderung mit Route.",
                "Tippe auf **Zu Foto oder Video hinzufügen** und wähle ein Foto oder Video.",
                "Ziehe die Linie oder die Werte, um sie zu verschieben, ändere ihre Größe "
                "mit zwei Fingern und wähle eine Farbe für die Linie.",
                "Tippe auf **Teilen**, um das Ergebnis zu sichern oder zu senden.",
            ],
            "Das geht auch mit Trainings, deren Route deine Apple Watch und andere Apps in "
            "Apple Health sichern. Bei einem Video zeichnet sich die Linie selbst, während "
            "es läuft. Die Werte sind deine Strecke und Zeit sowie Pace, Schritte oder "
            "Anstieg. Tippe auf **Werte**, um sie wegzulassen. Auf dem Ergebnis steht der "
            "Name der App, und ein einmaliger Kauf entfernt ihn.",
        ]),
        ("Zeigt Pedometer Trainings aus Apple Health?", [
            "Ja. Unter **Trainings** siehst du auch die Spaziergänge, Läufe und Wanderungen, "
            "die deine Apple Watch und andere Apps in Apple Health sichern. Wenn Pedometer "
            "fragt, tippe auf **Zugriff erlauben**, damit die App sie lesen darf. Öffne ein "
            "Training, um seine Werte, Diagramme und, falls vorhanden, seine Route zu sehen.",
        ]),
        ("Kann ich eine GPX-Datei importieren?", [
            "Ja. Öffne eine GPX-Datei aus der App „Dateien“, aus „Mail“, per AirDrop oder "
            "aus einer anderen App in Pedometer, oder tippe oben in **Trainings** auf die "
            "Taste zum Importieren. Hat die Datei Zeitangaben, wähle **Gehen**, **Laufen** "
            "oder **Wandern**, schalte **In Apple Health sichern** ein, wenn du sie auch "
            "dort haben möchtest, und tippe auf **Zu Trainings hinzufügen**. Sie wird als "
            "vergangene Aktivität hinzugefügt. Mit **Als Route sichern** wird jede GPX-Datei "
            "zu einer Route. Eine Datei ohne Zeitangaben oder von einer Rad- oder Autofahrt "
            "kann nur als Route gesichert werden.",
        ]),
        ("Kann ich mit Pedometer einer Route folgen?", [
            "Ja, auf dem iPhone. Sichere zuerst eine GPX-Datei als Route. Tippe in "
            "**Trainings** unter den Starttasten auf **Route**, wähle die Route und tippe "
            "dann auf **Gehen**, **Laufen** oder **Wandern**. Die Karte zeigt die Route, "
            "während du aufzeichnest. Eine Anzeige nennt die Strecke bis zum Start, dann die "
            "verbleibende Strecke, sobald du auf der Route bist, oder **Abseits der Route**, "
            "wenn du sie verlässt.",
        ]),
        ("Kann die App meine Herzfrequenz ohne Apple Watch zeigen?", [
            "Ja, mit iOS 26. Mit AirPods Pro 3, Powerbeats Pro 2 oder einem "
            "Bluetooth-Brustgurt siehst du deine Herzfrequenz live beim Gehen, Laufen und "
            "Wandern.",
        ]),
        ("Kann ich mein tägliches Schrittziel ändern?", [
            "Ja. Unter **Tagesziele** legst du Ziele für Schritte, Strecke und Stockwerke "
            "fest. Sie beginnen bei 10.000 Schritten, 8 km und 10 Stockwerken. Die Ringe "
            "der Widgets schließen sich bei deinen Zielen.",
        ]),
        ("Ist Pedometer wirklich kostenlos?", [
            "Ja. Alle Funktionen sind kostenlos, und es gibt kein Abo. Auf Fotos, Videos "
            "und Kartenbildern, die du teilst, steht der Name der App, und mit einem "
            "einmaligen Kauf unter **Einstellungen** › **App-Namen entfernen** verschwindet "
            "er. Unter **Einstellungen** › **Pedometer unterstützen** kannst du ein "
            "Trinkgeld geben, wenn du möchtest. Es ist freiwillig und schaltet nichts frei.",
        ]),
        ("Lädt Pedometer meine Gesundheitsdaten hoch?", [
            "Nein. Alles wird auf deinem iPhone und deiner Apple Watch gezählt und "
            "gespeichert, nichts wird hochgeladen. Pedometer liest Apple Health und "
            "schreibt nur die Spaziergänge, Läufe und Wanderungen hinein, die du "
            "aufzeichnest, und auf Wunsch die Aktivitäten, die du importierst. GPX-Dateien "
            "werden auf deinem iPhone gelesen, und Fotos und Videos mit deiner Route "
            "entstehen dort. Dein Standort wird nur während einer Aufzeichnung verwendet. "
            "Kein Konto, keine Analyse, kein Tracking. [Datenschutzerklärung (auf "
            "Englisch)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "schrittzaehler-sperrbildschirm",
        "title": "So bringst du einen Schrittzähler auf den Sperrbildschirm deines iPhones",
        "description": "Schritt für Schritt: ein kostenloses Schrittzähler-Widget auf den "
                       "Sperrbildschirm und den Home-Bildschirm des iPhones legen, mit "
                       "Strecke und Stockwerken daneben. Ohne Apple Watch und ohne Abo.",
        "lead": "Dein iPhone zählt deine Schritte schon. Pedometer zeigt die Zahl auf dem "
                "Sperrbildschirm, sodass du sie bei jedem Blick aufs Handy siehst. Das "
                "dauert etwa eine Minute, und du brauchst keine Apple Watch.",
        "choose": [
            ("Schritte", "In einem Ring, der sich beim Ziel schließt"),
            ("Strecke", "In einem Ring, in km oder Meilen"),
            ("Treppensteigen", "Eine Figur steigt eine Treppe hinauf"),
        ],
        "steps": [
            ("Pedometer laden",
             "Lade [Pedometer im App Store](store). Die App ist kostenlos und braucht kein "
             "Konto."),
            ("Apple Health verbinden",
             "Öffne Pedometer und tippe auf **Verbinden**. Erlaube das Lesen von Schritten, "
             "Strecke und Stockwerken. Dein iPhone hat sie die ganze Zeit gezählt, deshalb "
             "ist dein Verlauf sofort da."),
            ("Ziele festlegen",
             "Wähle unter **Tagesziele** ein Ziel für Schritte, Strecke und Stockwerke. Die "
             "Ringe der Widgets schließen sich, wenn du es erreichst."),
            ("Den Sperrbildschirm bearbeiten",
             "Sperre dein iPhone, wecke es, und halte dann den Sperrbildschirm gedrückt. "
             "Tippe auf **Anpassen** und wähle den Sperrbildschirm."),
            ("Das Widget hinzufügen",
             "Tippe auf den Bereich für Widgets unter der Uhr. Suche **Pedometer** in der "
             "Liste und tippe auf Schritte, Strecke oder Treppensteigen. Du kannst mehrere "
             "hinzufügen. In derselben Liste stehen auch Stundenbalken, Stempel, Zielzeit und "
             "Letzter Spaziergang."),
            ("Auf Fertig tippen",
             "Deine Schritte stehen jetzt auf dem Sperrbildschirm und werden über den Tag "
             "aktualisiert."),
            ("Auch auf den Home-Bildschirm",
             "Halte eine freie Stelle des Home-Bildschirms gedrückt, tippe auf "
             "**Bearbeiten** und dann auf **Widget hinzufügen**. Suche Pedometer und wische zu "
             "dem Widget und der Größe, die du möchtest. Es gibt acht Widgets: Heute, Ring, "
             "Stundenbalken, Sky Line, Füllstand, Stempel, Zielzeit und Letzter Spaziergang. "
             "Das große Widget „Heute“ zeigt dazu den Tag Stunde für Stunde."),
        ],
        "tips": [
            ("Hell, dunkel oder nur Schritte",
             "Halte ein Widget auf dem Home-Bildschirm gedrückt und wähle **Widget "
             "bearbeiten**, um es hell oder dunkel zu machen. Das Widget „Heute“ kann auch nur "
             "die Schritte zeigen."),
            ("Eine Farbe wählen",
             "Graphit, Blau, Grün, Orange, Pink oder Lila, für die Zielbalken, die "
             "Diagramme und die Widgets auf dem Home-Bildschirm."),
            ("Unterwegs?",
             "Öffne **Trainings** und tippe auf **Gehen**, **Laufen** oder **Wandern**, um "
             "deine Route per GPS aufzuzeichnen. Die Werte bleiben unterwegs auf dem "
             "Sperrbildschirm."),
            ("Auch auf der Apple Watch",
             "Die Komplikationen von Pedometer bringen deine Schritte, Strecke oder "
             "Stockwerke auf das Zifferblatt. Füge eine hinzu, wenn du das Zifferblatt "
             "bearbeitest."),
            ("Nichts wird hochgeladen",
             "Pedometer hat kein Konto. Die App liest Apple Health und speichert alles auf "
             "deinem iPhone und deiner Apple Watch."),
        ],
        "updated": "Geschrieben für Pedometer 1.9 unter iOS 26, Dezember 2026.",
        "cta_title": "Deine Schritte auf einen Blick",
        "cta_text": "Ein kostenloser Schrittzähler für Sperrbildschirm, Home-Bildschirm und "
                    "Apple Watch, mit Spaziergängen, Läufen und Wanderungen auf der Karte. "
                    "Kein Konto, kein Abo.",
    },
}
