"""Карусели v2: фото Андрея, фото и скриншоты сайта vocarena.ru."""
import pathlib
import build as B

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "base.css").read_text() + (ROOT / "v2.css").read_text()
HEAD = B.HEAD % CSS
W = 896  # ширина контента слайда

IMGW = {}
from PIL import Image
for f in (ROOT / "img").iterdir():
    IMGW[f.name] = Image.open(f).size


def top(i, n, big=False):
    s = 76 if big else 60
    return (f'<div class="top"><div class="brand"><svg width="{s}" height="{s}"><use href="#logo"/></svg>'
            f'Vocarena</div><div class="count">{i}/{n}</div></div>')


FOOT_COVER = ('<div class="foot"><div class="author"><b>Андрей Тихонов</b><span>вокальный педагог</span></div>'
              '<div class="swipe">Листай →</div></div>')
FOOT_IN = ('<div class="foot"><div class="author"><span>Андрей Тихонов</span></div>'
           '<div class="site">vocarena.ru</div></div>')
FOOT_CTA = ('<div class="foot"><div class="author"><b>Андрей Тихонов</b><span>вокальный педагог, автор Vocarena</span></div>'
            '<div class="site">vocarena.ru</div></div>')


def pcover(img, pos, h, label, title, lead, size=None, scale=None):
    bs = f"background-size:{scale};" if scale else ""
    hs = f' style="font-size:{size}px"' if size else ""
    ph = f'<div class="ph" style="height:{h}px;background-image:url(img/{img});background-position:{pos};{bs}"></div>'
    return ("pc", ph, f'<div class="txt"><div class="label">{label}</div><h1{hs}>{title}</h1><p class="lead">{lead}</p></div>')


PH = {  # фото Андрея: размер фона и сдвиг так, чтобы лицо было целиком над текстом
    "andy-overshirt.png": ("1080px auto", "center -190px"),
    "andy-suede.png": ("1080px auto", "center -127px"),
    "andy-portrait.png": ("1080px auto", "center -188px"),
    "andy-wide.jpg": ("1789px auto", "-245px 0px"),
    "andy-walnut.jpg": ("2688px auto", "-328px 140px"),
}


def tcover(img, label, title, lead, hs=80):
    size, pos = PH[img]
    ph = f'<div class="ph" style="height:900px;background-image:url(img/{img});background-size:{size};background-position:{pos};background-repeat:no-repeat;background-color:#15141b"></div>'
    return ("pt", ph, f'<div class="txt"><div class="label">{label}</div><h1 style="font-size:{hs}px">{title}</h1><p class="lead">{lead}</p></div>')


def tquote(img, q, sub):
    size, pos = PH[img]
    ph = f'<div class="ph" style="height:900px;background-image:url(img/{img});background-size:{size};background-position:{pos};background-repeat:no-repeat;background-color:#15141b"></div>'
    return ("pq", ph, f'<div class="txt"><div class="who"><span>Андрей Тихонов</span> · вокальный педагог</div>'
                      f'<div class="quote">{q}</div><p class="qsub">{sub}</p></div>')


def grid_cover(imgs, label, title, lead):
    cells = "".join(f'<div style="background-image:url(img/{im});background-position:{pos}"></div>' for im, pos in imgs)
    ph = f'<div class="ph" style="height:860px"><div class="grid4">{cells}</div></div>'
    return ("pc", ph, f'<div class="txt"><div class="label">{label}</div><h1>{title}</h1><p class="lead">{lead}</p></div>')


def shot(img, url, y0, y1, cw=800, x0=0):
    iw, ih = IMGW[img]
    s = W / cw
    h = round((y1 - y0) * s)
    path, _, rest = url.partition("/")
    u = f"<b>{path}</b>/{rest}" if rest else f"<b>{path}</b>"
    return (f'<div class="shot"><div class="bar"><i></i><i></i><i></i><span>{u}</span></div>'
            f'<div class="im" style="height:{h}px;background-image:url(img/{img});'
            f'background-size:{round(iw*s)}px auto;background-position:{-round(x0*s)}px {-round(y0*s)}px"></div></div>')


def band(img, h, pos="center"):
    return f'<div class="band" style="height:{h}px;background-image:url(img/{img});background-position:{pos}"></div>'


def quote(img, pos, tag, q, sub="", size="cover"):
    return (f'<div class="qph" style="background-image:url(img/{img});background-position:{pos};background-size:{size}"><div class="tag">{tag}</div></div>'
            f'<div class="quote">{q}</div>' + (f'<p class="qsub">{sub}</p>' if sub else ""))


def mini(items):
    return '<div class="mini">' + "".join(f'<div><em>{k}</em><span>{t}</span></div>' for k, t in enumerate(items, 1)) + '</div>'


def cta(slug, h1="Вся статья — <span class=\"a\">на vocarena.ru</span>"):
    return ('<div class="label">Полная версия</div>'
            f'<h1 style="font-size:70px">{h1}</h1>'
            + shot(f"art-{slug}.jpg", f"vocarena.ru/stati/{slug}", 100, 470, cw=785)
            + '<div style="display:flex;align-items:center;justify-content:space-between;margin-top:34px">'
              '<div class="cap" style="margin:0;font-size:29px;white-space:nowrap">Ссылка в шапке профиля</div>'
              '<div class="save" style="margin:0;font-size:25px;padding:20px 28px;white-space:nowrap">Сохрани, чтобы не потерять</div></div>')


TAG = '<span>Андрей Тихонов</span> · вокальный педагог'

C = {}

C["kak-ne-sryvatsya-na-vysokih-notah"] = [
    tcover("andy-portrait.png", "Статья · высокие ноты",
           '<span class="a">Срываешься</span><br>на высоких нотах?', "Чаще всего дело не в диапазоне"),
    ("in", '<div class="label">Причина</div>'
           '<h1>Гортань уходит вверх — <span class="a">и звук ломается</span></h1>'
           + shot("larynx-compare.png", "vocarena.ru/tools/voice-3d", 20, 470)
           + '<p class="cap">Голосовой аппарат 3D на Vocarena: слева гортань свободна, справа ушла вверх — вместе с ней зажимаются челюсть и шея.</p>'),
    tquote("andy-suede.png", '«Высокой ноте нужен <span class="a">не напор, а свобода</span> и ровная опора»',
           "Первая реакция почти у всех — надавить воздухом. Зажим от этого только растёт."),
    ("in", '<div class="label">Откуда зажим</div>'
           '<h1>Две частые <span class="a">причины</span></h1>'
           + band("psychology.jpg", 300, "center 35%")
           + B.cards([("<em>Эмоции.</em> «Потише», «не шуми»", "Тело годами училось сжиматься там, где нужно звучать громко."),
                      ("<em>Привычка</em> говорить вполголоса", "Гортань уходит вверх — и это переезжает в пение.")])),
    ("in", '<div class="label">План на день · 15–20 минут</div>'
           '<h1>Нужна <span class="a">мышечная память</span></h1>'
           + shot("trainer.jpg", "vocarena.ru/trainer", 170, 520)
           + mini(["<b>Дыхание</b> · 5 минут", "<b>Распевки в тренажёре</b> · 5–10 минут",
                   "<b>Любимая песня с тюнером</b> · 5 минут"])),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + B.errs([("Тянуться подбородком к ноте", "Голова уходит вверх, за ней гортань — горло сжимается ещё сильнее."),
                     ("Петь высокое вполголоса", "Та же привычка говорить тихо, только в песне."),
                     ("Заниматься рывками", "Час раз в неделю даёт меньше, чем 15–20 минут каждый день."),
                     ("Терпеть боль", "Если горло болит или голос хрипит — остановись. Пение не должно болеть.")])),
    ("cta", cta("kak-ne-sryvatsya-na-vysokih-notah")),
]

C["tipy-golosov"] = [
    grid_cover([("photo-calm.png", "62% 30%"), ("photo-cry.png", "52% 30%"),
                ("photo-boost.png", "55% 30%"), ("photo-sharp.png", "62% 30%")],
               "Статья · типы голосов", 'Какой у тебя <span class="a">тип голоса?</span>', "И почему это ориентир, а не ярлык"),
    ("in", '<div class="label">Классика</div>'
           '<h1>7 типов — <span class="a">и все пересекаются</span></h1>'
           + shot("range-types.jpg", "vocarena.ru/tools/range", 265, 650)
           + '<p class="cap">Диапазоны примерные и сильно пересекаются. Поэтому одной крайней ноты мало: важны тембр и удобная высота.</p>'),
    tquote("andy-overshirt.png", '«Я смотрю на возможности человека, <span class="a">а не на его рост</span>»',
           "У людей одного пола высота голоса объясняет меньше 2% различий в росте и весе."),
    ("in", '<div class="label">Как я определяю тип</div>'
           '<h1>Слушаю <span class="a">не только диапазон</span></h1>'
           '<div class="chips mid"><div class="chip">Сколько воздуха в звуке</div><div class="chip">Зажат или свободен</div>'
           '<div class="chip">Есть ли Режим Форсаж</div><div class="chip">Есть ли Режим плача</div>'
           '<div class="chip hl">Бэлтинг, микст или фальцет</div></div>'
           + '<p class="cap">Зажатый голос — как силуэт в мутной воде: чтобы разглядеть тип, бывает нужно 2–3 занятия.</p>'),
    ("in", '<div class="label">Мой подход</div>'
           '<h1>Голос — <span class="a">персонаж из игры</span></h1>'
           + B.meters([("Тембр", "тонкий — толстый", 6), ("Громкость", "", 7), ("Микст", "", 9), ("Бэлтинг", "", 5), ("Драйв", "", 3)])
           + '<p class="body s">У каждого свои шкалы. Задача — найти сильные и прокачать слабые.</p>'),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + B.errs([("Тип по росту или внешности", "Хрупкая девушка может мощно петь бэлтингом. Слушать надо голос."),
                     ("Тип по одной крайней ноте", "Важно, где голос свободен большую часть времени."),
                     ("Выводы по зажатому голосу", "Зажим прячет настоящее звучание. Сначала убери напряжение."),
                     ("Ярлык вместо развития", "«Я баритон, это не моё» — так легко закрыть себе дорогу.")])),
    ("cta", cta("tipy-golosov")),
]

C["kak-popadat-v-noty"] = [
    tcover("andy-overshirt.png", "Статья · интонация",
           '«Нет слуха» — <span class="a">чаще всего неправда</span>', "Почему голос промахивается мимо нот"),
    ("in", '<div class="label">Исследование</div>'
           '<h1>Мимо нот поют <span class="a">немногие</span></h1>'
           '<div class="hb">'
           '<div><div class="cap" style="margin:0">Студенты, которые считали, что не могут повторить мелодию</div>'
           '<div class="track"><div class="fill" style="width:62%;background:rgba(255,255,255,0.55)">&gt;50%</div></div></div>'
           '<div><div class="cap" style="margin:0">Те, кто на деле пел мимо нот</div>'
           '<div class="track"><div class="fill" style="width:24%;background:linear-gradient(90deg,#F5B841,#E98A3B)">10–15%</div></div></div>'
           '</div>'
           '<p class="body s">Проблема обычно не в ушах, а в связке «слышу — пою». И она тренируется.</p>'),
    tquote("andy-walnut.jpg", '«Нота сначала рождается <span class="a">в голове</span>, а уже потом — голосом»',
           "Не попадаешь — послушай ноту, промычи её и только потом пой на гласную."),
    ("in", '<div class="label">Интервалы</div>'
           '<h1>Тон и полутон <span class="a">решают всё</span></h1>'
           + shot("intervals.jpg", "vocarena.ru/game/intervals", 372, 700, cw=785)
           + '<p class="cap">Спел полутон вместо тона — и вышел из тональности. В тренажёре интервалов малая и большая секунда, то есть полутон и тон, открыты бесплатно.</p>'),
    ("in", '<div class="label">Тренажёр интонации</div>'
           '<h1>Видишь, <span class="a">насколько попал</span></h1>'
           + shot("accuracy.jpg", "vocarena.ru/game/accuracy", 405, 730, cw=785)
           + '<p class="cap">10 уровней — от одной ноты до гаммы и интервалов. На последнем допуск ±20 центов: пятая часть полутона.</p>'),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + shot("tuner-card.png", "vocarena.ru/tuner", 40, 300, cw=780)
           + B.errs([("Подъезжать к ноте снизу", "Как на скриншоте: звук начался ниже и дополз. Целься в ноту сразу."),
                     ("Петь, не думая", "Не услышал ноту заранее — голос её угадывает.")])),
    ("cta", cta("kak-popadat-v-noty")),
]

C["rezhimy-golosa"] = [
    tcover("andy-suede.png", "Статья · режимы голоса",
           'Почему голос <span class="a">садится</span> к концу вечера?', "Четыре режима и упражнение для каждого"),
    ("in", '<div class="label">Четыре режима</div>'
           '<h1>Разная <span class="a">звонкость</span></h1>'
           + shot("vocalises-modes.jpg", "vocarena.ru/materials/vocalises", 528, 890, cw=785)
           + '<p class="cap"><b>Спокойный</b> — без звонкости, <b>Режим плача</b> — половина, <b>Форсаж</b> — полная, <b>Острый</b> — полная, но резче. Плохих режимов нет.</p>'),
    ("in", '<div class="label">Моя история</div>'
           '<h1>1500 песен и <span class="a">3 × 45 минут</span></h1>'
           + band("mic-stage.jpg", 330, "center 40%")
           + '<p class="cap">Раньше пел старые песни по старой привычке — и голос садился, а впереди ещё два отделения.</p>'
           '<p class="cap">Теперь заранее знаю, где в песне какой режим. Голос распределяет нагрузку и доживает до конца вечера.</p>'),
    ("in", '<div class="label">Упражнение для каждого</div>'
           '<h1>Месса <span class="a">ди воче</span></h1>'
           f'<div class="viz">{B.svg_messa()}</div>'
           '<p class="body s">Одна нота: от тихого звука к громкому и обратно. Развивает динамику — а без динамики нет эмоций.</p>'),
    ("in", '<div class="label">Как делать</div>'
           '<h1>Месса ди воче <span class="a">по шагам</span></h1>'
           + mini(["<b>Одна нота</b> в середине диапазона, одна гласная",
                   "<b>Тише → громче</b> плавно, несколько секунд",
                   "<b>Громче → тише</b> так же плавно"])
           + shot("tuner-card.png", "vocarena.ru/tuner", 60, 330, cw=780)
           + '<p class="cap">Нота не должна уезжать — проверяй тюнером. На пике не дави воздухом.</p>'),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + B.errs([("Вся песня в одном режиме", "Звучит однообразно, а голос устаёт быстрее."),
                     ("Старые песни по старой привычке", "С песней возвращаются и старые ошибки. Разбери её заново."),
                     ("Петь на одной громкости", "Без динамики нет эмоций. Тренируй месса ди воче."),
                     ("Гнаться за чужим типом голоса", "Годами петь на пределе чужого звучания — путь к перегрузке.")])),
    ("cta", cta("rezhimy-golosa")),
]

C["ostryy-rezhim-vysokie-noty"] = [
    pcover("photo-sharp.png", "62% center", 800, "Статья · Острый режим",
           'Самые высокие ноты — <span class="a">через сужение</span>', "Почему бэлтинг упирается в потолок и что делать выше", size=90),
    ("in", '<div class="label">Анатомия</div>'
           '<h1>Кольцо <span class="a">над связками</span></h1>'
           + shot("sphincter.png", "vocarena.ru/stati/ostryy-rezhim", 0, 318, cw=600)
           + '<p class="cap">Вид сверху: справа хрящи подтянулись к надгортаннику — это сужение. В Vocarena мы зовём его <b>резкостью</b>.</p>'),
    ("in", '<div class="label">Что даёт сужение</div>'
           '<h1>Громче — <span class="a">без лишнего давления</span></h1>'
           + shot("voice3d-gortan.jpg", "vocarena.ru/tools/voice-3d", 330, 700)
           + '<p class="cap">Звонкость в Голосовом аппарате 3D — это и есть сужение входа в гортань. Резонансы собираются в пик около 3000 Гц.</p>'),
    ("in", '<div class="label">Потолок</div>'
           '<h1>Бэлтинг <span class="a">упирается в потолок</span></h1>'
           f'<div class="viz">{B.svg_ceiling()}</div>'
           '<p class="body s">Чем выше нота, тем труднее держать тяжёлую сборку — и певец начинает давить.</p>'),
    ("in", '<div class="label">Как найти</div>'
           '<h1>Начни со <span class="a">«Злой ведьмы»</span></h1>'
           + shot("ostryy-list.jpg", "vocarena.ru/materials/vocalises", 100, 445, cw=785)
           + '<p class="cap">Противное «НЯ-НЯ-НЯ!» в середине диапазона. Потом выше: «Кряканье», «Чайка», «Ведьмина сирена». Горло, челюсть и шея — свободны.</p>'),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + B.errs([("Делать резкость горлом", "Сжать горло — не значит сузить вход в гортань. Это зажим."),
                     ("Петь красиво", "Звук круглый и «правильный» — значит, сужения нет."),
                     ("Добавлять громкость давлением", "Громкость даёт сужение, а давление только нагружает связки."),
                     ("Терпеть боль и хрипоту", "Звук может быть противным, но горлу не должно быть больно.")])),
    ("cta", cta("ostryy-rezhim-vysokie-noty")),
]

C["kak-parodirovat-golosa"] = [
    tcover("andy-walnut.jpg", "Статья · пародия",
           'Пародия — <span class="a">лучшая тренировка</span> вокалиста', "Как я учился управлять голосом", hs=66),
    ("in", '<div class="label">Почему это работает</div>'
           '<h1>Тренирует не «что», <span class="a">а «как»</span></h1>'
           '<div class="vs big"><div class="bad" style="border-color:var(--line)"><div class="h" style="color:var(--muted)">Что</div><p>слова и ноты</p></div>'
           '<div class="good"><div class="h">Как</div><p>тембр, манера, грув, акцент</p></div></div>'
           '<p class="body">Когда человек намеренно меняет голос, сильнее работают зоны мозга, которые планируют речь, — это показали на томографе в 2013 году.</p>'),
    ("in", '<div class="label">Начни со звуков</div>'
           '<h1>Гортань — <span class="a">главная ручка</span></h1>'
           + shot("voice3d-gortan.jpg", "vocarena.ru/tools/voice-3d", 300, 650)
           + mini(["<b>Патрик</b> — гортань вниз", "<b>Губка Боб</b> — вверх и сужение над связками",
                   "<b>Сквидвард</b> — резкость и немного в нос"])),
    ("in", '<div class="label">Как в карате</div>'
           '<h1>Первая пародия <span class="a">всегда корявая</span></h1>'
           '<p class="body">Но движение уже чуть-чуть похоже — и мозг понял: «Я могу». Дальше дело повторений.</p>'
           + B.steps([("Запиши", "себя на диктофон"), ("Сравни", "чего не хватает до оригинала?"),
                      ("Повтори", "и поправь одну деталь")], compact=True)),
    tquote("andy-portrait.png", '«Однажды я озвучил <span class="a">целый фильм</span> с выключенным звуком»',
           "Включи фильм, нажми mute и говори за героев сам: меняй голоса, придумывай слова на ходу."),
    ("in", '<div class="label">⚠ Частые ошибки</div>'
           + B.errs([("Бояться звучать смешно", "Стеснение зажимает голос сильнее любой техники."),
                     ("Копировать всё сразу", "Снимай по одному элементу: манеру, грув, тембр."),
                     ("Не записывать себя", "Только запись покажет, насколько ты близко к оригиналу."),
                     ("Пародировать через силу", "Если приходится сжимать горло — это не пародия, а зажим."),
                     ("Путать пародию и свой голос", "Пародия — тренировка. На сцене — твой голос.")])),
    ("cta", cta("kak-parodirovat-golosa")),
]

C["pochemu-pevtsy-teryayut-golos"] = [
    pcover("mic-stage.jpg", "40% center", 900, "Статья · здоровье голоса",
           'Почему певцы <span class="a">теряют голос</span>', "Скрим, туры и как сберечь связки"),
    ("in", '<div class="label">Эффекты</div>'
           '<h1>Скрим — <span class="a">не зло</span></h1>'
           + band("photo-boost.png", 380, "center 30%")
           + '<div class="vs"><div class="good"><div class="h">Техника</div><p>звук рождается над связками, связки колеблются ровно</p></div>'
             '<div class="good"><div class="h">Дозировка</div><p>пара фраз, а не вся песня каждый вечер</p></div></div>'),
    ("in", '<div class="label">Главный враг голоса</div>'
           '<h1>Тур <span class="a">без восстановления</span></h1>'
           + band("psychology.jpg", 420, "center 30%")
           + '<p class="cap">20–30 городов подряд, каждый вечер на надрыве и уставшем голосе. Опасен не звонкий звук, а постоянные эффекты на пределе без отдыха.</p>'),
    ("in", '<div class="label">Истории</div>'
           '<h1>Когда нагрузка <span class="a">побеждает</span></h1>'
           + B.cards([("Стивен Тайлер", "2023 — повредил связки на концерте. 2024 — Aerosmith ушли с гастролей навсегда."),
                      ("Адель", "2011 — кровоизлияние в связку и операция. 2017 — отменила два финальных шоу тура."),
                      ("Джон Мейер", "2011 — операция из-за гранулёмы. 2012 — она вернулась, тур отменён.")], big=True)),
    ("in", '<div class="label">И наоборот</div>'
           '<h1>Звонко — <span class="a">не значит опасно</span></h1>'
           + B.cards([("Виктор Салтыков", "Звонкий, пронзительный голос — без хрипа и надрыва. Десятилетия спустя поёт свои хиты."),
                      ("Юрий Шатунов", "Простая техника: немного гнусавости, немного резкости. Голос оставался узнаваемым до последних концертов.")], big=True)
           + '<p class="body s">Эффекты — как специи: в отдельные фразы, а не в каждую песню.</p>'),
    ("in", '<div class="label">Как беречь голос</div>'
           + B.errs([("Сначала база", "Режимы голоса, опора, свобода гортани — потом эффекты."),
                     ("Перед туром — меньше эффектов", "И больше отдыха между концертами."),
                     ("Вода, сон, влажный воздух", "После концерта — поменьше разговоров."),
                     ("Голос резко пропал — к врачу", "Сразу остановись. Хрипота дольше 2–3 недель — к фониатру.")], ok=True)),
    ("cta", cta("pochemu-pevtsy-teryayut-golos")),
]


def render_slide(i, n, item):
    kind = item[0]
    if kind == "pc":
        _, ph, txt = item
        return f'<section class="slide pc" id="s{i}">{ph}{top(i, n, True)}{txt}{FOOT_COVER}</section>\n'
    if kind == "pt":
        _, ph, txt = item
        return f'<section class="slide pc pt" id="s{i}">{ph}{top(i, n, True)}{txt}{FOOT_COVER}</section>\n'
    if kind == "pq":
        _, ph, txt = item
        return f'<section class="slide pc pt" id="s{i}">{ph}{top(i, n)}{txt}{FOOT_IN}</section>\n'
    inner = item[1]
    foot = FOOT_CTA if kind == "cta" else FOOT_IN
    return f'<section class="slide inner" id="s{i}">{top(i, n)}{inner}{foot}</section>\n'


def build():
    for slug, slides in C.items():
        n = len(slides)
        body = "".join(render_slide(i, n, it) for i, it in enumerate(slides, 1))
        (ROOT / f"slides-{slug}.html").write_text(HEAD + body + "</body>\n</html>\n")
    return list(C)


if __name__ == "__main__":
    print(build())
