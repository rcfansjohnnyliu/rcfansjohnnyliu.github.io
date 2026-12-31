"""Build the homepage feature and bilingual design journal from shared milestones."""
from html import escape
from wheel_story import chapters, decisions, origin, routes, steps


def feature(lang):
    def t(cn, en):
        return escape((cn, en)[lang])

    link = t('wheel.html', 'wheel-en.html')
    links = []
    for key, label in routes.items():
        branch = chapters[key]
        links.append(f"""
        <a class="path-{key}" href="{link}#{key}">
          <img src="images/wheel/{branch['image']}.webp" alt="" width="110" height="104">
          <span><strong>{t(*label)}</strong><em>{branch['line']}</em><small>{t(*branch['brief'])}</small></span>
          <span aria-hidden="true">↗</span>
        </a>""")
    return f"""
      <div id="wheel-story" data-group="robotics">
        <div class="journal-intro">
          <p class="eyebrow">{t('研发历程', 'Design journal')}　/　2026.11 – 12</p>
          <h3><a href="{link}">{t('轮腿机器人','Wheel-legged robots')}</a></h3>
          <p>{t('车能站稳后，我想试试让一侧车轮先上台阶。为了单独调节屈膝动作，我', 'Once the robot could balance, I wanted it to climb a step one wheel at a time. To control knee flexion separately, I ')}<a href="{link}#to-servo">{t('从并联改成串联','switched to serial legs')}</a>{t('。另一条腿要在负重时快速伸直，我又', '. To extend the supporting leg quickly under load, I then ')}<a href="{link}#to-motor">{t('试了关节电机','tried joint motors')}</a>{t('。','.')}</p>
          <a class="journal-go" href="{link}">{t('看完整迭代过程','Follow the design process')}　→</a>
        </div>
        <div class="journal-paths">{''.join(links)}
        </div>
      </div>"""


def wheel_page(lang, site):
    def t(cn, en):
        return escape((cn, en)[lang])

    home = t('index.html', 'en.html')
    page = t('wheel.html', 'wheel-en.html')
    alt = t('wheel-en.html', 'wheel.html')
    title = t('轮腿机器人', 'Wheel-legged robots')
    author = t('刘正', 'Zheng Liu')
    nav = [('all', t('总览', 'Overview'))] + [(key, t(*label)) for key, label in routes.items()] + [('results', t('进展','Status'))]
    tabs = ''.join(f'<a href="#{key}" class="{key}">{label}</a>' for key, label in nav)

    def photo(pic, label, cn, en):
        caption = t(cn, en)
        return f"""<figure>
          <a href="images/wheel/{pic}.webp" aria-label="{t('放大','Enlarge')} · {label} · {caption}">
            <img src="images/wheel/{pic}.webp" alt="{label} · {caption}">
          </a>
          <figcaption><b>{label}</b> <span>{caption}</span></figcaption>
        </figure>"""

    def gallery(step):
        pics = step['views']
        mode = 'pair' if len(pics) > 1 else 'single'
        controls = ''
        if step.get('aligned'):
            mode += ' compare'
            controls = f"""<div class="switch" hidden role="group" aria-label="{t('选择对照方式','Compare views')}">
             <button aria-pressed="true">{t('并排','Both')}</button>
             <button aria-pressed="false">{pics[0][1]}</button>
             <button aria-pressed="false">{pics[1][1]}</button>
            </div>"""
        if step['key'] == 'ears':
            controls += f"""<a class="face" href="images/wheel/s-face.webp"><img src="images/wheel/s-face.webp" alt="{t('R5 紫色双耳版整机','R5 with the purple ears')}">{t('看双耳版正面与换电门','See the face and battery door')} ↗</a>"""
        return f'<div class="gallery {mode}"><div class="shots">{"".join(photo(*pic) for pic in pics)}</div>{controls}</div>'

    def decision(key, n):
        if key not in decisions:
            return ''
        change = decisions[key]
        target = change['target']
        return f"""
        <aside class="decision" id="to-{target}">
          <div class="turn-label"><span>{n:02d}　{t(*routes[key])}</span> → <span>{n+1:02d}　{t(*routes[target])}</span></div>
          <h3>{t(*change['title'])}</h3>
          <p>{t(*change['reason'])}</p>
          <p>{t(*change['choice'])}</p>
          <a href="#{target}">{t('接着看', 'Next')}　{t(*routes[target])} ↓</a>
        </aside>"""

    def chapter(key, n):
        branch = chapters[key]
        items = []
        for step in steps[key]:
            items.append(f"""
          <article id="{step['key']}">
            <div class="moment"><time>{step['date']}</time><b>{step['model']}</b></div>
            <h3>{t(*step['title'])}</h3>
            <p>{t(*step['action'])}</p>
            {gallery(step)}
            <p class="finding"><span aria-hidden="true">↳</span>{t(*step['result'])}</p>
          </article>""")
        heading = t(*branch['title'])
        if not lang:
            heading = heading.replace('，', '，<wbr>')
        return f"""
      <section class="chapter {key}" id="{key}">
        <div class="chapter-head">
          <div class="kicker">{t(*routes[key])}　/　{t('路线','Route')} {n:02d}</div>
          <h2>{heading}</h2>
          <p>{t(*branch['setup'])}</p>
        </div>
        <div class="chain">{''.join(items)}</div>{decision(key, n)}
      </section>"""

    def timeline():
        # Columns are periods, not generations. Gaps do not stand for missing models.
        rows = []
        periods = ['11.27 – 12.07', '12.14 – 16', '12.18 – 22', '12.28 – 30']
        dates = ''.join(f'<time>{date}</time>' for date in periods)
        for key, label in routes.items():
            groups = [[] for _ in periods]
            for step in steps[key]:
                start = step['date'][:5]
                col = sum(start >= edge for edge in ('12.14', '12.18', '12.28'))
                groups[col].append(f"""<a href="#{step['key']}" aria-label="{step['model']} · {t(*step['title'])}">
                    <time>{start}</time><span>{t(*step['short'])}</span></a>""")
            points = ''.join('<div>' + ''.join(group) + '</div>' for group in groups)
            rows.append(f'<div class="lane {key}"><a href="#{key}">{t(*label)} ↘</a>{points}</div>')
        return f"""<div class="map">
          <div class="periods"><span>{t('路线与日期','Route / date')}</span>{dates}</div>
          {''.join(rows)}
        </div>"""

    poses = ''.join(photo(*pic) for pic in [
        ('s-fold','55°','收腿','Folded'), ('s-stand','80°','站立','Standing'), ('s-extend','135°','伸腿','Extended')])
    chapters_html = ''.join(chapter(key, n) for n, key in enumerate(routes, 1))
    outcome = ''.join(f"""<li class="{key}"><a href="#{key}">{t(*routes[key])} ↖</a>
      <b>{model}</b><p>{t(*chapters[key]['status'])}</p></li>"""
        for key, model in [('parallel','P55'), ('servo','R11'), ('motor','R38')])

    return f"""<!doctype html>
<html lang="{t('zh-CN','en')}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title} · {t('研发历程','Design journal')} — {author}</title>
  <meta name="author" content="Zheng Liu">
  <meta name="description" content="{t(*origin)}">
  <meta property="og:title" content="{title} · {author}">
  <meta property="og:image" content="{site}images/wheel/s-face.webp">
  <link rel="canonical" href="{site}{page}">
  <link rel="alternate" hreflang="zh-CN" href="{site}wheel.html">
  <link rel="alternate" hreflang="en" href="{site}wheel-en.html">
  <link rel="icon" href="favicon.svg?v=10" type="image/svg+xml">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=10">
  <link rel="stylesheet" href="wheel.css?v=4">
  <script src="wheel.js?v=3" defer></script>
</head>
<body id="top">
  <header>
    <a class="brand" href="{home}"><img src="mark.svg?v=10" width="54" height="28" alt="">Zheng Liu</a>
    <a href="{home}#wheel-story">← {t('项目经历','Projects')}</a>
    <a id="language" href="{alt}" lang="{t('en','zh-CN')}">{t('EN','中文')}</a>
  </header>
  <main>
    <div class="lead" id="origin">
      <div>
        <div class="kicker">{t('研发历程', 'Design journal')}　/　2026.11.18 — 12.30</div>
        <h1>{title}</h1>
        <h2>{t('一只轮子先碰到台阶，另一条腿怎么办？','What if one wheel reaches a step first?')}</h2>
        <p>{t(*origin)}</p>
        <a class="go" href="#all">{t('看两次设计选择','Explore the two decisions')} ↓</a>
      </div>
      <div class="sequence">
        <div class="shots">{poses}</div>
        <small>{t('B-G2 R11　/　同一条腿的三个姿态，轮胎底部对齐','B-G2 R11　/　The same leg at three angles, tyres aligned at ground level')}</small>
      </div>
    </div>
    <nav aria-label="{t('阅读章节','Chapters')}"><div>{tabs}</div></nav>
    <div class="content">
      <section id="all" class="overview">
        <div class="start">
          {photo('m-start','V21','早期装配','Early assembly')}
          <div>
            <div class="kicker">{t('早期结构研究','Early layouts')}　/　V0 → V21</div>
            <h2>{t('先改机构，再换驱动','First the linkage, then the drives')}</h2>
            <p>{t('最初画侧视图时，我关心轮子能抬到哪里。把车身的重量算进去以后，问题变成了另一条腿能不能撑得住、伸得够快。三套方案有一段时间在同时迭代。两次设计选择把它们串在了一起。',
                  'The early side views showed where the wheel could go. Adding the body weight raised another question. Could the other leg support it and extend fast enough? The work overlapped in time. Two decisions connect the designs.')}</p>
          </div>
        </div>
        <div class="turn-links">
          <a href="#to-servo"><span>01 → 02</span>{t(*decisions['parallel']['title'])}</a>
          <a href="#to-motor"><span>02 → 03</span>{t(*decisions['servo']['title'])}</a>
        </div>
        {timeline()}
        <div class="map-note">{t('每行是一条路线。点时间线上的节点，看这次为什么改、怎么验证。','Read across a row to trace one design. Select a milestone to see the decision.')}</div>
      </section>
{chapters_html}
      <section id="results">
        <div class="kicker">2026.12.30　/　{t('阶段进展','Status')}</div>
        <h2>{t('回到台阶前，哪些能力还要验证？','Back at the step, what have I verified?')}</h2>
        <ol>{outcome}</ol>
        <div class="hardware">
          <div><b>{t('已有五杆样机 · 实机调试','Earlier five-bar prototype · hardware')}</b>
          <p>{t('我在已有样机上调平衡，把力矩饱和时间占比从 77.3% 降到 6.7%。上面三套设计各有自己的验证进度。','I reduced time in torque saturation from 77.3% to 6.7% while tuning balance on an earlier prototype. Each design above needs its own validation.')}</p></div>
          <a href="{home}#wheel">{t('看样机控制记录','See the control tests')} ↗</a>
        </div>
        <p class="credit">{t('整机图基于 SOLIDWORKS 装配几何，光照与材质为模拟效果。轮胎对照来自试配模型。日期依据设计与装配记录。','Views use SOLIDWORKS assembly geometry with simulated lighting and materials. Tyre comparisons use fit models. Dates follow design and assembly records.')}</p>
      </section>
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
