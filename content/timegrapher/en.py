# Timegrapher in English. build.py reads the dict L below.
#
# Same keys as content/unfollowers/en.py. English page copy stays in APPS; this
# file adds the FAQ and the guide (how to check a watch's accuracy).
#
# Copy rules: plain sentences, one idea each. Button names are the app's own
# (Timegrapher/Localizable.xcstrings) and are written in **bold**. Never name a
# rival app. Facts to keep true: the first watch is free and Pro is a one-time
# purchase; audio is analysed live and never recorded; beat rate is detected
# from 18,000 to 36,000 bph; a measurement stops by itself at 0:30. The verdict
# bands are the app's own (Timegrapher's verdict code): rate under 5 s/d is the
# chronometer range, under 15 acceptable, 30+ needs regulation; beat error
# under 0.3 ms well in beat, 0.8-1.5 adjustment recommended; amplitude 250-315
# healthy, under 220 low, under 200 very low, over 315 risk of knocking.
# Quartz watches with hands (2.10) are measured only from two dial photos a
# week or two apart, less than three weeks, with the result in seconds per
# month; two weeks is precise to under a second a month; they need a seconds
# hand. Digital displays (2.12): Type Quartz, then Display Digital (watch form
# or the Rate from photos screen); the app reads the time from each photo on
# the iPhone and the user checks or corrects the digits (Read again reads the
# zoomed-in area); the display must show the seconds; photos a week or more
# apart, weeks or months are fine. For any quartz watch, a result from photos
# less than a day apart is shown but not saved.
# Clock tab (2.14): its dial shows the day, date, month and moon phase; under
# the time it says how many days have passed since the last full or new moon.
# The "Date and moon phase" card on the same tab (it is not the Guide tab)
# gives today's steps: the date first, because on some watches the date also
# moves the moon; then the moon to full or new, whichever came last, and one
# step forward for each day since; no date changes between about 8 PM and 4 AM.
# The app is in English, German, Spanish, French, Brazilian Portuguese,
# Japanese, Simplified Chinese and Traditional Chinese (2.14); the site has no
# Chinese pages.
# Wear log (2.15): swipe left on a watch in the collection and tap Wore Today
# (Not Today undoes it); tap a day in the Calendar tab to set that day's
# watches. The calendar shows the watch worn each day; Days worn counts the
# days per watch and the days with no watch for Month, Year or All time,
# counted from the first day logged. Swiping left no longer deletes: open the
# watch, tap Edit, then Delete Watch at the bottom; the days it was worn stay
# in the calendar under its name.

L = {
    "name": "English",
    "path": "",
    "og_locale": "en_US",
    "ui": {
        "summary": "At a glance",
    },
    "guide_link": "How to check your mechanical watch's accuracy with an iPhone",
    "faq": [
        ("Can an iPhone measure how accurate my mechanical watch is?", [
            "Yes. Timegrapher listens to the watch through the iPhone's own microphone and "
            "works like a watchmaker's timing machine. In about 30 seconds it shows the rate "
            "(seconds gained or lost per day), the amplitude (how far the balance wheel "
            "swings) and the beat error (the difference between tick and tock).",
            "It works with automatic and hand-wound watches. The first watch is free, and "
            "there is no subscription. [See it on the App Store](store).",
        ]),
        ("How do I measure my watch with Timegrapher?", [
            [
                "Wind the watch and go somewhere quiet.",
                "Tap **Add watch** and enter the movement and its lift angle, if you know it.",
                "Tap **Measure** and rest the bottom edge of the iPhone firmly on the watch, "
                "ideally on the glass.",
                "Keep still. The measurement stops by itself at 0:30 and shows the rate, "
                "amplitude, beat error and a verdict.",
            ],
            "[Step-by-step guide](guide).",
        ]),
        ("What are good values for rate, amplitude and beat error?", [
            "These are the bands Timegrapher uses for its verdict:",
            [
                "**Rate:** within ±5 seconds a day is chronometer territory. Up to ±15 is "
                "fine for daily wear. From ±30 the watch needs regulating.",
                "**Amplitude:** 250° to 315° is healthy for a wound watch lying dial up. "
                "Below 220° a service is due soon, and below 200° the oil has probably "
                "dried. Above 315° the balance risks knocking.",
                "**Beat error:** under 0.3 ms is well in beat. From 0.8 ms an adjustment is "
                "worth it, and above 1.5 ms the watch is noticeably out of beat.",
            ],
            "Rates differ between positions, so note whether the watch was dial up, dial "
            "down or crown down. **Measure in positions** takes each one in turn.",
        ]),
        ("How do I know if my watch is magnetized?", [
            "A magnetized hairspring is the most common reason a mechanical watch suddenly "
            "gains time, often minutes a day. Timegrapher checks with the iPhone's "
            "magnetometer: tap **Check magnetism**, measure the background field, then hold "
            "the watch against the back of the iPhone. The difference is the answer.",
            "Take off any magnetic case, wallet or mount first. Every check is saved, so a "
            "check before and after demagnetizing shows whether it worked.",
        ]),
        ("What lift angle should I use?", [
            "The lift angle is a property of the movement, and Timegrapher uses it to work "
            "out the amplitude. Many Swiss movements use 52°, but plenty use other values, "
            "so look up your calibre. A wrong lift angle is the usual reason a phone app "
            "shows the wrong amplitude. The rate and beat error do not depend on it. "
            "In Timegrapher you can set it to a tenth of a degree.",
        ]),
        ("How accurate is a phone timegrapher compared to a bench machine?", [
            "Timegrapher times each tick to a fraction of a millisecond and fits thousands of "
            "them against the iPhone's clock, the same principle a bench machine uses. A "
            "quiet room and firm contact give the best readings. Bluetooth headphones "
            "compress the sound, so disconnect them and let the iPhone's own microphone "
            "listen.",
            "Treat the results as a guide. For a decision about a service, a bench machine "
            "and a watchmaker's judgement come first.",
        ]),
        ("Can I check how my watch runs on the wrist over a whole day?", [
            "Yes. **Rate from photos** compares two photos of the dial taken a day apart. "
            "Each photo records the exact time it was taken, so the position of the seconds "
            "hand shows how much the watch gained or lost while you wore it.",
        ]),
        ("Does it work with quartz and digital watches?", [
            "Yes, with photos. A quartz watch keeps time with a crystal and moves its "
            "seconds hand once a second, so there is no balance wheel for the microphone "
            "to listen to. When you add the watch, set its **Type** to **Quartz**. Then use "
            "**Rate from photos** on the watch's page: photograph the dial, and again a "
            "week or two later. Timegrapher shows how many seconds a month the watch "
            "gains or loses.",
            "Photos two weeks apart are precise to under a second a month. Keep them less "
            "than three weeks apart, because a seconds hand can't show a whole minute of "
            "drift. A watch with hands needs a seconds hand.",
            "A digital watch works too, if its display shows the seconds. Set its "
            "**Display** to **Digital** as well. On your iPhone, Timegrapher reads the "
            "time from each photo. Check the digits against the photo and correct any "
            "that are wrong, or zoom in on the time and tap **Read again**. The display "
            "shows the whole time, so the photos can be weeks or even months apart. The "
            "longer you wait, the more precise the result. For any quartz watch, a "
            "result from photos less than a day apart is shown but not saved.",
        ]),
        ("How do I set my watch's date and moon phase with Timegrapher?", [
            "Open the **Clock** tab. Its dial shows the day, date, month and moon "
            "phase along with the exact time. Below the dial, Timegrapher shows how "
            "many days have passed since the last full or new moon.",
            "The **Date and moon phase** section on the same tab gives the steps for "
            "today. Set the date first, because on some watches the date also moves "
            "the moon. Then set the moon to full or new, whichever came last, and "
            "advance it one step for each day since. Don't change the date between "
            "about 8 PM and 4 AM, when the date mechanism is turning.",
        ]),
        ("Can I keep track of which watch I wear each day?", [
            "Yes. In your collection, swipe left on a watch and tap **Wore Today**. To "
            "log another day, open the **Calendar** tab and tap that day. The calendar "
            "shows the watch you wore each day. Below it, **Days worn** counts the days "
            "you wore each watch and the days with no watch, for the month, the year or "
            "all time. Counting starts on the first day you log.",
            "Swiping left no longer deletes a watch. To delete one, open it, tap **Edit** "
            "and tap **Delete Watch** at the bottom. The days you wore it stay in the "
            "calendar.",
        ]),
        ("Is Timegrapher free?", [
            "Your first watch is free for good, with every measurement. **Timegrapher Pro** "
            "is a one-time purchase that removes the limit on watches. There is no "
            "subscription, and purchases restore on any device with the same Apple Account.",
        ]),
        ("Does Timegrapher record my audio?", [
            "No. The sound is analysed live and never recorded, saved or uploaded. Your "
            "collection stays on your iPhone. The optional price check searches Chrono24 for "
            "your watch's reference, and **Identify from Photo** sends that one photo to "
            "Apple's Private Cloud Compute only when you tap it. [Privacy policy](privacy).",
        ]),
        ("Which languages is Timegrapher in?", [
            "Timegrapher is in English, German, Spanish, French, Brazilian Portuguese, "
            "Japanese, Simplified Chinese and Traditional Chinese.",
        ]),
    ],
    "guide": {
        "slug": "check-watch-accuracy",
        "title": "How to check your mechanical watch's accuracy with an iPhone",
        "description": "Step by step: measure your automatic or hand-wound watch's rate, "
                       "amplitude and beat error with your iPhone's microphone, read the "
                       "results, and check it for magnetism.",
        "lead": "A timing machine tells you how fast or slow a mechanical watch runs and how "
                "healthy its movement is. Timegrapher turns your iPhone into one, using the "
                "microphone. A quiet room and firm contact give the steadiest reading.",
        "choose": [
            ("Rate", "Seconds gained or lost per day"),
            ("Amplitude", "How far the balance swings"),
            ("Beat error", "Tick against tock, in ms"),
        ],
        "steps": [
            ("Install Timegrapher",
             "Download [Timegrapher from the App Store](store). Your first watch is free. "
             "Allow microphone access when it asks."),
            ("Wind the watch",
             "Give a hand-wound watch a full wind, or wear an automatic for a while first. "
             "Amplitude is lower on a watch that is nearly run down."),
            ("Add the watch",
             "Tap **Add watch** and enter the brand, reference and movement. Set the **Lift "
             "angle** for your calibre, because the amplitude depends on it. **Identify from "
             "Photo** can suggest the brand and model."),
            ("Find a quiet spot",
             "A fridge hum or traffic costs accuracy. Take off Bluetooth headphones so the "
             "iPhone's own microphone listens."),
            ("Measure",
             "Tap **Measure** and rest the bottom edge of the iPhone firmly on the watch, "
             "ideally on the glass. Direct contact carries the ticks far better than air. "
             "The measurement stops by itself at 0:30."),
            ("Read the result",
             "You get the rate in seconds per day, the amplitude in degrees, the beat error in "
             "milliseconds and the beat rate, with a verdict from Excellent to Service needed "
             "and the reasons for it. The **Guide** tab explains each number."),
            ("Try other positions",
             "Rates change with position. **Measure in positions** takes the watch dial up, "
             "dial down and on its edge, and shows the spread between them."),
            ("Check for magnetism",
             "If the watch suddenly gains a lot of time, tap **Check magnetism**. It uses the "
             "iPhone's magnetometer and tells you whether the watch needs demagnetizing."),
        ],
        "tips": [
            ("Watch it over time",
             "Every reading is saved and charted, so a movement that slowly drifts shows up "
             "before it stops."),
            ("A day on the wrist",
             "**Rate from photos** compares two dial photos taken a day apart and shows how "
             "the watch ran while you wore it. For a quartz watch, take the photos a week "
             "or two apart. For a digital watch, leave a week or more between the photos. "
             "Timegrapher reads the time from each one."),
            ("Set the time, date and moon",
             "The **Clock** tab shows the exact time, with countdown tones before each "
             "minute. Its dial also shows the day, date, month and moon phase, and its "
             "**Date and moon phase** section explains how to set them on your watch."),
            ("Log what you wear",
             "Swipe left on a watch and tap **Wore Today**. The **Calendar** tab shows the "
             "watch you wore each day and how many days you wore each one."),
            ("What it's worth",
             "The price check gets current Chrono24 asking prices for your exact reference "
             "and keeps the median."),
            ("Pay once",
             "The first watch is free. Timegrapher Pro adds unlimited watches for one "
             "payment, with no subscription."),
        ],
        "updated": "Written for Timegrapher 2.15, November 2026.",
        "cta_title": "Time your watch tonight",
        "cta_text": "Rate, amplitude and beat error in 30 seconds, with the iPhone you "
                    "already have. First watch free, no subscription.",
    },
}
