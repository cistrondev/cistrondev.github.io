# Aloud in Spanish ("tú", neutral, as in the app). Keys are explained in
# content/unfollowers/en.py; facts to keep true are in en.py. Button names are
# the app's Spanish strings (Aloud/Localizable.xcstrings).
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "es.py"))["L"]["ui"]

L = {
    "name": "Español",
    "path": "es/",
    "og_locale": "es_ES",
    "ui": {
        **_ui,
        "summary": "Lo que Aloud lee",
        "tips": "Conviene saber",
        "appearance": "Aspecto de las capturas",
        "light": "Claro",
        "dark": "Oscuro",
        "what_people_say": "Lo que dice la gente.",
    },
    "page": {
        "video": None,   # the film is in English; it stays on the English page
        "shots_dir": "es",
        "tagline": "Todo lo que puedas leer, leído en voz alta.",
        "pricing": "Prueba gratis · Desbloqueo único",
        "platform": "iPhone y iPad · iOS 17 o posterior",
        "intro": (
            "Comparte un artículo, abre un PDF, escanea una página o pega cualquier texto.",
            "Aloud te lo lee con una voz natural creada en tu iPhone, frase a frase, y "
            "siempre recuerda por dónde ibas.",
        ),
        "features": [
            ("Voces naturales, en el dispositivo",
             "Diez voces para inglés, una para chino y cuatro que leen treinta idiomas más, entre ellos el "
             "español. Ningún servidor habla por ti, así que Aloud sigue leyendo en modo "
             "avión."),
            ("Artículos, PDF, libros",
             "Comparte desde cualquier navegador, abre PDF y libros EPUB desde Archivos, "
             "escanea páginas impresas con la cámara o pega tu propio texto."),
            ("Para leer mientras escuchas",
             "La frase que se está leyendo se ilumina. Mantén pulsada la barra del margen "
             "para recorrer todo el documento."),
            ("Más rápido, si quieres",
             "De 0,5× a 3× sin voz de ardilla, y con las pausas recortadas al final de cada "
             "frase si lo prefieres."),
            ("Para llevar",
             "Sigue leyendo con la pantalla bloqueada, con controles en la pantalla de "
             "bloqueo y en los AirPods, y un temporizador de reposo que baja el volumen poco "
             "a poco."),
            ("En todos tus dispositivos",
             "La sincronización con iCloud es opcional y guarda tu estantería como archivos "
             "de texto normales en tu propio iCloud Drive."),
        ],
        "privacy_title": "Tus documentos se quedan contigo.",
        "privacy": [
            "La voz se genera en tu iPhone. Tus documentos nunca se suben para "
            "convertirlos en voz.",
            "Las voces se descargan una vez desde un servidor público. Los artículos que "
            "compartes se obtienen de su propia web, como haría un navegador.",
            "Sin cuenta, sin analíticas, sin anuncios, sin rastreo.",
        ],
        "note": "",
        "reviews": [],
        "why": (
            "Sin servidores y sin suscripción.",
            "Muchas apps conocidas de texto a voz generan sus voces en sus propios "
            "servidores, así que los artículos y documentos que escuchas se suben allí "
            "primero, y sus planes premium pueden costar 139 $ al año o 29 $ al mes, casi "
            "350 $ al año. Aloud genera cada voz en tu iPhone, así que lo que lees nunca se "
            "envía a ninguna parte para leerlo. Y no hay suscripción: una sola compra "
            "opcional, tuya para siempre.",
        ),
        "access": (
            "Accesibilidad",
            "La comunidad ciega confía en Aloud.",
            "Muchas personas ciegas o con baja visión escuchan con Aloud. Si eres ciego o tienes baja visión y quieres la app completa gratis, solo tienes que escribirnos a cistron.support@icloud.com.",
        ),
        "shots": [
            "Todo lo que puedas leer, te lo lee en voz alta. Artículos, PDF y notas, leídos con una voz natural, frase a frase.",
            "Termina la lista de lectura. Escucha en el trayecto, paseando o mientras lavas los platos.",
            "Lee sin conexión, incluso en un avión. La voz se descarga una vez. Después, Aloud lee sin conexión a internet.",
            "Sin suscripción, anuncios ni rastreo. No hay cuenta ni pagos recurrentes, y no se recopila nada de lo que lees.",
            "Voces naturales en más de 30 idiomas. Diez voces para inglés y cuatro que leen treinta idiomas más, todas creadas en tu iPhone.",
            "Modo lectura: léelo a tu manera. El modo lectura oculta el reproductor para que leas la página tú mismo, con la fuente y el tamaño que prefieras.",
            "Escucha hasta a 3× de velocidad. De 0,5× a 3×, y si quieres con menos silencio entre frases. Un artículo de 30 minutos cabe en un paseo de 15.",
            "Tu estantería, en todos tus dispositivos. Activa la sincronización con iCloud y tu estantería te sigue. Cada lectura también se guarda en iCloud Drive como archivo de texto.",
            "Léelo en tu idioma. Traduce cualquier texto en tu iPhone y ve cada frase junto a su traducción. Aloud puede leer cualquiera de los dos idiomas.",
        ],
        "duo": {
            "title": "En el iPhone Duo",
            "sub": "La pantalla exterior es un reproductor, y abierto el iPhone muestra dos páginas.",
            "items": [
                ("cover", "cover", "Cerrado", "La voz sigue leyendo en la pantalla exterior.",
                 "Aloud en la pantalla exterior del iPhone Duo: la voz sigue leyendo, con controles de reproducción."),
                ("book", "spread", "Medio abierto", "Dos páginas enfrentadas, en cualquier ángulo.",
                 "Aloud en el iPhone Duo medio abierto: dos páginas enfrentadas."),
                ("flat", "spread", "Abierto", "Con una traducción, el original y la traducción aparecen lado a lado.",
                 "Aloud en el iPhone Duo abierto: el original en español en la página izquierda y "
                 "la traducción al inglés en la derecha, línea por línea."),
            ],
        },
    },
    "guide_link": "Cómo escuchar artículos, PDF y libros EPUB en el iPhone",
    "faq": [
        ("¿Qué app de texto a voz para iPhone no tiene suscripción?", [
            "Aloud lee en voz alta artículos, PDF, libros EPUB y cualquier texto con una voz "
            "natural. Se descarga gratis, y una sola compra dentro de la app quita el límite "
            "para siempre. No hay suscripción y nada se renueva.",
            "Las voces se generan en tu iPhone o iPad, así que lo que lees nunca se sube "
            "para convertirlo en voz, y Aloud sigue leyendo sin conexión a internet. No hay "
            "cuenta, ni anuncios, ni rastreo.",
        ]),
        ("¿Cómo escucho un artículo en el iPhone?", [
            [
                "Abre el artículo en Safari o en cualquier otra app.",
                "Toca **Compartir** y luego **Aloud**.",
                "Abre Aloud y pulsa reproducir. La frase que se está leyendo se ilumina en "
                "la página.",
            ],
            "Cuando compartes desde Safari, Aloud lee la página tal como Safari la muestra, "
            "así que también funcionan los artículos de webs en las que tienes la sesión "
            "iniciada. Los enlaces compartidos desde las apps de Facebook, Messenger e "
            "Instagram también funcionan. [Guía paso a paso](guide).",
        ]),
        ("¿Puede Aloud convertir un EPUB en audiolibro?", [
            "Sí. En la app Archivos, mantén pulsado el EPUB y toca **Compartir** y luego "
            "**Aloud**. En iOS 26 o posterior, también funciona **Abrir con** › **Aloud**. "
            "Otra opción es tocar **+** › **Importar un archivo** en Aloud. "
            "Aloud conserva la portada y los capítulos del libro. La lista "
            "**Capítulos** muestra cuánto se tarda en escuchar cada uno, y puedes empezar "
            "por cualquiera. Aloud recuerda por dónde ibas, así que un libro largo se "
            "escucha como un audiolibro.",
            "Los libros comprados con protección anticopia no se pueden abrir en otras apps, "
            "tampoco en Aloud. Los EPUB sin DRM, como los de Project Gutenberg o Standard "
            "Ebooks, funcionan.",
        ]),
        ("¿Lee PDF, también escaneados?", [
            "Sí. Comparte un PDF con Aloud desde la app Archivos, o toca **+** › "
            "**Importar un archivo** en Aloud. Aloud lee el texto en "
            "orden, y en un PDF escaneado reconoce primero el texto en el propio "
            "dispositivo.",
        ]),
        ("¿Puede leer una página impresa o una foto?", [
            "Sí. En Aloud, toca **+** › **Escanear páginas** y coloca la cámara sobre la "
            "página, o toca **+** › **Leer una foto** y elige fotos o capturas de pantalla. "
            "Aloud reconoce el texto y te lo lee. Varias páginas forman una sola lectura.",
            "El texto se reconoce en tu iPhone, y Aloud no guarda las imágenes. Algunos "
            "idiomas, como el griego, todavía no se pueden leer en imágenes.",
        ]),
        ("¿Aloud funciona sin conexión?", [
            "Sí. Cada voz se descarga una vez, la primera vez que la usas. Después la voz se "
            "genera en tu iPhone, así que Aloud lee en modo avión, en el metro o en un "
            "vuelo. Para traer un artículo nuevo hace falta internet; lo que ya está en tu "
            "estantería, no.",
        ]),
        ("¿Qué idiomas puede leer?", [
            "Diez voces naturales leen inglés, una lee chino y cuatro más leen otros treinta idiomas, "
            "entre ellos español, alemán, francés, italiano y portugués. La app está en "
            "español, inglés, alemán, francés, italiano, portugués y chino simplificado.",
        ]),
        ("¿Puede traducir lo que estoy leyendo?", [
            "Sí, en iOS 18 o posterior. Toca el botón de traducir en el lector y elige un "
            "idioma en **Traducir a**. El traductor de Apple trabaja en tu iPhone, así que no "
            "se envía nada. La página muestra entonces cada frase con su traducción, y "
            "**Leer en voz alta la traducción** hace que la voz lea el otro idioma.",
        ]),
        ("¿A qué velocidad puede leer?", [
            "De 0,5× a 3×, sin voz de ardilla. **Acortar las pausas** recorta el silencio "
            "entre frases, así que un artículo de 30 minutos cabe en un paseo de 15.",
        ]),
        ("¿Aloud es gratis?", [
            "Aloud se descarga gratis, con todas las voces y funciones. La estantería "
            "gratuita guarda tres lecturas a la vez. Una compra única, **Desbloquear "
            "Aloud**, quita el límite. No hay suscripción. [Ver en la App Store](store).",
        ]),
        ("¿Puedo traer mi lista de lectura de Pocket o Instapaper?", [
            "Sí. Exporta tus guardados de Instapaper, Raindrop o los marcadores de tu "
            "navegador, y en Aloud abre **Ajustes** › **Importar desde un archivo**. "
            "También funciona una exportación de Pocket que hayas guardado antes de su "
            "cierre en 2025. Un archivo ZIP entra tal cual, sin descomprimirlo. Aloud pone "
            "cada enlace en cola y descarga los artículos uno "
            "a uno. La estantería gratuita guarda tres lecturas, y el resto espera hasta "
            "que desbloquees Aloud o quites una lectura.",
        ]),
        ("¿Aloud sube mis documentos?", [
            "No. La voz se genera en tu iPhone. Allí se reconoce también el texto de las "
            "páginas escaneadas y de las fotos, y las imágenes no se guardan. Aloud descarga cada voz una vez desde un "
            "servidor público y obtiene los artículos que compartes de su propia web, como "
            "un navegador. **Sincronizar con iCloud** es opcional y guarda tu estantería "
            "como archivos de texto normales en tu propio iCloud Drive. [Política de "
            "privacidad](privacy).",
        ]),
    ],
    "guide": {
        "slug": "escuchar-articulos-y-libros",
        "title": "Cómo escuchar artículos, PDF y libros EPUB en el iPhone",
        "description": "Paso a paso: comparte un artículo desde Safari, abre un PDF o un "
                       "EPUB, escanea una página o pega cualquier texto, y deja que Aloud te lo lea con una voz "
                       "natural creada en tu iPhone, a tu velocidad, sin conexión.",
        "lead": "Aloud lee todo lo que puedes leer: un artículo de la web, un PDF, un libro "
                "EPUB, una página impresa o un texto que pegues. La voz se crea en tu iPhone, así que funciona "
                "sin conexión y nada de lo que lees se sube para convertirlo en voz. "
                "Así se añade cada tipo de texto y así se escucha.",
        "choose": [
            ("Artículos", "Compártelos desde Safari o cualquier app"),
            ("PDF y EPUB", "Compártelos desde Archivos"),
            ("Páginas impresas", "Escanéalas con la cámara"),
            ("Cualquier texto", "Pégalo"),
        ],
        "steps": [
            ("Instala Aloud",
             "Descarga [Aloud desde la App Store](store). Funciona en iPhone y iPad con iOS "
             "17 o posterior. La primera vez que pulsas reproducir, la voz se descarga una "
             "vez. Después funciona sin conexión."),
            ("Comparte un artículo",
             "Abre el artículo en Safari o en otra app, toca **Compartir** y luego "
             "**Aloud**. El artículo llega a tu estantería sin menús, anuncios ni "
             "comentarios. Desde Safari, Aloud lee la página tal como la ves, así que "
             "funcionan también los artículos de webs en las que tienes la sesión iniciada."),
            ("Abre un PDF o un EPUB",
             "En la app Archivos, mantén pulsado el PDF o el EPUB y toca **Compartir** y "
             "luego **Aloud**. El archivo aparece en tu estantería la próxima vez que abras "
             "Aloud. En iOS 26 o posterior, con un EPUB también funciona **Abrir con** › "
             "**Aloud**. Otra opción es tocar **+** › **Importar un archivo** en Aloud. Los PDF "
             "escaneados se reconocen en el dispositivo, y los libros EPUB conservan su "
             "portada y sus capítulos."),
            ("Escanea una página impresa",
             "Toca **+** › **Escanear páginas** y coloca la cámara sobre la página. Puedes "
             "escanear varias páginas seguidas, y forman una sola lectura. **Leer una foto** "
             "sirve para las fotos y capturas de pantalla que ya tienes. El texto se "
             "reconoce en tu iPhone, y las imágenes no se guardan."),
            ("Pega cualquier texto",
             "Toca **+** › **Pegar texto** para notas, correos o cualquier cosa que hayas "
             "copiado. **Pegar un enlace** acepta una dirección web."),
            ("Pulsa reproducir",
             "Abre una lectura y pulsa reproducir. La frase que se lee se ilumina y el resto "
             "queda atenuado. Mantén pulsada la barra del margen para recorrer todo el texto. "
             "En un libro, toca **Capítulos** en el menú ••• para empezar por cualquier "
             "capítulo."),
            ("Elige la velocidad",
             "Toca el botón de velocidad y elige entre 0,5× y 3×. Activa **Acortar las "
             "pausas** para recortar el silencio entre frases."),
            ("Bloquea el iPhone",
             "Aloud sigue leyendo con la pantalla bloqueada. Usa los controles de la "
             "pantalla de bloqueo o de los AirPods, y pon el **Temporizador de reposo** si "
             "escuchas en la cama: al final, la voz baja poco a poco."),
            ("Tradúcelo, si quieres",
             "En iOS 18 o posterior, toca el botón de traducir y elige un idioma en "
             "**Traducir a**. Cada frase aparece con su traducción, y **Leer en voz alta la "
             "traducción** cambia la voz al otro idioma."),
        ],
        "tips": [
            ("Recuerda por dónde ibas",
             "Cada lectura guarda dónde te quedaste, así que puedes pasar de un artículo a "
             "un libro y volver a la misma frase."),
            ("Modo lectura",
             "Toca el botón de las gafas para ocultar el reproductor y leer tú mismo, con la "
             "letra, el tamaño y el papel que elijas en **Aspecto**."),
            ("Tu lista de lectura",
             "Los guardados de Instapaper o Raindrop, los marcadores del navegador o una "
             "exportación antigua de Pocket entran por **Ajustes** › **Importar desde un "
             "archivo**, también si están en un ZIP."),
            ("Prueba gratis",
             "La estantería gratuita guarda tres lecturas. Una sola compra quita el límite, "
             "y no hay suscripción."),
        ],
        "updated": "Escrito para Aloud 3.6, diciembre de 2026.",
        "cta_title": "Escucha tu lista de lectura",
        "cta_text": "Aloud lee artículos, PDF y libros EPUB con una voz natural creada en tu "
                    "iPhone. Funciona sin conexión. Pagas una vez, sin suscripción.",
    },
}
