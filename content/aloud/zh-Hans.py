# Aloud in Simplified Chinese (你, as in the app and the App Store text). Keys
# are explained in content/unfollowers/en.py; facts to keep true are in en.py.
# Button names are the app's Chinese strings (Aloud/Localizable.xcstrings).
#
# One fact is particular to this page: since 3.7 the natural voice Yun reads
# Simplified Chinese (Mandarin). Traditional Chinese keeps the iPhone's own voice
# unless the reader chooses the natural one in 设置 › 按语言选择语音.
# The Serif / Sans / Rounded choice changes only Latin letters: don't offer a
# choice of font here. The app's screens are in Simplified Chinese since 3.6.
# Apple's words are those of iOS 27 (锁屏, 共享, 打开方式, “文件”App).

UI = {
    "nav_apps": "App",
    "nav_privacy": "隐私",
    "nav_about": "关于",
    "nav_contact": "联系",
    "trademark": "Instagram 和 Facebook 是 Meta Platforms, Inc. 的商标。Unfollowers 和 "
                 "Unfriended 是独立的 App，与 Meta 没有关联，也未获得 Meta 的认可或赞助。",
    "rights": "保留所有权利。",
    "overview": "概览",
    "privacy": "隐私",
    "app_store": "App Store",
    "view_on_store": "在 App Store 中查看",
    "coming_soon": "即将在 App Store 推出",
    "soon": "即将推出",
    "platform": "iPhone · iOS 17 或更高版本",
    "screenshots": "截屏",
    "prev": "上一组截屏",
    "next": "下一组截屏",
    "privacy_eyebrow": "隐私",
    "read_policy": "阅读隐私政策",
    "what_people_say": "用户评价",
    "more_apps": "更多 App",
    "languages": "语言",
    "faq": "常见问题",
    "summary": "Aloud 能读什么",
    "tips": "使用提示",
    "cta_more": "进一步了解 {name}",
    "appearance": "截屏外观",
    "light": "浅色",
    "dark": "深色",
    "out_of_5": "（满分 5 分）",
    "review_stars": "{n} 星（满分 5 星）",
    "decimal": ".",
}

L = {
    "name": "简体中文",
    "path": "zh-hans/",
    "og_locale": "zh_CN",
    "also": ["zh"],   # the only Chinese page, so it answers every kind of Chinese
    "ui": UI,
    "page": {
        "video": None,   # the film is in English; it stays on the English page
        "shots_dir": "zh-Hans",
        "tagline": "凡是你能读的，都能读给你听。",
        "pricing": "免费试用 · 一次购买解锁",
        "platform": "iPhone 和 iPad · iOS 17 或更高版本",
        "intro": (
            "共享文章、打开 PDF、扫描页面，或粘贴任何文本。",
            "Aloud 会一句一句读给你听，并始终记住你听到哪里。中文、英语和另外三十种语言都由"
            "自然语音朗读，语音在你的 iPhone 上生成。",
        ),
        "features": [
            ("在设备上生成的自然语音",
             "一个语音朗读中文，十个语音朗读英语，四个语音朗读日语、法语等另外三十种语言。"
             "朗读不经过服务器，所以在飞行模式下也能继续。"),
            ("文章、PDF 和图书",
             "从任意浏览器共享，从“文件”App 打开 PDF 和 EPUB 图书，用相机扫描印刷页面，"
             "或粘贴你自己的文本。"),
            ("边听边看",
             "正在朗读的句子会高亮显示。按住页边的刻度并滑动，就能前往整篇内容的任意位置。"),
            ("想快就快",
             "速度从 0.5× 到 3×，声音不会变尖。需要时，还可以缩短每个句号后的停顿。"),
            ("锁屏也能听",
             "屏幕锁定后继续朗读。可以用锁屏和 AirPods 控制播放，也可以设定睡眠定时，"
             "让声音渐弱后停止。"),
            ("每台设备上都有",
             "iCloud 同步是可选功能，会把你的书架以纯文本文件保存在你自己的 iCloud 云盘中。"),
        ],
        "privacy_title": "你的文档始终由你保管。",
        "privacy": [
            "语音在你的 iPhone 上生成。你的文档绝不会为了朗读而上传。",
            "语音从公共服务器下载一次。你共享的文章从原网站获取，和浏览器一样。",
            "没有账户，没有数据分析，没有广告，没有跟踪。",
        ],
        "note": "",
        # Word for word, trimmed with "……"; the English page has it in translation.
        "reviews": [
            {"stars": 5, "source": "App Store 评论，香港",
             "quote": "太难得了，支持简体中文后简直太方便了……"},
        ],
        "why": (
            "没有服务器，也没有订阅。",
            "许多热门的文字转语音 App 在自己的服务器上生成语音，所以你要听的文章和文档会先"
            "上传到那里。它们的高级版订阅可能要每年 139 美元，或每月 29 美元，一年将近 350 "
            "美元。Aloud 直接在你的 iPhone 上生成语音，你读的内容不会为了朗读而发送到任何"
            "地方。Aloud 也没有订阅，只有一项可选的购买，可以永久取消数量限制。",
        ),
        "access": (
            "无障碍",
            "深受盲人社区信赖。",
            "许多盲人和低视力读者用 Aloud 来听读。如果你是盲人或低视力者，想免费获得完整版，"
            "请发邮件到 cistron.support@icloud.com。",
        ),
        "shots": [
            "凡是你能读的，都能读给你听。文章、PDF 和笔记，在你的 iPhone 上一句一句读出来。",
            "攒下的文章，慢慢听完。通勤、散步或洗碗的时候，都可以听。",
            "离线也能朗读，坐飞机也能听。自然语音只需下载一次，之后没有网络也能朗读。",
            "没有订阅，没有广告，也不跟踪你。不用注册账户，不会自动续费，也不收集你读的任何内容。",
            "自然语音，朗读 32 种语言。中文由 Yun 朗读，10 个语音朗读英语，4 个语音朗读日语、法语等 30 种语言。",
            "想自己看，就用阅读模式。阅读模式会隐藏播放器，文字大小、纸张颜色和栏宽都可以调整。",
            "听得更快，最高 3 倍速。速度从 0.5× 到 3×，还可以缩短句间停顿。30 分钟的文章，散步 15 分钟就能听完。",
            "每台设备上，都有你的书架。只需打开 iCloud 同步。每篇内容还会以纯文本文件存入 iCloud 云盘。",
            "外文文章，对照中文来读。在 iPhone 上翻译，原文和译文逐句对照，两种语言都可以朗读。",
        ],
        "duo": {
            "title": "在 iPhone Duo 上",
            "sub": "外屏是一个播放器，打开后显示左右两页。",
            "items": [
                ("cover", "cover", "合上", "语音在外屏上继续朗读。",
                 "iPhone Duo 外屏上的 Aloud：语音继续朗读，并显示播放控件。"),
                ("book", "spread", "半开", "左右两页相对，任何角度都可以。",
                 "半开的 iPhone Duo 上的 Aloud：左右两页相对。"),
                ("flat", "spread", "打开", "打开翻译后，原文和译文并排显示。",
                 "打开的 iPhone Duo 上的 Aloud：左页是西班牙语原文，右页是英语译文，逐行对应。"),
            ],
        },
    },
    # The frame of content/privacy/aloud.zh-Hans.md, a translation of aloud.md:
    # change both together.
    "policy": {
        "title": "Aloud 隐私政策",
        "heading": "隐私政策",
        "description": "Aloud 如何处理你的信息：不收集任何数据，没有账户，没有数据分析。文档留在你的 iPhone "
                       "上，网络只用来下载语音和获取你添加的文章。",
        "note": "本页是[英文版隐私政策](english)的中文译文。如有出入，以英文版为准。",
    },
    "guide_link": "如何在 iPhone 上听文章、PDF 和 EPUB 图书",
    "faq": [
        ("iPhone 上有没有不用订阅的文字转语音 App？", [
            "Aloud 可以朗读文章、PDF、EPUB 图书和任何文本。App 可以免费下载，一次 App 内购买"
            "即可永久取消数量限制。没有订阅，也不会自动续费。",
            "中文、英语和另外三十种语言都由自然语音朗读。语音在你的 iPhone 或 iPad 上生成，所以你读的内容绝不会为了朗读而上传，没有网络也能听。"
            "不需要账户，没有广告，也没有跟踪。",
        ]),
        ("怎样在 iPhone 上听文章？", [
            [
                "在 Safari 浏览器或其他 App 中打开文章。",
                "轻点**共享**，然后轻点 **Aloud**。",
                "打开 Aloud，轻点播放。正在朗读的句子会高亮显示。",
            ],
            "从 Safari 浏览器共享时，Aloud 会按 Safari 显示的页面来朗读，所以需要登录才能看的"
            "文章也可以。从 Facebook、Messenger 或 Instagram App 共享的链接也能使用。"
            "[分步指南](guide)。",
        ]),
        ("Aloud 能把 EPUB 变成有声书吗？", [
            "可以。在“文件”App 中按住 EPUB，轻点**共享**，然后轻点 **Aloud**。在 iOS 26 或更高"
            "版本上，也可以使用**打开方式** › **Aloud**。你还可以在 Aloud 中轻点 **+** › "
            "**导入文件**。Aloud 会保留图书的封面和章节。**章节**列表会显示每一章要听多久，"
            "你可以从任意一章开始。Aloud 会记住你听到哪里，长篇图书也能像有声书一样播放。",
            "从书店购买的带有 DRM 保护的图书，其他 App 都无法打开，Aloud 也不例外。没有 DRM "
            "保护的 EPUB 可以使用，例如 Project Gutenberg 或 Standard Ebooks 提供的图书。",
        ]),
        ("Aloud 能朗读 PDF 吗？扫描版也可以吗？", [
            "可以。在“文件”App 中把 PDF 共享到 Aloud，或在 Aloud 中轻点 **+** › **导入文件**。"
            "Aloud 会按正确的顺序朗读文字。如果是扫描版 PDF，会先在设备上识别文字。",
        ]),
        ("Aloud 能朗读印刷页面或照片吗？", [
            "可以。在 Aloud 中轻点 **+** › **扫描页面**，然后把相机对准页面。也可以轻点 **+** › "
            "**朗读照片中的文字**，选择照片或截屏。Aloud 会识别文字并读给你听。多页会合成一篇内容。",
            "文字在你的 iPhone 上识别，Aloud 不会保留图片。希腊语等少数语言目前还无法从图片中识别。",
        ]),
        ("Aloud 可以离线使用吗？", [
            "可以。每个自然语音只需下载一次，在你第一次使用时下载。之后语音在你的 iPhone 上生成，"
            "所以在飞行模式下、地铁里或飞机上都能朗读。获取新文章仍需要联网，已经在书架上的内容"
            "则不需要。",
        ]),
        ("Aloud 能朗读哪些语言？", [
            "一个自然语音朗读中文（普通话），十个朗读英语，另外四个朗读三十种其他语言，包括日语、"
            "韩语、法语、德语、西班牙语、俄语和阿拉伯语。繁体中文默认由 iPhone 自带的语音朗读。在"
            "**设置** › **按语言选择语音**中，你可以为每种语言换成喜欢的语音。App 界面有简体中文、英语、"
            "德语、西班牙语、法语、意大利语和葡萄牙语。",
        ]),
        ("Aloud 能翻译我正在读的内容吗？", [
            "可以，需要 iOS 18 或更高版本。在阅读页面轻点翻译按钮，然后在**翻译成**下面选择一种"
            "语言。Apple 的翻译功能在你的 iPhone 上完成翻译，内容不会发送到任何地方。页面会显示"
            "每个句子和它的译文。打开**朗读译文**，就可以听译文；关闭后，听到的是原文。",
        ]),
        ("Aloud 最快能读多快？", [
            "从 0.5× 到 3×，声音不会变尖。**缩短停顿**会减少句子之间的空白。用 2× 速度，30 分钟的文章，"
            "散步 15 分钟就能听完。",
        ]),
        ("Aloud 是免费的吗？", [
            "Aloud 可以免费下载，包含所有语音和功能。免费书架可以同时放三篇内容。购买一次"
            "**解锁 Aloud**，就能取消数量限制。没有订阅。[在 App Store 中查看](store)。",
        ]),
        ("可以把 Pocket 或 Instapaper 的阅读列表带过来吗？", [
            "可以。先从 Instapaper、Raindrop 或浏览器导出书签，然后在 Aloud 中打开**设置** › "
            "**从文件导入**。Pocket 已在 2025 年停止服务，如果你之前保存过导出文件，也可以使用。"
            "ZIP 文件不用解压，可以直接导入。Aloud 会把所有链接排好队，逐篇获取文章。免费书架"
            "可以放三篇内容，其余的会等到你解锁 Aloud 或移除一篇内容后再加入。",
        ]),
        ("Aloud 会上传我的文档吗？", [
            "不会。语音在你的 iPhone 上生成。扫描页面和照片中的文字也在 iPhone 上识别，图片不会"
            "保留。Aloud 从公共服务器下载每个自然语音一次，并从原网站获取你共享的文章，和浏览器"
            "一样。**通过 iCloud 同步**是可选功能，会把你的书架以纯文本文件保存在你自己的 iCloud "
            "云盘中。[隐私政策](privacy)。",
        ]),
    ],
    "guide": {
        "slug": "listen-to-articles-and-books",
        "title": "如何在 iPhone 上听文章、PDF 和 EPUB 图书",
        "description": "分步说明：从 Safari 浏览器共享文章、打开 PDF 或 EPUB、扫描页面或粘贴任何"
                       "文本，让 Aloud 按你的速度读给你听，离线也可以。",
        "lead": "凡是你能读的，Aloud 都能读给你听：网页文章、PDF、EPUB 图书、印刷页面，或你粘贴的"
                "文本。语音在你的 iPhone 上生成，所以离线也能使用，你读的内容绝不会为了朗读而上传。"
                "下面逐一介绍每种内容怎么听。",
        "choose": [
            ("文章", "从 Safari 浏览器或其他 App 共享"),
            ("PDF 和 EPUB", "从“文件”App 共享"),
            ("印刷页面", "用相机扫描"),
            ("任何文本", "直接粘贴"),
        ],
        "steps": [
            ("安装 Aloud",
             "从 [App Store 下载 Aloud](store)。Aloud 可以在 iPhone 和 iPad 上使用，需要 iOS 17 "
             "或更高版本。第一次播放中文、英语等语言的内容时，会下载一次自然语音，之后离线也能使用。"),
            ("共享文章",
             "在 Safari 浏览器或其他 App 中打开文章，轻点**共享**，然后轻点 **Aloud**。文章会加入"
             "书架，不带菜单、广告和评论。从 Safari 浏览器共享时，Aloud 朗读的就是你看到的页面，"
             "所以登录后才能看的文章也可以。"),
            ("打开 PDF 或 EPUB",
             "在“文件”App 中按住 PDF 或 EPUB，轻点**共享**，然后轻点 **Aloud**。下次打开 Aloud 时，"
             "文件就在你的书架上。在 iOS 26 或更高版本上，EPUB 也可以使用**打开方式** › **Aloud**。"
             "你还可以在 Aloud 中轻点 **+** › **导入文件**。扫描版 PDF 会在设备上识别文字，EPUB "
             "图书会保留封面和章节。"),
            ("扫描印刷页面",
             "轻点 **+** › **扫描页面**，然后把相机对准页面。你可以连续扫描多页，它们会合成一篇"
             "内容。已有的照片和截屏，可以用**朗读照片中的文字**来读。文字在你的 iPhone 上识别，"
             "图片不会保留。"),
            ("粘贴任何文本",
             "轻点 **+** › **粘贴文本**，可以粘贴笔记、邮件或任何拷贝的内容。**粘贴链接**用来粘贴网址。"),
            ("开始播放",
             "打开一篇内容，轻点播放。正在朗读的句子会高亮显示，其余文字颜色较浅。按住页边的刻度"
             "并滑动，就能前往整篇内容的任意位置。读书时，轻点 ••• 菜单中的**章节**，可以从任意"
             "一章开始。"),
            ("设定速度",
             "轻点速度按钮，在 0.5× 到 3× 之间选择。打开**缩短停顿**，可以减少句子之间的空白。"),
            ("锁定 iPhone",
             "屏幕锁定后，Aloud 会继续朗读。你可以用锁屏或 AirPods 控制播放。如果在床上听，可以"
             "设定**睡眠定时**：时间一到，声音会渐弱并停止。"),
            ("需要时翻译",
             "在 iOS 18 或更高版本上，轻点翻译按钮，在**翻译成**下面选择一种语言。每个句子都会和"
             "译文一起显示。打开**朗读译文**，语音就会改读译文。"),
        ],
        "tips": [
            ("记住你的位置",
             "每篇内容都会记住你停在哪里。你可以在文章和图书之间切换，回来时仍从同一句开始。"),
            ("阅读模式",
             "轻点眼镜按钮可以隐藏播放器，自己阅读页面。在**外观**中可以选择文字大小、纸张和栏宽。"),
            ("你的阅读列表",
             "从 Instapaper、Raindrop、浏览器书签或以前的 Pocket 导出的链接，可以通过**设置** › "
             "**从文件导入**加入 Aloud，ZIP 文件也可以。"),
            ("免费试用",
             "免费书架可以放三篇内容。购买一次就能取消数量限制，没有订阅。"),
        ],
        "updated": "适用于 Aloud 3.6，写于 2026 年 12 月。",
        "cta_title": "把你的阅读列表听完",
        "cta_text": "Aloud 会把文章、PDF 和 EPUB 图书读给你听。离线也能使用，只需付费一次，没有订阅。",
    },
}
