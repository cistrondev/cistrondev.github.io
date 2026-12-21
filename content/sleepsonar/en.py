# Sleep Sonar in English. build.py reads the dict L below.
#
# Same keys as content/atlas/en.py: the FAQ only (no guide yet; the app isn't released). English page copy stays in
# APPS. Facts to keep true: microphone on only during a night or a placement check; only short clips are kept
# (3 s before to 2 s after a sound, 40 s in all; a breathing pause 66 s at most), and loud stretches while the phone is
# locked, until the app is next open; the sonar is an 18-20 kHz sweep, above what most adults hear; only network use is
# the App Store for the Sleep Sonar Plus purchase; not a medical device; breathing pauses are informational.

L = {
    "name": "English",
    "path": "",
    "og_locale": "en_US",
    "faq": [
        ("Can my iPhone tell me whether I snore?", [
            "Yes. Put the phone on the nightstand and start the night. Sleep Sonar listens all night and keeps a "
            "short clip of each snore, each bit of sleep talk and each cough, with the time it happened. In the "
            "morning you see how long you snored and can play the clips. Sleep Sonar is coming soon to the App Store.",
        ]),
        ("Is Sleep Sonar free?", [
            "Yes. Sleep Sonar is free and opens the nights of the last seven days. Older nights stay on your "
            "iPhone until you delete them, and Sleep Sonar Plus, a one-time purchase, opens them with their "
            "reports and clips, also the ones you recorded before buying it. There is no subscription.",
        ]),
        ("Does it work if I don't snore?", [
            "Yes. Besides listening, the phone plays a sweep between 18 and 20 kHz, too high for most adults to "
            "hear, and reads its echo from your chest. That shows your breathing rate, how restless you were "
            "and an estimate of how long you slept, whether or not you make a sound.",
        ]),
        ("Does it work with Apple Health?", [
            "Yes, if you want it to. Turn on Save to Apple Health on the home screen and each night is added to "
            "the Health app on your iPhone: the time in bed, the sleep estimate as time asleep and awake, and your "
            "breathing rate minute by minute. Older nights can be added one at a time from their report. The app "
            "never reads anything from Health.",
        ]),
        ("Does it record me all night?", [
            "It listens all night and keeps only short clips: each sound it recognises, with some of what came "
            "before and after it (40 seconds at most), and each breathing pause (66 seconds at most). "
            "Everything else is analysed and discarded as it happens. While the phone is locked or another app "
            "is open, iOS doesn't let the app recognise sounds, so it keeps the loud stretches until you next "
            "open it, saves a clip of each sound it recognises in them and deletes the stretches. There is no "
            "account and nothing is uploaded.",
        ]),
        ("Can I hear the sonar? Can my dog?", [
            "Most adults can't hear it: it sits between 18 and 20 kHz. Children and some young adults may. Some "
            "dogs and cats can, so if a pet reacts, turn the sonar off on the home screen. The sound detection "
            "keeps working without it.",
        ]),
        ("Where should the phone go?", [
            "On the nightstand on your side of the bed, an arm's length from your chest (30 to 70 cm), about "
            "mattress height and plugged in. Lay it face up with the bottom edge toward you, or stand it "
            "upright in a stand, vertical with the screen toward you. Not sideways: on its side the sonar finds "
            "your breathing far less often. The placement check tells you, usually within 30 seconds, whether "
            "it can find your breathing.",
        ]),
        ("Does it detect sleep apnea?", [
            "No. Sleep Sonar is not a medical device. It can show stretches of more than ten seconds without a "
            "breath while you lie still, for your information, but it cannot diagnose sleep apnea or anything "
            "else. If you see many pauses on most nights, or someone has noticed you stop breathing in your "
            "sleep, talk to a doctor.",
        ]),
        ("Does Sleep Sonar upload anything?", [
            "No. Its only connection is the App Store, for the optional Sleep Sonar Plus purchase. The sonar, "
            "the sound recognition and every report run on your iPhone, and deleting the app deletes what it "
            "saved on the phone. An earlier backup keeps its copy. [Privacy policy](privacy).",
        ]),
    ],
}
