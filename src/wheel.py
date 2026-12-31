"""Generate the two public project essays."""
from html import escape
from wheel_story import routes, entries, intro, premise

def wheel_page(lang, site):
    def t(cn, en):
        return escape((cn, en)[lang])

    home = t('index.html', 'en.html')
    page = t('wheel.html', 'wheel-en.html')
    alt = t('wheel-en.html', 'wheel.html')
    title = t('轮腿机器人', 'Wheel-legged robots')
    author = t('刘正', 'Zheng Liu')
    tabs = ''.join(f'<a href="#{key}">{t(*pair)}</a>' for key, pair in routes.items())
    def photo(pic, label, cn, en, eager=False):
        caption = t(cn, en)
        return f"""<figure>
          <a href="images/wheel/{pic}.webp" aria-label="{t('放大','Enlarge')} · {label} · {caption}">
            <img src="images/wheel/{pic}.webp" alt="{label} · {caption}" {'fetchpriority="high"' if eager else 'loading="eager"'}>
          </a>
          <figcaption><b>{label}</b><span>{caption}</span></figcaption>
        </figure>"""

    sections = []
    for num, (date, key, group, model, heading, first, second, images, result) in enumerate(entries, 1):
        label = t(*routes[group]) if group in routes else t('早期探索', 'Exploration')
        views = ''.join(photo(*pic) for pic in images)
        extra = ''
        if key == 'bridge':
            poses = ''.join(photo(*p) for p in [
                ('s-fold','55°','收腿','Folded'), ('s-stand','80°','站立','Standing'), ('s-extend','135°','伸腿','Extended')])
            extra = f"""<details class="poses"><summary>{t('看同一条腿怎样收起和展开','See the same leg fold and extend')}　/　R11</summary>
            <div class="shots three">{poses}</div>
            <p>{t('同一比例的三个固定姿态。观察上盖与轮心的距离。','Three fixed poses at the same scale. Watch the distance between the lid and the axle.')}</p></details>"""
        sections.append(f"""
    <section class="entry {group}" id="{key}" data-route="{group}">
      <div class="stamp"><time>{date}</time><span>{label}</span><b>{model}</b></div>
      <div class="story">
        <h2>{t(*heading)}</h2>
        <p>{t(*first)}</p>
        <div class="shots {'pair' if len(images)>1 else 'single'}">{views}</div>
        <p>{t(*second)}</p>
        <p class="result">{t(*result)}</p>{extra}
      </div>
    </section>""")

    return f"""<!doctype html>
<html lang="{t('zh-CN','en')}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title} · {t('设计手记','Design journal')} — {author}</title>
  <meta name="author" content="Zheng Liu">
  <meta name="description" content="{t(*premise)}">
  <meta property="og:title" content="{title} · {author}">
  <meta property="og:image" content="{site}images/wheel/s-face.webp">
  <link rel="canonical" href="{site}{page}">
  <link rel="alternate" hreflang="zh-CN" href="{site}wheel.html">
  <link rel="alternate" hreflang="en" href="{site}wheel-en.html">
  <link rel="icon" href="favicon.svg?v=10" type="image/svg+xml">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=10">
  <link rel="stylesheet" href="wheel.css">
  <script src="wheel.js" defer></script>
</head>
<body id="top">
  <header><a href="{home}#projects">←　{author}　/　{t('项目','Projects')}</a>
   <a id="language" href="{alt}" lang="{t('en','zh-CN')}">{t('EN','中文')}</a></header>
  <main>
    <div class="lead">
      <div>
        <div class="eyebrow">{t('设计手记', 'Design journal')}　/　2026.11 — 12</div>
        <h1>{title}</h1>
        <h2>{t('那根挡住小腿的梁','The brace that got in the way')}</h2>
        <p>{t(*intro)}</p>
        <p>{t(*premise)}</p>
        <a class="go" href="#all">{t('从最初的设计读起','Start at the beginning')}　↓</a>
      </div>
      {photo('s-face','B-G2  /  R5','双耳版 · 装配模型','Twin-ear design · CAD assembly',True)}
    </div>
    <nav id="all" aria-label="{t('按子项目阅读','Read by project')}"><div>
      <a href="#all" aria-current="true">{t('完整历程','Full story')}</a>{tabs}
    </div></nav>
    <div class="feed">
      <div class="byline"><span id="context" aria-live="polite">{t('三个子项目交叉推进，按设计记录日期排列。','Three overlapping projects, in order of the design records.')}</span>
        <span>{t('点图放大','Select a view to enlarge')}</span></div>
{''.join(sections)}
      <div class="end">
        <a href="#all" id="again">{t('从头读完整历程','Read the full story')} ↑</a>
        <a href="{home}#wheel">{t('五杆样机的实机控制记录','Hardware control on the five-bar prototype')} ↗</a>
      </div>
      <p class="credit">{t('整机图来自 SOLIDWORKS 装配几何，光照与材质为模拟效果。轮胎对照来自试配模型。日期依据设计与装配记录，文中标明待试项目。','Robot views use SOLIDWORKS assembly geometry with simulated lighting and materials. Tyre comparisons show fit models. Dates follow design and assembly records. Pending tests are identified in the text.')}</p>
    </div>
  </main>
  <footer><a href="{home}">© {author}</a><a href="#top">{t('回到顶部','Back to top')} ↑</a></footer>
  <dialog aria-label="{t('整机大图','Assembly viewer')}">
    <button type="button" id="close" aria-label="{t('关闭','Close')}">×</button>
    <img alt="">
    <div><button type="button" id="prev" aria-label="{t('上一张','Previous')}">←</button>
    <span aria-live="polite"></span><button type="button" id="next" aria-label="{t('下一张','Next')}">→</button></div>
  </dialog>
</body>
</html>"""
