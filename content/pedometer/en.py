# Pedometer in English. build.py reads the dict L below.
#
# Same keys as content/unfollowers/en.py. English page copy stays in APPS; this
# file adds the FAQ and the guide (a step counter on the Lock Screen).
#
# Copy rules: plain sentences, one idea each. Button names are the app's own
# (Pedometer Shared/Localizable.xcstrings) or Apple's, written in **bold**.
# Never name a rival. Facts to keep true: free, no subscription; the tip jar is
# optional and unlocks nothing; reads Apple Health and writes only the walks,
# runs and hikes you record (iPhone or Apple Watch), and imported activities
# only when asked; location only while recording; live heart rate needs iOS 26
# and AirPods Pro 3, Powerbeats Pro 2 or a Bluetooth strap; goals start at
# 10,000 steps, 8 km or 5 miles, 10 flights. Don't say "no ads": the app shows
# a card for LifeTrends. 1.9: only a GPX file with times (on foot) can be added
# to Workouts, any can be saved as a route; following a route is on the iPhone
# only: the map shows the route, the label the distance to the start, then the
# distance left once on it, or Off route. Never call it navigation or
# directions. The import button in Workouts is an icon (no visible label).
# 1.10: Add to Photo or Video is on the summary of anything with a route; another
# app's route is there only if that app saves it to Apple Health. The app's name is
# on every photo, video and map picture people share, until the one-time purchase in
# Settings, Remove the app's name (no price here, it differs by country). The color
# is the outline's only.

L = {
    "name": "English",
    "path": "",
    "og_locale": "en_US",
    "ui": {
        "summary": "Lock Screen widgets",
    },
    "guide_link": "How to put a step counter on your iPhone Lock Screen",
    "faq": [
        ("What is a free step counter app for iPhone without a subscription?", [
            "Pedometer is free, with no subscription and no account. It shows your steps, "
            "distance and flights climbed as plain numbers and charts, and puts them on "
            "your Lock Screen and Home Screen as widgets. It also records walks, runs and "
            "hikes with GPS, and it has an Apple Watch app. An optional tip jar unlocks "
            "nothing. [See it on the App Store](store).",
        ]),
        ("How do I show my step count on the iPhone Lock Screen?", [
            [
                "Install Pedometer, open it and tap **Connect** to let it read Apple Health.",
                "Touch and hold the Lock Screen, tap **Customize**, then choose the Lock "
                "Screen.",
                "Tap the widget area under the clock, choose **Pedometer**, and add Steps, "
                "Distance or Flights climbed.",
                "Tap **Done**.",
            ],
            "The steps and distance widgets sit in a ring that closes at your goal. Four "
            "more widgets fit the Lock Screen too: Hour Bars, Stamps, Goal Time and Last "
            "Walk. [Step-by-step guide](guide).",
        ]),
        ("Do I need an Apple Watch?", [
            "No. Your iPhone counts your steps on its own when you carry it, and it records "
            "walks, runs and hikes without a watch. If you also wear an Apple Watch, "
            "Pedometer reads Apple Health, which combines the steps from both without "
            "counting them twice.",
        ]),
        ("Does Pedometer have an Apple Watch app?", [
            "Yes. It shows today's steps against your goal, with distance, flights climbed "
            "and active energy, and your day hour by hour. It uses the goals and color you "
            "set on your iPhone. To record a walk, run or hike on the watch, scroll to "
            "**Record** and tap **Walk**, **Run** or **Hike**. Each one is saved to Apple "
            "Health and shows in **Workouts** on your iPhone. Complications put your steps, "
            "distance or flights climbed on the watch face.",
        ]),
        ("Can it record walks, runs and hikes with GPS?", [
            "Yes. Open **Workouts** and tap **Walk**, **Run** or **Hike**. The map draws "
            "your route and shows time, distance, speed or pace, calories, elevation and "
            "climb. While you go, the numbers stay on the Lock Screen with a pause button. "
            "Each one is saved to Apple Health with its route, and a hike is saved as a "
            "hiking workout. You can also share a picture of each one, or put your route on "
            "a photo or video.",
        ]),
        ("How do I put my route on a photo or video?", [
            [
                "In **Workouts**, open a walk, run or hike that has a route.",
                "Tap **Add to Photo or Video** and choose a photo or video.",
                "Drag the outline or the numbers to move them, pinch to change their size, "
                "and pick a color for the outline.",
                "Tap **Share** to save or send the result.",
            ],
            "This also works with workouts that your Apple Watch and other apps save to "
            "Apple Health with their route. On a video, the outline draws itself as the "
            "video plays. The numbers are your distance and time, with your pace, steps or "
            "climb. Tap **Stats** to leave them off. The result shows the app's name, and a "
            "one-time purchase removes it.",
        ]),
        ("Does Pedometer show workouts from Apple Health?", [
            "Yes. **Workouts** also lists the walks, runs and hikes that your Apple Watch and "
            "other apps save in Apple Health. If Pedometer asks, tap **Allow Access** to let "
            "it read them. Open one for its numbers and charts, and its route when it has "
            "one.",
        ]),
        ("Can I import a GPX file?", [
            "Yes. Open a GPX file in Pedometer from Files, Mail, AirDrop or another app, or "
            "tap the import button at the top of **Workouts**. If the file has times, "
            "choose **Walk**, **Run** or **Hike**, turn on **Save to Apple Health** if you "
            "want it there too, and tap **Add to Workouts**. It is added as a past activity. "
            "Any GPX file can also be saved with **Save as Route**. A file without times, or "
            "one from a ride or a drive, can be saved as a route only.",
        ]),
        ("Can I follow a route with Pedometer?", [
            "Yes, on your iPhone. First save a GPX file as a route. In **Workouts**, tap "
            "**Route** under the start buttons, choose the route, then tap **Walk**, **Run** "
            "or **Hike**. The map shows the route while you record. A label shows the "
            "distance to the start, then the distance left once you are on the route, or "
            "**Off route** if you leave it.",
        ]),
        ("Can it show my heart rate without an Apple Watch?", [
            "Yes, on iOS 26. With AirPods Pro 3, Powerbeats Pro 2 or a Bluetooth heart rate "
            "strap, your heart rate shows live during a walk, run or hike.",
        ]),
        ("Can I change my daily step goal?", [
            "Yes. Set a daily goal for steps, distance and flights climbed. They start at "
            "10,000 steps, 8 km or 5 miles, and 10 flights. The widgets close their rings at "
            "your goals.",
        ]),
        ("Can I see my step history and records?", [
            "Yes. History shows one chart per number for the last week, month or year, with "
            "the daily average and the change from the period before. Records show your "
            "totals for every month and year, and your best day, week and month for steps, "
            "flights climbed and walking speed.",
        ]),
        ("Is Pedometer really free?", [
            "Yes. Every feature is free and there is no subscription. Photos, videos and "
            "map pictures you share show the app's name, and a one-time purchase under "
            "**Settings** › **Remove the app's name** takes it off. Under **Settings** › "
            "**Support Pedometer** you can leave a tip if you like. Tips are optional and "
            "unlock nothing.",
        ]),
        ("Does Pedometer upload my health data?", [
            "No. Everything is counted and stored on your iPhone and Apple Watch, and "
            "nothing is uploaded. Pedometer reads Apple Health and writes to it only the "
            "walks, runs and hikes you record, and the activities you import when you ask "
            "it to. GPX files are read on your iPhone, and photos and videos with your "
            "route are made there. Your location is used only while you record. There is no "
            "account, no analytics and no tracking. [Privacy policy](privacy).",
        ]),
    ],
    "guide": {
        "slug": "step-counter-lock-screen",
        "title": "How to put a step counter on your iPhone Lock Screen",
        "description": "Step by step: add a free step counter widget to your iPhone Lock "
                       "Screen and Home Screen, with distance and flights climbed beside "
                       "it. No Apple Watch or subscription needed.",
        "lead": "Your iPhone already counts your steps. Pedometer puts that count on your "
                "Lock Screen, so you see it every time you pick up the phone. It takes about "
                "a minute, and you need no Apple Watch.",
        "choose": [
            ("Steps", "In a ring that closes at your goal"),
            ("Distance", "In a ring, in km or miles"),
            ("Flights climbed", "A figure climbs a staircase"),
        ],
        "steps": [
            ("Install Pedometer",
             "Download [Pedometer from the App Store](store). It is free, with no account."),
            ("Connect Apple Health",
             "Open Pedometer and tap **Connect**. Allow it to read steps, distance and "
             "flights climbed. Your iPhone has been counting these all along, so your "
             "history appears right away."),
            ("Set your goals",
             "Choose a daily goal for steps, distance and flights climbed under **Daily "
             "goals**. The widget rings close when you reach them."),
            ("Edit the Lock Screen",
             "Lock your iPhone, wake it, then touch and hold the Lock Screen. Tap "
             "**Customize** and choose the Lock Screen."),
            ("Add the widget",
             "Tap the widget area under the clock. Find **Pedometer** in the list and tap "
             "Steps, Distance or Flights climbed. You can add more than one. Hour Bars, "
             "Stamps, Goal Time and Last Walk are in the same list."),
            ("Tap Done",
             "Your step count is now on the Lock Screen and updates through the day."),
            ("Add it to the Home Screen too",
             "Touch and hold an empty part of the Home Screen, tap **Edit**, then **Add "
             "Widget**. Search for Pedometer and swipe to the widget and size you want. There "
             "are eight widgets: Today, Ring, Hour Bars, Sky Line, Level, Stamps, Goal Time "
             "and Last Walk. The large Today widget adds the day hour by hour."),
        ],
        "tips": [
            ("Light, dark or steps only",
             "Touch and hold a Home Screen widget and choose **Edit Widget** to make it "
             "light or dark. The Today widget can also show the steps alone."),
            ("Pick a color",
             "Graphite, blue, green, orange, pink or purple, for the goal bars, the charts "
             "and the Home Screen widgets."),
            ("Going for a walk?",
             "Open **Workouts** and tap **Walk**, **Run** or **Hike** to record your route "
             "with GPS. The numbers stay on the Lock Screen while you go."),
            ("On your Apple Watch too",
             "Pedometer's complications put your steps, distance or flights climbed on the "
             "watch face. Add one when you edit the face."),
            ("Nothing is uploaded",
             "Pedometer has no account. It reads Apple Health and keeps everything on your "
             "iPhone and Apple Watch."),
        ],
        "updated": "Written for Pedometer 1.9 on iOS 26, December 2026.",
        "cta_title": "Your steps, at a glance",
        "cta_text": "A free step counter for your Lock Screen, Home Screen and Apple Watch, "
                    "with walks, runs and hikes on a map. No account, no subscription.",
    },
}
