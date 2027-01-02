# Pedometer in Spanish ("tú", as in the app and the App Store text). Keys are
# explained in content/unfollowers/en.py; facts to keep true are in en.py.
# App words from Shared/Localizable.xcstrings (Conectar, Caminata, Carrera,
# Senderismo, Entrenos, Ruta, Registrar, Permitir acceso, Guardar en Apple Salud,
# Añadir a Entrenos, Guardar como ruta, Fuera de la ruta, Objetivos diarios,
# Apoyar a Pedometer, Ajustes); iOS and watchOS words are Apple's Spanish
# (Spain): Archivos, complicaciones, esfera, "entreno de senderismo". A hike is
# an "excursión" in the prose, as in the App Store text. Screenshots are the
# es-ES set.
# 1.10: Añadir a una foto o un vídeo, Datos, Compartir, Quitar el nombre de la app.
import runpy
from pathlib import Path

_ui = runpy.run_path(str(Path(__file__).parents[1] / "unfollowers" / "es.py"))["L"]["ui"]

L = {
    "name": "Español",
    "path": "es/",
    "og_locale": "es_ES",
    "ui": {**_ui, "summary": "Widgets de la pantalla de bloqueo"},
    "page": {
        "shots_dir": "es",
        "tagline": "Tus pasos en la pantalla de bloqueo.",
        "pricing": "Gratis",
        "intro": (
            "Pasos, distancia y pisos subidos, en números y gráficos claros.",
            "Pedometer lee Apple Salud y muestra el recuento de hoy en tu pantalla de "
            "bloqueo y tu pantalla de inicio. Tu iPhone cuenta tus pasos por sí solo, y si "
            "llevas un Apple Watch, sus pasos también cuentan. También registra caminatas, "
            "carreras y excursiones en tu iPhone o en tu Apple Watch.",
        ),
        "features": [
            ("Hoy",
             "Tus pasos frente a tu objetivo, con lo que te falta. La distancia y los pisos "
             "frente a sus objetivos, con la energía activa y la velocidad al caminar."),
            ("Caminatas, carreras y excursiones",
             "Registra una caminata, una carrera o una excursión con GPS: tu ruta en el "
             "mapa, con velocidad o ritmo, altitud, desnivel y calorías. Cada una se guarda "
             "en Apple Salud con su ruta."),
            ("Apple Watch",
             "Tus pasos de hoy junto a tu objetivo, con la distancia, los pisos subidos, la "
             "energía activa y tu día hora a hora. Registra una caminata, una carrera o una "
             "excursión desde la muñeca. Se guarda en Apple Salud y aparece en Entrenos en "
             "tu iPhone. Las complicaciones muestran tus pasos, tu distancia o los pisos "
             "subidos en la esfera."),
            ("Frecuencia cardiaca en directo",
             "Con AirPods Pro 3, Powerbeats Pro 2 o una banda de frecuencia cardiaca "
             "Bluetooth, ves tu frecuencia cardiaca en directo (iOS 26)."),
            ("En la pantalla de bloqueo",
             "Mientras andas, el tiempo, la distancia, la velocidad, el pulso y las "
             "calorías siguen en la pantalla de bloqueo, con un botón de pausa."),
            ("Comparte una caminata",
             "Una imagen de cada caminata, carrera o excursión, con el mapa y tus datos, "
             "para cualquier app."),
            ("Tu ruta en una foto o un vídeo",
             "Pon el trazado de una caminata, carrera o excursión en una foto o un vídeo "
             "tuyos, con tu distancia y tu tiempo. En un vídeo, el trazado se dibuja solo a "
             "medida que avanza la reproducción. Lo que compartes muestra el nombre de la "
             "app, y puedes quitarlo con una compra única."),
            ("Archivos GPX y rutas",
             "Añade a Entrenos un archivo GPX con horas como caminata, carrera o excursión, "
             "o guarda cualquier archivo GPX como ruta. En el iPhone, el mapa muestra la "
             "ruta mientras registras, con la distancia que te falta cuando ya estás en "
             "ella."),
            ("Entrenos de Apple Salud",
             "En Entrenos también aparecen las caminatas, carreras y excursiones que tu "
             "Apple Watch y otras apps guardan en Apple Salud. Abre una para ver sus datos y "
             "gráficos, y su ruta si la tiene."),
            ("Tus objetivos",
             "Fija un objetivo diario de pasos, distancia y pisos. Empiezan en 10.000 "
             "pasos, 8 km y 10 pisos."),
            ("Historial",
             "Un gráfico por dato para la última semana, el último mes o el último año, con "
             "la media diaria y el cambio respecto al periodo anterior."),
            ("Widgets de la pantalla de bloqueo",
             "Los pasos y la distancia, cada uno dentro de un anillo que se cierra al llegar "
             "a tu objetivo, y los pisos, con una figura que sube una escalera. Otros cuatro "
             "widgets también se pueden añadir a la pantalla de bloqueo: Barras por hora, "
             "Sellos, Hora del objetivo y Última caminata."),
            ("Widgets de la pantalla de inicio",
             "Hay ocho widgets para elegir, cada uno claro, oscuro o automático. «Hoy» es la "
             "misma tarjeta que en la app, pequeña, mediana o grande, y solo con los pasos si "
             "quieres. Los demás vienen en tamaño pequeño y mediano. «Sellos» y «Hora del "
             "objetivo» también vienen en grande."),
            ("Widgets para tu objetivo",
             "«Anillo» se cierra cuando tus pasos llegan a tu objetivo. «Nivel» muestra tus "
             "pasos como un nivel que sube hacia él. «Sellos» es una página del mes con un "
             "sello por cada día que alcanzas tu objetivo de pasos. «Hora del objetivo» "
             "muestra a qué hora lo alcanzarás probablemente, si el resto del día es como un "
             "día habitual."),
            ("Widgets para tu día",
             "«Barras por hora» muestra los pasos de hoy hora a hora, con el resto de un día "
             "habitual en gris. «Sky Line» muestra cuántos pasos te faltan hoy, bajo un cielo "
             "que sigue al sol. «Última caminata» muestra la última caminata, carrera o "
             "excursión que has registrado con tu iPhone, y su ruta."),
            ("Por horas",
             "Los pasos de hoy hora a hora, junto a tu día habitual de las últimas cuatro "
             "semanas."),
            ("Récords",
             "Totales de cada mes y año, y tu mejor día, semana y mes en pasos, pisos y "
             "velocidad al caminar."),
            ("Tu color",
             "Grafito, azul, verde, naranja, rosa o morado para las barras de objetivo, los "
             "gráficos y los widgets de la pantalla de inicio."),
        ],
        "privacy_title": "No se sube nada.",
        "privacy": [
            "Lee Apple Salud y solo escribe en ella las caminatas, carreras y excursiones "
            "que registras y, si se lo pides, las actividades que importas.",
            "Tu ubicación solo se usa mientras registras y se queda en tu iPhone y en tu "
            "Apple Watch.",
            "Todo se cuenta y se guarda en tu iPhone y en tu Apple Watch, y los archivos GPX "
            "se leen en tu iPhone.",
            "Las fotos y los vídeos con tu ruta se crean en tu iPhone y solo van adonde tú "
            "los envíes.",
            "Sin cuenta, sin analíticas, sin rastreo.",
        ],
        "note": "Pedometer no es un dispositivo médico y no da consejos médicos.",
        "shots": [
            "Tus pasos en la pantalla de bloqueo: un widget contador de pasos en tres formatos, con la distancia y los pisos al lado.",
            "Cada paso cuenta: lee Apple Salud e incluye los pasos del Apple Watch.",
            "Camina, corre, haz senderismo: registra tu ruta con GPS o sigue una ruta de un archivo GPX.",
            "En tiempo real, y luego a compartir: tus datos en la pantalla de bloqueo y una imagen de tu ruta para cualquier app.",
            "Tu ruta en un vídeo: el trazado se dibuja solo a medida que avanza el vídeo.",
            "O en una foto: con tu distancia, tu ritmo y tu tiempo.",
            "También en tu pantalla de inicio: ocho widgets, entre ellos un anillo de objetivo, los pasos por hora y tu última caminata.",
            "Tu día, hora a hora: los pasos de hoy junto a un día habitual.",
            "Objetivo cumplido, día tras día: un calendario marca cada día en que alcanzas tu objetivo de pasos.",
            "Elige tu color: seis colores para las barras, los gráficos y los widgets.",
            "Tu semana de un vistazo: barras diarias, la media y el cambio.",
            "No se sube nada: sin cuenta, sin rastreo.",
        ],
    },
    "guide_link": "Cómo poner un contador de pasos en la pantalla de bloqueo del iPhone",
    "faq": [
        ("¿Hay un contador de pasos gratis para iPhone sin suscripción?", [
            "Pedometer es gratis, sin suscripción y sin cuenta. Muestra tus pasos, la "
            "distancia y los pisos subidos en números y gráficos claros, y los pone como "
            "widgets en la pantalla de bloqueo y la pantalla de inicio. También registra "
            "caminatas, carreras y excursiones con GPS, y tiene una app para el Apple Watch. "
            "Un bote de propinas opcional no desbloquea nada. "
            "[Ver en el App Store](store).",
        ]),
        ("¿Cómo muestro mis pasos en la pantalla de bloqueo del iPhone?", [
            [
                "Instala Pedometer, ábrelo y toca **Conectar** para que pueda leer Apple Salud.",
                "Mantén pulsada la pantalla de bloqueo, toca **Personalizar** y elige la "
                "pantalla de bloqueo.",
                "Toca la zona de widgets bajo la hora, elige **Pedometer** y añade los pasos, "
                "la distancia o los pisos subidos.",
                "Toca **OK**.",
            ],
            "Los widgets de pasos y distancia van dentro de un anillo que se cierra al llegar "
            "a tu objetivo. Otros cuatro widgets también se pueden añadir a la pantalla de "
            "bloqueo: Barras por hora, Sellos, Hora del objetivo y Última caminata. [Guía paso "
            "a paso](guide).",
        ]),
        ("¿Necesito un Apple Watch?", [
            "No. Tu iPhone cuenta tus pasos por sí solo cuando lo llevas encima, y registra "
            "caminatas, carreras y excursiones sin reloj. Si además llevas un Apple Watch, "
            "Pedometer lee Apple Salud, que junta los pasos de los dos sin contarlos dos "
            "veces.",
        ]),
        ("¿Pedometer tiene app para el Apple Watch?", [
            "Sí. Muestra tus pasos de hoy junto a tu objetivo, con la distancia, los pisos "
            "subidos y la energía activa, y tu día hora a hora. Usa los objetivos y el color "
            "que has elegido en tu iPhone. Para registrar una caminata, una carrera o una "
            "excursión en el reloj, desplázate hasta **Registrar** y toca **Caminata**, "
            "**Carrera** o **Senderismo**. Cada una se guarda en Apple Salud y aparece en "
            "**Entrenos** en tu iPhone. Las complicaciones muestran tus pasos, tu distancia "
            "o los pisos subidos en la esfera.",
        ]),
        ("¿Puede registrar caminatas, carreras y excursiones con GPS?", [
            "Sí. Abre **Entrenos** y toca **Caminata**, **Carrera** o **Senderismo**. El "
            "mapa dibuja tu ruta y muestra el tiempo, la distancia, la velocidad o el "
            "ritmo, las calorías, la altitud y el desnivel. Mientras andas, los datos "
            "siguen en la pantalla de bloqueo con un botón de pausa. Cada una se guarda en "
            "Apple Salud con su ruta, y una excursión se guarda como entreno de senderismo. "
            "También puedes compartir una imagen de la actividad o poner tu ruta en una "
            "foto o un vídeo.",
        ]),
        ("¿Cómo pongo mi ruta en una foto o un vídeo?", [
            [
                "En **Entrenos**, abre una caminata, carrera o excursión que tenga ruta.",
                "Toca **Añadir a una foto o un vídeo** y elige una foto o un vídeo.",
                "Arrastra el trazado o los datos para moverlos, pellizca para cambiar su "
                "tamaño y elige un color para el trazado.",
                "Toca **Compartir** para guardar o enviar el resultado.",
            ],
            "También funciona con los entrenos que tu Apple Watch y otras apps guardan en "
            "Apple Salud con su ruta. En un vídeo, el trazado se dibuja solo a medida que "
            "avanza el vídeo. Los datos son tu distancia y tu tiempo, además del ritmo, los "
            "pasos o el desnivel. Toca **Datos** si no quieres mostrarlos. El resultado "
            "muestra el nombre de la app, y puedes quitarlo con una compra única.",
        ]),
        ("¿Pedometer muestra los entrenos de Apple Salud?", [
            "Sí. En **Entrenos** también aparecen las caminatas, carreras y excursiones que "
            "tu Apple Watch y otras apps guardan en Apple Salud. Si Pedometer te lo pide, "
            "toca **Permitir acceso** para que pueda leerlas. Abre una para ver sus datos y "
            "gráficos, y su ruta si la tiene.",
        ]),
        ("¿Puedo importar un archivo GPX?", [
            "Sí. Abre un archivo GPX en Pedometer desde la app Archivos, Mail, AirDrop u "
            "otra app, o toca el botón de importar en la parte superior de **Entrenos**. Si "
            "el archivo tiene horas, elige **Caminata**, **Carrera** o **Senderismo**, "
            "activa **Guardar en Apple Salud** si también lo quieres allí y toca **Añadir a "
            "Entrenos**. Se añade como una actividad pasada. Cualquier archivo GPX se puede "
            "guardar también con **Guardar como ruta**. Un archivo sin horas, o de un "
            "recorrido en bici o en coche, solo se puede guardar como ruta.",
        ]),
        ("¿Puedo seguir una ruta con Pedometer?", [
            "Sí, en el iPhone. Primero guarda un archivo GPX como ruta. En **Entrenos**, toca "
            "**Ruta** debajo de los botones para empezar, elige la ruta y luego toca "
            "**Caminata**, **Carrera** o **Senderismo**. El mapa muestra la ruta mientras "
            "registras. Una etiqueta indica la distancia hasta el inicio, luego la distancia "
            "que te falta cuando ya estás en la ruta, o **Fuera de la ruta** si te sales de "
            "ella.",
        ]),
        ("¿Puede mostrar mi frecuencia cardiaca sin Apple Watch?", [
            "Sí, con iOS 26. Con AirPods Pro 3, Powerbeats Pro 2 o una banda de frecuencia "
            "cardiaca Bluetooth, ves tu frecuencia cardiaca en directo durante una caminata, "
            "una carrera o una excursión.",
        ]),
        ("¿Puedo cambiar mi objetivo diario de pasos?", [
            "Sí. En **Objetivos diarios** fijas un objetivo de pasos, distancia y pisos. "
            "Empiezan en 10.000 pasos, 8 km y 10 pisos. Los anillos de los widgets se cierran "
            "al llegar a tus objetivos.",
        ]),
        ("¿Pedometer es gratis de verdad?", [
            "Sí. Todas las funciones son gratis y no hay suscripción. Las fotos, los vídeos "
            "y las imágenes del mapa que compartes muestran el nombre de la app, y puedes "
            "quitarlo con una compra única en **Ajustes** › **Quitar el nombre de la app**. "
            "En **Ajustes** › **Apoyar a Pedometer** puedes dejar una propina si quieres. "
            "Es opcional y no desbloquea nada.",
        ]),
        ("¿Pedometer sube mis datos de salud?", [
            "No. Todo se cuenta y se guarda en tu iPhone y en tu Apple Watch, y no se sube "
            "nada. Pedometer lee Apple Salud y solo escribe en ella las caminatas, carreras "
            "y excursiones que registras y, si se lo pides, las actividades que importas. "
            "Los archivos GPX se leen en tu iPhone, y las fotos y los vídeos con tu ruta "
            "también se crean en él. Tu ubicación solo se usa mientras registras. Sin "
            "cuenta, sin analíticas, sin rastreo. [Política de privacidad (en "
            "inglés)](privacy).",
        ]),
    ],
    "guide": {
        "slug": "contador-pasos-pantalla-bloqueo",
        "title": "Cómo poner un contador de pasos en la pantalla de bloqueo del iPhone",
        "description": "Paso a paso: añade un widget contador de pasos gratis a la pantalla "
                       "de bloqueo y a la pantalla de inicio del iPhone, con la distancia y "
                       "los pisos al lado. Sin Apple Watch ni suscripción.",
        "lead": "Tu iPhone ya cuenta tus pasos. Pedometer pone esa cifra en la pantalla de "
                "bloqueo, para que la veas cada vez que coges el móvil. Lleva un minuto, y no "
                "necesitas un Apple Watch.",
        "choose": [
            ("Pasos", "En un anillo que se cierra en tu objetivo"),
            ("Distancia", "En un anillo, en km o millas"),
            ("Pisos subidos", "Una figura sube una escalera"),
        ],
        "steps": [
            ("Instala Pedometer",
             "Descarga [Pedometer del App Store](store). Es gratis y no pide cuenta."),
            ("Conecta Apple Salud",
             "Abre Pedometer y toca **Conectar**. Permite leer los pasos, la distancia y los "
             "pisos subidos. Tu iPhone los ha contado siempre, así que tu historial aparece "
             "enseguida."),
            ("Fija tus objetivos",
             "Elige un objetivo diario de pasos, distancia y pisos en **Objetivos diarios**. "
             "Los anillos de los widgets se cierran al alcanzarlos."),
            ("Edita la pantalla de bloqueo",
             "Bloquea el iPhone, actívalo y mantén pulsada la pantalla de bloqueo. Toca "
             "**Personalizar** y elige la pantalla de bloqueo."),
            ("Añade el widget",
             "Toca la zona de widgets bajo la hora. Busca **Pedometer** en la lista y toca "
             "pasos, distancia o pisos subidos. Puedes añadir más de uno. En la misma lista "
             "están Barras por hora, Sellos, Hora del objetivo y Última caminata."),
            ("Toca OK",
             "Tus pasos ya están en la pantalla de bloqueo y se actualizan durante el día."),
            ("Ponlo también en la pantalla de inicio",
             "Mantén pulsada una zona vacía de la pantalla de inicio, toca **Editar** y "
             "luego **Añadir widget**. Busca Pedometer y desliza hasta el widget y el tamaño "
             "que quieras. Hay ocho widgets: Hoy, Anillo, Barras por hora, Sky Line, Nivel, "
             "Sellos, Hora del objetivo y Última caminata. El widget «Hoy» grande añade el día "
             "hora a hora."),
        ],
        "tips": [
            ("Claro, oscuro o solo pasos",
             "Mantén pulsado un widget de la pantalla de inicio y elige **Editar widget** "
             "para ponerlo claro u oscuro. En el widget «Hoy» también puedes dejar solo los "
             "pasos."),
            ("Elige un color",
             "Grafito, azul, verde, naranja, rosa o morado, para las barras de objetivo, los "
             "gráficos y los widgets de la pantalla de inicio."),
            ("¿Sales a caminar?",
             "Abre **Entrenos** y toca **Caminata**, **Carrera** o **Senderismo** para "
             "registrar tu ruta con GPS. Los datos siguen en la pantalla de bloqueo mientras "
             "andas."),
            ("También en tu Apple Watch",
             "Las complicaciones de Pedometer muestran tus pasos, tu distancia o los pisos "
             "subidos en la esfera. Añade una cuando edites la esfera."),
            ("No se sube nada",
             "Pedometer no tiene cuenta. Lee Apple Salud y lo guarda todo en tu iPhone y en "
             "tu Apple Watch."),
        ],
        "updated": "Escrito para Pedometer 1.9 en iOS 26, diciembre de 2026.",
        "cta_title": "Tus pasos, de un vistazo",
        "cta_text": "Un contador de pasos gratis para la pantalla de bloqueo, la de inicio y "
                    "el Apple Watch, con caminatas, carreras y excursiones en el mapa. Sin "
                    "cuenta, sin suscripción.",
    },
}
