#!/usr/bin/env python3
"""Builds the static site from the APPS list below and content/privacy/*.md.

    python3 build.py

Writes index.html, privacy/index.html, and <slug>/index.html plus
<slug>/privacy/index.html for every app (and <slug>/<language>/privacy/ where
content/privacy/<slug>.<language>.md holds a translation). The output is plain HTML with
relative links, so it works on GitHub Pages at a user site
(name.github.io) or a project site (name.github.io/repo) alike.
No dependencies beyond the Python standard library.
"""
import decimal
import hashlib
import html
import json
import pathlib
import re
import runpy
import datetime

ROOT = pathlib.Path(__file__).resolve().parent
BRAND = "Cistron"                 # header wordmark and page titles
SITE_URL = "https://cistrondev.github.io/"   # canonical address; also used by sitemap.xml
COMPANY = "Cistron Development"   # copyright line
# Contact address. Leave empty to hide the Contact links and every policy's
# "## Contact" section; set it and rebuild to bring them back.
EMAIL = "cistron.support@icloud.com"
# Google Search Console ownership check (URL-prefix property for
# https://cistrondev.github.io/). Leave in place or verification lapses.
GOOGLE_SITE_VERIFICATION = "0HO-cftcZWuRyvlFjb1OlFsgFgWXaGyS6AsLK70I34Q"
# Proves to Toolradar (a software directory) that this site is ours, so the
# company profile can list the apps. Empty removes the tag.
TOOLRADAR_VERIFICATION = "toolradar-verify-rOrqezKzteNECKs2sFwvBf"
YEAR = 2026
SHOT_W, SHOT_H = 642, 1389  # screenshots are 1284×2778 exports at half size
WIDE_W, WIDE_H = 1311, 603  # a game played in landscape ("wide": True): 2622×1206 exports at half size
# Star ratings come from content/ratings.json, which `python3 ratings.py`
# fills from every App Store country. A live app shows its stars on its pages
# and home tile once its average, rounded to one decimal as the App Store
# shows it, is at least MIN_RATING. Run ratings.py, then this script, to
# refresh them.
MIN_RATING = 4.6

# Screenshots live at assets/img/<slug>/01.webp, 02.webp, … in the order of
# `shots`; each entry is that image's alt text. `tile` picks which three
# appear on the home page.
#
# Optional: `stats` is a list of (figure, caption) pairs, and `reviews` a list
# of excerpts from real reviews — quote them word for word (trim with "…",
# never reword) and attribute by where they were posted, not by reviewer name.
# `stars` is optional: leave it out for sources without ratings, like Reddit.
#
# `dark_shots: True` means a dark-mode set exists at assets/img/<slug>/dark/
# (same numbering); the gallery then gets a Light/Dark switch.
#
# `duo` adds an "iPhone Duo" showcase under the gallery: a subtitle and up to
# three phones, each (pose, image, label, caption, alt). pose is "cover" (the
# folded cover screen, 699×1017), "tent" (standing half open, hinge up: the cover
# screen in landscape, 1017×699), "book" (half open) or "flat" (open); the last
# two take a 1427×1004 inner-screen image. Images live at
# assets/img/<slug>/duo/<image>-light.webp, plus <image>-dark.webp when the app
# has `dark_shots`.
#
# Optional `access`: (eyebrow, heading, paragraph), a panel under `why` for
# an accessibility message. An email address in the paragraph becomes a link.
#
# Optional `why`: (heading, paragraph) on how the app differs from its
# competitors. Keep every claim true for this app and never name a rival.
#
# `live: False` is for an app that is not on the App Store yet: its pages say
# "Coming soon" where the App Store buttons and the price would be. On release
# day, remove the line and fill in `pricing`.
#
# `languages` lists the languages the app's page exists in, English first.
# Each has a file content/<slug>/<code>.py (see content/unfollowers/en.py):
# the page copy, an FAQ and a how-to guide. Every language version links to
# all the others with hreflang tags, and English is the x-default.
APPS = [
    {
        "slug": "aloud",
        "name": "Aloud",
        "store_name": "Aloud — Text to Speech Reader",
        "id": "6795773116",
        "tagline": "Anything you can read, read aloud.",
        "pricing": "Free to try · One-time unlock",
        "intro": (
            "Share an article, open a PDF, scan a page, or paste any text.",
            "Aloud reads it to you in a natural voice generated on your iPhone, "
            "sentence by sentence, and always keeps your place.",
        ),
        "features": [
            ("Natural voices, on device",
             "Ten voices for English, one for Chinese and four that read thirty more languages. No "
             "server does the talking, so Aloud keeps reading in airplane mode."),
            ("Articles, PDFs, books",
             "Share from any browser, open PDFs and EPUB books from Files, scan "
             "printed pages with the camera, or paste your own text."),
            ("Read along",
             "The sentence being spoken is lit. Hold the margin rail to scrub "
             "through the whole document."),
            ("Faster, if you like",
             "From 0.5× to 3× without the chipmunk voice, with pauses trimmed at "
             "every full stop if you want them."),
            ("With the screen locked",
             "Keeps reading with the screen locked, with lock-screen and AirPods "
             "controls and a sleep timer that fades out."),
            ("On every device",
             "Optional iCloud sync keeps your shelf as plain text files in your "
             "own iCloud Drive."),
        ],
        "privacy_title": "Your documents stay with you.",
        "privacy": [
            "Speech is generated on your iPhone. Your documents are never uploaded to be spoken.",
            "Voices download once from a public host. Articles you share are "
            "fetched from their own website, as a browser would.",
            "No account, no analytics, no ads, no tracking.",
        ],
        "network": (
            "Downloads each voice once from Hugging Face, and fetches articles you "
            "share from their own websites. Optional iCloud sync keeps your shelf in your "
            "own iCloud Drive. Nothing else is uploaded."
        ),
        "note": "",
        "reviews": [
            {"stars": 5, "source": "App Store review, United States",
             "quote": "I use this daily to listen to the Economist and New Yorker… "
                      "it sounds super natural and it just works"},
            {"source": "Review on Reddit",
             "quote": "Holy moly, that UI is beautiful. One of the most beautiful "
                      "apps I’ve seen!"},
            {"stars": 5, "source": "App Store review, Hong Kong (translated from Chinese)",
             "quote": "So rare to find! Now that it supports Simplified Chinese, "
                      "it’s just so convenient. Awesome!"},
        ],
        "tile": [1, 2, 6],
        "dark_shots": True,
        "platform": "iPhone and iPad · iOS 17 or later",
        # A short film under the intro; English only (its words are English), the language pages set None.
        "video": {
            "src": "assets/video/aloud-promo.mp4",
            "poster": "assets/img/aloud/promo-poster.webp",
            "title": "Aloud in 22 seconds",
            "label": "A 22-second film: 'Anything you can read, read aloud' lighting up word by word, an article "
                     "shared to Aloud and read sentence by sentence, the speed dial going to 2×, books, two "
                     "languages and the voices, and the line 'No subscription. No ads. No tracking.'",
        },
        "languages": ["en", "de", "es", "fr", "it", "pt-BR", "zh-Hans"],
        "category": "ProductivityApplication",   # schema.org applicationCategory
        "duo": {
            "sub": "The cover screen is a player, and the open phone shows two pages.",
            "items": [
                ("cover", "cover", "Folded", "The voice keeps going on the cover screen.",
                 "Aloud on the iPhone Duo's cover screen: the voice keeps reading, with play controls."),
                ("book", "spread", "Half open", "Two facing pages, at any angle.",
                 "Aloud on the half-open iPhone Duo: two facing pages."),
                ("flat", "spread", "Open", "With a translation on, the original and the translation sit side by side.",
                 "Aloud on the open iPhone Duo: the Spanish original on the left page, the English "
                 "translation on the right, row for row."),
            ],
        },
        "why": (
            "No servers and no subscription.",
            "Many popular text-to-speech apps make their voices on their own "
            "servers, so the articles and documents you listen to are uploaded "
            "there first, and their premium plans can cost $139 a year, or $29 a "
            "month (nearly $350 a year). Aloud makes every voice right on your "
            "iPhone, so what you read is never sent anywhere to be spoken. There "
            "is no subscription either: one optional purchase removes the limit for good.",
        ),
        "access": (
            "Accessibility",
            "Trusted by the blind community.",
            "Many blind and low-vision readers listen with Aloud. If you are blind or "
            "low-vision and would like the full app for free, just email us at "
            "cistron.support@icloud.com.",
        ),
        "shots": [
            "Anything you can read, it reads to you. Articles, PDFs and notes, read in a natural voice, sentence by sentence.",
            "Get through the reading list. Listen on the commute, on a walk or while doing the dishes.",
            "Reads offline, even on a flight. The voice downloads once. After that, Aloud reads without an internet connection.",
            "No subscription, ads or tracking. There is no account and nothing renews, and nothing you read is collected.",
            "Natural voices for over 30 languages. Ten voices for English and four that read thirty more languages, all made on your iPhone.",
            "Reader mode: read it your way. Reader mode hides the player so you can read the page yourself, in the font and size you like.",
            "Listen at up to 3× speed. From 0.5× to 3×, with the silence between sentences trimmed if you like. A 30-minute article fits a 15-minute walk.",
            "Your shelf, on every device. Turn on iCloud sync and your shelf follows you. Each piece is also saved in iCloud Drive as a plain text file.",
            "Read it in your language. Translate any piece on your iPhone and see each sentence beside its translation. Aloud can read either language aloud.",
        ],
    },
    {
        "slug": "lifetrends",
        "name": "LifeTrends",
        "store_name": "LifeTrends: Health Insights",
        "id": "6787547184",
        "tagline": "The patterns hiding in your health data.",
        "pricing": "Free",
        "intro": (
            "You walk more on weekends. You sleep less on Sunday nights.",
            "LifeTrends reads the Apple Health history already on your iPhone, "
            "tells you in plain English what is in it, and shows the "
            "numbers behind every claim.",
        ),
        "features": [
            ("Only patterns that hold up",
             "A pattern only appears when it is large enough to matter and "
             "unlikely to be chance. When the evidence is thin, you see nothing."),
            ("Weekdays, seasons, body clock",
             "Weekday against weekend, month by month across your whole history, "
             "and your daily rhythm hour by hour."),
            ("Trips and places",
             "Worked out from the dates and locations of your photos and matched "
             "against cities built into the app. LifeTrends never looks at the pictures."),
            ("Every number, charted",
             "Each metric over your entire history, plus the correlations between "
             "them that hold up."),
            ("The whole story",
             "Tap any finding for the gap, the sample sizes, and whether it still "
             "holds this year."),
            ("No score or streaks",
             "There is no readiness number, no coaching voice and no advice you did "
             "not ask for."),
        ],
        "privacy_title": "Your health data never leaves your iPhone.",
        "privacy": [
            "Health data is read, analyzed and kept on your iPhone, and never uploaded.",
            "From Photos it reads only dates and locations, never the images.",
            "No account, no analytics, no ads, no tracking.",
        ],
        "network": (
            "Health data never leaves. If you tap Current Location outside the "
            "built-in city list, one approximate position goes to Apple to name the "
            "city, and the App Store loads the prices of the optional tips."
        ),
        "note": "LifeTrends is not a medical device and does not give medical advice.",
        "tile": [1, 2, 4],
        # A short film under the intro (assets/video/<file>.mp4 + a poster): plays on tap, never on its own.
        "video": {
            "src": "assets/video/lifetrends-promo.mp4",
            "poster": "assets/img/lifetrends/promo-poster.webp",
            "title": "LifeTrends in 20 seconds",
            "label": "A 20-second film: neurons seen through a microscope eyepiece and the line 'Your life has "
                     "patterns.', trend cards such as 'You walk more on weekends', a scatter plot linking more "
                     "active days to lower blood pressure, and the line 'Nothing is ever uploaded.'",
        },
        "languages": ["en"],
        "category": "HealthApplication",   # schema.org applicationCategory
        "shots": [
            "Your life has patterns: LifeTrends finds them in your health data.",
            "It knows where you were: see the cities where you move more.",
            "It reads your body clock: jet lag, measured in your own sleep.",
            "Trends by season: month by month, across your whole history.",
            "Tap a finding for details: the gap, the sample size, and whether it still holds.",
            "Every number, over time: each metric you track, charted.",
            "How your numbers relate: correlations, shown only when significant.",
            "How it decides: a significance test decides what you see.",
            "Your best days, on record, tagged with the city you were in.",
        ],
    },
    {
        "slug": "timegrapher",
        "name": "Timegrapher",
        "store_name": "Timegrapher — Watch Accuracy",
        "id": "6788081843",
        "tagline": "A watchmaker's timing machine, in your iPhone.",
        "pricing": "First watch free · One-time Pro unlock",
        "intro": (
            "Rate, amplitude, and beat error in about thirty seconds.",
            "Timegrapher listens to your mechanical watch through the iPhone's "
            "microphone, then keeps your whole collection, every reading, and what "
            "each watch is worth, in one place.",
        ),
        "features": [
            ("Rate, amplitude, beat error",
             "Seconds gained or lost per day, how far the balance swings, and "
             "the symmetry of tick and tock. Beat rate detected from 18,000 to 36,000 bph."),
            ("Readings that hold steady",
             "It tracks the room's noise floor and rejects stray sounds. Amplitude "
             "comes from your calibre's own lift angle, set to a tenth of a degree."),
            ("Measure in positions",
             "The app guides you through six positions, or four for a quicker check, "
             "and shows the average rate and the spread between positions, the way a "
             "watchmaker checks a movement."),
            ("Your collection",
             "Every watch with its reference, movement, lift angle, and up to 13 "
             "photos. Every reading is saved and charted, and a reminder tells you "
             "when to measure again. Share a one-page report as a PDF or an image, "
             "or export a CSV file. Identify from Photo suggests the brand and model."),
            ("What you wore",
             "Swipe left on a watch and tap Wore Today, or tap a day in the Calendar "
             "tab. The calendar shows the watch you wore each day and counts the days "
             "you wore each one and the days with no watch."),
            ("Accuracy from two photos",
             "Photograph the dial today and again tomorrow. Timegrapher compares the "
             "photos with your iPhone's clock and shows how the watch ran on your "
             "wrist. Quartz watches work too: take the photos a week or two apart to "
             "see how many seconds a month they gain or lose. On a digital watch, "
             "Timegrapher reads the time on the display for you to check."),
            ("Know what it's worth",
             "Current Chrono24 asking prices for your exact reference, with the "
             "median worked out on your iPhone."),
            ("Magnetism check",
             "A magnetized hairspring is the most common reason a watch suddenly "
             "gains time. Sweep the watch across the back of your iPhone and its "
             "magnetometer tells you whether it needs demagnetizing."),
            ("Atomic clock, date and moon phase",
             "The Clock tab shows the exact time from Apple's time server and how far "
             "your iPhone is off. Countdown tones before each minute help you set your "
             "watch to the second. The dial also shows the day, date, month and moon "
             "phase, and the tab explains how to set a calendar or moonphase watch."),
        ],
        "privacy_title": "Audio is never recorded.",
        "privacy": [
            "Microphone audio is analyzed live and is never recorded or saved.",
            "Your collection and measurements are stored only on your iPhone.",
            "The optional price check searches Chrono24 for your watch's "
            "reference.",
            "Identify from Photo sends the photo to Apple's Private Cloud "
            "Compute only when you tap it. Apple doesn't keep it, and the "
            "developer never sees it.",
            "The Clock tab gets the time from Apple's time server. The "
            "request carries no personal data.",
        ],
        "network": (
            "Only when you use a feature that needs it. The Clock tab asks "
            "time.apple.com for the time. The price check searches only your "
            "watch's brand and reference on Chrono24. Identify from Photo sends "
            "that one photo to Apple's Private Cloud Compute. Audio is never "
            "recorded."
        ),
        "note": "",
        "reviews": [
            {"stars": 5, "source": "App Store review, United States",
             "quote": "I tried other timegrapher apps but the results vary. This is the "
                      "first app that allows you to keep track of different watches and "
                      "the results are pretty close to my Weishi 1000. Needless to say, "
                      "I stopped using the Weishi."},
            {"source": "Review on Reddit",
             "quote": "Timegrapher is extremely reliable. I get an accurate measure of "
                      "the rate of my watches in no time! It also let’s me track the "
                      "price of my collection over the years"},
            {"stars": 5, "source": "App Store review, Argentina (translated from Spanish)",
             "quote": "Awesome! A very good app."},
        ],
        "tile": [1, 3, 6],
        "languages": ["en", "de", "es", "fr", "pt-BR", "ja"],
        "category": "UtilitiesApplication",   # schema.org applicationCategory
        "shots": [
            "Your iPhone is a timing machine: rate, amplitude, and beat error in 30 seconds.",
            "Readings that hold steady: quiet movements, even in noisy rooms.",
            "Your entire collection at a glance: the age, health and value of every watch, kept on your iPhone.",
            "What you wore, day by day: swipe to log today's watch and see how often you wear each one.",
            "Time, date and moon phase: everything you need to set a calendar or moonphase watch.",
            "See the drift before it matters, and know when to service your watch.",
            "Know what it's worth: the Chrono24 median for your exact reference.",
            "Is your watch magnetized? Checked in ten seconds.",
            "Accuracy over a day of wear: two photos, a day apart, show how it ran on your wrist.",
        ],
    },
    {
        "slug": "unfollowers",
        "name": "Unfollowers",
        "store_name": "Unfollowers Tracker: No Login",
        "id": "6787521130",
        "tagline": "See who unfollowed you on Instagram, with no login.",
        "pricing": "Free · One-time unlock",
        "intro": (
            "Instagram doesn't tell you who unfollowed you, but your own data export shows it.",
            "Unfollowers reads the official export you download from Instagram "
            "yourself and shows what changed, without ever asking for your "
            "password.",
        ),
        "features": [
            ("Who unfollowed you",
             "Tracked across imports, with the date each change was caught."),
            ("Unfollowers you still follow",
             "A tag on each account that unfollowed you says whether you still "
             "follow them."),
            ("Probably blocked",
             "Accounts that left your followers and your following at the same "
             "moment. The app marks them as a likely block."),
            ("Who doesn't follow back",
             "The classic list, plus mutuals and requests that were never "
             "accepted."),
            ("Who followed first",
             "For each mutual, who followed first and how long the other took to "
             "follow back. Stats shows the split as a chart."),
            ("Who you interact with most",
             "Your likes, comments, and story reactions, counted from your own "
             "export."),
            ("Your history, charted",
             "Growth and follow-back charts built from the follow dates in your "
             "export."),
            ("Share your year",
             "Your year in followers, your OG crew and who you hype most, as cards "
             "for your story."),
            ("No login",
             "The app has no sign-in screen, so your password stays with you."),
        ],
        "privacy_title": "Your export never leaves your iPhone.",
        "privacy": [
            "Your Instagram export is read and stored only on your iPhone.",
            "No account, no analytics, no ads, no tracking.",
            "Checking whether an account still exists, loading pictures for your share "
            "cards and, if you switch it on, reading your follower count about once a day "
            "send only usernames to Instagram, without logging in.",
        ],
        "network": (
            "Only usernames, sent to Instagram without logging in when a profile check "
            "runs, when the share cards load profile pictures, or about once a day for "
            "your follower count if you switch that on. Your export stays on your iPhone."
        ),
        "note": "Unfollowers is an independent app, not affiliated with Instagram or Meta.",
        "stats": [
            ("Tens of thousands", "of downloads"),
            ("#48", "in Social Networking on the App Store in Greece, September 2026"),
        ],
        "reviews": [
            {"stars": 5, "source": "App Store review, United States",
             "quote": "This is what I call good UX and solving a problem that a "
                      "corporation doesn’t provide in a non-intrusive way."},
            {"stars": 5, "source": "App Store review, United States",
             "quote": "The best follower tracker out there. The only one that plots "
                      "your number of followers over the years"},
            {"stars": 5, "source": "App Store review, Greece",
             "quote": "Using this app I realised my fiancées mom unfollowed me!! "
                      "Love that no ads are involved!"},
        ],
        "tile": [1, 2, 4],
        "languages": ["en", "pt-BR", "es", "it", "fr", "de", "el", "nl", "tr", "ja", "ko", "ru", "ar", "he", "pl"],
        "category": "SocialNetworkingApplication",   # schema.org applicationCategory
        "why": (
            "Your password stays with you.",
            "Most follower trackers ask for your Instagram password, then access "
            "your account in the background. Instagram warns that letting "
            "unauthorized apps into your account puts it at risk, and people who "
            "use them regularly report locked, suspended, or “action blocked” "
            "accounts. Unfollowers never asks for your password and never signs "
            "in as you. It reads the data export that Instagram gives you. There "
            "is no subscription, and one optional purchase unlocks everything.",
        ),
        "shots": [
            "We tell you what Instagram won't: who doesn't follow you back, who probably blocked you, "
            "who unfollowed you, who deleted their account, whose stories you like most and who never "
            "accepted your follow request.",
            "Still following your unfollowers? A tag on each account that unfollowed you says whether "
            "you still follow them.",
            "Track your follower growth: a growth chart from your follow dates, follow-back "
            "percentages, your oldest follower and your longest follow.",
            "Who made the first move? For each mutual, who followed first and how long the other took "
            "to follow back.",
            "Share your year: cards of your year in followers, your OG crew and who you hype most, for "
            "your story.",
        ],
    },
    {
        "slug": "unfriended",
        "name": "Unfriended",
        "store_name": "Unfriended: Who Deleted Me?",
        "id": "6792587859",
        "tagline": "Find out who unfriended you on Facebook.",
        "pricing": "Free",
        "intro": (
            "Facebook friendship is mutual, so no single snapshot can show who left.",
            "Unfriended compares two of your own Facebook data exports, a few "
            "weeks apart, and shows what changed. It all happens on your iPhone, "
            "and the app has no network code of its own.",
        ),
        "features": [
            ("Who dropped you",
             "Friends who unfriended you, deactivated, or deleted their account."),
            ("Renames spotted",
             "Name changes are matched by the exact second a friendship began, so "
             "a new name never looks like an unfriend."),
            ("Your own removals",
             "Kept apart using Facebook's own record, with real dates."),
            ("Requests and followers",
             "Requests left unanswered, rejections, followers, and following."),
            ("Your friendship history",
             "Friends over time, your most social year, and your oldest friends, "
             "ranked."),
            ("A one-minute how-to",
             "The app shows every tap it takes to download your export from "
             "Facebook."),
        ],
        "privacy_title": "Nothing leaves your iPhone.",
        "privacy": [
            "Your Facebook export is read and stored only on your iPhone.",
            "The app sends nothing of yours anywhere. Only the optional tips go through Apple.",
            "No login, no account, no analytics, no ads.",
        ],
        "network": "Nothing about you. The App Store loads the prices of the optional tips.",
        "note": "Unfriended is an independent app, not affiliated with Facebook or Meta.",
        "tile": [2, 5, 6],
        "languages": ["en"],
        "category": "SocialNetworkingApplication",   # schema.org applicationCategory
        "shots": [
            "Who dropped you? Import your Facebook export twice and the diff spills the tea. There's no login.",
            "They dropped you. Facebook won't say. Import one export now, one later.",
            "Your export stays put: no login, no password, and nothing leaves your phone.",
            "New name, who dis? Renames are matched by the exact friend-since second, so they never look like an unfriend.",
            "Your friend eras, charted: friends over time and your most social year, from your own history.",
            "Day-one besties: your oldest friends, ranked, with receipts back to 2009.",
            "Left on read: pending requests both ways, plus rejections, followers and following.",
        ],
    },
    {
        "slug": "pedometer",
        "name": "Pedometer",
        "store_name": "Pedometer: Step Counter Widget",
        "id": "6822166433",
        "tagline": "Your steps, on your Lock Screen.",
        "pricing": "Free",
        "intro": (
            "Steps, distance, and flights climbed, as plain numbers and charts.",
            "Pedometer reads Apple Health and puts today's count on your Lock "
            "Screen and Home Screen. Your iPhone counts steps on its own, and "
            "Apple Watch steps are included if you wear one. It also records "
            "walks, runs, and hikes on your iPhone or your Apple Watch.",
        ),
        "features": [
            ("Today",
             "Your steps against your goal, with what is left to go. Distance "
             "and flights climbed against their goals, with active energy and "
             "walking speed beside them."),
            ("Walks, runs, and hikes",
             "Record a walk, run, or hike with GPS: your route on a map, with "
             "speed or pace, elevation, climb, and calories. Each one is saved "
             "to Apple Health with its route."),
            ("Apple Watch",
             "Today's steps against your goal, with distance, flights climbed, "
             "active energy, and your day hour by hour. Record a walk, run, or "
             "hike from your wrist. It is saved to Apple Health and shows in "
             "Workouts on your iPhone. Complications put your steps, distance, "
             "or flights climbed on the watch face."),
            ("Live heart rate",
             "With AirPods Pro 3, Powerbeats Pro 2, or a Bluetooth heart rate "
             "strap, your heart rate shows live during a walk, run, or hike "
             "(iOS 26)."),
            ("On the Lock Screen",
             "While you walk, the time, distance, speed, heart rate, and "
             "calories stay on the Lock Screen, with a pause button."),
            ("Share a walk",
             "A picture of each walk, run, or hike, with the map and your "
             "numbers, for any app you like."),
            ("Your route on a photo or video",
             "Put the outline of a walk, run, or hike on your own photo or video, with your "
             "distance and time. On a video, the outline draws itself as the video plays. "
             "What you share shows the app's name, and a one-time purchase removes it."),
            ("GPX files and routes",
             "Add a GPX file with times as a past walk, run, or hike, or save "
             "any GPX file as a route. On your iPhone, the map shows the route "
             "while you record, with the distance left once you are on it."),
            ("Workouts from Apple Health",
             "Workouts also lists the walks, runs, and hikes that your Apple "
             "Watch and other apps save in Apple Health. Open one for its "
             "numbers and charts, and its route when it has one."),
            ("Your own goals",
             "Set a daily goal for steps, distance, and flights climbed. They "
             "start at 10,000 steps, 8 km or 5 miles, and 10 flights."),
            ("History",
             "One chart per number, for the last week, month, or year, with the "
             "daily average and the change from the period before."),
            ("Lock Screen widgets",
             "Steps and distance, each inside a ring that closes at your goal, "
             "and flights climbed, with a figure that climbs a staircase to "
             "your goal. Four more fit the Lock Screen too: Hour Bars, Stamps, "
             "Goal Time, and Last Walk."),
            ("Home Screen widgets",
             "Choose from eight widgets, each in light, dark, or automatic. Today "
             "is the same card as the app, small, medium, or large, and can show "
             "the steps alone. The others come in small and medium. Stamps and "
             "Goal Time also come in large."),
            ("Widgets for your goal",
             "Ring closes as your steps reach your goal. Level shows your steps "
             "as a level that rises toward it. Stamps is a month page with a "
             "stamp for each day you reach your steps goal. Goal Time shows when "
             "you will probably reach it, if the rest of the day goes like a "
             "usual day."),
            ("Widgets for your day",
             "Hour Bars shows today's steps hour by hour, with the rest of a "
             "usual day in gray. Sky Line shows how many steps are left today, "
             "under a sky that follows the sun. Last Walk shows the latest walk, "
             "run, or hike you recorded on your iPhone, with its route."),
            ("By hour",
             "Today's steps hour by hour, beside your usual day over the last "
             "four weeks."),
            ("Records",
             "Totals of steps, distance, and flights for every month and year, "
             "and your best day, week, and month for steps, flights climbed, "
             "and walking speed."),
            ("Your color",
             "Choose graphite, blue, green, orange, pink, or purple for the goal "
             "bars, the charts, and the Home Screen widgets."),
        ],
        "privacy_title": "Nothing is uploaded.",
        "privacy": [
            "Reads Apple Health, and writes to it only the walks, runs, and hikes "
            "you record, and the activities you import when you ask it to.",
            "Your location is used only while you record, and stays on your "
            "iPhone and Apple Watch.",
            "Everything is counted and stored on your iPhone and Apple Watch, and "
            "GPX files are read on your iPhone.",
            "Photos and videos with your route are made on your iPhone and go only where "
            "you send them.",
            "No account, no analytics, no tracking.",
        ],
        "network": "Only the map, which Apple Maps draws, and the optional tips and "
                   "purchase, which the App Store handles. A photo, video, or GPX file "
                   "you pick from iCloud is downloaded first. Nothing about you is "
                   "sent.",
        "note": "Pedometer is not a medical device and does not give medical advice.",
        "tile": [1, 2, 3],
        "languages": ["en", "de", "es", "fr", "it", "nl", "pt-BR", "ja"],
        "category": "HealthApplication",   # schema.org applicationCategory
        "shots": [
            "Your steps on the Lock Screen: a step counter widget in three shapes, with distance and stairs beside it.",
            "Every step, counted: reads Apple Health, Apple Watch steps included.",
            "Walks, runs, and hikes: track your route with GPS, or follow one from a GPX file.",
            "Watch it live, share it after: live stats on the Lock Screen, and a picture of your route for any app.",
            "Your route on a video: the outline draws itself as the video plays.",
            "Or on a photo: with your distance, pace, and time.",
            "On your Home Screen, too: eight widgets, with a goal ring, hourly steps, your last walk, and more.",
            "Your day, hour by hour: today's steps beside a usual day.",
            "Goal reached, day after day: a calendar marks each day you reach your steps goal.",
            "Choose your color: six colors for the goal bars, the charts, and the widgets.",
            "Your week, at a glance: daily bars, the average, and the change.",
            "Nothing is uploaded: no account, no tracking.",
        ],
    },
    {
        "slug": "voiceclone",
        "name": "Voice Clone",
        "store_name": "Voice Clone: Private & Offline",
        "id": "6826862088",
        # The voice model needs 8 GB of memory, so newer iPhones only.
        "platform": "iPhone 15 Pro or later · iOS 18 or later",
        "tagline": "Text to speech in your own voice.",
        "pricing": "Free",
        "intro": (
            "Record a short sample of your voice or choose an audio file, type "
            "any text in one of 22 languages, and hear it read in your voice.",
            "The voice model runs on your iPhone, so your recordings and clips "
            "stay with you. There is no account and nothing to buy.",
        ),
        "features": [
            ("Your voice in 15 seconds",
             "Talk for 10 to 15 seconds in your normal voice, or use an audio "
             "file. The app learns your voice from that one sample, on your "
             "iPhone."),
            ("Type anything",
             "Type what it should say and tap Generate. A long text starts "
             "playing as soon as its first sentence is ready."),
            ("22 languages",
             "Record once, in any language, then make clips in Arabic, Chinese, "
             "Danish, Dutch, English, Finnish, French, German, Greek, Hindi, "
             "Italian, Japanese, Korean, Malay, Norwegian, Polish, Portuguese, "
             "Russian, Spanish, Swahili, Swedish or Turkish. When your text "
             "looks like another language, the app offers to switch."),
            ("Works offline",
             "You download the voice model once, about 1.9 GB, with one button. "
             "After that it works in airplane mode."),
            ("Your clips",
             "Every clip is saved with its text and language. Play it, share "
             "it, save it to Files, or delete it."),
            ("No account, no credits",
             "There is nothing to sign up for and no credits to buy."),
        ],
        "privacy_title": "Nothing leaves your iPhone.",
        "privacy": [
            "Your voice sample, your text, and your clips stay on your iPhone.",
            "The voice model runs on the phone. Nothing is uploaded.",
            "Each clip is labelled as AI-generated in its file information.",
            "No account, no analytics, no tracking.",
        ],
        "network": "Only the one-time download of the voice model from Hugging "
                   "Face, and the App Store for the prices of the optional tips. "
                   "Nothing about you is sent.",
        "note": "Needs an iPhone 15 Pro or later, for its 8 GB of memory. Clone "
                "only your own voice, or the voice of someone who agreed to it.",
        "tile": [1, 3, 5],
        "languages": ["en"],
        "category": "MultimediaApplication",   # schema.org applicationCategory
        "shots": [
            "Clone your voice on your iPhone: the voice model runs on the phone.",
            "Record 15 seconds of your voice: say anything, in your normal voice.",
            "Type anything, hear it in your voice: long texts start after the first sentence.",
            "Works in airplane mode: after a one-time download, no internet needed.",
            "Speak 22 languages in your own voice: record once, in any language.",
            "No account, no credits: save clips to Files or share them.",
        ],
    },
    {
        "slug": "atlas",
        "name": "Atlas",
        "store_name": "Atlas: Travel Map From Photos",
        "id": "6826944036",
        "tagline": "Every country and city you've been to, from your photos.",
        "pricing": "Free",
        "intro": (
            "Atlas finds the countries and cities you've been to in the photos "
            "on your iPhone and puts them on a world map.",
            "It reads only the location and date saved with each photo, on the "
            "phone. There is no account, and nothing is uploaded.",
        ),
        "features": [
            ("Your map, filled in",
             "Every country in your photos, on a world map you can zoom into, or "
             "on a globe you can spin and zoom. Tap any country to see how many "
             "times you've been, or to add one that isn't in your photos. Tap the "
             "line under your count to see how much of the world's land you've "
             "covered."),
            ("Every city",
             "The towns and cities in your photos, listed on each country's page "
             "with the days you spent there. Tap a city to see its photos, or zoom "
             "in on the map to see your cities with their names. Atlas finds them "
             "on your iPhone, from a list built into the app."),
            ("Every trip",
             "Each visit to a country, with its dates. Tap a trip to see its "
             "photos and hide any that aren't from it. Merge trips that were "
             "really one."),
            ("Lived here",
             "Countries with 90 or more days of photos within a year are marked "
             "as places you've lived, in a deeper colour, with how long you lived "
             "there. Moving somewhere new doesn't count as time away."),
            ("Stats",
             "Trips, days away and cities, countries per year (tap a year to see "
             "where you went), your busiest years, the countries you go back to "
             "most, and your longest trips."),
            ("Share your map",
             "A picture of your map and flags, or of one country with its cities, "
             "for an Instagram post or Story; a 12-second video of your globe "
             "turning; or all your flags as emoji for your bio."),
            ("Fewer false visits",
             "Pictures saved from Instagram, WhatsApp and other apps are left "
             "out. You can add, edit or remove any country yourself."),
        ],
        "video": {
            "src": "assets/video/atlas-promo.mp4",
            "poster": "assets/img/atlas/promo-poster.webp",
            "title": "Atlas in 22 seconds",
            "label": "A 22-second film: a world map filling in from the photos on an iPhone until it reads 34 "
                     "countries, a New York trip's photos, travels year by year, the turning globe on iPhone Duo, and the "
                     "line 'Your photos stay on your iPhone'.",
        },
        "duo": {
            "sub": "Unfold it for a globe of your travels.",
            "items": [
                ("cover", "cover", "Folded",
                 "Your count, the map and your countries on the cover screen.",
                 "Atlas on the iPhone Duo's cover screen: 34 countries, a world map with "
                 "them filled in, and the list of countries."),
                ("book", "map", "Half open",
                 "The whole world map, across both halves.",
                 "Atlas on the half-open iPhone Duo: a world map with the visited countries "
                 "filled in."),
                ("flat", "globe", "Open",
                 "A globe of your countries that turns slowly. Tap one to see your visits.",
                 "Atlas on the open iPhone Duo: a turning globe with the visited countries "
                 "filled in."),
            ],
        },
        "privacy_title": "Your photos stay on your iPhone.",
        "privacy": [
            "Atlas reads the location and date of your photos on the phone.",
            "There is no account, and nothing is uploaded.",
            "No analytics, no ads, no tracking.",
            "Deleting the app deletes everything it saved.",
        ],
        "network": "Nothing about you. The App Store loads the prices of the optional tips. "
                   "A photo kept only in iCloud is downloaded by Photos when you open it, as "
                   "in the Photos app.",
        "note": "",
        "tile": [1, 2, 7],
        "languages": ["en"],
        "category": "TravelApplication",   # schema.org applicationCategory
        "shots": [
            "Every country you've been to, on one map: the count, the map and your list.",
            "Zoom in to see every city you've been to: Europe with the cities' names.",
            "Found in your photos, on your iPhone: nothing is uploaded.",
            "Tap any country to see your visits: zoom in anywhere on the map, or switch to the globe.",
            "Each country's cities, with your days there: Italy's map and its cities.",
            "Every trip, with its photos: a New York trip's dates and pictures.",
            "Your travels, year by year: trips, days away, countries and cities.",
            "Share your map as a Story: a post, one country or a globe video too.",
        ],
    },
    {
        "slug": "jobsitecalc",
        "name": "Jobsite Calc",
        "store_name": "Jobsite Calc: Feet Inch Math",
        "id": "6827232124",
        "platform": "iPhone and iPad · iOS 17 or later",
        "category": "UtilitiesApplication",
        "tagline": "Feet, inches and fractions.",
        "pricing": "Free",
        "intro": (
            "A feet-inch-fraction calculator for framers, carpenters and "
            "contractors.",
            "Type a measurement the way you read it on the tape, see the whole "
            "calculation on screen, and lay out stairs, rafters and concrete from "
            "it. Every tool is free, with no ads, account or subscription, and "
            "the app works without an internet connection.",
        ),
        "features": [
            ("Feet, inches and fractions",
             "Enter 12' 3-1/2\" with the Feet, Inch and / keys. Add, subtract, "
             "multiply and divide, and get the answer to the nearest 1/16, or to "
             "another fraction you choose in Settings. The whole expression stays on screen, with "
             "parentheses, and every result goes on a tape you can reuse, copy or "
             "share."),
            ("Convert with one tap",
             "Tap the unit on the result to cycle feet-inches, inches, decimal "
             "feet, yards, metres, centimetres and millimetres. Areas, volumes and "
             "angles convert too."),
            ("Stairs with the code check",
             "Enter the total rise and get the risers, treads, stringer length, "
             "angle and stairwell opening, drawn as a stringer. A green or red "
             "check against the 7-3/4 inch riser, 10 inch tread and 6' 8\" "
             "headroom limits, which you can change."),
            ("Rafters and roofs",
             "Common, hip, valley and jack rafters from a pitch and a run, with "
             "the plumb and level cuts and the jack list. Irregular hips. Roof "
             "squares, bundles and sheets."),
            ("Concrete and materials",
             "Slabs, footings, columns and piers in cubic yards and bags. Drywall "
             "and sheathing sheets, block, brick, studs and plates, board feet "
             "and lumber cost."),
            ("Triangles, spacing and angles",
             "Right triangles from any two of rise, run, diagonal and pitch. "
             "Balusters and pickets with every gap the same. Crown and compound "
             "miters, polygons, circles and arcs."),
        ],
        "privacy_title": "What you type stays on your iPhone.",
        "privacy": [
            "All the math is done on your iPhone, and nothing you type is sent anywhere.",
            "No account, no analytics, no tracking, no ads.",
            "Your settings and your tape stay on your iPhone.",
            "The optional tips go through Apple, and they unlock nothing.",
        ],
        "network": "Nothing about you. The App Store loads the prices of the "
                   "optional tips.",
        "note": "It has a dark screen, big keys and key clicks for gloves and "
                "sunlight, and it works with no signal.",
        "tile": [1, 2, 3],
        "shots": [
            "Feet, inches and fractions, with the whole calculation on screen.",
            "Stairs from the total rise: risers, treads, stringer and the code check.",
            "Rafters from a pitch and a run, with the plumb and level cuts.",
            "Concrete slabs, footings and piers in cubic yards and bags.",
            "Big keys on a dark screen, built for gloves.",
            "Every result on a tape, to reuse, copy or share.",
        ],
        "languages": ["en", "es"],
    },
    {
        "slug": "sleepsonar",
        "name": "Sleep Sonar",
        "store_name": "Sleep Sonar: Snore Recorder",
        "id": "",
        "live": False,
        "tagline": "Your snoring, sleep talk and breathing, recorded from the nightstand.",
        "pricing": "Free · One-time unlock",
        "intro": (
            "Sleep Sonar records your night from the nightstand. It listens for snoring and sleep talk, and "
            "follows your breathing with a sonar most adults can't hear, even if you make no sound.",
            "Everything is worked out on your iPhone. There is no account, nothing is uploaded, and the app "
            "keeps only short clips: the sounds it recognised and any breathing pauses.",
        ),
        "features": [
            ("How much you snore",
             "Every night's report shows the minutes of snoring, the number of sleep-talk moments and the "
             "sounds in between, on one timeline. Drag a finger across it to see any moment."),
            ("When you slept",
             "The home screen shows an estimate of when you fell asleep, when you woke up and how long you "
             "slept, how much you snored, and a summary of your last seven nights."),
            ("Hear it back",
             "Each snore, each bit of sleep talk and each cough is kept as a short clip, with some of what came "
             "before and after it, so you can play it in the morning."),
            ("Breathing by sonar",
             "The phone plays a sweep between 18 and 20 kHz, above what most adults can hear, and reads its "
             "echo from your chest. That gives your breathing rate through the night, whether or not you snore."),
            ("Restless or asleep",
             "The sonar also sees when you turn over or get up, so the report shows your restless minutes and "
             "an estimate of how long you slept."),
            ("Apple Health, if you want",
             "Turn on Save to Apple Health and each night's time in bed, sleep estimate and breathing rate go "
             "into the Health app on your iPhone. The app never reads anything from Health."),
            ("Breathing pauses",
             "Stretches of more than ten seconds without a breath while you lie still are listed for your "
             "information. Sleep Sonar is not a medical device and does not diagnose sleep apnea."),
            ("A placement check",
             "Lie down and breathe: the app says, usually within 30 seconds, whether it can find your "
             "breathing, how far away you are, and what to change if not."),
            ("Free for a week of nights",
             "Sleep Sonar opens the nights of the last seven days for free. Older nights stay on your iPhone, "
             "and Sleep Sonar Plus, a one-time purchase, opens them. There is no subscription."),
            ("A bedside clock on iPhone Duo",
             "Stand the phone half open on the nightstand. Folded into a tent, the cover screen becomes a large, "
             "dim clock with your breathing rate under it; set like a laptop, the clock takes the upright half "
             "and the night's details the flat half. The screen stays on, the clock drifts a little each minute "
             "to spare the display, and a tap dims it further."),
        ],
        # A short film under the intro (assets/video/<file>.mp4 + a poster): plays on tap, never on its own.
        "video": {
            "src": "assets/video/sleepsonar-promo.mp4",
            "poster": "assets/img/sleepsonar/promo-poster.webp",
            "title": "Sleep Sonar in 25 seconds",
            "label": "A 25-second film: a painted night with the line 'Track your snoring, breathing and sleep with just your iPhone.', the "
                     "night screen finding your breathing, the morning report under a painted sunrise, the home "
                     "screen with when you fell asleep and woke up, iPhone Duo standing and half open as a bedside "
                     "clock, and the line 'Nothing leaves your iPhone'.",
        },
        "duo": {
            "title": "A bedside clock on iPhone Duo",
            "sub": "Stand it half open on the nightstand and the night screen becomes a dim clock.",
            "items": [
                ("tent", "tent", "Standing",
                 "Folded into a tent, the cover screen shows a large, dim clock with your breathing rate under it. "
                 "Tap the clock to dim it further.",
                 "Sleep Sonar on an iPhone Duo standing in a tent on the nightstand: a large dim clock reading 2:47 AM "
                 "on the cover screen, with '15 breaths a minute · Quiet' under it."),
                ("book", "book", "Half open",
                 "A dim clock on one page, your breathing and the night's sounds on the other.",
                 "Sleep Sonar on the half-open iPhone Duo: a large dim clock on the left page, the breathing wave and "
                 "sound level on the right."),
                ("flat", "report", "Open",
                 "In the morning, the whole night on one page.",
                 "Sleep Sonar's night report filling the open iPhone Duo under a painted sunrise: 31 minutes of "
                 "snoring, 3 sleep-talk moments and 15 breaths a minute on the left, the night's timeline on the right."),
            ],
        },
        "privacy_title": "Nothing leaves your iPhone.",
        "privacy": [
            "The sonar, the sound recognition and every report run on the phone.",
            "The app analyses the night as it happens and keeps only short clips: the sounds it recognised and "
            "any breathing pauses. While the phone is locked or another app is open, it keeps the loud "
            "stretches until you next open it, then saves a clip of each sound it recognises in them and "
            "deletes the stretches.",
            "There is no account, and nothing is uploaded. No analytics, no ads, no tracking.",
            "Apple Health gets a night only if you turn that on or add it yourself, and the app reads nothing "
            "from it.",
            "Delete a night to delete its clips. Deleting the app deletes what it saved on the phone; an "
            "earlier backup keeps its copy.",
        ],
        "network": "Nothing about you. The App Store shows the price of Sleep Sonar Plus and handles the purchase.",
        "note": "",
        "tile": [1, 2, 3],
        "languages": ["en"],
        "category": "HealthApplication",   # schema.org applicationCategory
        "shots": [
            "A night's report under a painted sunrise: 31 minutes of snoring, 3 sleep-talk moments, 15 breaths a "
            "minute, 7 h 18 min asleep.",
            "The home screen under a painted moon and sailboat, with last night: fell asleep at 11:26 PM, woke up at "
            "6:44 AM, 7 h 18 min asleep.",
            "The night screen at 2:47 AM: 15 breaths a minute at 49 cm, and the breathing wave.",
            "The list of sounds, each with a play button: sleep talk, snoring, a cough, a door slam.",
            "The last seven nights: usually fell asleep at 11:30 PM and woke up at 6:12 AM, 6 h 52 min asleep and "
            "22 minutes of snoring a night.",
            "The night's timeline while dragging: 2:45 AM, 16 breaths a minute, snoring for 10 minutes.",
            "The placement check: found you at 49 cm, 15 breaths a minute, good placement.",
        ],
    },
    {
        "slug": "deadavenue",
        "name": "Dead Avenue",
        "store_name": "Dead Avenue: Zombie Shooter",
        "id": "",
        "live": False,
        "platform": "iPhone and iPad with an A12 chip or newer · iOS 18 or later",
        "category": "GameApplication",
        "wide": True,
        "tagline": "A zombie night in the real Manhattan.",
        "pricing": "Free · Optional cash packs",
        "video": {
            "src": "assets/video/deadavenue-promo.mp4",
            "poster": "assets/img/deadavenue/promo-poster.webp",
            "size": (1920, 886),
            "title": "Dead Avenue in 55 seconds",
            "label": "A 55-second film of the game. 42nd Street is empty at sunset, then full of zombies. The player "
                     "fights near the Flatiron Building and on Park Avenue, and sees the Empire State Building. The "
                     "map moves from Times Square to Orchard Street. A night window there sells weapons. Then come a "
                     "fight on Doyers Street and a secret place. The power goes out in Times Square. The player fires "
                     "a flare, holds out, and climbs up to a helicopter over the East River. At the end, Washington "
                     "Square Park has no zombies. Short headlines name the features described on this page.",
        },
        "intro": (
            "A first-person zombie game set on the whole island of Manhattan, from the Battery to Inwood.",
            "The streets, buildings, parks and trees come from New York City's open data. Start at any corner, "
            "stay alive until sunrise, fight your way off the island, or walk the city without zombies.",
        ),
        "features": [
            ("The real city",
             "About 45,000 buildings stand where they really stand, with their real outlines and heights. More "
             "than 50 famous buildings were modeled by hand. Search for an address, a corner, a station or a "
             "park, and start there."),
            ("Hold out",
             "Pick a corner and stay alive until dawn. The dead come in waves, and a whole night takes about "
             "19 minutes."),
            ("Escape",
             "Walk the real streets to a pick-up point at a bridge, a tunnel, a ferry or a heliport. "
             "The map shows the shortest way. Fire the "
             "flare, hold out until the helicopter comes and climb up. Subway entrances on the way save your "
             "progress."),
            ("Walk",
             "Explore the streets without zombies, at dusk, at midnight or at first light."),
            ("Cash, shops and hidden cases",
             "Zombies and supply crates give you cash. The few shops that are still open sell weapons, ammo, "
             "first aid and grenades. You can also buy cash for them as an in-app purchase, but you never "
             "need it. More than 700 weapon cases are hidden around the island. "
             "Weapons you find or buy are yours for good."),
            ("Secret places",
             "40 small scenes stand at real addresses. They come from the stories and the history of New York. "
             "Each one has a hint, and you find the way yourself."),
            ("Your controls",
             "Play by touch or with a game controller, on iPad also with a keyboard and mouse. Move the "
             "buttons, switch sides, choose how much blood you see, and turn on captions for sounds."),
        ],
        "privacy_title": "Nothing leaves your device.",
        "privacy": [
            "The developer runs no server. You can play in airplane mode.",
            "No account, no analytics, no tracking, no ads.",
            "Your settings, your saved night, your finds and your savings stay on your device.",
            "The whole game is free. Cash you buy stays in your savings until you spend it.",
        ],
        "network": "Nothing about you. The App Store shows the prices of the cash packs and handles the purchase.",
        "note": "The story, the characters, the shops and the signs are invented. The City of New York and its agencies "
                "have nothing to do with this game and do not endorse it.",
        "tile": [1],
        "shots": [
            "Zombies come down Broome Street in SoHo at nightfall.",
            "Times Square at sunset, with invented advertisements.",
            "Doyers Street in Chinatown, on a walk without zombies.",
            "A night window sells weapons, ammo, first aid and grenades for the game's cash.",
            "The arch in Washington Square Park, seen across the fountain.",
        ],
    },
]

PRINCIPLES = [
    ("Minimal",
     "Each app does one job, with no feed or clutter competing for your attention.",
     '<circle cx="14" cy="14" r="10"/><circle cx="14" cy="14" r="2.6" fill="currentColor" stroke="none"/>'),
    ("Local",
     "Your data is processed right on your iPhone. We run no servers, so we never see it.",
     '<rect x="8" y="3" width="12" height="22" rx="3"/><path d="M12.5 6h3"/>'),
    ("Safe",
     "There are no accounts or passwords, so there is nothing of yours to leak.",
     '<rect x="6" y="12.5" width="16" height="11.5" rx="2.5"/><path d="M9.5 12.5V9a4.5 4.5 0 0 1 9 0v3.5"/>'),
    ("Ad-free",
     "None of the apps has ads, analytics or tracking.",
     '<circle cx="14" cy="14" r="10"/><path d="M7 21 21 7"/>'),
    ("Subscription-free",
     "No subscriptions, and no free trials that turn into charges.",
     '<path d="M4.5 14.2 14.2 4.5H23.5v9.3L13.8 23.5z"/><circle cx="18.6" cy="9.4" r="1.7"/>'),
]

# The site's own words: navigation, footer, buttons. A language file's `ui`
# replaces any of these on that language's pages. On a 375-pixel phone the
# header links must stay within about 178px of text and the app bar's two
# links within about 112px, so long languages use short words there.
# Languages written right to left: their pages get <html dir="rtl">.
RTL = {"ar", "he"}

UI_EN = {
    "nav_apps": "Apps",
    "nav_privacy": "Privacy",
    "nav_about": "About",
    "nav_contact": "Contact",
    "trademark": "Instagram and Facebook are trademarks of Meta Platforms, Inc. Unfollowers "
                 "and Unfriended are independent apps and are not affiliated with, endorsed "
                 "by, or sponsored by Meta.",
    "rights": "All rights reserved.",
    "overview": "Overview",
    "privacy": "Privacy",
    "app_store": "App Store",
    "view_on_store": "View on the App Store",
    "coming_soon": "Coming soon to the App Store",
    "soon": "Coming soon",
    "platform": "iPhone · iOS 17 or later",
    "screenshots": "Screenshots",
    "prev": "Previous screenshots",
    "next": "Next screenshots",
    "privacy_eyebrow": "Privacy",
    "read_policy": "Read the privacy policy",
    "what_people_say": "What people say.",
    "more_apps": "More apps",
    "languages": "Languages",
    "faq": "Questions and answers",
    "summary": "What to choose",
    "tips": "Good to know",
    "cta_more": "About {name}",
    "appearance": "Screenshot appearance",
    "light": "Light",
    "dark": "Dark",
    # Star rating "★★★★★ 4.8": out_of_5 is read by screen readers only;
    # decimal is the decimal mark in "4.8".
    "out_of_5": " out of 5",
    # A review's stars, for screen readers
    "review_stars": "{n} out of 5 stars",
    "decimal": ".",
}

# ---------------------------------------------------------------- helpers

esc = html.escape


def versioned(path):
    """<path>?v=<content hash>, so browsers refetch a file after every change
    (GitHub Pages lets them reuse any file for 10 minutes otherwise)."""
    digest = hashlib.sha1((ROOT / path).read_bytes()).hexdigest()[:8]
    return f"{path}?v={digest}"


def asset(name):
    return versioned(f"assets/{name}")


def store_url(app):
    return f"https://apps.apple.com/app/id{app['id']}"


def is_live(app):
    """False for an app that is not on the App Store yet (`live: False`)."""
    return app.get("live", True)


def shot_path(app, n, dark=False):
    """A language with its own screenshots keeps them in a subfolder
    (`shots_dir`), e.g. assets/img/unfollowers/es/01.webp."""
    folder = app["slug"] + (f"/{app['shots_dir']}" if app.get("shots_dir") else "")
    return f"assets/img/{folder}/{'dark/' if dark else ''}{n:02d}.webp"


def shot_size(app):
    return (WIDE_W, WIDE_H) if app.get("wide") else (SHOT_W, SHOT_H)


def shot(app, n, dark=False):
    return versioned(shot_path(app, n, dark))


def icon(app):
    return versioned(f"assets/img/{app['slug']}/icon.png")


def inline_md(text):
    text = esc(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    # An address ends where Chinese text or its marks begin; there is no space.
    text = re.sub(r"(https?://[^\s)<\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]+)", r'<a href="\1">\1</a>', text)
    text = re.sub(r"(?<![\w/])([\w.+-]+@[\w-]+(?:\.[\w-]+)+)", r'<a href="mailto:\1">\1</a>', text)
    return text


LIST_ITEM = re.compile(r"^(- |\d+\. )")


# The line that dates a policy: "**Last updated: …**", or the same words in
# the language of a translated one.
POLICY_DATE = re.compile(r"\*\*(Effective date|Last updated|最近更新)[:：] ?.+\*\*")


def md_to_html(source):
    """Converts the small Markdown subset the privacy policies use.

    Returns (title, date, body_html). Handles # / ## headings, paragraphs,
    - and 1. lists with indented continuation lines, **bold**, bare URLs and
    email addresses.
    """
    title, date, out = "", "", []
    for block in re.split(r"\n\s*\n", source.strip()):
        lines = block.splitlines()
        first = lines[0]
        if first.startswith("# "):
            title = first[2:].strip()
        elif first.startswith("## "):
            out.append(f"<h2>{inline_md(first[3:].strip())}</h2>")
        elif POLICY_DATE.fullmatch(first.strip()):
            date = first.strip().strip("*")
        elif LIST_ITEM.match(first):
            tag = "ol" if first[0].isdigit() else "ul"
            items = []
            for line in lines:
                if LIST_ITEM.match(line):
                    items.append(LIST_ITEM.sub("", line).strip())
                else:
                    items[-1] += " " + line.strip()
            lis = "".join(f"<li>{inline_md(i)}</li>" for i in items)
            out.append(f"<{tag}>{lis}</{tag}>")
        else:
            out.append(f"<p>{inline_md(' '.join(l.strip() for l in lines))}</p>")
    return title, date, "\n".join(out)


# ---------------------------------------------------------------- languages

def load_languages(app):
    """The app's language files, in the order of its `languages` list. Each
    file defines a dict L; this adds its `code`. The English page copy stays
    in APPS, so en.py adds only the FAQ and the guide."""
    langs = []
    for code in app.get("languages", []):
        L = runpy.run_path(str(ROOT / "content" / app["slug"] / f"{code}.py"))["L"]
        langs.append({**L, "code": code})
    return langs


def lang_dir(app, L):
    """Folder of an app's page in one language: unfollowers/ or unfollowers/es/."""
    return f"{app['slug']}/{L['path']}"


def guide_dir(app, L):
    return f"{lang_dir(app, L)}{L['guide']['slug']}/"


def up(folder):
    """Relative prefix from a page in `folder` back to the site root."""
    return "../" * folder.count("/")


def alternates(langs, url_of):
    """[(hreflang, URL)] for every language version, English first. A language
    file's `also` adds codes served by the same page (pt-BR also answers "pt")."""
    out = []
    for x in langs:
        out.append((x["code"], url_of(x)))
        out += [(code, url_of(x)) for code in x.get("also", [])]
    return out


def hreflang_links(cluster):
    """<link rel="alternate"> for every language version of a page, plus
    x-default (the English one, listed first). `cluster`: [(code, URL)]."""
    links = [f'  <link rel="alternate" hreflang="{code}" href="{url}">' for code, url in cluster]
    links.append(f'  <link rel="alternate" hreflang="x-default" href="{cluster[0][1]}">')
    return "\n".join(links)


def json_ld(data):
    """A schema.org block for search engines and chat assistants."""
    text = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False, indent=1)
    text = text.replace("</", "<\\/")   # a string can't close the <script>
    return f'  <script type="application/ld+json">\n{text}\n  </script>'


LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def rich(text, links):
    """Language-file text to HTML: **bold**, and [label](key) links, where
    key is an entry of `links` (guide, store, privacy) or a URL."""
    text = esc(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return LINK.sub(lambda m: f'<a href="{esc(links.get(m.group(2), m.group(2)))}">{m.group(1)}</a>', text)


def plain(text):
    """The same text without markup, for structured data."""
    return LINK.sub(r"\1", text.replace("**", ""))


def blocks_html(blocks, links, sep="\n"):
    """An FAQ answer: each string is a paragraph, each list a numbered list."""
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append(f"<p>{rich(b, links)}</p>")
        else:
            out.append("<ol>" + "".join(f"<li>{rich(i, links)}</li>" for i in b) + "</ol>")
    return sep.join(out)


def language_nav(langs, current, p, folder_of):
    """Links to the same page in every language; `folder_of(L)` gives its folder."""
    ui = {**UI_EN, **current.get("ui", {})}

    def item(L):
        here = ' aria-current="page"' if L is current else ""
        return (f'        <li><a href="{p}{folder_of(L)}" hreflang="{L["code"]}" '
                f'lang="{L["code"]}"{here}>{esc(L["name"])}</a></li>')

    items = "\n".join(item(L) for L in langs)
    return f"""    <nav class="langs" aria-label="{esc(ui['languages'])}">
      <h2>{esc(ui['languages'])}</h2>
      <ul>
{items}
      </ul>
    </nav>
"""


def faq_section(L, links, ui):
    items = "\n".join(f"""        <div class="faq-item">
          <h3>{esc(q)}</h3>
          <div class="faq-answer">
            {blocks_html(a, links, chr(10) + "            ")}
          </div>
        </div>""" for q, a in L["faq"])
    return f"""    <section class="faq" id="faq">
      <h2>{esc(ui['faq'])}</h2>
      <div class="faq-list">
{items}
      </div>
    </section>

"""


# ---------------------------------------------------------------- chrome

def page(*, prefix, title, description, body, local_nav="", app_id=None, scripts=False,
         lang="en", ui=UI_EN, head=""):
    """`lang` and `ui` translate the page's frame; `head` adds tags to <head>
    (hreflang links, structured data)."""
    home = prefix or "./"
    google = (f'\n  <meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">'
              if GOOGLE_SITE_VERIFICATION else "")
    if TOOLRADAR_VERIFICATION:
        google += f'\n  <meta name="toolradar-verify" content="{TOOLRADAR_VERIFICATION}">'
    nav_contact = f'        <li><a href="mailto:{EMAIL}">{esc(ui["nav_contact"])}</a></li>\n' if EMAIL else ""
    footer_contact = f'          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>\n' if EMAIL else ""
    banner = f'\n  <meta name="apple-itunes-app" content="app-id={app_id}">' if app_id else ""
    script = f'\n  <script src="{prefix}{asset("site.js")}" defer></script>' if scripts else ""
    head = f"\n{head}" if head else ""
    # An empty nav_about leaves the link out, where longer words need the room on phones.
    about = f'        <li><a href="{home}#about">{esc(ui["nav_about"])}</a></li>\n' if ui["nav_about"] else ""
    return f"""<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang in RTL else ""}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#ffffff">{google}
  <link rel="icon" type="image/png" sizes="32x32" href="{prefix}{asset('favicon-32.png')}">
  <link rel="icon" type="image/png" sizes="16x16" href="{prefix}{asset('favicon-16.png')}">
  <link rel="icon" type="image/png" sizes="48x48" href="{prefix}{asset('favicon-48.png')}">
  <link rel="apple-touch-icon" href="{prefix}{asset('apple-touch-icon.png')}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">{banner}
  <link rel="stylesheet" href="{prefix}{asset('site.css')}">{script}{head}
</head>
<body>
  <header class="globalnav">
    <nav class="globalnav-inner" aria-label="Site">
      <a class="wordmark" href="{home}" lang="en">{BRAND}</a>
      <ul>
        <li><a href="{home}#apps">{esc(ui["nav_apps"])}</a></li>
        <li><a href="{prefix}privacy/">{esc(ui["nav_privacy"])}</a></li>
{about}{nav_contact}      </ul>
    </nav>
  </header>
{local_nav}
  <main>
{body}
  </main>
  <footer class="footer">
    <div class="footer-inner">
      <p>{esc(ui["trademark"])}</p>
      <div class="footer-row">
        <p>Copyright © {YEAR} {COMPANY}. {esc(ui["rights"])}</p>
        <ul>
          <li><a href="{home}#apps">{esc(ui["nav_apps"])}</a></li>
          <li><a href="{prefix}privacy/">{esc(ui["nav_privacy"])}</a></li>
{footer_contact}        </ul>
      </div>
    </div>
  </footer>
</body>
</html>
"""


def policy_source(app, L=None):
    """The app's privacy policy: content/privacy/<slug>.md, or its translation
    <slug>.<code>.md for a language that has one (None if it hasn't)."""
    code = (L or {}).get("code", "en")
    path = ROOT / "content/privacy" / (f"{app['slug']}.md" if code == "en" else f"{app['slug']}.{code}.md")
    return path if path.exists() else None


def policy_dir(app, L=None):
    """Folder of the policy a page in this language leads to: the translation
    where there is one, the English page otherwise."""
    if L and policy_source(app, L):
        return f"{lang_dir(app, L)}privacy/"
    return f"{app['slug']}/privacy/"


def local_nav(app, prefix, current, ui=UI_EN, home=None, policy=None):
    """`home` is the folder of the app page this nav leads back to (the
    page in the reader's language), `policy` that of the privacy policy."""
    here = ' aria-current="page"'
    home = home or f"{app['slug']}/"
    policy = policy or policy_dir(app)
    store = (f'\n        <li><a class="pill pill-small" href="{store_url(app)}">{esc(ui["app_store"])}</a></li>'
             if is_live(app) else "")
    return f"""  <nav class="localnav" aria-label="{esc(app['name'])}">
    <div class="localnav-inner">
      <a class="localnav-title" href="{prefix}{home}">{esc(app['name'])}</a>
      <ul>
        <li><a href="{prefix}{home}"{here if current == 'overview' else ''}>{esc(ui["overview"])}</a></li>
        <li><a href="{prefix}{policy}"{here if current == 'privacy' else ''}>{esc(ui["privacy"])}</a></li>{store}
      </ul>
    </div>
  </nav>"""


# Every page's public address, collected as pages are written, for sitemap.xml.
PAGE_URLS = []
# Page URL -> the day its HTML last changed. A page whose HTML is the same as
# on disk keeps the date the previous sitemap.xml gave it.
TODAY = datetime.date.today().isoformat()
LASTMOD = {}


def _old_lastmod():
    path = ROOT / "sitemap.xml"
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    return dict(re.findall(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", text))


OLD_LASTMOD = _old_lastmod()

# Search and AI crawlers named in robots.txt. "User-agent: *" already allows
# them; naming them says plainly that answer engines are welcome.
AI_CRAWLERS = [
    "Googlebot", "Bingbot", "Applebot", "Applebot-Extended", "Google-Extended",
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
    "Claude-User", "PerplexityBot", "Perplexity-User", "DuckAssistBot",
    "Amazonbot", "meta-externalagent", "MistralAI-User", "CCBot",
]
# IndexNow key (Bing, Yandex, Seznam, Naver): the file <key>.txt at the site
# root proves the site is ours, so changed URLs can be pushed to Bing at once.
INDEXNOW_KEY = "c1a7f0e2b9d84d5fa3e6b2c4d8f1a903"
# Page URL -> its language versions [(code, URL)], repeated in sitemap.xml.
ALTERNATES = {}


def write(path, text):
    if path.endswith(".html"):
        # The one official address of the page, so search engines don't treat
        # /aloud/ and /aloud/index.html as two pages.
        url = SITE_URL + path.removesuffix("index.html")
        text = text.replace("</head>", f'  <link rel="canonical" href="{url}">\n'
                                       f'  <meta property="og:url" content="{url}">\n</head>', 1)
        PAGE_URLS.append(url)
        old = ROOT / path
        same = old.exists() and old.read_text(encoding="utf-8") == text
        LASTMOD[url] = OLD_LASTMOD.get(url, TODAY) if same else TODAY
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def search_files():
    """sitemap.xml lists every page; robots.txt allows everything and points
    crawlers at the sitemap. Both are rebuilt from the pages just written.
    Pages that exist in several languages list them all, as in their <head>."""
    def entry(u):
        cluster = ALTERNATES.get(u)
        mod = f"\n    <lastmod>{LASTMOD[u]}</lastmod>" if u in LASTMOD else ""
        links = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{code}" href="{esc(url)}"/>'
            for code, url in (cluster + [("x-default", cluster[0][1])] if cluster else []))
        return f"  <url>\n    <loc>{esc(u)}</loc>{mod}{links}\n  </url>"

    urls = "\n".join(entry(u) for u in PAGE_URLS)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
          ' xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          f"{urls}\n</urlset>\n")
    bots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_CRAWLERS)
    write("robots.txt", f"User-agent: *\nAllow: /\n\n{bots}Sitemap: {SITE_URL}sitemap.xml\n")


# ---------------------------------------------------------------- pages

def home_page():
    p = ""
    principles = "\n".join(
        f"""      <li class="principle">
        <svg viewBox="0 0 28 28" aria-hidden="true">{svg}</svg>
        <h3>{name}.</h3>
        <p>{text}</p>
      </li>""" for name, text, svg in PRINCIPLES)

    tiles = []
    for app in APPS:
        w, h = shot_size(app)
        store = (f'<a class="pill pill-outline" href="{store_url(app)}">App Store</a>'
                 if is_live(app) else '<span class="pill pill-soon">Coming soon</span>')
        imgs = "".join(
            f'<img src="{p}{shot(app, n)}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
            for n in app["tile"])
        rating = rating_line(app, UI_EN, "tile-rating")
        rating = f"\n        {rating}" if rating else ""
        tiles.append(f"""      <article class="tile">
        <img class="app-icon" src="{p}{icon(app)}" width="256" height="256" alt="">
        <h3>{esc(app['name'])}</h3>
        <p class="tile-tagline">{esc(app['tagline'])}</p>{rating}
        <p class="tile-actions">
          <a class="pill" href="{p}{app['slug']}/">Learn more</a>
          {store}
        </p>
        <div class="tile-shots{' tile-shots-wide' if app.get('wide') else ''}">{imgs}</div>
      </article>""")

    body = f"""    <section class="hero">
      <p class="eyebrow">Built for iPhone</p>
      <h1>Apps that mind <br>their own business.</h1>
      <p class="hero-sub">Minimal iPhone apps with no accounts, no ads and no subscriptions.</p>
    </section>

    <section class="principles-wrap" aria-label="Principles">
      <ul class="principles">
{principles}
      </ul>
    </section>

    <section class="apps" id="apps">
      <h2 class="section-title">The apps.</h2>
      <div class="tiles">
{chr(10).join(tiles)}
      </div>
    </section>

    <section class="closing">
      <h2>We respect your privacy.</h2>
      <p>We don't know who you are, and we'd like to keep it that way. With no accounts, no analytics, and no ads, there's nothing about you for us, advertisers, or data brokers to see. And the apps never ask for your Instagram or Facebook password.</p>
      <p><a class="more" href="privacy/">Read our privacy policies</a></p>
    </section>

    <section class="about" id="about">
      <p class="eyebrow">About the name</p>
      <h2 class="about-word">cis·tron</h2>
      <p>A cistron is the stretch of DNA that does one complete job: it carries the instructions for a single protein. The word comes from biology's <i>cis</i>-<i>trans</i> test, and <i>cis</i> is Latin for “on this side”. That's the idea behind every app here: each does one job well, and does it on your side, on your iPhone.</p>
    </section>"""

    org = {"@type": "Organization", "@id": f"{SITE_URL}#org", "name": COMPANY,
           "alternateName": BRAND, "url": SITE_URL,
           "logo": f"{SITE_URL}assets/apple-touch-icon.png",
           **({"email": EMAIL} if EMAIL else {}),
           "sameAs": ["https://apps.apple.com/developer/id6787521132"]}
    apps = {"@type": "ItemList", "name": f"iPhone apps by {COMPANY}",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "url": f"{SITE_URL}{a['slug']}/",
                 "name": a["store_name"]} for i, a in enumerate(APPS, 1)]}
    write("index.html", page(
        prefix=p, title=f"{BRAND} · Apps for iPhone",
        description="Minimal iPhone apps that work on your phone, with no accounts, ads or tracking. "
                    "See who unfollowed you, count steps, time a watch or hear articles read aloud.",
        body=body, head=json_ld({"@graph": [org, apps]})))


def stars(review, ui=UI_EN):
    if "stars" not in review:
        return ""
    n = review["stars"]
    return f'            <p class="stars" aria-label="{esc(ui["review_stars"].format(n=n))}">{"★" * n}</p>\n'


def load_ratings():
    path = ROOT / "content" / "ratings.json"
    return json.loads(path.read_text())["apps"] if path.exists() else {}


RATINGS = load_ratings()


def app_rating(app):
    """(average to one decimal, number of ratings) for a live app rated at
    least MIN_RATING on the App Store, else None."""
    entry = RATINGS.get(app["id"]) if is_live(app) else None
    if not entry or not entry["count"]:
        return None
    average = decimal.Decimal(str(entry["average"])).quantize(
        decimal.Decimal("0.1"), rounding=decimal.ROUND_HALF_UP)
    return (float(average), entry["count"]) if average >= decimal.Decimal(str(MIN_RATING)) else None


def rating_line(app, ui, extra_class=""):
    """Five stars filled to the average, then the figure, e.g. ★★★★★ 4.8.
    Empty below MIN_RATING."""
    rating = app_rating(app)
    if not rating:
        return ""
    average, _ = rating
    fills = [min(max(average - i, 0), 1) for i in range(5)]
    stars_html = "".join(f'<span style="--fill: {f:.0%}">★</span>' for f in fills)
    figure = f"{average:.1f}".replace(".", ui["decimal"])
    classes = f"rating {extra_class}".strip()
    return (f'<p class="{classes}">'
            f'<span class="rating-stars" aria-hidden="true">{stars_html}</span> '
            f'<strong>{figure}</strong><span class="visually-hidden">{esc(ui["out_of_5"])}</span></p>')


def duo_showcase(app, p):
    """A row under the gallery: the app on the iPhone Duo, folded, half open
    and open flat (see `duo` in the notes at the top). It sits inside the
    gallery section, so the Light/Dark switch swaps these images along with
    the screenshots."""
    duo = app.get("duo")
    if not duo:
        return "", ""
    slug = app["slug"]

    def img(name, size, alt=""):
        light = f"{p}{versioned(f'assets/img/{slug}/duo/{name}-light.webp')}"
        dark_path = f"assets/img/{slug}/duo/{name}-dark.webp"
        dark = f"{p}{versioned(dark_path)}" if (ROOT / dark_path).exists() else light
        tag = (f'<img src="{light}" data-light="{light}" data-dark="{dark}" {size} '
               f'alt="{esc(alt)}" loading="lazy" decoding="async">')
        # An animated WebP next to the still (<name>-anim.webp) plays unless the visitor asked for reduced
        # motion, as in the gallery. (The Light/Dark switch swaps only the still; an app with both dark images
        # and animations would need a dark animation too.)
        anim = f"assets/img/{slug}/duo/{name}-anim.webp"
        if (ROOT / anim).exists():
            return (f'<picture><source srcset="{p}{versioned(anim)}" type="image/webp" '
                    f'media="(prefers-reduced-motion: no-preference)">{tag}</picture>')
        # A long animation is a video instead (<name>-anim.mp4, optionally .webm too): far smaller than an
        # animated WebP. The still is its poster; site.js plays it only while it is on screen and only when the
        # visitor hasn't asked for reduced motion, so without JavaScript the still shows.
        video = f"assets/img/{slug}/duo/{name}-anim.mp4"
        if (ROOT / video).exists():
            webm = f"assets/img/{slug}/duo/{name}-anim.webm"
            sources = (f'<source src="{p}{versioned(webm)}" type="video/webm">' if (ROOT / webm).exists() else "")
            sources += f'<source src="{p}{versioned(video)}" type="video/mp4">'
            return (f'<video {size} poster="{light}" muted loop playsinline preload="none" '
                    f'aria-label="{esc(alt)}" data-motion>{sources}</video>')
        return tag

    cover = 'width="699" height="1017"'
    inner = 'width="1427" height="1004"'
    tent = 'width="1017" height="699"'
    phones = []
    for pose, name, label, caption, alt in duo["items"]:
        if pose == "cover":
            art = (f'<div class="duo-closed"><div class="duo-screen">{img(name, cover, alt)}'
                   f'<span class="duo-camera"></span></div></div>')
        elif pose == "tent":
            # Standing on the nightstand, folded into a tent, hinge up: the cover screen in landscape.
            art = (f'<div class="duo-tent"><div class="duo-screen duo-screen-tent">{img(name, tent, alt)}'
                   f'<span class="duo-camera duo-camera-tent"></span></div></div>')
        elif pose == "book":
            art = (f"""<div class="duo-book">
                <div class="duo-half duo-half-left">{img(name, inner, alt)}</div>
                <div class="duo-half duo-half-right">{img(name, inner)}</div>
              </div>""")
        else:
            art = f'<div class="duo-flat">{img(name, inner, alt)}</div>'
        phones.append(f"""          <li>
            <figure>
              {art}
              <figcaption><strong>{esc(label)}</strong> {esc(caption)}</figcaption>
            </figure>
          </li>""")
    items = "\n".join(phones)
    row = f"""
      <div class="duo-row">
        <h2 class="duo-title">{esc(duo.get("title", "On iPhone Duo"))}</h2>
        <p class="duo-sub">{esc(duo["sub"])}</p>
        <ul class="duo-track">
{items}
        </ul>
      </div>"""
    return "", row


def proof_section(app, ui=UI_EN):
    """Stats and review excerpts for an app page; empty when it has neither."""
    stats, reviews = app.get("stats", []), app.get("reviews", [])
    if not stats and not reviews:
        return ""
    parts = []
    if stats:
        items = "".join(
            f"<li><strong>{esc(fig)}</strong><span>{esc(cap)}</span></li>" for fig, cap in stats)
        parts.append(f'      <ul class="stats">{items}</ul>')
    if reviews:
        cards = "\n".join(f"""        <li>
          <figure class="review">
{stars(r, ui)}            <blockquote><p>“{esc(r['quote'])}”</p></blockquote>
            <figcaption>{esc(r['source'])}</figcaption>
          </figure>
        </li>""" for r in reviews)
        single = " reviews-single" if len(reviews) == 1 else ""
        parts.append(f"""      <h2 class="proof-title">{esc(ui["what_people_say"])}</h2>
      <ul class="reviews{single}">
{cards}
      </ul>""")
    return '    <section class="proof">\n' + "\n".join(parts) + "\n    </section>\n"


def base_platform(app):
    """The platform line in English, e.g. "iPhone · iOS 17 or later"."""
    return next((a.get("platform") for a in APPS if a["slug"] == app["slug"]), None) \
        or UI_EN["platform"]


def app_structured_data(app, L, url, links):
    """schema.org SoftwareApplication + FAQPage for one language version."""
    store = store_url(app)
    lead, rest = app["intro"]
    software = {
        "@type": "SoftwareApplication",
        "@id": f"{SITE_URL}{app['slug']}/#app",
        "name": app["store_name"],
        "alternateName": app["name"],
        "url": url,
        "inLanguage": L["code"],
        "description": f"{lead}{'' if L['code'].startswith('zh') else ' '}{rest}",
        "applicationCategory": app.get("category", "UtilitiesApplication"),
        "operatingSystem": "iOS {}.0 or later".format(
            (re.findall(r"iOS (\d+)", base_platform(app)) or ["17"])[0]),
        "availableOnDevice": "iPhone",
        **({"downloadUrl": store, "installUrl": store, "sameAs": store} if is_live(app) else {}),
        "image": f"{SITE_URL}assets/img/{app['slug']}/icon.png",
        "screenshot": [SITE_URL + shot_path(app, i) for i in range(1, len(app["shots"]) + 1)],
        "featureList": [title for title, _ in app["features"]],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "@id": f"{SITE_URL}#org", "name": COMPANY,
                      "url": SITE_URL},
    }
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "inLanguage": L["code"],
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": blocks_html(a, links, "")}}
                       for q, a in L["faq"]],
    }
    return json_ld({"@graph": [software, faq]})


def app_page(base, langs=(), L=None):
    """An app's page. With a language file `L`, its `page` entries replace the
    English copy in APPS, and the page gains the FAQ, a link to the export
    guide, the language list, hreflang links and structured data."""
    L = L or {}
    app = {**base, **L.get("page", {})}
    ui = {**UI_EN, **L.get("ui", {})}
    folder = lang_dir(base, L) if L else f"{base['slug']}/"
    p = up(folder)
    dark = app.get("dark_shots", False)
    w, h = shot_size(app)

    def variants(i):
        if not dark:
            return ""
        return f' data-light="{p}{shot(app, i)}" data-dark="{p}{shot(app, i, dark=True)}"'

    def slide(i, alt):
        img = (f'<img src="{p}{shot(app, i)}"{variants(i)} width="{w}" height="{h}" alt="{esc(alt)}" '
               f'loading="{"eager" if i < 4 else "lazy"}" decoding="async">')
        # An animated WebP next to the still (assets/img/<slug>/NN-anim.webp) plays for everyone except people
        # who asked their system to reduce motion; they keep the still.
        anim = shot_path(app, i).replace(".webp", "-anim.webp")
        if (ROOT / anim).exists():
            return (f'<picture><source srcset="{p}{versioned(anim)}" type="image/webp" '
                    f'media="(prefers-reduced-motion: no-preference)">{img}</picture>')
        return img

    shots = "\n".join(f"          <li>{slide(i, alt)}</li>" for i, alt in enumerate(app["shots"], 1))
    toggle = f"""
        <div class="appearance-toggle" role="group" aria-label="{esc(ui["appearance"])}">
          <button type="button" data-appearance="light" aria-pressed="true">{esc(ui["light"])}</button>
          <button type="button" data-appearance="dark" aria-pressed="false">{esc(ui["dark"])}</button>
        </div>""" if dark else ""
    duo_button, duo_dialog = duo_showcase(app, p)
    features = "\n".join(
        f"""        <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>""" for t, d in app["features"])
    privacy = "\n".join(f"          <li>{esc(b)}</li>" for b in app["privacy"])
    others = "\n".join(
        f"""        <li><a href="{p}{o['slug']}/"><img class="app-icon" src="{p}{icon(o)}" width="256" height="256" alt=""><span>{esc(o['name'])}</span></a></li>"""
        for o in APPS if o is not base)
    note = f'\n      <p class="note">{esc(app["note"])}</p>' if app["note"] else ""
    proof = proof_section(app, ui)
    why = ""
    if "why" in app:
        heading, text = app["why"]
        why = f"""    <section class="why">
      <h2>{esc(heading)}</h2>
      <p>{esc(text)}</p>
    </section>

"""
    access = ""
    if "access" in app:
        eyebrow, heading, text = app["access"]
        access = f"""    <section class="access">
      <p class="eyebrow">{esc(eyebrow)}</p>
      <h2>{esc(heading)}</h2>
      <p>{inline_md(text)}</p>
    </section>

"""
    lead, rest = app["intro"]
    gap = "" if L.get("code", "").startswith("zh") else " "   # no space after a Chinese full stop
    if is_live(app):
        meta = app["pricing"]
        store = f'<a class="pill pill-large" href="{store_url(app)}">{esc(ui["view_on_store"])}</a>'
    else:
        meta = ui["soon"]
        store = f'<span class="pill pill-large pill-soon">{esc(ui["coming_soon"])}</span>'
    policy = policy_dir(base, L)
    privacy_href = "privacy/" if policy == f"{folder}privacy/" else f"{p}{policy}"
    hero_rating = rating_line(app, ui)
    hero_rating = f"\n      {hero_rating}" if hero_rating else ""

    guide_link = faq = languages = head = ""
    if L:
        links = {"store": store_url(base), "privacy": f"{p}{policy}"}
        if "guide" in L:
            links["guide"] = f"{p}{guide_dir(base, L)}"
            guide_link = (f'\n      <p class="intro-link"><a class="more" href="{links["guide"]}">'
                          f'{esc(L["guide_link"])}</a></p>')
        faq = faq_section(L, links, ui)
        if len(langs) > 1:
            languages = "\n" + language_nav(langs, L, p, lambda x: lang_dir(base, x))
        url = SITE_URL + folder
        cluster = alternates(langs, lambda x: SITE_URL + lang_dir(base, x))
        ALTERNATES[url] = cluster
        absolute = {"store": store_url(base), "privacy": f"{SITE_URL}{policy}"}
        if "guide" in L:
            absolute["guide"] = SITE_URL + guide_dir(base, L)
        head = "\n".join([f'  <meta property="og:locale" content="{L["og_locale"]}">',
                          hreflang_links(cluster),
                          app_structured_data(app, L, url, absolute)])

    promo = ""
    if video := app.get("video"):
        wide, high = video.get("size", (1920, 1080))          # a film of a game held sideways is wider than 16:9
        shape = f' style="aspect-ratio: {wide} / {high}"' if (wide, high) != (1920, 1080) else ""
        promo = f"""
    <section class="promo">
      <h2>{esc(video["title"])}</h2>
      <video controls playsinline preload="metadata" width="{wide}" height="{high}"{shape} poster="{p}{versioned(video["poster"])}" aria-label="{esc(video["label"])}">
        <source src="{p}{versioned(video["src"])}" type="video/mp4">
      </video>
    </section>
"""

    body = f"""    <section class="app-hero">
      <img class="app-icon app-icon-large" src="{p}{icon(app)}" width="256" height="256" alt="{esc(app['name'])} app icon">
      <h1>{esc(app['name'])}</h1>
      <p class="app-tagline">{esc(app['tagline'])}</p>{hero_rating}
      <p class="app-meta">{esc(meta)} · {esc(app.get("platform", ui["platform"]))}</p>
      <p>{store}</p>
    </section>

    <section class="gallery{' gallery-wide' if app.get('wide') else ''}" data-gallery aria-label="{esc(ui["screenshots"])}">
      <ul class="gallery-track" tabindex="0">
{shots}
      </ul>
      <div class="gallery-controls">{duo_button}{toggle}
        <div class="gallery-paddles">
          <button type="button" data-prev aria-label="{esc(ui["prev"])}"><svg viewBox="0 0 36 36" aria-hidden="true"><path d="M20.5 11 13.5 18l7 7"/></svg></button>
          <button type="button" data-next aria-label="{esc(ui["next"])}"><svg viewBox="0 0 36 36" aria-hidden="true"><path d="M15.5 11l7 7-7 7"/></svg></button>
        </div>
      </div>{duo_dialog}
    </section>

    <section class="intro">
      <p><strong>{esc(lead)}</strong>{gap}{esc(rest)}</p>{guide_link}
    </section>
{promo}
    <section class="features">
      <ul>
{features}
      </ul>
    </section>

{why}{access}{proof}{faq}
    <section class="privacy-card">
      <div>
        <p class="eyebrow">{esc(ui["privacy_eyebrow"])}</p>
        <h2>{esc(app['privacy_title'])}</h2>
        <p><a class="more" href="{privacy_href}">{esc(ui["read_policy"])}</a></p>
      </div>
      <ul class="checks">
{privacy}
      </ul>
    </section>
{note}{languages}
    <section class="more-apps">
      <h2>{esc(ui["more_apps"])}</h2>
      <ul>
{others}
      </ul>
    </section>"""

    write(f"{folder}index.html", page(
        prefix=p, title=f"{app['name']}: {app['tagline']}",
        description=f"{lead}{gap}{rest}", body=body,
        local_nav=local_nav(base, p, "overview", ui, folder, policy),
        app_id=app["id"] if is_live(app) else None, scripts=True,
        lang=L.get("code", "en"), ui=ui, head=head))


def guide_page(base, langs, L):
    """Step by step: how to get the data the app reads, in one language."""
    app = {**base, **L.get("page", {})}
    ui = {**UI_EN, **L.get("ui", {})}
    g = L["guide"]
    folder = guide_dir(base, L)
    home = lang_dir(base, L)
    p = up(folder)
    store = store_url(base)
    links = {"app": f"{p}{home}", "store": store, "privacy": f"{p}{policy_dir(base, L)}"}
    store_pill = (f'<a class="pill" href="{store}">{esc(ui["view_on_store"])}</a>' if is_live(base)
                  else f'<span class="pill pill-soon">{esc(ui["coming_soon"])}</span>')

    summary = "\n".join(
        f"          <div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in g["choose"])
    steps = "\n".join(f"""        <li id="step-{i}">
          <h2>{esc(title)}</h2>
          <p>{rich(text, links)}</p>
        </li>""" for i, (title, text) in enumerate(g["steps"], 1))
    tips = "\n".join(f"""        <div>
          <h3>{esc(title)}</h3>
          <p>{rich(text, links)}</p>
        </div>""" for title, text in g["tips"])

    body = f"""    <article class="guide">
      <p class="eyebrow"><a href="{p}{home}">{esc(app['name'])}</a></p>
      <h1>{esc(g['title'])}</h1>
      <p class="guide-lead">{rich(g['lead'], links)}</p>
      <div class="guide-summary">
        <p class="guide-summary-title">{esc(ui['summary'])}</p>
        <dl>
{summary}
        </dl>
      </div>
      <ol class="guide-steps">
{steps}
      </ol>
      <h2 class="guide-tips-title">{esc(ui['tips'])}</h2>
      <div class="guide-tips">
{tips}
      </div>
      <p class="guide-updated">{esc(g['updated'])}</p>
      <aside class="guide-cta">
        <img class="app-icon" src="{p}{icon(base)}" width="256" height="256" alt="">
        <h2>{esc(g['cta_title'])}</h2>
        <p>{esc(g['cta_text'])}</p>
        <p class="guide-cta-actions">
          {store_pill}
          <a class="more" href="{p}{home}">{esc(ui['cta_more'].format(name=app['name']))}</a>
        </p>
      </aside>
    </article>

{language_nav(langs, L, p, lambda x: guide_dir(base, x))}"""

    url = SITE_URL + folder
    cluster = alternates(langs, lambda x: SITE_URL + guide_dir(base, x))
    ALTERNATES[url] = cluster
    howto = json_ld({
        "@type": "HowTo",
        "name": g["title"],
        "description": g["description"],
        "inLanguage": L["code"],
        "url": url,
        "step": [{"@type": "HowToStep", "position": i, "name": title, "text": plain(text),
                  "url": f"{url}#step-{i}"}
                 for i, (title, text) in enumerate(g["steps"], 1)],
    })
    head = "\n".join([f'  <meta property="og:locale" content="{L["og_locale"]}">',
                      hreflang_links(cluster), howto])
    write(f"{folder}index.html", page(
        prefix=p, title=g["title"], description=g["description"], body=body,
        local_nav=local_nav(base, p, "guide", ui, home, policy_dir(base, L)),
        app_id=base["id"] if is_live(base) else None,
        lang=L["code"], ui=ui, head=head))


def privacy_description(app):
    """Search snippet for a privacy page. Bing asks for 150-160 characters, so a
    short network line gets a general sentence added."""
    text = f"How {app['name']} handles your information: {app['network']}"
    if len(text) < 140:
        for tail in (" See what stays on your iPhone and what it sends.", " See what stays on your iPhone."):
            if len(text + tail) <= 160:
                return text + tail
    return text


def privacy_page(app, langs=(), L=None):
    """The English policy, or with `L` its translation. A translated policy
    says that the English text is the original; the texts around it are the
    language file's `policy` (title, heading, description, note)."""
    L = L or {}
    t = L.get("policy", {})
    ui = {**UI_EN, **L.get("ui", {})}
    folder = policy_dir(app, L)
    p = up(folder)
    source = policy_source(app, L).read_text(encoding="utf-8")
    if EMAIL:
        source = source.replace("{{email}}", EMAIL)
    else:
        source = re.sub(r"\n## (?:Contact|联系方式)\n.*?(?=\n## |\Z)", "\n", source, flags=re.S)
    _, date, content = md_to_html(source)
    english = f"{p}{app['slug']}/privacy/"
    note = f'<br>{rich(t["note"], {"english": english})}' if t else ""
    # The languages the policy can be read in, once there are two of them.
    versions = [x for x in langs if policy_source(app, x)]
    languages = head = ""
    if len(versions) > 1:
        here = next(x for x in versions if x["code"] == L.get("code", "en"))
        cluster = alternates(versions, lambda x: SITE_URL + policy_dir(app, x))
        ALTERNATES[SITE_URL + folder] = cluster
        languages = "\n" + language_nav(versions, here, p, lambda x: policy_dir(app, x))
        head = f'  <meta property="og:locale" content="{here["og_locale"]}">\n' + hreflang_links(cluster)
    body = f"""    <article class="policy">
      <p class="eyebrow"><a href="../">{esc(app['name'])}</a></p>
      <h1>{esc(t.get("heading", "Privacy Policy"))}</h1>
      <p class="policy-date">{esc(date)}{note}</p>
{content}
    </article>{languages}"""
    write(f"{folder}index.html", page(
        prefix=p, title=t.get("title", f"{app['name']} Privacy Policy"),
        description=t.get("description") or privacy_description(app),
        body=body, local_nav=local_nav(app, p, "privacy", ui, lang_dir(app, L) if L else None, folder),
        app_id=app["id"] if is_live(app) else None,
        lang=L.get("code", "en"), ui=ui, head=head))


def privacy_index():
    p = "../"
    rows = "\n".join(f"""        <li>
          <a class="policy-row" href="{p}{app['slug']}/privacy/">
            <img class="app-icon" src="{p}{icon(app)}" width="256" height="256" alt="">
            <span class="policy-row-text">
              <strong>{esc(app['name'])}</strong>
              <span>{esc(app['network'])}</span>
            </span>
            <span class="policy-row-link">Privacy policy</span>
          </a>
        </li>""" for app in APPS)
    body = f"""    <section class="privacy-hero">
      <h1>Privacy.</h1>
      <p class="hero-sub">None of these apps has accounts, analytics, advertising, or tracking. We run no servers, so your data never reaches us.</p>
    </section>

    <section class="policies">
      <h2>What leaves your iPhone</h2>
      <ul>
{rows}
      </ul>
    </section>"""
    write("privacy/index.html", page(
        prefix=p, title=f"Privacy · {BRAND}",
        description="What each Cistron app sends over the network, if anything, and what stays on your iPhone, "
                    "with a link to every app's full privacy policy in plain words.",
        body=body))


def faq_text(blocks):
    """An FAQ answer as plain Markdown, for llms-full.txt."""
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append(plain(b))
        else:
            out.append("\n".join(f"{i}. {plain(x)}" for i, x in enumerate(b, 1)))
    return "\n\n".join(out)


def llms_files(all_langs):
    """llms.txt (llmstxt.org): a short Markdown map of the site for AI
    assistants, and llms-full.txt with every app's facts, FAQ and guide in
    English, so an assistant can answer from one file."""
    short = [f"# {BRAND}",
             "",
             f"> {BRAND} ({COMPANY}) makes minimal iPhone apps that work on the device. "
             "None of them has accounts, ads, analytics or tracking, and none is a "
             "subscription: each is free to download, and some have one optional "
             "one-time purchase.",
             "",
             f"Contact: {EMAIL}" if EMAIL else "",
             "",
             "## Apps", ""]
    full = [f"# {BRAND}: every app, in full", "",
            f"> {BRAND} ({COMPANY}) makes minimal iPhone apps that work on the device, "
            "with no accounts, ads, analytics, tracking or subscriptions.", ""]
    for app in APPS:
        langs = all_langs[app["slug"]]
        url = f"{SITE_URL}{app['slug']}/"
        lead, rest = app["intro"]
        status = (f"{app['pricing']}. App Store: {store_url(app)}" if is_live(app)
                  else "Coming soon to the App Store")
        short.append(f"- [{app['store_name']}]({url}): {app['tagline']} {lead} "
                     f"{status}.")
        full += [f"## {app['store_name']}", "",
                 f"Page: {url}",
                 f"Price: {app['pricing'] if is_live(app) else 'not released yet'}",
                 *([f"App Store rating: {app_rating(app)[0]:.1f} out of 5"]
                   if app_rating(app) else []),
                 f"Runs on: {app.get('platform', UI_EN['platform'])}",
                 *( [f"App Store: {store_url(app)}"] if is_live(app) else [] ),
                 f"Privacy policy: {url}privacy/",
                 f"What it sends over the network: {app['network']}"]
        if len(langs) > 1:
            full.append("This page in other languages: " + ", ".join(
                f"{L['name']} {SITE_URL}{lang_dir(app, L)}" for L in langs[1:]))
        full += ["", f"{lead} {rest}", "", "### Features", ""]
        full += [f"- **{t}.** {d}" for t, d in app["features"]]
        full += ["", f"### Privacy: {app['privacy_title']}", ""]
        full += [f"- {b}" for b in app["privacy"]]
        if app.get("note"):
            full += ["", app["note"]]
        if app.get("access"):
            full += ["", f"### {app['access'][1]}", "", app["access"][2]]
        en = next((L for L in langs if L["code"] == "en"), None)
        if en:
            full += ["", "### Questions and answers", ""]
            for q, a in en["faq"]:
                full += [f"**{q}**", "", faq_text(a), ""]
            if "guide" in en:
                g = en["guide"]
                full += [f"### {g['title']}", "", f"Guide: {SITE_URL}{guide_dir(app, en)}", "",
                         plain(g["lead"]), ""]
                full += [f"{i}. **{t}.** {plain(x)}" for i, (t, x) in enumerate(g["steps"], 1)]
                full += [""]
                short.append(f"  - Guide: [{g['title']}]({SITE_URL}{guide_dir(app, en)})")
        full.append("")
    short += ["", "## More", "",
              f"- [Privacy policies]({SITE_URL}privacy/): what each app sends over the network, if anything",
              f"- [Everything in one file]({SITE_URL}llms-full.txt): each app's features, privacy, FAQ and guide",
              ""]
    write("llms.txt", "\n".join(short))
    write("llms-full.txt", "\n".join(full))


if __name__ == "__main__":
    home_page()
    privacy_index()
    all_langs = {}
    for app in APPS:
        langs = all_langs[app["slug"]] = load_languages(app)
        for L in langs:
            app_page(app, langs, L)
            if "guide" in L:
                guide_page(app, langs, L)
        if not langs:
            app_page(app)
        privacy_page(app, langs)
        for L in langs:
            if L["code"] != "en" and policy_source(app, L):
                privacy_page(app, langs, L)
    llms_files(all_langs)
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY)
    search_files()
