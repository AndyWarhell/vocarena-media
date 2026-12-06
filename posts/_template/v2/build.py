"""Сборка HTML каруселей Vocarena по утверждённому шаблону (posts/_template)."""
import pathlib

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "base.css").read_text()

HEAD = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="node_modules/@fontsource/unbounded/700.css">
<link rel="stylesheet" href="node_modules/@fontsource/unbounded/800.css">
<link rel="stylesheet" href="node_modules/@fontsource/manrope/500.css">
<link rel="stylesheet" href="node_modules/@fontsource/manrope/600.css">
<link rel="stylesheet" href="node_modules/@fontsource/manrope/700.css">
<style>
%s
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute">
  <defs>
    <linearGradient id="vg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8A4DF0"/><stop offset="1" stop-color="#C04BD8"/></linearGradient>
    <linearGradient id="ag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E0458F"/><stop offset="1" stop-color="#FF5E8A"/></linearGradient>
    <symbol id="logo" viewBox="0 0 100 100">
      <rect width="100" height="100" rx="22" fill="#0B0A10"/>
      <path d="M16 26 L36 74 L52 30" fill="none" stroke="url(#vg)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M50 74 L66 28 L84 74" fill="none" stroke="url(#ag)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
    </symbol>
  </defs>
</svg>
"""


def slide(i, n, kind, inner):
    logo = 76 if kind == "cover" else 60
    top = (f'<div class="top"><div class="brand"><svg width="{logo}" height="{logo}"><use href="#logo"/></svg>'
           f'Vocarena</div><div class="count">{i}/{n}</div></div>')
    if kind == "cover":
        foot = ('<div class="foot"><div class="author"><b>Андрей Тихонов</b><span>вокальный педагог</span></div>'
                '<div class="swipe">Листай →</div></div>')
        cls = "cover"
    elif kind == "cta":
        foot = ('<div class="foot"><div class="author"><b>Андрей Тихонов</b><span>вокальный педагог, автор Vocarena</span></div>'
                '<div class="site">vocarena.ru</div></div>')
        cls = "inner"
    else:
        foot = ('<div class="foot"><div class="author"><span>Андрей Тихонов</span></div>'
                '<div class="site">vocarena.ru</div></div>')
        cls = "inner"
    return f'<section class="slide {cls}" id="s{i}">\n  {top}\n  {inner}\n  {foot}\n</section>\n'


def cta(text):
    return ('<div class="label">Полная версия</div>'
            '<h1 style="font-size:78px">Вся статья — <span class="a">на vocarena.ru</span></h1>'
            f'<p class="body" style="font-size:38px">{text}</p>'
            '<div class="save">Сохрани, чтобы не потерять</div>')


def errs(items, ok=False):
    rows = "".join(f'<div class="err"><b>{b}</b><span>{s}</span></div>' for b, s in items)
    return f'<div class="errs{" ok" if ok else ""}">{rows}</div>'


def steps(items, compact=False):
    rows = "".join(f'<div class="step"><div class="num">{k}</div><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
                   for k, (t, s) in enumerate(items, 1))
    return f'<div class="steps{" c" if compact else ""}">{rows}</div>'


def cards(items, big=False):
    return f'<div class="cards{" big" if big else ""}">' + "".join(f'<div class="card"><div class="t">{t}</div><div class="s">{s}</div></div>' for t, s in items) + '</div>'


def meters(items, segs=10):
    out = []
    for name, val, on in items:
        cells = "".join(f'<i class="{"on" if k < on else ""}"></i>' for k in range(segs))
        out.append(f'<div class="meter"><div class="row"><div class="n">{name}</div><div class="v">{val}</div></div><div class="segs">{cells}</div></div>')
    return '<div class="meters">' + "".join(out) + '</div>'


# ---------- SVG-иллюстрации ----------

def svg_ranges():
    # диапазоны из статьи «Типы голосов», шкала E2..C6 (MIDI 40..84)
    rows = [("Бас", 40, 64, "E2–E4", "m"), ("Баритон", 43, 67, "G2–G4", "m"), ("Тенор", 48, 72, "C3–C5", "m"),
            ("Контратенор", 55, 76, "G3–E5", "m"), ("Контральто", 53, 77, "F3–F5", "f"),
            ("Меццо-сопрано", 57, 81, "A3–A5", "f"), ("Сопрано", 60, 84, "C4–C6", "f")]
    x0, w, lo, hi = 320, 540, 40, 84
    X = lambda m: x0 + (m - lo) / (hi - lo) * w
    g = []
    for c, lab in [(48, "C3"), (60, "C4"), (72, "C5"), (84, "C6")]:
        g.append(f'<line x1="{X(c):.0f}" y1="0" x2="{X(c):.0f}" y2="560" stroke="rgba(255,255,255,0.10)" stroke-width="2" stroke-dasharray="6 8"/>')
        g.append(f'<text x="{X(c):.0f}" y="600" fill="#8E93A0" font-family="Manrope" font-weight="700" font-size="26" text-anchor="middle">{lab}</text>')
    for k, (name, a, b, rng, sex) in enumerate(rows):
        y = 20 + k * 78
        col = "#F5B841" if sex == "m" else "#E98074"
        g.append(f'<text x="0" y="{y+36}" fill="#F4F4F6" font-family="Manrope" font-weight="700" font-size="31">{name}</text>')
        g.append(f'<rect x="{X(a):.0f}" y="{y+8}" width="{X(b)-X(a):.0f}" height="40" rx="12" fill="{col}" fill-opacity="0.9"/>')
        g.append(f'<text x="{X(a)+16:.0f}" y="{y+37}" fill="#15141b" font-family="Manrope" font-weight="700" font-size="24">{rng}</text>')
    return f'<svg width="896" height="612" viewBox="0 0 896 612">{"".join(g)}</svg>'


def svg_piano():
    whites = ["До", "Ре", "Ми", "Фа", "Соль", "Ля", "Си", "До"]
    W, H, kw = 896, 400, 112
    g = []
    hl = {0: "#F5B841", 1: "#F5B841", 2: "#E98074", 3: "#E98074"}
    for k, n in enumerate(whites):
        fill = hl.get(k, "#ECECF0")
        g.append(f'<rect x="{k*kw+2}" y="70" width="{kw-4}" height="{H-70}" rx="12" fill="{fill}"/>')
        g.append(f'<text x="{k*kw+kw/2}" y="{H-24}" fill="#15141b" font-family="Manrope" font-weight="700" font-size="26" text-anchor="middle">{n}</text>')
    for k in [0, 1, 3, 4, 5]:
        g.append(f'<rect x="{(k+1)*kw-34}" y="70" width="68" height="190" rx="8" fill="#15141b" stroke="#2c2b33" stroke-width="2"/>')
    # скобки
    g.append('<path d="M 30 52 L 30 30 L 194 30 L 194 52" fill="none" stroke="#F5B841" stroke-width="5"/>')
    g.append('<text x="112" y="18" fill="#F5B841" font-family="Unbounded" font-weight="700" font-size="28" text-anchor="middle">тон</text>')
    g.append('<path d="M 254 52 L 254 30 L 418 30 L 418 52" fill="none" stroke="#E98074" stroke-width="5"/>')
    g.append('<text x="336" y="18" fill="#E98074" font-family="Unbounded" font-weight="700" font-size="28" text-anchor="middle">полутон</text>')
    return f'<svg width="{W}" height="{H}" viewBox="0 -14 {W} {H+14}">{"".join(g)}</svg>'


def svg_messa():
    return ('<svg width="896" height="400" viewBox="0 0 896 300">'
            '<defs><linearGradient id="mg" x1="0" x2="1"><stop offset="0" stop-color="#F5B841" stop-opacity="0.25"/>'
            '<stop offset="0.5" stop-color="#F5B841" stop-opacity="1"/><stop offset="1" stop-color="#F5B841" stop-opacity="0.25"/></linearGradient></defs>'
            '<polygon points="30,130 448,20 866,130 448,240" fill="url(#mg)"/>'
            '<line x1="10" y1="130" x2="886" y2="130" stroke="#15141b" stroke-width="4" stroke-dasharray="10 10"/>'
            '<text x="30" y="292" fill="#8E93A0" font-family="Manrope" font-weight="700" font-size="30">тихо</text>'
            '<text x="448" y="292" fill="#F5B841" font-family="Manrope" font-weight="700" font-size="30" text-anchor="middle">громко</text>'
            '<text x="866" y="292" fill="#8E93A0" font-family="Manrope" font-weight="700" font-size="30" text-anchor="end">тихо</text>'
            '</svg>')


def svg_spectrum():
    return ('<svg width="896" height="360" viewBox="0 0 896 360">'
            '<line x1="0" y1="300" x2="896" y2="300" stroke="rgba(255,255,255,0.18)" stroke-width="2"/>'
            '<path d="M 0 110 C 160 120, 300 190, 450 240 S 760 290, 896 295" fill="none" stroke="#8E93A0" stroke-width="6" stroke-dasharray="14 10"/>'
            '<path d="M 0 150 C 120 120, 220 190, 340 210 C 440 225, 470 60, 540 50 C 610 42, 640 200, 720 250 S 860 285, 896 288" fill="none" stroke="#F5B841" stroke-width="8"/>'
            '<circle cx="540" cy="50" r="14" fill="#F5B841"/>'
            '<text x="572" y="40" fill="#F5B841" font-family="Unbounded" font-weight="700" font-size="28">≈3000 Гц</text>'
            '<text x="0" y="345" fill="#8E93A0" font-family="Manrope" font-weight="700" font-size="26">низкие частоты</text>'
            '<text x="896" y="345" fill="#8E93A0" font-family="Manrope" font-weight="700" font-size="26" text-anchor="end">высокие</text>'
            '<rect x="0" y="14" width="34" height="8" rx="4" fill="#F5B841"/><text x="48" y="26" fill="#F4F4F6" font-family="Manrope" font-weight="700" font-size="26">голос</text>'
            '<rect x="0" y="52" width="34" height="8" rx="4" fill="#8E93A0"/><text x="48" y="64" fill="#F4F4F6" font-family="Manrope" font-weight="700" font-size="26">оркестр</text>'
            '</svg>')


def svg_ceiling():
    bars = [("Бэлтинг", 250, "rgba(255,255,255,0.30)"), ("Острый режим", 360, "url(#cg)"), ("Микст на основе Режима плача", 330, "rgba(233,128,116,0.85)")]
    g = ['<defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5B841"/><stop offset="1" stop-color="#E98A3B"/></linearGradient></defs>']
    base = 400
    for k, (name, h, fill) in enumerate(bars):
        x = 40 + k * 290
        g.append(f'<rect x="{x}" y="{base-h}" width="220" height="{h}" rx="20" fill="{fill}"/>')
    g.append(f'<line x1="0" y1="{base-250}" x2="896" y2="{base-250}" stroke="#E98074" stroke-width="4" stroke-dasharray="14 10"/>')
    g.append(f'<text x="0" y="{base-264}" fill="#E98074" font-family="Unbounded" font-weight="700" font-size="24">потолок бэлтинга</text>')
    labels = ["Бэлтинг", "Острый режим", "Микст на Режиме плача"]
    for k, lab in enumerate(labels):
        x = 40 + k * 290 + 110
        words = lab.split(" ", 1) if k == 2 else [lab]
        for j, w in enumerate(words if k != 2 else ["Микст на", "Режиме плача"]):
            g.append(f'<text x="{x}" y="{base+44+j*34}" fill="#D3D5DC" font-family="Manrope" font-weight="700" font-size="27" text-anchor="middle">{w}</text>')
    return f'<svg width="896" height="480" viewBox="0 0 896 480">{"".join(g)}</svg>'


def svg_ring():
    return ('<svg width="896" height="430" viewBox="0 0 896 430">'
            '<path d="M 240 0 L 240 130 C 240 190, 290 214, 300 224" fill="none" stroke="#D3D5DC" stroke-width="6"/>'
            '<path d="M 420 0 L 420 130 C 420 190, 370 214, 360 224" fill="none" stroke="#D3D5DC" stroke-width="6"/>'
            '<ellipse cx="330" cy="230" rx="44" ry="14" fill="none" stroke="#F5B841" stroke-width="8"/>'
            '<path d="M 300 238 L 296 330" stroke="#D3D5DC" stroke-width="6" fill="none"/>'
            '<path d="M 360 238 L 364 330" stroke="#D3D5DC" stroke-width="6" fill="none"/>'
            '<path d="M 296 335 L 324 352 L 296 362 Z" fill="#E98074"/>'
            '<path d="M 364 335 L 336 352 L 364 362 Z" fill="#E98074"/>'
            '<path d="M 296 362 L 296 430 M 364 362 L 364 430" stroke="#D3D5DC" stroke-width="6"/>'
            '<line x1="440" y1="70" x2="520" y2="70" stroke="rgba(255,255,255,0.25)" stroke-width="3"/>'
            '<text x="536" y="80" fill="#D3D5DC" font-family="Manrope" font-weight="700" font-size="30">глотка</text>'
            '<line x1="390" y1="230" x2="520" y2="230" stroke="#F5B841" stroke-width="3"/>'
            '<text x="536" y="222" fill="#F5B841" font-family="Unbounded" font-weight="700" font-size="28">кольцо — вход</text>'
            '<text x="536" y="258" fill="#F5B841" font-family="Unbounded" font-weight="700" font-size="28">в гортань</text>'
            '<line x1="380" y1="350" x2="520" y2="350" stroke="#E98074" stroke-width="3"/>'
            '<text x="536" y="360" fill="#E98074" font-family="Manrope" font-weight="700" font-size="30">связки</text>'
            '</svg>')


def svg_mute():
    return ('<svg width="240" height="180" viewBox="0 0 200 150">'
            '<path d="M 20 50 L 60 50 L 110 10 L 110 140 L 60 100 L 20 100 Z" fill="#F5B841"/>'
            '<path d="M 140 45 L 190 105 M 190 45 L 140 105" stroke="#E98074" stroke-width="14" stroke-linecap="round"/>'
            '</svg>')


def dots(n, on, cols=10):
    g = []
    for k in range(n):
        x, y = (k % cols) * 88 + 34, (k // cols) * 88 + 34
        g.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{"#F5B841" if k < on else "rgba(255,255,255,0.12)"}"/>')
    rows = (n + cols - 1) // cols
    return f'<svg width="896" height="{rows*88}" viewBox="0 0 896 {rows*88}">{"".join(g)}</svg>'


# ---------- Карусели ----------

C = {}

C["kak-ne-sryvatsya-na-vysokih-notah"] = [
    ("cover", '<div class="label">Статья · высокие ноты</div>'
              '<h1><span class="a">Срываешься</span><br>на высоких<br>нотах?</h1>'
              '<p class="lead">Чаще всего дело не в диапазоне. Разбираю, откуда зажим и как его снять</p>'),
    ("inner", '<div class="label">Причина</div>'
              '<h1>Дело <span class="a">в зажиме</span>, а не в диапазоне</h1>'
              '<p class="body">Гортань резко уходит вверх и застревает там. Места в горле меньше — и на высокой ноте звук ломается или выходит сдавленным.</p>'
              '<div class="tiles"><div class="tile hl"><b>Гортань ↑</b><span>уходит вверх и застревает</span></div>'
              '<div class="tile"><b>Челюсть</b><span>напрягается</span></div>'
              '<div class="tile"><b>Корень языка</b><span>напрягается</span></div>'
              '<div class="tile"><b>Шея</b><span>напрягается</span></div></div>'),
    ("inner", '<div class="label">Главная ошибка</div>'
              '<h1>Не дави <span class="a">воздухом</span></h1>'
              '<p class="body">Первая реакция почти у всех — больше воздуха и усилия горлом. Зажим от этого только растёт.</p>'
              '<div class="vs big"><div class="bad"><div class="h">✕ Напор</div><p>больше воздуха, больше усилия горлом — звук ломается</p></div>'
              '<div class="good"><div class="h">✓ Свобода</div><p>свободное горло и ровная опора — нота звучит</p></div></div>'
              '<p class="body">Высокой ноте нужен не напор, а свобода.</p>'),
    ("inner", '<div class="label">Откуда зажим</div>'
              '<h1>Две частые <span class="a">причины</span></h1>'
              + cards([("<em>Эмоции.</em> «Потише», «не шуми»", "Тело годами училось сжиматься — и сжимается там, где нужно звучать громко."),
                       ("<em>Привычка</em> говорить вполголоса", "Когда говоришь тихо и поднимаешь тон, гортань уходит вверх. Это переезжает в пение.")], big=True)
              + '<p class="body s">Хорошая новость: это переучивается. Плохая — не за один вечер.</p>'),
    ("inner", '<div class="label">План на день · 15–20 минут</div>'
              '<h1>Нужна <span class="a">мышечная память</span></h1>'
              + steps([("Дыхание · 5 мин", "«Удивлённый вдох», «Соломинка»"),
                       ("Распевки · 5–10 мин", "«Ленивый вздох», «Октавный лифт»"),
                       ("Песня с тюнером · 5 мин", "где наверху уходишь мимо")], compact=True)
              + '<p class="body s">Час раз в неделю даёт меньше, чем 15–20 минут каждый день.</p>'),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Тянуться подбородком к ноте", "Голова уходит вверх, за ней гортань — горло сжимается ещё сильнее."),
                      ("Петь высокое вполголоса", "Та же привычка говорить тихо, только в песне."),
                      ("Ждать результата от понимания", "Понял, как надо, — но мышцы ещё не умеют. Нужны повторения."),
                      ("Терпеть боль", "Если горло болит или голос хрипит — остановись. Пение не должно болеть.")])),
    ("cta", cta("Откуда берётся зажим, как мы работаем с учениками и упражнения на каждый день — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["tipy-golosov"] = [
    ("cover", '<div class="label">Статья · типы голосов</div>'
              '<h1>Какой у тебя <span class="a">тип голоса?</span></h1>'
              '<p class="lead">И почему это ориентир, а не ярлык</p>'),
    ("inner", '<div class="label">Классика</div>'
              '<h1>7 типов — <span class="a">и все пересекаются</span></h1>'
              f'<div class="viz">{svg_ranges()}</div>'),
    ("inner", '<div class="label">Анатомия</div>'
              '<h1>Рост <span class="a">не подскажет</span></h1>'
              '<div class="bignum">&lt;2%</div>'
              '<p class="bigcap">различий в росте и весе у людей одного пола объясняет высота голоса. Двухметровый мужчина не обязательно бас.</p>'),
    ("inner", '<div class="label">Как я определяю тип</div>'
              '<h1>Слушаю <span class="a">не только диапазон</span></h1>'
              '<div class="chips mid"><div class="chip">Сколько воздуха в звуке</div><div class="chip">Зажат или свободен</div>'
              '<div class="chip">Есть ли Режим Форсаж</div><div class="chip">Есть ли Режим плача</div>'
              '<div class="chip hl">Бэлтинг, микст или фальцет</div></div>'
              '<p class="body s">Зажатый голос — как силуэт в мутной воде: чтобы разглядеть тип, бывает нужно 2–3 занятия.</p>'),
    ("inner", '<div class="label">Мой подход</div>'
              '<h1>Голос — <span class="a">персонаж из игры</span></h1>'
              + meters([("Тембр", "тонкий — толстый", 6), ("Громкость", "", 7), ("Микст", "", 9), ("Бэлтинг", "", 5), ("Драйв", "", 3)])
              + '<p class="body s">У каждого свои шкалы. Задача — найти сильные и прокачать слабые.</p>'),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Тип по росту или внешности", "Хрупкая девушка может мощно петь бэлтингом. Слушать надо голос."),
                      ("Тип по одной крайней ноте", "Важно, где голос свободен большую часть времени."),
                      ("Выводы по зажатому голосу", "Зажим прячет настоящее звучание. Сначала убери напряжение."),
                      ("Ярлык вместо развития", "«Я баритон, это не моё» — так легко закрыть себе дорогу.")])),
    ("cta", cta("Что говорят исследования и как примерно понять свой тип самому — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["kak-popadat-v-noty"] = [
    ("cover", '<div class="label">Статья · интонация</div>'
              '<h1>«Нет слуха» — <span class="a">чаще всего неправда</span></h1>'
              '<p class="lead">Почему голос промахивается мимо нот и как тренировать точность</p>'),
    ("inner", '<div class="label">Исследование</div>'
              '<h1>Мимо нот поют <span class="a">немногие</span></h1>'
              '<div class="hb">'
              '<div><div class="cap">Студенты, которые считали, что не могут повторить мелодию</div>'
              '<div class="track"><div class="fill" style="width:62%;background:rgba(255,255,255,0.55)">&gt;50%</div></div></div>'
              '<div><div class="cap">Те, кто на деле пел мимо нот</div>'
              '<div class="track"><div class="fill" style="width:24%;background:linear-gradient(90deg,#F5B841,#E98A3B)">10–15%</div></div></div>'
              '</div>'
              '<p class="body s">Проблема обычно не в ушах, а в связке «слышу — пою». И она тренируется.</p>'),
    ("inner", '<div class="label">Главное</div>'
              '<h1>Нота сначала рождается <span class="a">в голове</span></h1>'
              + steps([("Послушай", "ноту или фразу"), ("Услышь внутри", "промычи её"), ("Спой", "на гласную")])
              + '<p class="body s">Поёшь, не думая, — голос ноту угадывает.</p>'),
    ("inner", '<div class="label">Интервалы</div>'
              '<h1>Тон и полутон <span class="a">решают всё</span></h1>'
              f'<div class="viz">{svg_piano()}</div>'
              '<p class="body s">Спел полутон вместо тона — и вышел из тональности. А широкие скачки неточные певцы недопевают.</p>'),
    ("inner", '<div class="label">Каждый аспект — отдельно</div>'
              '<h1>Один проход — <span class="a">одна задача</span></h1>'
              + steps([("Ноты", "думаешь только о них"), ("Ритм", "где спеть чуть позже доли"),
                       ("Динамика и подача", "громче, тише, эмоция"), ("Техника", "не думая о нотах")], compact=True)
              + '<p class="body s">Потом собираешь всё, как пазл.</p>'),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Петь, не думая", "Не услышал ноту заранее — голос её угадывает."),
                      ("Путать тон и полутон", "Один неверный шаг — и ты вышел из тональности."),
                      ("Подъезжать к ноте снизу", "Целься в ноту сразу, с первого звука."),
                      ("Тренировать только песнями", "Песня смешивает всё сразу, мозгу не на чем сосредоточиться."),
                      ("Гнаться за громкостью", "Громче — не значит точнее. Зажатое горло уводит ноту.")])),
    ("cta", cta("План на 15 минут в день и чем тренировать интонацию на Vocarena — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["rezhimy-golosa"] = [
    ("cover", '<div class="label">Статья · режимы голоса</div>'
              '<h1>Почему голос <span class="a">садится</span> к концу вечера?</h1>'
              '<p class="lead">Четыре режима голоса и упражнение, которое стоит петь каждому</p>'),
    ("inner", '<div class="label">Четыре режима</div>'
              '<h1>Разная <span class="a">звонкость</span></h1>'
              + meters([("Спокойный режим", "без звонкости", 0), ("Режим плача", "половина", 5),
                        ("Режим Форсаж", "полная, мощь", 10), ("Острый режим", "полная, легче и резче", 10)])
              + '<p class="body s">Плохих режимов нет — есть подходящие для конкретного места в песне.</p>'),
    ("inner", '<div class="label">Моя история</div>'
              '<h1>1500 песен и <span class="a">3 × 45 минут</span></h1>'
              '<div class="sets">'
              '<div class="set"><div class="lvl" style="height:100%"></div><div class="r">I</div><div class="m" style="color:#15141b">45 мин</div></div>'
              '<div class="set"><div class="lvl low" style="height:45%"></div><div class="r">II</div><div class="m">45 мин</div></div>'
              '<div class="set"><div class="lvl low" style="height:20%"></div><div class="r">III</div><div class="m">45 мин</div></div></div>'
              '<div class="setcap">Раньше: пара старых песен по старой привычке — и голос садится, а впереди ещё два отделения</div>'
              '<p class="body">Теперь я заранее знаю, где в песне какой режим. Голос распределяет нагрузку и доживает до конца вечера.</p>'),
    ("inner", '<div class="label">Упражнение для каждого</div>'
              '<h1>Месса <span class="a">ди воче</span></h1>'
              f'<div class="viz">{svg_messa()}</div>'
              '<p class="body s">Одна нота: от тихого звука к громкому и обратно. Развивает динамику — а без динамики нет эмоций.</p>'),
    ("inner", '<div class="label">Как делать</div>'
              '<h1>Месса ди воче <span class="a">по шагам</span></h1>'
              + steps([("Одна нота", "удобная, в середине диапазона, одна гласная"),
                       ("Тише → громче", "плавно, несколько секунд"),
                       ("Громче → тише", "так же плавно, в тишину")], compact=True)
              + '<p class="body s">Нота не уезжает — проверяй тюнером. На пике не дави воздухом.</p>'),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Вся песня в одном режиме", "Звучит однообразно, а голос устаёт быстрее."),
                      ("Старые песни по старой привычке", "С песней возвращаются и старые ошибки. Разбери её заново."),
                      ("Петь на одной громкости", "Без динамики нет эмоций. Тренируй месса ди воче."),
                      ("Гнаться за чужим типом голоса", "Годами петь на пределе чужого звучания — путь к перегрузке.")])),
    ("cta", cta("Как отличать режимы и почему важно найти свой голос — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["ostryy-rezhim-vysokie-noty"] = [
    ("cover", '<div class="label">Статья · Острый режим</div>'
              '<h1>Самые высокие ноты — <span class="a">через сужение</span></h1>'
              '<p class="lead">Почему бэлтинг упирается в потолок и что делать выше</p>'),
    ("inner", '<div class="label">Анатомия</div>'
              '<h1>Кольцо <span class="a">над связками</span></h1>'
              f'<div class="viz">{svg_ring()}</div>'
              '<p class="body s">Мышцы умеют сужать вход в гортань. В Vocarena это сужение мы называем резкостью.</p>'),
    ("inner", '<div class="label">Что даёт сужение</div>'
              '<h1>Громче — <span class="a">без лишнего давления</span></h1>'
              f'<div class="viz">{svg_spectrum()}</div>'
              '<p class="body s">Резонансы собираются в пик около 3000 Гц. Поэтому оперного певца слышно поверх оркестра без микрофона.</p>'),
    ("inner", '<div class="label">Потолок</div>'
              '<h1>Бэлтинг <span class="a">упирается в потолок</span></h1>'
              f'<div class="viz">{svg_ceiling()}</div>'
              '<p class="body s">Чем выше нота, тем труднее держать тяжёлую сборку — и певец начинает давить.</p>'),
    ("inner", '<div class="label">Как найти</div>'
              '<h1>Острый режим <span class="a">по шагам</span></h1>'
              + steps([("Свобода", "сначала без зажима в Спокойном режиме"),
                       ("Образ", "«Злая ведьма»: противное «НЯ-НЯ-НЯ!»"),
                       ("Середина диапазона", "найди сужение на удобных нотах"),
                       ("Вверх постепенно", "«Кряканье», «Чайка», «Ведьмина сирена»")], compact=True)),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Делать резкость горлом", "Сжать горло — не значит сузить вход в гортань. Это зажим."),
                      ("Петь красиво", "Звук круглый и «правильный» — значит, сужения нет."),
                      ("Добавлять громкость давлением", "Громкость даёт сужение, а давление только нагружает связки."),
                      ("Терпеть боль и хрипоту", "Звук может быть противным, но горлу не должно быть больно.")])),
    ("cta", cta("Что говорят исследования, чем сужение отличается от зажима и упражнения — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["kak-parodirovat-golosa"] = [
    ("cover", '<div class="label">Статья · пародия</div>'
              '<h1>Пародия — <span class="a">лучшая тренировка</span> вокалиста</h1>'
              '<p class="lead">Как я учился управлять голосом, изображая мультяшек и артистов</p>'),
    ("inner", '<div class="label">Почему это работает</div>'
              '<h1>Тренирует не «что», <span class="a">а «как»</span></h1>'
              '<div class="vs big"><div class="bad" style="border-color:var(--line)"><div class="h" style="color:var(--muted)">Что</div><p>слова и ноты</p></div>'
              '<div class="good"><div class="h">Как</div><p>тембр, манера, грув, акцент</p></div></div>'
              '<p class="body">Когда человек намеренно меняет голос, сильнее работают зоны мозга, которые планируют речь, — это показали на томографе в 2013 году. Каждая пародия — новые микронастройки для твоего пения.</p>'),
    ("inner", '<div class="label">Начни со звуков</div>'
              '<h1>Три мультяшных <span class="a">голоса</span></h1>'
              + cards([("<em>Патрик</em> — низко", "гортань опускаем"),
                       ("<em>Губка Боб</em> — пищит", "гортань заметно поднимаем и сужаем пространство над связками"),
                       ("<em>Сквидвард</em> — резко", "включаем резкость и немного уводим звук в нос")], big=True)
              + '<p class="body s">Не знаешь этих терминов — не страшно. Просто пробуй.</p>'),
    ("inner", '<div class="label">Как в карате</div>'
              '<h1>Первая пародия <span class="a">всегда корявая</span></h1>'
              '<p class="body">Но движение уже чуть-чуть похоже — и мозг понял: «Я могу». Дальше дело повторений.</p>'
              + steps([("Запиши", "себя на диктофон"),
                       ("Сравни", "чего не хватает до оригинала?"), ("Повтори", "и поправь одну деталь")], compact=True)),
    ("inner", '<div class="label">Следующий уровень</div>'
              '<h1>Озвучь фильм <span class="a">без звука</span></h1>'
              f'<div class="viz">{svg_mute()}</div>'
              '<p class="body">Включи фильм или мультфильм, нажми mute и говори за героев сам: меняй голоса, придумывай слова на ходу.</p>'
              + cards([("Моя история", "Однажды после выступления мы с ребятами выключили звук у фильма — и я озвучил его целиком. Мы так смеялись!")])),
    ("inner", '<div class="label">⚠ Частые ошибки</div>'
              + errs([("Бояться звучать смешно", "Стеснение зажимает голос сильнее любой техники."),
                      ("Копировать всё сразу", "Снимай по одному элементу: манеру, грув, тембр."),
                      ("Не записывать себя", "Только запись покажет, насколько ты близко к оригиналу."),
                      ("Пародировать через силу", "Если приходится сжимать горло — это не пародия, а зажим."),
                      ("Путать пародию и свой голос", "Пародия — тренировка. На сцене — твой голос.")])),
    ("cta", cta("Как я пришёл от пародий к рэпу и мелизматике и как не перегрузить голос — в разделе «Статьи». Ссылка в шапке профиля.")),
]

C["pochemu-pevtsy-teryayut-golos"] = [
    ("cover", '<div class="label">Статья · здоровье голоса</div>'
              '<h1>Почему певцы <span class="a">теряют голос</span></h1>'
              '<p class="lead">Скрим, туры и как сберечь связки</p>'),
    ("inner", '<div class="label">Эффекты</div>'
              '<h1>Скрим — <span class="a">не зло</span></h1>'
              '<p class="body">Исследования показывают: при правильной технике эффекты можно делать, не травмируя связки. Звук рождается над ними.</p>'
              '<div class="vs big"><div class="good"><div class="h">Техника</div><p>учиться с педагогом, а не на пределе громкости</p></div>'
              '<div class="good"><div class="h">Дозировка</div><p>пара фраз, а не вся песня каждый вечер</p></div></div>'),
    ("inner", '<div class="label">Главный враг голоса</div>'
              '<h1>Тур <span class="a">без восстановления</span></h1>'
              f'<div class="viz">{dots(30, 30)}</div>'
              '<p class="body s">20–30 городов подряд, каждый вечер на надрыве и уставшем голосе. Опасен не звонкий звук, а постоянные эффекты на пределе без отдыха.</p>'),
    ("inner", '<div class="label">Истории</div>'
              '<h1>Когда нагрузка <span class="a">побеждает</span></h1>'
              + cards([("Стивен Тайлер", "2023 — повредил связки на концерте. 2024 — Aerosmith ушли с гастролей навсегда."),
                       ("Адель", "2011 — кровоизлияние в связку и операция. 2017 — отменила два финальных шоу тура."),
                       ("Джон Мейер", "2011 — операция из-за гранулёмы. 2012 — она вернулась, тур отменён.")])),
    ("inner", '<div class="label">И наоборот</div>'
              '<h1>Звонко — <span class="a">не значит опасно</span></h1>'
              + cards([("Виктор Салтыков", "Звонкий, пронзительный голос — без хрипа и надрыва. Десятилетия спустя поёт свои хиты."),
                       ("Юрий Шатунов", "Простая техника: немного гнусавости, немного резкости. Голос оставался узнаваемым до последних концертов.")], big=True)
              + '<p class="body s">Опасен не звонкий звук, а эффекты на пределе без отдыха. Эффекты — как специи: в отдельные фразы.</p>'),
    ("inner", '<div class="label">Как беречь голос</div>'
              + errs([("Сначала база", "Режимы голоса, опора, свобода гортани — потом эффекты."),
                      ("Перед туром — меньше эффектов", "И больше отдыха между концертами."),
                      ("Вода, сон, влажный воздух", "После концерта — поменьше разговоров."),
                      ("Голос резко пропал — к врачу", "Сразу остановись. Хрипота дольше 2–3 недель — к фониатру.")], ok=True)),
    ("cta", cta("Истории артистов, почему воздушный звук тоже не бесплатен и что делать, если любишь экстрим, — в разделе «Статьи». Ссылка в шапке профиля.")),
]


def build():
    out = ROOT / "html"
    out.mkdir(exist_ok=True)
    for slug, slides in C.items():
        n = len(slides)
        body = "".join(slide(i, n, kind, inner) for i, (kind, inner) in enumerate(slides, 1))
        (ROOT / f"slides-{slug}.html").write_text(HEAD % CSS + body + "</body>\n</html>\n")
    return list(C)


if __name__ == "__main__":
    print(build())
