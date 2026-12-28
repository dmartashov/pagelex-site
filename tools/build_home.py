"""Builds the home pages of pagelex.app from one template.

Run from the repository root: python3 tools/build_home.py .

Builds every language in T: en, uk, es, de. Spanish and German texts are AI-translated from English.

Demo: each language has its own book page and English word (page, word, pos, gloss, tr, caption).
Pick a word whose everyday meaning readers of that language know, used in another meaning in a
public-domain book; it doesn't have to be the same word for every language.

The drawn notifications, the page score and the card's part of speech use the app's own texts in each
language (PageLex, Localizable.xcstrings): change them only when the app's texts change.

Pictures: assets/logo*.png, assets/icon-*.png and favicon.ico come from the app's logo and icon,
assets/og-<language>.png are the link previews (1200 × 630). Visits are counted by GoatCounter
(assets/count.js, its script v2.7.0, unchanged, ISC license), only on these pages.

Copy rule: describe what the reader feels and gets, not how the app works. Don't name
algorithms, review modes, thresholds, word lists or AI models.
"""
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1])
SITE = "https://pagelex.app"
# The stylesheet's address changes with its content, so a browser never pairs a new page with an old, cached stylesheet.
CSS = "/assets/site.css?v=" + hashlib.sha256((ROOT / "assets/site.css").read_bytes()).hexdigest()[:8]
COUNTER = "https://pagelex.goatcounter.com/count"
OG_LOCALE = {"en": "en_US", "uk": "uk_UA", "es": "es_ES", "de": "de_DE"}

# Public domain: Lewis Carroll, "Alice's Adventures in Wonderland" (1865), chapter 1.
ALICE_PAGE = (
    '<p>Alice was <span class="w mastered">beginning</span> to get very tired of sitting by her sister on the '
    '<span class="w new tapped">bank</span>, and of having nothing to do: once or twice she had '
    '<span class="w new">peeped</span> into the book her sister was reading, but it had no pictures or '
    '<span class="w learning">conversations</span> in it, “and what is the use of a book,” thought Alice '
    '“without pictures or conversations?”</p>'
    '<p>So she was <span class="w learning">considering</span> in her own mind (as well as she could, for the hot '
    'day made her feel very sleepy and stupid), whether the pleasure of making a '
    '<span class="w new">daisy</span>-chain would be <span class="w mastered">worth</span> the trouble of getting up '
    'and picking the daisies, when suddenly a White Rabbit with pink eyes ran close by her.</p>'
)

T = {
    "en": dict(
        path="/", name="English", short="EN",
        title="PageLex: read paper books in English and watch the words light up",
        desc="Snap a page of a paper book in English and watch the words light up: the ones you know, the ones you're learning and the new ones. Tap for the meaning the author meant. iPhone app, coming 2027.",
        eyebrow="For readers learning English",
        h1="Read paper books in English. Watch the words light up.",
        lead="Snap a page, and PageLex shows what you know, what you're learning and what's new, right on the page. One tap gives you the meaning the author meant, in your language.",
        launch="Coming to the App Store in 2027", note="iPhone · iOS 27",
        beta_btn="Join the free beta", end_h="Try it with the book you're reading now",
        beta_note="One tap opens an email to support@pagelex.app. We'll reply with an invitation to TestFlight, Apple's app for testing.",
        beta_body="Hi! I'd like to join the PageLex beta.\n\nMy iPhone model:\n",
        demo_label="Example: a book page with colored words and the card for the tapped word",
        page=ALICE_PAGE, word="bank", pos="noun", gloss="Here: the side of a river, not a place for money.",
        tr="orilla", tr_lang="Spanish",
        caption="Everyone knows “bank” as a place for money. Here Alice sits on the bank of a river, and PageLex knows the difference.",
        screens=dict(
            word="fortune",
            page="A page of Pride and Prejudice in PageLex on an iPhone: new words in blue, words you're learning in yellow, mastered words in green",
            meaning="Smart meaning, noun: a lot of money to live well. In Spanish: Mucho dinero para vivir bien",
            score="Page score in PageLex: 96% known on this page, 1 new word",
            caption="“Fortune” often means luck. Here it's a lot of money, and PageLex knows the difference.",
            phrase_h="It spots phrases",
            phrase_lead="Sometimes a word is only part of a phrase. “Last” is one thing, “at last” means finally. Tap the word, and PageLex shows you the phrase.",
            phrase_sentence="“…have you heard that Netherfield Park is let <b>at last</b>?”",
            phrase="Phrase, adverb: at last. Translated without context: Por fin",
        ),
        notif=[("now", "12 words waiting, 4 from Alice in Wonderland"), ("yesterday", "8 words waiting, 3 from Sherlock Holmes")],
        score_label="Page score", score_sub="You know 96% of this page",
        og_alt="A book page in PageLex: new, learning and mastered words in blue, yellow and green",
        magic_h="Reading, with a little magic",
        magic=[
            ("Your page lights up", "Snap a page and watch it change: new words, words you're learning, words you've mastered. Everything else is already yours."),
            ("The meaning the author meant", "Tap a word to see what it means in this very sentence, with a translation into your language."),
            ("Words that stay with you", "Check the meaning that fits, and the word comes back at just the right moment, with the sentence from your book, until it's truly yours."),
        ],
        legend=[("new", "New"), ("learning", "Learning"), ("mastered", "Mastered"), ("", "Known: no color")],
        daily_h="A few minutes a day",
        daily_lead="PageLex reminds you when it's time, so new words don't slip away. Short reviews, always with the sentence where you met the word.",
        progress_h="Watch your progress, on paper",
        progress_lead="Every page tells you how much of it you understood. Page by page, fewer words light up, because now you know them.",
        priv_h="Everything stays on your iPhone",
        priv_lead="Many apps send your photos to the cloud. PageLex doesn't.",
        priv=[
            ("No account", "No sign-up and no sign-in. Open the app and scan."),
            ("No analytics in the app", "The app doesn't tell us what you read or tap. This website counts visits, without cookies."),
            ("Works offline", "Read and review anywhere, even on a plane, once your language is downloaded."),
            ("Photos stay with you", "Page photos never leave your iPhone and are deleted after each scan."),
        ],
        faq_h="Questions",
        faq=[
            ("Which iPhones?", "Any iPhone with iOS 27. On an iPhone 15 Pro or newer with Apple Intelligence, PageLex also explains what the word means in your sentence; the iPhone and Siri have to be set to the same language, one that Apple Intelligence supports. On other iPhones you pick the meaning that fits from a list."),
            ("Which languages?", "You read in English. Translations come in about 20 languages, including Ukrainian, Spanish and German. The app itself is in English, Ukrainian, Spanish and German."),
            ("Ebooks too?", "PageLex is made for paper books, but a screenshot of an ebook page works too."),
            ("How much does it cost?", "PageLex is a subscription with a free trial. Prices will be in the App Store at launch."),
            ("When can I try it?", "PageLex comes to the App Store in 2027. Want to try it earlier? Join the free beta with the button at the top of this page, or follow us on Instagram, YouTube or TikTok to hear first."),
        ],
        support="Support", privacy="Privacy", terms="Terms", follow="Follow",
    ),
    "uk": dict(
        path="/uk/", name="Українська", short="UA",
        title="PageLex: читайте паперові книжки англійською, і слова засвітяться",
        desc="Сфотографуйте сторінку паперової книжки англійською, і слова засвітяться: ті, що ви знаєте, ті, що вчите, і нові. Торкніться слова, щоб отримати значення, яке мав на увазі автор. Застосунок для iPhone, з'явиться у 2027 році.",
        eyebrow="Для тих, хто читає англійською й вивчає мову",
        h1="Читайте паперові книжки англійською. Слова засвітяться самі.",
        lead="Сфотографуйте сторінку, і PageLex покаже прямо на ній, що ви вже знаєте, що вчите і що бачите вперше. Один дотик дає значення, яке мав на увазі автор, вашою мовою.",
        launch="З'явиться в App Store у 2027 році", note="iPhone · iOS 27",
        beta_btn="Спробувати бету безкоштовно", end_h="Спробуйте з книжкою, яку читаєте зараз",
        beta_note="Кнопка відкриє лист на support@pagelex.app. У відповідь ми надішлемо запрошення в TestFlight, застосунок Apple для тестування.",
        beta_body="Привіт! Хочу долучитися до бета-тесту PageLex.\n\nМодель мого iPhone:\n",
        demo_label="Приклад: сторінка книжки з кольоровими словами і картка слова, якого торкнулися",
        page=ALICE_PAGE, word="bank", pos="іменник", gloss="Here: the side of a river, not a place for money.",
        tr="берег", tr_lang="українська",
        caption="Усі знають «bank» як банк. Але тут Аліса сидить на березі річки, і PageLex це розуміє.",
        screens=dict(
            word="fortune",
            page="Сторінка «Гордості й упередження» в PageLex на iPhone: нові слова сині, ті, що вивчаються, жовті, засвоєні зелені",
            meaning="Розумне значення, іменник: a lot of money to live well. Багато грошей, щоб жити добре",
            score="Оцінка сторінки в PageLex: 96% відомо на цій сторінці, 3 нові слова",
            caption="«Fortune» схоже на фортуну. Але тут це великі гроші, і PageLex це розуміє.",
            phrase_h="Помічає вирази",
            phrase_lead="Іноді слово — лише частина виразу. Course — це «курс», а of course — «звичайно». Торкніться слова, і PageLex підкаже, що перед вами вираз.",
            phrase_sentence="“Reeling and Writhing, <b>of course</b>, to begin with,” the Mock Turtle replied…",
            phrase="Вираз, прислівник: of course. Перекладено без контексту: Звичайно",
        ),
        notif=[("зараз", "Чекають 12 слів, 4 з них з Alice in Wonderland"), ("вчора", "Чекають 8 слів, 3 з них з Sherlock Holmes")],
        score_label="Оцінка сторінки", score_sub="Ви знаєте 96% цієї сторінки",
        og_alt="Сторінка книжки в PageLex: нові слова сині, ті, що вивчаються, жовті, засвоєні зелені",
        magic_h="Читання з дрібкою магії",
        magic=[
            ("Сторінка оживає", "Сфотографуйте сторінку й подивіться, як вона змінюється: нові слова, слова, які ви вчите, і вже засвоєні. Усе інше ви вже знаєте."),
            ("Значення, яке мав на увазі автор", "Торкніться слова й побачте, що воно означає саме в цьому реченні, з перекладом вашою мовою."),
            ("Слова, що залишаються з вами", "Позначте значення, яке підходить, і слово повертатиметься саме тоді, коли треба, разом із реченням з вашої книжки, доки не стане вашим."),
        ],
        legend=[("new", "Нове"), ("learning", "Вивчається"), ("mastered", "Засвоєне"), ("", "Відоме: без кольору")],
        daily_h="Кілька хвилин на день",
        daily_lead="PageLex нагадає, коли час повторити, щоб нові слова не вислизали. Короткі повторення, завжди з реченням, де ви зустріли слово.",
        progress_h="Прогрес видно на папері",
        progress_lead="Кожна сторінка покаже, скільки ви з неї зрозуміли. Сторінка за сторінкою кольорових слів меншає, бо тепер ви їх знаєте.",
        priv_h="Усе залишається на вашому iPhone",
        priv_lead="Багато застосунків відправляють ваші фото в хмару. PageLex — ні.",
        priv=[
            ("Без акаунта", "Без реєстрації та входу. Відкрийте застосунок і скануйте."),
            ("Без аналітики в застосунку", "Застосунок не повідомляє нам, що ви читаєте й чого торкаєтеся. Цей сайт рахує відвідування, без cookies."),
            ("Працює офлайн", "Читайте й повторюйте будь-де, навіть у літаку, коли мову завантажено."),
            ("Фото залишаються з вами", "Фото сторінок ніколи не залишають ваш iPhone і видаляються після кожного сканування."),
        ],
        faq_h="Питання",
        faq=[
            ("На яких iPhone працює?", "На будь-якому iPhone з iOS 27. На iPhone 15 Pro і новіших з Apple Intelligence PageLex ще й пояснює, що слово означає у вашому реченні. Apple Intelligence поки не підтримує українську, тому для пояснень мовою iPhone і Siri має бути, наприклад, англійська; сам PageLex при цьому може бути українською. На інших iPhone ви вибираєте значення, яке підходить, зі списку."),
            ("Які мови?", "Ви читаєте англійською. Переклад є приблизно 20 мовами, серед них українська, іспанська й німецька. Сам застосунок має чотири мови: українську, англійську, іспанську й німецьку."),
            ("А електронні книжки?", "PageLex створений для паперових книжок, але скриншот сторінки електронної книжки теж підійде."),
            ("Скільки коштує?", "PageLex працює за підпискою з безкоштовним пробним періодом. Ціни будуть в App Store на старті."),
            ("Коли можна спробувати?", "PageLex з'явиться в App Store у 2027 році. Хочете спробувати раніше? Долучайтеся до безкоштовного бета-тесту кнопкою вгорі сторінки або стежте за нами в Instagram, YouTube чи TikTok, щоб дізнатися першими."),
        ],
        support="Підтримка", privacy="Конфіденційність", terms="Умови", follow="Ми в мережі",
    ),
}

PP_WORDS = {
    "universally": "learning", "acknowledged": "mastered", "single": "new", "possession": "learning",
    "fortune": "new", "want": "learning", "neighbourhood": "mastered", "rightful": "new", "property": "mastered",
}


def pp_page(tapped):
    """Public domain: Jane Austen, "Pride and Prejudice" (1813), chapter 1. `tapped` gets the tap outline."""
    def w(word):
        cls = PP_WORDS[word] + (" tapped" if word == tapped else "")
        return f'<span class="w {cls}">{word}</span>'
    return (
        f'<p>It is a truth {w("universally")} {w("acknowledged")}, that a {w("single")} man in '
        f'{w("possession")} of a good {w("fortune")}, must be in {w("want")} of a wife.</p>'
        f'<p>However little known the feelings or views of such a man may be on his first entering a '
        f'{w("neighbourhood")}, this truth is so well fixed in the minds of the surrounding families, that he '
        f'is considered the {w("rightful")} {w("property")} of some one or other of their daughters.</p>'
    )


T["es"] = dict(
    path="/es/", name="Español", short="ES",
    title="PageLex: lee libros en papel en inglés y mira cómo se iluminan las palabras",
    desc="Haz una foto de una página de un libro en inglés y mira cómo se iluminan las palabras: las que conoces, las que estás aprendiendo y las nuevas. Toca una para ver el significado que quiso darle el autor. App para iPhone, llega en 2027.",
    eyebrow="Para quien lee en inglés y aprende el idioma",
    h1="Lee libros en papel en inglés. Mira cómo se iluminan las palabras.",
    lead="Haz una foto de la página y PageLex te muestra, sobre la misma página, lo que ya sabes, lo que estás aprendiendo y lo nuevo. Un toque te da el significado que quiso darle el autor, en tu idioma.",
    launch="Llega al App Store en 2027", note="iPhone · iOS 27",
    beta_btn="Prueba la beta gratis", end_h="Pruébala con el libro que estás leyendo ahora",
    beta_note="El botón abre un correo a support@pagelex.app. Te responderemos con una invitación a TestFlight, la app de Apple para hacer pruebas.",
    beta_body="¡Hola! Quiero unirme a la beta de PageLex.\n\nModelo de mi iPhone:\n",
    demo_label="Ejemplo: una página de libro con palabras de colores y la tarjeta de la palabra tocada",
    page=pp_page("single"), word="single", pos="adjetivo", gloss="Here: not married, not “only one”.",
    tr="soltero", tr_lang="español",
    caption="Todos conocen «single» como «único». Aquí significa «soltero», y PageLex lo entiende.",
    screens=dict(
        word="fortune",
        page="Una página de Orgullo y prejuicio en PageLex en un iPhone: palabras nuevas en azul, en aprendizaje en amarillo y dominadas en verde",
        meaning="Significado inteligente, sustantivo: a lot of money to live well. En español: Mucho dinero para vivir bien",
        score="Puntuación de la página en PageLex: 96% conocidas en esta página, 1 palabra nueva",
        caption="«Fortune» muchas veces significa suerte. Aquí es mucho dinero, y PageLex lo entiende.",
        phrase_h="Detecta expresiones",
        phrase_lead="A veces una palabra es solo parte de una expresión. «Course» es «curso», pero «of course» es «por supuesto». Toca la palabra y PageLex te muestra la expresión.",
        phrase_sentence="“Reeling and Writhing, <b>of course</b>, to begin with,” the Mock Turtle replied…",
        phrase="Expresión, adverbio: of course. Traducido sin contexto: Por supuesto",
    ),
    notif=[("ahora", "12 palabras pendientes, 4 de Alice in Wonderland"), ("ayer", "8 palabras pendientes, 3 de Sherlock Holmes")],
    score_label="Puntuación de la página", score_sub="Conoces el 96% de esta página",
    og_alt="Una página de libro en PageLex: palabras nuevas en azul, en aprendizaje en amarillo y dominadas en verde",
    magic_h="Leer, con un poco de magia",
    magic=[
        ("La página se ilumina", "Haz una foto y mira cómo cambia: palabras nuevas, palabras que estás aprendiendo y palabras que ya dominas. Todo lo demás ya es tuyo."),
        ("El significado que quiso darle el autor", "Toca una palabra y mira qué significa en esta misma frase, con la traducción a tu idioma."),
        ("Palabras que se quedan contigo", "Marca el significado que encaja y la palabra volverá justo en el momento adecuado, con la frase de tu libro, hasta que sea tuya de verdad."),
    ],
    legend=[("new", "Nueva"), ("learning", "Aprendiendo"), ("mastered", "Dominada"), ("", "Conocida: sin color")],
    daily_h="Unos minutos al día",
    daily_lead="PageLex te avisa cuando toca repasar, para que las palabras nuevas no se escapen. Repasos cortos, siempre con la frase donde encontraste la palabra.",
    progress_h="Tu progreso, sobre el papel",
    progress_lead="Cada página te dice cuánto entendiste. Página a página se iluminan menos palabras, porque ahora ya las conoces.",
    priv_h="Todo se queda en tu iPhone",
    priv_lead="Muchas apps envían tus fotos a la nube. PageLex no.",
    priv=[
        ("Sin cuenta", "Sin registro ni inicio de sesión. Abre la app y escanea."),
        ("Sin analítica en la app", "La app no nos dice qué lees ni qué tocas. Esta web cuenta las visitas, sin cookies."),
        ("Funciona sin conexión", "Lee y repasa donde quieras, incluso en un avión, una vez descargado tu idioma."),
        ("Las fotos se quedan contigo", "Las fotos de las páginas nunca salen de tu iPhone y se borran tras cada escaneo."),
    ],
    faq_h="Preguntas",
    faq=[
        ("¿En qué iPhone funciona?", "En cualquier iPhone con iOS 27. En un iPhone 15 Pro o posterior con Apple Intelligence, PageLex también explica qué significa la palabra en tu frase; el iPhone y Siri deben estar en el mismo idioma, uno compatible con Apple Intelligence. En los demás iPhone eliges en una lista el significado que encaja."),
        ("¿Qué idiomas?", "Lees en inglés. Las traducciones llegan en unos 20 idiomas, entre ellos español, alemán y ucraniano. La app está en español, inglés, alemán y ucraniano."),
        ("¿También ebooks?", "PageLex está pensada para libros en papel, pero una captura de pantalla de un ebook también funciona."),
        ("¿Cuánto cuesta?", "PageLex es una suscripción con prueba gratuita. Los precios estarán en el App Store en el lanzamiento."),
        ("¿Cuándo puedo probarla?", "PageLex llega al App Store en 2027. ¿Quieres probarla antes? Únete a la beta gratuita con el botón de arriba de esta página o síguenos en Instagram, YouTube o TikTok para enterarte primero."),
    ],
    support="Soporte", privacy="Privacidad", terms="Condiciones", follow="Síguenos",
)

T["de"] = dict(
    path="/de/", name="Deutsch", short="DE",
    title="PageLex: lies gedruckte Bücher auf Englisch und sieh die Wörter aufleuchten",
    desc="Fotografiere eine Seite eines englischen Buchs und sieh zu, wie die Wörter aufleuchten: die bekannten, die, die du gerade lernst, und die neuen. Tippe ein Wort an für die Bedeutung, die der Autor meinte. iPhone-App, kommt 2027.",
    eyebrow="Für alle, die auf Englisch lesen und die Sprache lernen",
    h1="Lies gedruckte Bücher auf Englisch. Sieh die Wörter aufleuchten.",
    lead="Fotografiere eine Seite, und PageLex zeigt dir direkt darauf, was du schon kennst, was du gerade lernst und was neu ist. Einmal tippen, und du siehst die Bedeutung, die der Autor meinte, in deiner Sprache.",
    launch="Kommt 2027 in den App Store", note="iPhone · iOS 27",
    beta_btn="Beta kostenlos testen", end_h="Probier es mit dem Buch, das du gerade liest",
    beta_note="Der Button öffnet eine E-Mail an support@pagelex.app. Wir antworten mit einer Einladung zu TestFlight, Apples App zum Testen.",
    beta_body="Hallo! Ich möchte an der PageLex-Beta teilnehmen.\n\nMein iPhone-Modell:\n",
    demo_label="Beispiel: eine Buchseite mit farbigen Wörtern und der Karte zum angetippten Wort",
    page=pp_page("fortune"), word="fortune", pos="Substantiv", gloss="Here: a lot of money, not luck.",
    tr="Vermögen", tr_lang="Deutsch",
    caption="„Fortune“ klingt nach Glück. Hier ist es ein großes Vermögen, und PageLex versteht das.",
    screens=dict(
        word="fortune",
        page="Eine Seite aus „Stolz und Vorurteil“ in PageLex auf einem iPhone: neue Wörter blau, Wörter beim Lernen gelb, gemeisterte grün",
        meaning="Smarte Bedeutung, Substantiv: a lot of money to live well. Auf Deutsch: Viel Geld, um gut zu leben",
        score="Seitenwertung in PageLex: 96% bekannt auf dieser Seite, 1 neues Wort",
        caption="„Fortune“ klingt nach Glück. Hier ist es ein großes Vermögen, und PageLex versteht das.",
        phrase_h="Erkennt Wendungen",
        phrase_lead="Manchmal ist ein Wort nur Teil einer Wendung. „Course“ heißt „Kurs“, aber „of course“ heißt „natürlich“. Tippe das Wort an, und PageLex zeigt dir die Wendung.",
        phrase_sentence="“Reeling and Writhing, <b>of course</b>, to begin with,” the Mock Turtle replied…",
        phrase="Wendung, Adverb: of course. Ohne Kontext übersetzt: Natürlich",
    ),
    notif=[("jetzt", "12 Wörter warten, 4 aus Alice in Wonderland"), ("gestern", "8 Wörter warten, 3 aus Sherlock Holmes")],
    score_label="Seitenwertung", score_sub="Du kennst 96% dieser Seite",
    og_alt="Eine Buchseite in PageLex: neue Wörter blau, Wörter beim Lernen gelb, gemeisterte grün",
    magic_h="Lesen, mit ein bisschen Magie",
    magic=[
        ("Deine Seite leuchtet auf", "Fotografiere eine Seite und sieh zu, wie sie sich verändert: neue Wörter, Wörter, die du lernst, und Wörter, die du sicher kannst. Alles andere kennst du schon."),
        ("Die Bedeutung, die der Autor meinte", "Tippe ein Wort an und sieh, was es genau in diesem Satz bedeutet, mit Übersetzung in deine Sprache."),
        ("Wörter, die bleiben", "Hake die passende Bedeutung ab, und das Wort kommt genau im richtigen Moment zurück, mit dem Satz aus deinem Buch, bis es wirklich dir gehört."),
    ],
    legend=[("new", "Neu"), ("learning", "Lernen"), ("mastered", "Gemeistert"), ("", "Bekannt: ohne Farbe")],
    daily_h="Ein paar Minuten am Tag",
    daily_lead="PageLex erinnert dich, wenn es Zeit ist, damit dir neue Wörter nicht entwischen. Kurze Wiederholungen, immer mit dem Satz, in dem dir das Wort begegnet ist.",
    progress_h="Dein Fortschritt, auf Papier",
    progress_lead="Jede Seite zeigt dir, wie viel du verstanden hast. Seite für Seite leuchten weniger Wörter auf, weil du sie jetzt kennst.",
    priv_h="Alles bleibt auf deinem iPhone",
    priv_lead="Viele Apps schicken deine Fotos in die Cloud. PageLex nicht.",
    priv=[
        ("Kein Konto", "Keine Registrierung, keine Anmeldung. App öffnen und scannen."),
        ("Keine Nutzungsanalyse in der App", "Die App verrät uns nicht, was du liest oder antippst. Diese Website zählt Besuche, ohne Cookies."),
        ("Funktioniert offline", "Lies und wiederhole überall, sogar im Flugzeug, sobald deine Sprache geladen ist."),
        ("Fotos bleiben bei dir", "Seitenfotos verlassen nie dein iPhone und werden nach jedem Scan gelöscht."),
    ],
    faq_h="Fragen",
    faq=[
        ("Auf welchen iPhones?", "Auf jedem iPhone mit iOS 27. Auf einem iPhone 15 Pro oder neuer mit Apple Intelligence erklärt PageLex auch, was das Wort in deinem Satz bedeutet; iPhone und Siri müssen dafür auf dieselbe Sprache eingestellt sein, die Apple Intelligence unterstützt. Auf anderen iPhones wählst du die passende Bedeutung aus einer Liste."),
        ("Welche Sprachen?", "Du liest auf Englisch. Übersetzungen gibt es in etwa 20 Sprachen, darunter Deutsch, Spanisch und Ukrainisch. Die App selbst gibt es auf Deutsch, Englisch, Spanisch und Ukrainisch."),
        ("Auch E-Books?", "PageLex ist für gedruckte Bücher gemacht, aber ein Screenshot einer E-Book-Seite funktioniert auch."),
        ("Was kostet es?", "PageLex ist ein Abo mit kostenlosem Testzeitraum. Die Preise stehen zum Start im App Store."),
        ("Wann kann ich es ausprobieren?", "PageLex kommt 2027 in den App Store. Du willst es früher testen? Nimm mit dem Button oben auf dieser Seite an der kostenlosen Beta teil oder folge uns auf Instagram, YouTube oder TikTok, um es zuerst zu erfahren."),
    ],
    support="Support", privacy="Datenschutz", terms="Nutzungsbedingungen", follow="Folgen",
)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def beta_href(t):
    """The beta signup is a mailto link: subject "PageLex beta", a short pre-filled body in the page's language."""
    return "mailto:support@pagelex.app?subject=" + quote("PageLex beta") + "&body=" + quote(t["beta_body"])


def page(code):
    t = T[code]
    path = t["path"]
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{c}" href="{SITE}{v["path"]}">' for c, v in T.items()
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    langs = "\n".join(
        f'      <li><a href="{v["path"]}" lang="{c}" hreflang="{c}" title="{v["name"]}"'
        + (' aria-current="page"' if c == code else "")
        + f'>{v["short"]}</a></li>'
        for c, v in T.items()
    )
    magic = "\n".join(
        f'      <li class="tile"><span class="step-num" aria-hidden="true">{n}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></li>'
        for n, (h, p) in enumerate(t["magic"], 1)
    )
    legend = "\n".join(
        (f'      <li><span class="w {cls}">{esc(lbl)}</span></li>' if cls else f"      <li>{esc(lbl)}</li>")
        for cls, lbl in t["legend"]
    )
    priv = "\n".join(f'      <li class="tile"><h3>{esc(h)}</h3><p>{esc(p)}</p></li>' for h, p in t["priv"])
    notifs = "\n".join(
        f'      <div class="notif"><img src="/assets/icon-120.png" alt="" width="38" height="38"><div><div class="top"><strong>PageLex</strong>'
        f'<span>{esc(when)}</span></div><p>{esc(text)}</p></div></div>'
        for when, text in t["notif"]
    )
    if "screens" in t:
        # Real screenshots (assets/screens/): the page, the meaning's row on the card, the page score.
        x = t["screens"]
        demo = f'''    <figure class="demo screens">
      <div class="phone"><img src="/assets/screens/{code}-page.webp" alt="{esc(x["page"])}" width="645" height="1398"></div>
      <div class="meaning">
        <p lang="en"><span class="w new">{esc(x["word"])}</span></p>
        <img src="/assets/screens/{code}-meaning.webp" alt="{esc(x["meaning"])}" width="760" height="190">
      </div>
      <figcaption>{esc(x["caption"])}</figcaption>
    </figure>
'''
        score = f'''    <div class="phone cut"><img src="/assets/screens/{code}-score.webp" alt="{esc(x["score"])}" width="774" height="900"></div>
'''
        phrase = f'''<section id="phrases">
  <div class="wrap feature flip">
    <div>
      <h2>{esc(x["phrase_h"])}</h2>
      <p class="section-lead">{esc(x["phrase_lead"])}</p>
    </div>
    <div class="meaning phrase">
      <p lang="en">{x["phrase_sentence"]}</p>
      <img src="/assets/screens/{code}-phrase.webp" alt="{esc(x["phrase"])}" width="760" height="292">
    </div>
  </div>
</section>

'''
    else:
        phrase = ""
        demo = f'''    <figure class="demo" aria-label="{esc(t["demo_label"])}">
      <div class="paper" lang="en">
        {t["page"]}
      </div>
      <div class="card" aria-hidden="true">
        <div class="head"><span class="word" lang="en">{esc(t["word"])}</span><span class="pos">{esc(t["pos"])}</span></div>
        <p class="tr">{esc(t["tr"])}<span>{esc(t["tr_lang"])}</span></p>
        <p class="why" lang="en">{esc(t["gloss"])}</p>
      </div>
      <figcaption>{esc(t["caption"])}</figcaption>
    </figure>
'''
        score = f'''    <div class="mock score" aria-hidden="true">
      <p class="label">{esc(t["score_label"])}</p>
      <p class="big">96%</p>
      <p class="sub">{esc(t["score_sub"])}</p>
      <div class="bar"><span></span><span></span><span></span></div>
    </div>
'''

    def button(place):
        """`place` tells the two buttons apart in the visit counts: "" at the top, "-end" at the bottom."""
        return (f'<a class="btn" href="{esc(beta_href(t))}" data-goatcounter-click="join-beta-{code}{place}" '
                f'data-goatcounter-title="Beta button ({code}{place})">{esc(t["beta_btn"])}</a>')

    faq = "\n".join(f"      <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"])
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["desc"])}">
<link rel="canonical" href="{SITE}{path}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="PageLex">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["desc"])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{OG_LOCALE[code]}">
<meta property="og:image" content="{SITE}/assets/og-{code}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t["og_alt"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fbfaf7" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111214" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.ico?v=2" sizes="16x16 32x32 48x48">
<link rel="icon" href="/assets/icon-96.png?v=2" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="stylesheet" href="{CSS}">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{path}"><picture><source srcset="/assets/logo-dark.png" media="(prefers-color-scheme: dark)"><img src="/assets/logo.png" alt="PageLex" width="137" height="33"></picture></a>
    <ul class="lang" aria-label="Language">
{langs}
    </ul>
  </div>
</header>

<main>
<div class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">{esc(t["eyebrow"])}</p>
      <h1>{esc(t["h1"])}</h1>
      <p class="lead">{esc(t["lead"])}</p>
      <div class="cta">
        {button("")}
        <span class="note">{esc(t["note"])}</span>
      </div>
      <p class="beta-note">{esc(t["beta_note"])}</p>
      <p class="launch">{esc(t["launch"])}</p>
    </div>
{demo}  </div>
</div>

<section id="magic">
  <div class="wrap">
    <h2>{esc(t["magic_h"])}</h2>
    <ul class="grid three">
{magic}
    </ul>
    <ul class="legend">
{legend}
    </ul>
  </div>
</section>

{phrase}<section id="daily">
  <div class="wrap feature">
    <div>
      <h2>{esc(t["daily_h"])}</h2>
      <p class="section-lead">{esc(t["daily_lead"])}</p>
    </div>
    <div aria-hidden="true">
{notifs}
    </div>
  </div>
</section>

<section id="progress">
  <div class="wrap feature flip">
    <div>
      <h2>{esc(t["progress_h"])}</h2>
      <p class="section-lead">{esc(t["progress_lead"])}</p>
    </div>
{score}  </div>
</section>

<section id="privacy">
  <div class="wrap">
    <h2>{esc(t["priv_h"])}</h2>
    <p class="section-lead">{esc(t["priv_lead"])}</p>
    <ul class="grid four">
{priv}
    </ul>
  </div>
</section>

<section id="faq">
  <div class="wrap faq">
    <h2>{esc(t["faq_h"])}</h2>
{faq}
  </div>
</section>

<section id="beta" class="end">
  <div class="wrap">
    <h2>{esc(t["end_h"])}</h2>
    <p class="note">{esc(t["note"])} · {esc(t["launch"])}</p>
    {button("-end")}
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <ul>
      <li><a href="/support/">{esc(t["support"])}</a></li>
      <li><a href="/privacy/">{esc(t["privacy"])}</a></li>
      <li><a href="/terms/">{esc(t["terms"])}</a></li>
      <li><a href="mailto:support@pagelex.app">support@pagelex.app</a></li>
    </ul>
    <ul aria-label="{esc(t["follow"])}">
      <li><a href="https://www.instagram.com/pagelex.app/" rel="me">Instagram</a></li>
      <li><a href="https://www.youtube.com/@pagelex" rel="me">YouTube</a></li>
      <li><a href="https://www.tiktok.com/@pagelex.app" rel="me">TikTok</a></li>
      <li>© 2026 PageLex</li>
    </ul>
  </div>
</footer>
<script data-goatcounter="{COUNTER}" async src="/assets/count.js"></script>
</body>
</html>
"""


for code, v in T.items():
    out = ROOT / "index.html" if v["path"] == "/" else ROOT / v["path"].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(code), encoding="utf-8")
    print("wrote", out)

# The pages edited by hand get only the stylesheet's new address.
for name in ("support", "privacy", "terms"):
    out = ROOT / name / "index.html"
    text = out.read_text(encoding="utf-8")
    out.write_text(re.sub(r'href="/assets/site\.css[^"]*"', f'href="{CSS}"', text), encoding="utf-8")
    print("stylesheet address in", out)
