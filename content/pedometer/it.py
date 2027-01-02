# Pedometer in Italian ("tu", as in the app and the App Store text). Keys are
# explained in content/unfollowers/en.py; facts to keep true are in en.py.
# App words from Shared/Localizable.xcstrings (Collega, Camminata, Corsa,
# Trekking, Allenamenti, Percorso, Registra, Consenti l'accesso, Salva in Apple
# Salute, Aggiungi ad Allenamenti, Salva come percorso, Fuori percorso, Obiettivi
# giornalieri, Sostieni Pedometer, Impostazioni); iOS and watchOS words are
# Apple's Italian (app File, complicazioni, quadrante, "allenamento di
# trekking").
# 1.10: Aggiungi a una foto o un video, Dati, Condividi, Rimuovi il nome dell'app.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "it.py"))["L"]["ui"]

L = {
    "name": "Italiano",
    "path": "it/",
    "og_locale": "it_IT",
    "ui": {**_ui, "summary": "Widget della schermata di blocco"},
    "page": {
        "shots_dir": "it",
        "tagline": "I tuoi passi sulla schermata di blocco.",
        "pricing": "Gratis",
        "intro": (
            "Passi, distanza e piani saliti, in numeri e grafici chiari.",
            "Pedometer legge Apple Salute e mette il conteggio di oggi sulla schermata di "
            "blocco e nella schermata Home. Il tuo iPhone conta i passi da solo, e se porti "
            "un Apple Watch anche i suoi passi vengono contati. Registra anche camminate, "
            "corse e trekking sul tuo iPhone o sul tuo Apple Watch.",
        ),
        "features": [
            ("Oggi",
             "I tuoi passi rispetto all'obiettivo, con quanto manca. Distanza e piani "
             "rispetto ai loro obiettivi, con energia attiva e velocità di camminata."),
            ("Camminate, corse e trekking",
             "Registra una camminata, una corsa o un trekking con il GPS: il percorso sulla "
             "mappa, con velocità o passo, altitudine, dislivello e calorie. Ogni "
             "registrazione viene salvata in Apple Salute con il suo percorso."),
            ("Apple Watch",
             "I passi di oggi rispetto all'obiettivo, con distanza, piani saliti, energia "
             "attiva e la tua giornata ora per ora. Registra una camminata, una corsa o un "
             "trekking dal polso. La registrazione viene salvata in Apple Salute e compare in "
             "Allenamenti sul tuo iPhone. Le complicazioni mettono sul quadrante i passi, la "
             "distanza o i piani saliti."),
            ("Frequenza cardiaca in diretta",
             "Con AirPods Pro 3, Powerbeats Pro 2 o una fascia cardio Bluetooth vedi la "
             "frequenza cardiaca in diretta (iOS 26)."),
            ("Sulla schermata di blocco",
             "Mentre cammini, tempo, distanza, velocità, battito e calorie restano sulla "
             "schermata di blocco, con un pulsante di pausa."),
            ("Condividi una camminata",
             "Un'immagine di ogni camminata, corsa o trekking, con la mappa e i tuoi dati, "
             "per qualsiasi app."),
            ("Il tuo percorso su una foto o un video",
             "Metti il tracciato di una camminata, di una corsa o di un trekking su una tua "
             "foto o un tuo video, con distanza e tempo. Su un video, il tracciato si "
             "disegna da solo mentre il video scorre. Su ciò che condividi compare il nome "
             "dell'app, che puoi rimuovere con un acquisto una tantum."),
            ("File GPX e percorsi",
             "Aggiungi un file GPX con orari ad Allenamenti, come camminata, corsa o "
             "trekking, oppure salva qualsiasi file GPX come percorso. Sull'iPhone la mappa "
             "mostra il percorso mentre registri, con la distanza rimanente una volta che "
             "sei sul percorso."),
            ("Allenamenti da Apple Salute",
             "In Allenamenti trovi anche le camminate, le corse e i trekking che il tuo Apple "
             "Watch e altre app salvano in Apple Salute. Aprine uno per vederne dati e "
             "grafici, e il percorso quando c'è."),
            ("I tuoi obiettivi",
             "Imposta un obiettivo giornaliero per passi, distanza e piani. Si parte da "
             "10.000 passi, 8 km e 10 piani."),
            ("Cronologia",
             "Un grafico per ogni dato per l'ultima settimana, l'ultimo mese o l'ultimo "
             "anno, con la media giornaliera e la variazione rispetto al periodo prima."),
            ("Widget della schermata di blocco",
             "Passi e distanza, ognuno in un anello che si chiude all'obiettivo, e i piani, "
             "con una figura che sale una scala. Altri quattro widget si possono aggiungere "
             "anche alla schermata di blocco: Barre orarie, Timbri, Ora dell'obiettivo e "
             "Ultima camminata."),
            ("Widget della schermata Home",
             "Puoi scegliere tra otto widget, ognuno chiaro, scuro o automatico. “Oggi” è la "
             "stessa scheda dell'app, piccola, media o grande, e solo con i passi se "
             "preferisci. Gli altri sono disponibili nel formato piccolo e medio. “Timbri” e "
             "“Ora dell'obiettivo” sono disponibili anche in quello grande."),
            ("Widget per il tuo obiettivo",
             "“Anello” si chiude quando i tuoi passi raggiungono l'obiettivo. “Livello” mostra "
             "i passi come un livello che sale verso l'obiettivo. “Timbri” è una pagina del "
             "mese con un timbro per ogni giorno in cui raggiungi l'obiettivo di passi. “Ora "
             "dell'obiettivo” mostra quando probabilmente lo raggiungerai, se il resto della "
             "giornata va come una giornata tipo."),
            ("Widget per la tua giornata",
             "“Barre orarie” mostra i passi di oggi ora per ora, con il resto di una giornata "
             "tipo in grigio. “Sky Line” mostra quanti passi mancano oggi, sotto un cielo che "
             "segue il sole. “Ultima camminata” mostra la tua ultima registrazione con "
             "l'iPhone, che sia una camminata, una corsa o un trekking, insieme al percorso."),
            ("Per ora",
             "I passi di oggi ora per ora, accanto alla tua giornata tipo delle ultime "
             "quattro settimane."),
            ("Record",
             "I totali di ogni mese e anno, e il tuo giorno, settimana e mese migliori per "
             "passi, piani e velocità di camminata."),
            ("Il tuo colore",
             "Grafite, blu, verde, arancione, rosa o viola per le barre degli obiettivi, i "
             "grafici e i widget della schermata Home."),
        ],
        "privacy_title": "Nulla viene caricato.",
        "privacy": [
            "Legge Apple Salute e vi scrive solo le camminate, le corse e i trekking che "
            "registri e, se lo chiedi, le attività che importi.",
            "La tua posizione si usa solo durante la registrazione e resta sul tuo iPhone e "
            "sul tuo Apple Watch.",
            "Tutto viene contato e salvato sul tuo iPhone e sul tuo Apple Watch, e i file "
            "GPX vengono letti sul tuo iPhone.",
            "Le foto e i video con il tuo percorso vengono creati sul tuo iPhone e vanno "
            "solo dove li mandi tu.",
            "Nessun account, nessuna analisi, nessun tracciamento.",
        ],
        "note": "Pedometer non è un dispositivo medico e non dà consigli medici.",
        "shots": [
            "I tuoi passi sulla schermata di blocco: un widget contapassi in tre formati, con distanza e piani accanto.",
            "Ogni passo conta: legge Apple Salute, include i passi di Apple Watch.",
            "Camminate, corse e trekking: registra il percorso con il GPS o seguine uno da un file GPX.",
            "In diretta, poi da condividere: i dati in diretta sulla schermata di blocco e un'immagine del percorso per ogni app.",
            "Il tuo percorso su un video: il tracciato si disegna da solo mentre il video scorre.",
            "O su una foto: con distanza, passo e tempo.",
            "Anche nella schermata Home: otto widget, tra cui un anello dell'obiettivo, i passi ora per ora e l'ultima camminata.",
            "La tua giornata, ora per ora: i passi di oggi accanto a una giornata tipo.",
            "Obiettivo raggiunto, giorno dopo giorno: un calendario segna ogni giorno in cui raggiungi l'obiettivo di passi.",
            "Scegli il tuo colore: sei colori per le barre, i grafici e i widget.",
            "La tua settimana a colpo d'occhio: barre giornaliere, la media e la variazione.",
            "Nulla viene caricato: nessun account, nessun tracciamento.",
        ],
    },
    "guide_link": "Come mettere un contapassi sulla schermata di blocco dell'iPhone",
    "faq": [
        ("Esiste un contapassi gratis per iPhone senza abbonamento?", [
            "Pedometer è gratis, senza abbonamento e senza account. Mostra passi, distanza "
            "e piani saliti in numeri e grafici chiari, e li mette come widget sulla "
            "schermata di blocco e nella schermata Home. Registra anche camminate, corse e "
            "trekking con il GPS, e ha un'app per Apple Watch. Una mancia facoltativa non "
            "sblocca nulla. [Vedi su App Store](store).",
        ]),
        ("Come mostro i miei passi sulla schermata di blocco dell'iPhone?", [
            [
                "Installa Pedometer, aprilo e tocca **Collega** per permettergli di leggere "
                "Apple Salute.",
                "Tieni premuta la schermata di blocco, tocca **Personalizza** e scegli la "
                "schermata di blocco.",
                "Tocca l'area dei widget sotto l'ora, scegli **Pedometer** e aggiungi passi, "
                "distanza o piani saliti.",
                "Tocca **Fine**.",
            ],
            "I widget di passi e distanza stanno in un anello che si chiude all'obiettivo. "
            "Altri quattro widget si possono aggiungere anche alla schermata di blocco: Barre "
            "orarie, Timbri, Ora dell'obiettivo e Ultima camminata. [La guida passo "
            "passo](guide).",
        ]),
        ("Serve un Apple Watch?", [
            "No. Il tuo iPhone conta i passi da solo quando lo porti con te, e registra "
            "camminate, corse e trekking senza orologio. Se porti anche un Apple Watch, "
            "Pedometer legge Apple Salute, che unisce i passi dei due senza contarli due "
            "volte.",
        ]),
        ("Pedometer ha un'app per Apple Watch?", [
            "Sì. Mostra i passi di oggi rispetto all'obiettivo, con distanza, piani saliti ed "
            "energia attiva, oltre alla tua giornata ora per ora. Usa gli obiettivi e il "
            "colore impostati sul tuo iPhone. Per registrare una camminata, una corsa o un "
            "trekking sull'orologio, scorri fino a **Registra** e tocca **Camminata**, "
            "**Corsa** o **Trekking**. Ogni registrazione viene salvata in Apple Salute e "
            "compare in **Allenamenti** sul tuo iPhone. Le complicazioni mettono sul "
            "quadrante i passi, la distanza o i piani saliti.",
        ]),
        ("Può registrare camminate, corse e trekking con il GPS?", [
            "Sì. Apri **Allenamenti** e tocca **Camminata**, **Corsa** o **Trekking**. La "
            "mappa disegna il percorso e mostra tempo, distanza, velocità o passo, calorie, "
            "altitudine e dislivello. Mentre cammini, i dati restano sulla schermata di "
            "blocco con un pulsante di pausa. Ogni registrazione viene salvata in Apple "
            "Salute con il percorso, un trekking come allenamento di trekking, e puoi "
            "condividerne un'immagine o mettere il tuo percorso su una foto o un video.",
        ]),
        ("Come metto il mio percorso su una foto o un video?", [
            [
                "In **Allenamenti**, apri una camminata, una corsa o un trekking con un "
                "percorso.",
                "Tocca **Aggiungi a una foto o un video** e scegli una foto o un video.",
                "Trascina il tracciato o i dati per spostarli, pizzica per cambiarne le "
                "dimensioni e scegli un colore per il tracciato.",
                "Tocca **Condividi** per salvare il risultato o inviarlo.",
            ],
            "Funziona anche con gli allenamenti che il tuo Apple Watch e altre app salvano "
            "in Apple Salute con il loro percorso. Su un video, il tracciato si disegna da "
            "solo mentre il video scorre. I dati sono distanza e tempo, con il passo, il "
            "numero di passi o il dislivello. Tocca **Dati** per nasconderli. Sul risultato "
            "compare il nome dell'app, che puoi rimuovere con un acquisto una tantum.",
        ]),
        ("Pedometer mostra gli allenamenti di Apple Salute?", [
            "Sì. In **Allenamenti** trovi anche le camminate, le corse e i trekking che il "
            "tuo Apple Watch e altre app salvano in Apple Salute. Se Pedometer lo chiede, "
            "tocca **Consenti l'accesso** per permettergli di leggerli. Aprine uno per "
            "vederne dati e grafici, e il percorso quando c'è.",
        ]),
        ("Posso importare un file GPX?", [
            "Sì. Apri un file GPX in Pedometer dall'app File, da Mail, tramite AirDrop o da "
            "un'altra app, oppure tocca il pulsante di importazione in alto in "
            "**Allenamenti**. Se il file contiene orari, scegli **Camminata**, **Corsa** o "
            "**Trekking**, attiva **Salva in Apple Salute** se lo vuoi anche lì e tocca "
            "**Aggiungi ad Allenamenti**. Viene aggiunto come attività passata. Qualsiasi "
            "file GPX si può anche salvare con **Salva come percorso**. Un file senza orari, "
            "o di un giro in bici o in auto, si può salvare solo come percorso.",
        ]),
        ("Posso seguire un percorso con Pedometer?", [
            "Sì, sull'iPhone. Prima salva un file GPX come percorso. In **Allenamenti**, "
            "tocca **Percorso** sotto i pulsanti Camminata, Corsa e Trekking, scegli il "
            "percorso e poi avvia una camminata, una corsa o un trekking. La mappa mostra il "
            "percorso mentre registri. Un'etichetta indica la distanza dall'inizio del "
            "percorso, poi la distanza rimanente una volta che sei sul percorso, oppure "
            "**Fuori percorso** se lo lasci.",
        ]),
        ("Può mostrare la frequenza cardiaca senza Apple Watch?", [
            "Sì, con iOS 26. Con AirPods Pro 3, Powerbeats Pro 2 o una fascia cardio "
            "Bluetooth vedi la frequenza cardiaca in diretta durante una camminata, una "
            "corsa o un trekking.",
        ]),
        ("Posso cambiare l'obiettivo giornaliero di passi?", [
            "Sì. In **Obiettivi giornalieri** imposti un obiettivo per passi, distanza e "
            "piani. Si parte da 10.000 passi, 8 km e 10 piani. Gli anelli dei widget si "
            "chiudono ai tuoi obiettivi.",
        ]),
        ("Pedometer è davvero gratis?", [
            "Sì. Tutte le funzioni sono gratis e non c'è abbonamento. Sulle foto, sui video "
            "e sulle immagini della mappa che condividi compare il nome dell'app, e un "
            "acquisto una tantum in **Impostazioni** › **Rimuovi il nome dell'app** lo "
            "toglie. In **Impostazioni** › **Sostieni Pedometer** puoi lasciare una mancia, "
            "se vuoi. È facoltativa e non sblocca nulla.",
        ]),
        ("Pedometer carica i miei dati sanitari?", [
            "No. Tutto viene contato e salvato sul tuo iPhone e sul tuo Apple Watch, e non "
            "si carica nulla. Pedometer legge Apple Salute e vi scrive solo le camminate, "
            "le corse e i trekking che registri e, se lo chiedi, le attività che importi. I "
            "file GPX vengono letti sul tuo iPhone, e le foto e i video con il tuo percorso "
            "vengono creati lì. La posizione si usa solo durante la registrazione. Nessun "
            "account, nessuna analisi, nessun tracciamento. [Informativa sulla privacy (in "
            "inglese)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "contapassi-schermata-blocco",
        "title": "Come mettere un contapassi sulla schermata di blocco dell'iPhone",
        "description": "Passo passo: aggiungi un widget contapassi gratis alla schermata di "
                       "blocco e alla schermata Home dell'iPhone, con distanza e piani "
                       "accanto. Senza Apple Watch e senza abbonamento.",
        "lead": "Il tuo iPhone conta già i passi. Pedometer mette quel numero sulla schermata "
                "di blocco, così lo vedi ogni volta che prendi il telefono. Ci vuole circa un "
                "minuto, e non serve un Apple Watch.",
        "choose": [
            ("Passi", "In un anello che si chiude all'obiettivo"),
            ("Distanza", "In un anello, in km o miglia"),
            ("Piani saliti", "Una figura sale una scala"),
        ],
        "steps": [
            ("Installa Pedometer",
             "Scarica [Pedometer da App Store](store). È gratis e non chiede un account."),
            ("Collega Apple Salute",
             "Apri Pedometer e tocca **Collega**. Consenti la lettura di passi, distanza e "
             "piani saliti. Il tuo iPhone li ha sempre contati, quindi la cronologia appare "
             "subito."),
            ("Imposta gli obiettivi",
             "Scegli un obiettivo giornaliero per passi, distanza e piani in **Obiettivi "
             "giornalieri**. Gli anelli dei widget si chiudono quando li raggiungi."),
            ("Modifica la schermata di blocco",
             "Blocca l'iPhone, riattivalo e tieni premuta la schermata di blocco. Tocca "
             "**Personalizza** e scegli la schermata di blocco."),
            ("Aggiungi il widget",
             "Tocca l'area dei widget sotto l'ora. Trova **Pedometer** nell'elenco e tocca "
             "passi, distanza o piani saliti. Puoi aggiungerne più di uno. Nello stesso elenco "
             "ci sono anche Barre orarie, Timbri, Ora dell'obiettivo e Ultima camminata."),
            ("Tocca Fine",
             "I tuoi passi ora sono sulla schermata di blocco e si aggiornano durante il "
             "giorno."),
            ("Anche nella schermata Home",
             "Tieni premuta un'area vuota della schermata Home, tocca **Modifica** e poi "
             "**Aggiungi widget**. Cerca Pedometer e scorri fino al widget e alla dimensione "
             "che vuoi. I widget sono otto: Oggi, Anello, Barre orarie, Sky Line, Livello, "
             "Timbri, Ora dell'obiettivo e Ultima camminata. Il widget “Oggi” grande aggiunge "
             "la giornata ora per ora."),
        ],
        "tips": [
            ("Chiaro, scuro o solo passi",
             "Tieni premuto un widget della schermata Home e scegli **Modifica widget** per "
             "renderlo chiaro o scuro. Nel widget “Oggi” puoi anche lasciare solo i passi."),
            ("Scegli un colore",
             "Grafite, blu, verde, arancione, rosa o viola, per le barre degli obiettivi, i "
             "grafici e i widget della schermata Home."),
            ("Esci a camminare?",
             "Apri **Allenamenti** e tocca **Camminata**, **Corsa** o **Trekking** per "
             "registrare il percorso con il GPS. I dati restano sulla schermata di blocco "
             "mentre cammini."),
            ("Anche su Apple Watch",
             "Le complicazioni di Pedometer mettono sul quadrante i passi, la distanza o i "
             "piani saliti. Aggiungine una quando modifichi il quadrante."),
            ("Nulla viene caricato",
             "Pedometer non ha account. Legge Apple Salute e tiene tutto sul tuo iPhone e "
             "sul tuo Apple Watch."),
        ],
        "updated": "Scritto per Pedometer 1.9 su iOS 26, dicembre 2026.",
        "cta_title": "I tuoi passi, a colpo d'occhio",
        "cta_text": "Un contapassi gratis per la schermata di blocco, la schermata Home e "
                    "Apple Watch, con camminate, corse e trekking sulla mappa. Nessun "
                    "account, nessun abbonamento.",
    },
}
