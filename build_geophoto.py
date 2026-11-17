#!/usr/bin/env python3
"""Writes the six pages of the Geophoto site into ./geophoto/, served at
https://phaooo.github.io/geophoto/ as part of the personal homepage.

    python3 build_geophoto.py

All the copy (Chinese, English, Japanese) lives in this file; the stylesheet, the script and
the pictures in geophoto/assets/ are kept by hand. Standard library only.
"""

from html import escape
from pathlib import Path

# Where the folder will be served from, with a trailing slash — for example
# "https://example.com/geophoto/". When set, every page gets a canonical link, absolute
# hreflang links and Open Graph tags. Leave empty and the pages still work anywhere.
BASE_URL = "https://phaooo.github.io/geophoto/"

CONTACT = "phaooo678@gmail.com"
UPDATED = "2026-11-17"
APP_VERSION = "1.1"

OUT = Path(__file__).resolve().parent / "geophoto"

LANGS = ["en", "zh", "ja"]
HTML_LANG = {"en": "en", "zh": "zh-Hans", "ja": "ja"}
OG_LOCALE = {"en": "en_US", "zh": "zh_CN", "ja": "ja_JP"}
LANG_NAME = {"en": "English", "zh": "中文", "ja": "日本語"}
HOME = {"en": "index.html", "zh": "zh.html", "ja": "ja.html"}
PRIVACY = {"en": "privacy.html", "zh": "privacy-zh.html", "ja": "privacy-ja.html"}

# The personal homepage this folder sits under, and what its link is called in each language.
HOMEPAGE = "../"
MAKER = {"en": "Peng Hao’s homepage", "zh": "彭浩的个人主页", "ja": "Peng Haoのホームページ"}
MADE_BY = {"en": "Made by Peng Hao", "zh": "彭浩 制作", "ja": "制作：Peng Hao"}

# The order of the thumbnails in the app, and the sample photo each one is shown with.
TEMPLATES = [
    ("fade", "hitachi"), ("ticket", "matsushima"), ("trace", "urayasu"), ("margin", "matsushima"),
    ("underlayer", "matsushima"), ("glassCard", "urayasu"), ("split", "hitachi"), ("label", "urayasu"),
    ("typeWindow", "urayasu"), ("obi", "hitachi"), ("orbit", "matsushima"), ("editorial", "hitachi"),
]
HERO = ["ticket", "trace", "fade"]  # left, front, right

T = {
    "en": {
        "title": "Geophoto — Put every photo back where it was taken",
        "description": "Geophoto reads where and when a photo was taken, adds a small map in the photo’s own "
                       "colors, and lays it out as one picture to share. For iPhone and iPad.",
        "skip": "Skip to content",
        "nav_templates": "Templates", "nav_features": "Features", "nav_privacy": "Privacy",
        "h1": "Put every photo back<br>where it was taken",
        "lede": "Geophoto reads where and when a photo was taken, adds a small map in the photo’s own colors, "
                "and lays it out as one picture to share.",
        "soon": "Coming soon to the App Store",
        "download": "Download on the App Store",
        "see_templates": "See the templates",
        "meta": "iPhone and iPad · Requires iOS 26.5 or later · No account needed",
        "hero_alt": {
            "ticket": "A photo of a fishing boat at dusk made into a ticket, with a small map and the date on the stub",
            "trace": "A night photo with the nearby streets drawn over it as lines of light",
            "fade": "A photo of a tree-lined path fading into a map of the same green",
        },
        "steps_h": "Three steps, one picture",
        "steps_p": "There is nothing to set up. Open a photo and the picture is already there.",
        "steps": [
            ("Choose a photo", "Pick one from your library, or tap Geophoto in the Photos share sheet."),
            ("The place and time appear", "A photo remembers where and when it was taken. Geophoto reads that, "
                                          "finds the place name, and draws a small map to match."),
            ("Save it or send it", "Export one picture in 4:5, 1:1, or 9:16, then save it to your library "
                                   "or share it."),
        ],
        "templates_h": "Twelve templates",
        "templates_p": "Each one sets the photo, the map, the place name, and the date in a different way. "
                       "Switch between them at any time.",
        "templates": {
            "fade": ("Fade", "The photo dissolves into the map along the horizon."),
            "ticket": ("Ticket", "A photo card with a tear-off stub."),
            "trace": ("Trace", "Streets become lines of light, or ink on paper."),
            "margin": ("Margin", "A white border, like a print from the lab."),
            "underlayer": ("Underlay", "The photo sinks into a pale map along an arc."),
            "glassCard": ("Glass Card", "A glass card floats over the photo, with white streets inside."),
            "split": ("Split", "Photo above, map below, the name on the seam."),
            "label": ("Label", "A spec label on the photo, with a line-drawn map."),
            "typeWindow": ("Type Window", "The place name, set large, is a window onto the map."),
            "obi": ("Obi", "The name runs down a paper band, like the one on a Japanese book."),
            "orbit": ("Orbit", "The photo sits in a round lens, with the map all around."),
            "editorial": ("Editorial", "A big date and a small map, like a magazine page."),
        },
        "template_alt": "The {name} template",
        "craft_h": "Every detail is yours to change",
        "craft_p": "The first version is made for you. After that, everything on it can move.",
        "editor_alt": "The Geophoto editor on iPhone: the picture above, the template settings below",
        "features": [
            ("A map in the photo’s colors", "Geophoto picks the key colors out of your photo and tints the map "
                                            "to match. You can also choose your own color, or keep the standard "
                                            "Apple map."),
            ("Move anything", "Drag and zoom the map, drop the marker on the exact spot, move the text, and change "
                              "the font. The marker can be a range circle, a pin, or an icon from three sets."),
            ("Live Photos stay live", "Start with a Live Photo and you can export a Live Photo: the picture moves "
                                      "inside the template, and its sound comes along."),
            ("Three ratios, up to 3x", "4:5, 1:1, or 9:16, as PNG or JPEG, from 1080 pixels wide up to 3240. "
                                       "PNG keeps rounded corners and transparent backgrounds."),
            ("History keeps your pictures", "Every picture you export stays in History, sorted by when you edited "
                                            "it or when it was taken. Open one to keep editing."),
            ("No location? Search for one", "If a photo has no location, search for a place and set it yourself. "
                                            "You can also edit the place name whenever it isn’t right."),
        ],
        "privacy_h": "Your photos stay on your device",
        "privacy_p": "Geophoto has no servers of its own. To draw the map and find the place name, only the "
                     "photo’s coordinates are sent to Apple’s map service. The photo itself never leaves your "
                     "device unless you share it.",
        "nots": ["No accounts", "No ads", "No analytics", "No third-party code"],
        "privacy_link": "Read the privacy policy",
        "foot_privacy": "Privacy Policy", "foot_contact": "Contact",
        "legal": "Apple, App Store, iPhone, iPad, and Live Photos are trademarks of Apple Inc.",
    },
    "zh": {
        "title": "Geophoto — 把照片放回它被拍下的地方",
        "description": "Geophoto 读取照片里的拍摄地点和时间，配一小块同色调的地图，排成一张可以分享的图。"
                       "适用于 iPhone 和 iPad。",
        "skip": "跳到正文",
        "nav_templates": "模板", "nav_features": "功能", "nav_privacy": "隐私",
        "h1": "把照片放回<br>它被拍下的地方",
        "lede": "Geophoto 读取照片里的拍摄地点和时间，配一小块同色调的地图，排成一张可以分享的图。",
        "soon": "即将登陆 App Store",
        "download": "在 App Store 下载",
        "see_templates": "看看模板",
        "meta": "iPhone 与 iPad · 需要 iOS 26.5 或更高版本 · 不用注册账号",
        "hero_alt": {
            "ticket": "一张黄昏渔船的照片做成了票根，票根上有一小块地图和日期",
            "trace": "一张夜景照片，附近的街道画成了光线叠在上面",
            "fade": "一张林荫道的照片，下方渐渐溶进一块同样绿色的地图",
        },
        "steps_h": "三步，一张图",
        "steps_p": "不用先设置什么。打开一张照片，图就已经排好了。",
        "steps": [
            ("选一张照片", "从相册里选，或者在相册的分享面板里点 Geophoto。"),
            ("地点和时间自己出现", "照片记得它是在哪里、什么时候拍的。Geophoto 把这些读出来，认出地名，"
                                   "再配上一小块地图。"),
            ("存下来，或发出去", "导出成 4:5、1:1 或 9:16 的一张图，存进相册，或者直接分享。"),
        ],
        "templates_h": "十二个模板",
        "templates_p": "每个模板都是照片、地图、地名和日期的一种排法，随时可以换。",
        "templates": {
            "fade": ("渐隐", "照片沿着地平线，渐渐溶进地图。"),
            "ticket": ("票根", "一张照片卡，带一截可以撕下的票根。"),
            "trace": ("光迹", "街道变成夜里的光线，或纸上的墨线。"),
            "margin": ("留白", "四周一圈白边，像一张冲印出来的照片。"),
            "underlayer": ("底图", "照片沿一道弧线，沉进淡淡的地图。"),
            "glassCard": ("玻璃卡", "一张玻璃卡片浮在照片上，里面是白色的路网。"),
            "split": ("分割", "上面是照片，下面是地图，地名骑在接缝上。"),
            "label": ("标签", "照片上贴一张标签，地图是黑白线稿。"),
            "typeWindow": ("字窗", "大大的地名，就是看地图的窗。"),
            "obi": ("书腰", "竖排的地名印在一条纸带上，像书的腰封。"),
            "orbit": ("环形", "照片装在一枚圆镜片里，四周是地图。"),
            "editorial": ("杂志", "大大的日期，小小的地图，像杂志的一页。"),
        },
        "template_alt": "「{name}」模板",
        "craft_h": "每一处都可以改",
        "craft_p": "第一版已经替你排好。在这之后，图上的每样东西都能动。",
        "editor_alt": "iPhone 上的 Geophoto 编辑器：上面是成图，下面是模板的设置",
        "features": [
            ("地图跟着照片的颜色", "Geophoto 从照片里取出主色，把地图染成同一个色调。也可以自己挑一个颜色，"
                                   "或者用 Apple 地图原本的样子。"),
            ("样样都能动", "拖动和缩放地图，把标记放到确切的位置，移动文字，换字体。标记可以是范围圆、图钉，"
                           "或者三套图标里的一枚。"),
            ("实况照片还是实况照片", "选进来的是实况照片，导出的也可以是实况照片：照片在模板里动起来，"
                                     "声音也还在。"),
            ("三种比例，最高 3x", "4:5、1:1、9:16，PNG 或 JPEG，宽 1080 像素起，最高 3240 像素。"
                                  "圆角和透明背景在 PNG 里原样保留。"),
            ("做过的图都在历史里", "导出过的图留在历史里，按编辑时间或拍摄时间排开。点开就能接着改。"),
            ("没有位置信息也行", "照片里没有记录拍摄地点时，搜索一个地点放上去。地名认得不对，也可以自己改。"),
        ],
        "privacy_h": "照片留在你的设备上",
        "privacy_p": "Geophoto 没有自己的服务器。为了画地图、认地名，只有照片的拍摄坐标会发给 Apple 的地图服务。"
                     "除非你自己分享，照片不会离开你的设备。",
        "nots": ["没有账号", "没有广告", "没有数据统计", "没有第三方代码"],
        "privacy_link": "阅读隐私声明",
        "foot_privacy": "隐私声明", "foot_contact": "联系",
        "legal": "Apple、App Store、iPhone、iPad 和实况照片（Live Photos）是 Apple Inc. 的商标。",
    },
    "ja": {
        "title": "Geophoto — 写真を、撮った場所へ。",
        "description": "Geophotoは、写真に記録された撮影場所と日時を読み取り、写真と同じ色調の小さな地図を添えて、"
                       "シェアできる一枚に仕上げます。iPhone・iPad対応。",
        "skip": "本文へスキップ",
        "nav_templates": "テンプレート", "nav_features": "機能", "nav_privacy": "プライバシー",
        "h1": "写真を、<br>撮った場所へ。",
        "lede": "Geophotoは、写真に記録された撮影場所と日時を読み取り、写真と同じ色調の小さな地図を添えて、"
                "シェアできる一枚に仕上げます。",
        "soon": "App Storeで近日公開",
        "download": "App Storeでダウンロード",
        "see_templates": "テンプレートを見る",
        "meta": "iPhone・iPad対応 · iOS 26.5以降 · アカウント登録不要",
        "hero_alt": {
            "ticket": "夕暮れの漁船の写真をチケット風に仕上げた画像。半券に小さな地図と日付が入っている",
            "trace": "夜景の写真に、周辺の街路が光の線として重ねられた画像",
            "fade": "並木道の写真が、同じ緑色の地図へと溶けていく画像",
        },
        "steps_h": "3ステップで、一枚に",
        "steps_p": "準備はいりません。写真を開けば、もう一枚ができあがっています。",
        "steps": [
            ("写真を選ぶ", "ライブラリから選ぶか、写真アプリの共有シートでGeophotoをタップします。"),
            ("場所と日時が現れる", "写真は、どこでいつ撮られたかを覚えています。Geophotoがそれを読み取り、"
                                   "地名を調べ、小さな地図を添えます。"),
            ("保存する、送る", "4:5、1:1、9:16の一枚に書き出して、ライブラリに保存するか、そのままシェアします。"),
        ],
        "templates_h": "12のテンプレート",
        "templates_p": "写真、地図、地名、日付の組み方が、テンプレートごとに違います。いつでも切り替えられます。",
        "templates": {
            "fade": ("フェード", "写真が地平線に沿って、地図へ溶けていきます。"),
            "ticket": ("チケット", "写真のカードに、切り離せる半券をつけて。"),
            "trace": ("光跡", "街路が夜の光の線に、あるいは紙の上のインクの線に。"),
            "margin": ("余白", "プリントした写真のように、白いふちをつけます。"),
            "underlayer": ("アンダーレイ", "写真が弧を描いて、淡い地図に沈みます。"),
            "glassCard": ("ガラスカード", "写真の上にガラスのカード。中には白い道路網。"),
            "split": ("スプリット", "上に写真、下に地図。地名はその境目に。"),
            "label": ("ラベル", "写真にラベルを一枚。地図は白黒の線画です。"),
            "typeWindow": ("文字窓", "大きく組んだ地名が、地図をのぞく窓になります。"),
            "obi": ("帯", "縦書きの地名を、本の帯のように。"),
            "orbit": ("オービット", "丸いレンズの中に写真、そのまわりに地図。"),
            "editorial": ("エディトリアル", "大きな日付と小さな地図。雑誌の1ページのように。"),
        },
        "template_alt": "テンプレート「{name}」",
        "craft_h": "すみずみまで、変えられる",
        "craft_p": "最初の一枚は自動でできあがります。そのあとは、画像の中のすべてを動かせます。",
        "editor_alt": "iPhoneのGeophoto編集画面。上に画像、下にテンプレートの設定が並んでいる",
        "features": [
            ("写真の色をまとう地図", "写真からキーカラーを取り出し、地図を同じ色調に染めます。好きな色を選ぶことも、"
                                     "Appleマップそのままの見た目にすることもできます。"),
            ("なんでも動かせる", "地図をドラッグやピンチで動かし、マーカーを正確な位置に置き、文字を動かし、"
                                 "フォントを変えられます。マーカーは範囲円、ピン、3セットのアイコンから選べます。"),
            ("Live PhotosはLive Photosのまま", "Live Photosを選ぶと、Live Photosとして書き出せます。"
                                               "テンプレートの中で写真が動き、音もそのまま残ります。"),
            ("3つの比率、最大3x", "4:5、1:1、9:16。PNGまたはJPEGで、幅1080ピクセルから最大3240ピクセルまで。"
                                  "PNGなら角丸や透明な背景もそのまま残ります。"),
            ("作った画像は履歴に", "書き出した画像は履歴に残り、編集日時または撮影日時の順に並びます。"
                                   "開けば、続きから編集できます。"),
            ("位置情報がなくても", "写真に撮影場所が記録されていないときは、場所を検索して設定できます。"
                                   "地名が違っていれば、自分で書き直せます。"),
        ],
        "privacy_h": "写真は、あなたのデバイスの中に",
        "privacy_p": "Geophotoは独自のサーバを持っていません。地図を描き地名を調べるために、撮影地点の座標だけが"
                     "Appleの地図サービスに送られます。あなたが共有しないかぎり、写真がデバイスの外に出ることは"
                     "ありません。",
        "nots": ["アカウントなし", "広告なし", "アクセス解析なし", "サードパーティのコードなし"],
        "privacy_link": "プライバシーポリシーを読む",
        "foot_privacy": "プライバシーポリシー", "foot_contact": "お問い合わせ",
        "legal": "Apple、App Store、iPhone、iPad、Live Photosは、Apple Inc.の商標です。",
    },
}

APPLE_PRIVACY = "https://www.apple.com/legal/privacy/"

# The privacy statement. Each section: (heading, [blocks]); a block is a paragraph (str) or a list ([str]).
# Inline HTML is allowed in the text.
P = {
    "en": {
        "title": "Privacy Policy — Geophoto",
        "description": "Geophoto collects no personal data. No accounts, no ads, no analytics, no third-party code.",
        "h1": "Privacy Policy",
        "dated": f"Last updated {UPDATED} · Geophoto {APP_VERSION} for iPhone and iPad",
        "summary_h": "Geophoto collects no personal data.",
        "summary": "There are no accounts, no ads, no analytics, and no third-party code in the app. "
                   "The developer never receives, and cannot see, your photos, your locations, or anything else "
                   "you do in Geophoto.",
        "sections": [
            ("Photos", [[
                "The photos you choose are read and processed only on your device. Geophoto gets a photo through "
                "the system photo picker, so it sees the one you picked and nothing else in your library. It never "
                "asks for permission to read your library.",
                "When you save a finished picture, iOS asks whether Geophoto may <strong>add</strong> photos to "
                "your library. That permission can add; it cannot read.",
                "When you send a photo to Geophoto from another app’s share sheet, a copy waits in Geophoto’s "
                "own storage on your device and is deleted once the app has opened it.",
            ]]),
            ("Location", [[
                "Geophoto does not use your device’s location. It never asks for location permission and does "
                "not know where you are.",
                "The only locations it works with are the one recorded inside a photo file when it was taken, "
                "and places you search for and choose yourself.",
            ]]),
            ("Apple’s map service", [
                "To draw the map and find the place name, Geophoto uses Apple’s MapKit, which sends these to "
                "Apple’s map service:",
                [
                    "the coordinates of the place where the photo was taken, to fetch the map and the name of "
                    "that area;",
                    "the text you type when you search for a place.",
                ],
                "The photo itself is never sent, and neither is anything else about it. Apple handles these "
                f"requests under <a href=\"{APPLE_PRIVACY}\" rel=\"noopener\">its own privacy policy</a>. This is "
                "the only time Geophoto uses the network, and the developer receives none of it.",
            ]),
            ("What is kept on your device", [
                [
                    "<strong>History.</strong> Pictures you export or save are kept in the app’s own storage, "
                    "each with a copy of its photo and your editing choices, so you can open one and keep "
                    "editing. Touch and hold a picture in History to delete it.",
                    "<strong>Preferences.</strong> Choices such as export size and format.",
                    "<strong>Temporary files.</strong> The video of a Live Photo you are editing, or a file "
                    "being prepared for sharing. The app or iOS clears these.",
                ],
                "All of this stays on your device. If you back up your device to iCloud or to a computer, it may "
                "be included in that backup, which Apple handles according to your backup settings. Deleting "
                "Geophoto deletes all of it.",
            ]),
            ("The pictures you export", [
                "A finished picture shows the place name, the date, the map, and the coordinates if you chose to "
                "show them. Anyone you share it with can see them, so check that the picture shows only what you "
                "want to make public. The exported file does not carry the GPS metadata of the original photo.",
            ]),
            ("Children", [
                "Geophoto collects no personal data from anyone, including children.",
            ]),
            ("Changes to this policy", [
                "If the way the app handles data changes, this page will be updated and the date at the top "
                "will change.",
            ]),
            ("Contact", [
                f"Questions about this policy or about Geophoto: <a href=\"mailto:{CONTACT}\">{CONTACT}</a>.",
            ]),
        ],
    },
    "zh": {
        "title": "隐私声明 — Geophoto",
        "description": "Geophoto 不收集任何个人数据。没有账号、没有广告、没有数据统计，也没有第三方代码。",
        "h1": "隐私声明",
        "dated": f"最后更新 {UPDATED} · 适用于 iPhone 和 iPad 上的 Geophoto {APP_VERSION}",
        "summary_h": "Geophoto 不收集任何个人数据。",
        "summary": "app 里没有账号、没有广告、没有数据统计，也不含任何第三方代码。你的照片、位置，"
                   "以及你在 Geophoto 里做的任何事，开发者都接收不到，也看不到。",
        "sections": [
            ("照片", [[
                "你选的照片只在你的设备上读取和处理。Geophoto 通过系统的照片选择器拿到照片，所以它只看得到你选中的"
                "那一张，看不到相册里的其他内容，也从不申请读取相册的权限。",
                "把成图存进相册时，系统会问你是否允许 Geophoto 向相册<strong>添加</strong>照片。这项权限只能添加，"
                "不能读取。",
                "从其他 app 的分享面板把照片送到 Geophoto 时，这张照片的一份副本会暂时放在设备上 Geophoto "
                "自己的存储空间里，app 打开它之后就会删除。",
            ]]),
            ("位置", [[
                "Geophoto 不使用你设备的定位功能。它从不申请定位权限，也不知道你现在在哪里。",
                "它用到的位置只有两种：拍摄时记录在照片文件里的地点，以及你自己搜索并选定的地点。",
            ]]),
            ("Apple 的地图服务", [
                "为了画地图、认出地名，Geophoto 使用 Apple 的 MapKit，它会把下面这些内容发给 Apple 的地图服务：",
                [
                    "照片拍摄地点的坐标，用来取得那一带的地图和地名；",
                    "你在搜索地点时输入的文字。",
                ],
                "照片本身不会被发送，照片的其他信息也不会。这些请求由 Apple 按照"
                f"<a href=\"{APPLE_PRIVACY}\" rel=\"noopener\">它自己的隐私政策</a>处理。这是 Geophoto "
                "唯一会联网的地方，开发者接收不到其中任何内容。",
            ]),
            ("保存在你设备上的内容", [
                [
                    "<strong>历史。</strong>你导出或保存过的图会留在 app 自己的存储空间里，每张都带着照片的一份副本"
                    "和你的编辑选择，方便以后打开接着改。在历史里长按一张图就可以删除它。",
                    "<strong>偏好设置。</strong>导出尺寸、格式这一类的选择。",
                    "<strong>临时文件。</strong>正在编辑的实况照片的视频、准备分享的文件等，由 app 或系统清理。",
                ],
                "这些内容都只在你的设备上。如果你把设备备份到 iCloud 或电脑，它们可能会包含在备份里，由 Apple "
                "按你的备份设置处理。删除 Geophoto 会把它们全部删除。",
            ]),
            ("你导出的图", [
                "成图上会显示地名、日期和地图，以及你选择显示的坐标。你把图分享给谁，谁就能看到这些信息，"
                "所以分享前请确认图上只有你愿意公开的内容。导出的文件不带原照片的 GPS 元数据。",
            ]),
            ("儿童", [
                "Geophoto 不收集任何人的个人数据，包括儿童。",
            ]),
            ("本声明的变更", [
                "如果 app 处理数据的方式有了变化，这一页会更新，顶部的日期也会随之修改。",
            ]),
            ("联系", [
                f"对这份声明或 Geophoto 有任何疑问，请写信到 <a href=\"mailto:{CONTACT}\">{CONTACT}</a>。",
            ]),
        ],
    },
    "ja": {
        "title": "プライバシーポリシー — Geophoto",
        "description": "Geophotoは個人データを一切収集しません。アカウントも、広告も、アクセス解析も、"
                       "サードパーティのコードもありません。",
        "h1": "プライバシーポリシー",
        "dated": f"最終更新日 {UPDATED} · iPhone・iPad用 Geophoto {APP_VERSION}",
        "summary_h": "Geophotoは個人データを一切収集しません。",
        "summary": "このアプリには、アカウントも、広告も、アクセス解析も、サードパーティのコードもありません。"
                   "あなたの写真や位置情報、Geophotoの中での操作を、開発者が受け取ることも見ることもありません。",
        "sections": [
            ("写真", [[
                "選んだ写真は、あなたのデバイスの中だけで読み込まれ、処理されます。Geophotoはシステムの写真ピッカーを"
                "通して写真を受け取るため、見えるのはあなたが選んだ1枚だけです。ライブラリのほかの内容は見えず、"
                "ライブラリを読み取る許可を求めることもありません。",
                "完成した画像を保存するとき、Geophotoがライブラリに写真を<strong>追加</strong>してよいか、"
                "iOSが確認します。この許可でできるのは追加だけで、読み取りはできません。",
                "ほかのアプリの共有シートからGeophotoに写真を送ると、そのコピーがデバイス上のGeophoto専用の領域に"
                "一時的に置かれ、アプリが開いた時点で削除されます。",
            ]]),
            ("位置情報", [[
                "Geophotoは、デバイスの位置情報を使いません。位置情報の許可を求めることはなく、あなたが今どこに"
                "いるかも知りません。",
                "扱う位置は2種類だけです。撮影時に写真ファイルに記録された場所と、あなたが自分で検索して選んだ"
                "場所です。",
            ]]),
            ("Appleの地図サービス", [
                "地図を描き地名を調べるために、GeophotoはAppleのMapKitを使います。その際、次の情報がAppleの"
                "地図サービスに送られます。",
                [
                    "写真の撮影地点の座標（その周辺の地図と地名を取得するため）",
                    "場所を検索するときに入力した文字",
                ],
                "写真そのものや、写真に関するそのほかの情報が送られることはありません。これらのリクエストは、"
                f"<a href=\"{APPLE_PRIVACY}\" rel=\"noopener\">Appleのプライバシーポリシー</a>に基づいてAppleが"
                "処理します。Geophotoが通信を行うのはこのときだけで、開発者がその内容を受け取ることはありません。",
            ]),
            ("デバイスに保存されるもの", [
                [
                    "<strong>履歴。</strong>書き出した画像や保存した画像は、写真のコピーと編集内容とともにアプリ専用の"
                    "領域に残り、あとで開いて続きから編集できます。履歴で画像を長押しすると削除できます。",
                    "<strong>設定。</strong>書き出しのサイズやフォーマットなどの選択。",
                    "<strong>一時ファイル。</strong>編集中のLive Photosのビデオや、共有のために用意したファイルなど。"
                    "アプリまたはiOSが消去します。",
                ],
                "これらはすべて、あなたのデバイスの中にだけあります。デバイスをiCloudやコンピュータにバックアップ"
                "している場合は、そのバックアップに含まれることがあり、バックアップの設定に従ってAppleが扱います。"
                "Geophotoを削除すると、すべて削除されます。",
            ]),
            ("書き出した画像", [
                "完成した画像には、地名、日付、地図、そして表示を選んだ場合は座標が入ります。画像を共有した相手には"
                "これらが見えるので、公開してよい内容だけが写っていることを確かめてください。書き出したファイルに、"
                "元の写真のGPSメタデータは含まれません。",
            ]),
            ("お子様について", [
                "Geophotoは、お子様を含め、だれの個人データも収集しません。",
            ]),
            ("このポリシーの変更", [
                "アプリのデータの扱い方が変わった場合は、このページを更新し、冒頭の日付を改めます。",
            ]),
            ("お問い合わせ", [
                f"このポリシーやGeophotoについてのご質問は、<a href=\"mailto:{CONTACT}\">{CONTACT}</a> まで"
                "お寄せください。",
            ]),
        ],
    },
}

# The marker from the app's icon: a ring with a dot in the middle.
MARK = ('<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="none" '
        'stroke="currentColor" stroke-width="1.6" opacity=".55"/><circle cx="10" cy="10" r="3.2" '
        'fill="currentColor"/></svg>')

# The homepage's mark: two branches that avoid each other.
PH_MARK = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path class="lo" d="M3 21Q11 12.5 21 12.5"/>'
           '<path class="up" d="M3 11.5Q13 11.5 21 3"/></svg>')

# index.html is English. A first-time visitor whose browser is set to Chinese or Japanese is sent to
# that page; anyone who arrived from one of the sibling pages, or has picked a language, is left alone.
REDIRECT = """<script>
(function () {
  try {
    var pages = { zh: "zh.html", ja: "ja.html" };
    var picked = localStorage.getItem("geophoto.lang");
    if (!picked) {
      var from = document.referrer ? new URL(document.referrer) : null;
      var here = location.pathname.replace(/[^/]*$/, "");
      if (from && from.origin === location.origin && from.pathname.indexOf(here) === 0 &&
          /(zh|ja|privacy(-zh|-ja)?)\\.html$/.test(from.pathname)) return;
      picked = (navigator.language || "").slice(0, 2).toLowerCase();
    }
    if (pages[picked]) location.replace(pages[picked] + location.hash);
  } catch (e) {}
})();
</script>
"""


def head(lang, title, description, files, redirect=False):
    this = files[lang]
    lines = [
        "<!doctype html>",
        f'<html lang="{HTML_LANG[lang]}">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        f"<title>{escape(title)}</title>",
        f'<meta name="description" content="{escape(description)}">',
        '<meta name="theme-color" content="#0b1422">',
        '<meta name="color-scheme" content="dark">',
        '<meta name="format-detection" content="telephone=no">',
    ]
    if redirect:
        lines.append(REDIRECT.rstrip())
    for other in LANGS:
        lines.append(f'<link rel="alternate" hreflang="{HTML_LANG[other]}" href="{BASE_URL}{files[other]}">')
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{BASE_URL}{files["en"]}">')
    if BASE_URL:
        canonical = BASE_URL if this == "index.html" else BASE_URL + this
        lines += [
            f'<link rel="canonical" href="{canonical}">',
            f'<meta property="og:url" content="{canonical}">',
            f'<meta property="og:image" content="{BASE_URL}assets/og.jpg">',
            '<meta property="og:image:width" content="1200">',
            '<meta property="og:image:height" content="630">',
            '<meta name="twitter:card" content="summary_large_image">',
        ]
    lines += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Geophoto">',
        f'<meta property="og:title" content="{escape(title)}">',
        f'<meta property="og:description" content="{escape(description)}">',
        f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
        '<link rel="icon" type="image/png" href="assets/icon-64.png">',
        '<link rel="apple-touch-icon" href="assets/icon-180.png">',
        '<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="assets/style.css">',
        "</head>",
    ]
    return "\n".join(lines)


def top(lang, files, on_privacy):
    t = T[lang]
    home = HOME[lang]
    nav = [
        (f"{home}#templates", t["nav_templates"], False),
        (f"{home}#features", t["nav_features"], False),
        (PRIVACY[lang], t["nav_privacy"], on_privacy),
    ]
    here, chosen = ' aria-current="page"', ' aria-current="true"'
    nav_html = "".join(
        f'<a href="{href}"{here if current else ""}>{escape(label)}</a>'
        for href, label, current in nav)
    langs_html = "".join(
        f'<a href="{files[code]}" lang="{HTML_LANG[code]}" hreflang="{HTML_LANG[code]}" data-lang="{code}"'
        f'{chosen if code == lang else ""}>{LANG_NAME[code]}</a>'
        for code in ["zh", "en", "ja"])
    return f"""<body>
<a class="skip" href="#main">{escape(t["skip"])}</a>
<header class="top">
  <div class="wrap">
    <a class="maker" href="{HOMEPAGE}" data-home aria-label="{escape(MAKER[lang])}">{PH_MARK}<span aria-hidden="true">PH</span></a>
    <a class="brand" href="{home}"><img src="assets/icon-128.png" width="28" height="28" alt=""><span>Geophoto</span></a>
    <nav class="nav" aria-label="Geophoto">{nav_html}</nav>
    <div class="langs" role="group" aria-label="Language / 语言 / 言語">{langs_html}</div>
  </div>
</header>"""


def foot(lang):
    t = T[lang]
    return f"""<footer class="foot">
  <div class="wrap">
    <a class="brand" href="{HOME[lang]}"><img src="assets/icon-128.png" width="24" height="24" alt=""><span>Geophoto</span></a>
    <a href="{PRIVACY[lang]}">{escape(t["foot_privacy"])}</a>
    <a href="mailto:{CONTACT}">{escape(t["foot_contact"])}: {CONTACT}</a>
    <a href="{HOMEPAGE}" data-home>{escape(MADE_BY[lang])}</a>
    <span>© 2026 Geophoto</span>
    <p class="legal">{escape(t["legal"])}</p>
  </div>
</footer>
<script src="assets/site.js" defer></script>
</body>
</html>
"""


def home_page(lang):
    t = T[lang]
    img = f"assets/img/{lang}"
    photo_of = dict(TEMPLATES)

    prints = []
    for kind, place in zip(HERO, ["left", "front", "right"]):
        prints.append(
            f'<figure class="print {place}"><img src="{img}/{kind}.jpg" width="640" height="800" '
            f'alt="{escape(t["hero_alt"][kind])}" fetchpriority="high"></figure>')

    steps = "\n".join(
        f'      <li><span class="n">{i:02d}</span><h3>{escape(title)}</h3><p>{escape(body)}</p></li>'
        for i, (title, body) in enumerate(t["steps"], 1))

    tiles = []
    for kind, _ in TEMPLATES:
        name, desc = t["templates"][kind]
        alt = t["template_alt"].format(name=name)
        tiles.append(
            f'      <li class="template"><figure><div class="shot"><img src="{img}/{kind}.jpg" width="640" '
            f'height="800" loading="lazy" decoding="async" alt="{escape(alt)}"></div>'
            f'<figcaption><span class="name">{escape(name)}</span>'
            f'<span class="desc">{escape(desc)}</span></figcaption></figure></li>')

    features = "\n".join(
        f'        <div class="feature"><h3>{escape(title)}</h3><p>{escape(body)}</p></div>'
        for title, body in t["features"])

    nots = "".join(f"<li>{escape(item)}</li>" for item in t["nots"])
    assert photo_of[HERO[1]] == "urayasu"  # the stamp under the fan is this photo's place and time

    return f"""{head(lang, t["title"], t["description"], HOME, redirect=(lang == "en"))}
{top(lang, HOME, False)}
<main id="main">
  <div class="hero">
    <div class="wrap">
      <div class="hero-text">
        <img class="hero-icon" src="assets/icon-256.png" width="76" height="76" alt="">
        <h1>{t["h1"]}</h1>
        <p class="lede">{escape(t["lede"])}</p>
        <div class="cta-row">
          <span class="cta soon" data-store="{escape(t["download"])}">{MARK}<span data-label>{escape(t["soon"])}</span></span>
          <a class="text-link" href="#templates">{escape(t["see_templates"])}</a>
        </div>
        <p class="meta">{escape(t["meta"])}</p>
      </div>
      <div class="hero-art">
        <div class="fan">
          {prints[0]}
          {prints[2]}
          {prints[1]}
          <p class="stamp" aria-hidden="true"><b>35.6336° N&nbsp;&nbsp;139.8876° E</b>&nbsp;&nbsp;·&nbsp;&nbsp;2026.07.19&nbsp;&nbsp;23:26</p>
        </div>
      </div>
    </div>
  </div>

  <section class="band" id="how">
    <div class="wrap">
      <div class="section-head">
        <h2>{escape(t["steps_h"])}</h2>
        <p>{escape(t["steps_p"])}</p>
      </div>
      <ol class="steps">
{steps}
      </ol>
    </div>
  </section>

  <section id="templates">
    <div class="wrap">
      <div class="section-head">
        <h2>{escape(t["templates_h"])}</h2>
        <p>{escape(t["templates_p"])}</p>
      </div>
      <ul class="templates">
{chr(10).join(tiles)}
      </ul>
    </div>
  </section>

  <section class="band" id="features">
    <div class="wrap">
      <div class="section-head">
        <h2>{escape(t["craft_h"])}</h2>
        <p>{escape(t["craft_p"])}</p>
      </div>
      <div class="craft">
        <figure class="phone"><img src="{img}/editor.jpg" width="660" height="1434" loading="lazy" decoding="async" alt="{escape(t["editor_alt"])}"></figure>
        <div class="features">
{features}
        </div>
      </div>
    </div>
  </section>

  <section id="privacy">
    <div class="wrap promise">
      <div>
        <h2>{escape(t["privacy_h"])}</h2>
        <ul class="nots">{nots}</ul>
      </div>
      <div class="body">
        <p>{escape(t["privacy_p"])}</p>
        <a class="text-link" href="{PRIVACY[lang]}">{escape(t["privacy_link"])}</a>
      </div>
    </div>
  </section>
</main>
{foot(lang)}"""


def privacy_page(lang):
    p = P[lang]
    parts = []
    for heading, blocks in p["sections"]:
        parts.append(f"      <h2>{heading}</h2>")
        for block in blocks:
            if isinstance(block, list):
                items = "\n".join(f"        <li>{item}</li>" for item in block)
                parts.append(f"      <ul>\n{items}\n      </ul>")
            else:
                parts.append(f"      <p>{block}</p>")
    body = "\n".join(parts)
    return f"""{head(lang, p["title"], p["description"], PRIVACY)}
{top(lang, PRIVACY, True)}
<main id="main" class="doc">
  <div class="wrap">
    <article>
      <h1>{p["h1"]}</h1>
      <p class="dated">{p["dated"]}</p>
      <div class="summary">
        <strong>{p["summary_h"]}</strong>
        <p>{p["summary"]}</p>
      </div>
{body}
    </article>
  </div>
</main>
{foot(lang)}"""


def main():
    OUT.mkdir(exist_ok=True)
    for lang in LANGS:
        (OUT / HOME[lang]).write_text(home_page(lang), encoding="utf-8")
        (OUT / PRIVACY[lang]).write_text(privacy_page(lang), encoding="utf-8")
        print("wrote", HOME[lang], PRIVACY[lang])

    # Every picture a page points at must be in the folder.
    missing = []
    for lang in LANGS:
        for kind, _ in TEMPLATES:
            missing.append(OUT / "assets" / "img" / lang / f"{kind}.jpg")
        missing.append(OUT / "assets" / "img" / lang / "editor.jpg")
    for name in ["icon-64.png", "icon-128.png", "icon-180.png", "icon-256.png", "style.css", "site.js",
                 "fonts/archivo.woff2"]:
        missing.append(OUT / "assets" / name)
    if BASE_URL:
        missing.append(OUT / "assets" / "og.jpg")
    missing = [str(path.relative_to(OUT)) for path in missing if not path.exists()]
    if missing:
        raise SystemExit("missing files:\n  " + "\n  ".join(missing))


if __name__ == "__main__":
    main()
