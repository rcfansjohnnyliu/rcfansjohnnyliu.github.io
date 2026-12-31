"""Generate bilingual home, project and AI workflow pages with Python 3.10+ and the standard library."""
from pathlib import Path
from html import escape
from projects import projects, categories
from profile import early, honors, schools, skills
from wheel import feature, wheel_page

base = Path(__file__).resolve().parents[1]
site = 'https://rcfansjohnnyliu.github.io/'
github = 'https://github.com/rcfansjohnnyliu'
email = 'johnny_liu020908@163.com'
icons = {
    'external': '<path d="M5 19 19 5M6 5h13v13"/>',
    'down': '<path d="M12 3v17m-7-7 7 7 7-7"/>',
    'up': '<path d="M12 21V4m-7 7 7-7 7 7"/>',
    'next': '<path d="M3 12h17m-7-7 7 7-7 7"/>',
    'prev': '<path d="M21 12H4m7-7-7 7 7 7"/>',
    'close': '<path d="m5 5 14 14M19 5 5 19"/>',
    'mail': '<rect x="2" y="4.5" width="20" height="15" rx="2.5"/><path d="m3 6 9 7 9-7"/>',
    'plus': '<path d="M4 12h16M12 4v16"/>',
    'copy': '<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 5V3H4v13h1"/>',
    'github': '<path stroke="none" fill="currentColor" d="M12 .7a11.6 11.6 0 0 0-3.67 22.6c.58.1.79-.26.79-.56v-2.2c-3.23.7-3.91-1.36-3.91-1.36-.53-1.34-1.29-1.7-1.29-1.7-1.05-.72.08-.71.08-.71 1.16.08 1.77 1.19 1.77 1.19 1.04 1.78 2.72 1.27 3.38.97.11-.75.41-1.27.74-1.56-2.58-.29-5.29-1.29-5.29-5.73 0-1.26.45-2.3 1.19-3.11-.12-.3-.52-1.48.12-3.08 0 0 .97-.31 3.19 1.19a11 11 0 0 1 5.81 0c2.21-1.5 3.18-1.19 3.18-1.19.64 1.6.24 2.78.12 3.08.75.81 1.2 1.85 1.2 3.11 0 4.46-2.72 5.43-5.31 5.72.42.36.79 1.07.79 2.15v3.23c0 .31.21.67.8.56A11.6 11.6 0 0 0 12 .7Z"/>',
}

def icon(name):
    return f'<svg class="icon icon-{name}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</svg>'

def t(pair, english=None):
    if english is not None: pair = (pair, english)
    return escape(pair if isinstance(pair,str) else pair[lang])

def chart(title, change, rows):
    peak = max(x for _,x,_ in rows)
    bars = ''.join(f'<div class="measure"><span>{t(label)}</span><div aria-hidden="true"><i style="width:{value/peak*100:.2f}%"></i></div><b>{t(unit)}</b></div>' for label,value,unit in rows)
    return f'<figure class="plot"><figcaption>{t(title)} <strong>{change}</strong></figcaption>{bars}</figure>'

def project(p):
    pid = p['id']
    title = t(p['title'])
    tags = ''.join(f'<li>{escape(s)}</li>' for s in p['tags'])
    notes = ''.join(f'<p>{t(para)}</p>' for para in p['body'])
    journal = ''
    if pid == 'wheel':
        from wheel_story import routes
        story = t('wheel.html', 'wheel-en.html')
        links = ''.join(f'<a href="{story}#{key}">{t(*label)} ↗</a>' for key, label in routes.items())
        journal = f'<div class="journal"><a href="{story}">{t("阅读完整研发历程", "Read the design journal")} →</a><div>{links}</div></div>'
    charts = ''.join(chart(*c) for c in p.get('charts',[]))
    return f"""
    <details class="project" id="{pid}" data-group="{p['category']}">
      <summary aria-labelledby="{pid}-name" aria-describedby="{pid}-lead">
        <span class="art {pid}"><img loading="lazy" src="images/{p['image']}.webp" alt=""><span class="field">{t(p['field'])}</span><span class="open-icon">{icon('external')}</span></span>
        <span class="title" id="{pid}-name">{title}</span>
        <span class="summary" id="{pid}-lead">{t(p['lead'])}</span>
      </summary>
      <article>
        <p class="eyebrow">{t(p['field'])}</p>
        <h2 id="{pid}-heading">{title}</h2>
        <p class="meta">{t(p['note'])}</p>
        <ul class="tags">{tags}</ul>{journal}
        <h3>{t(p['question'])}</h3>
        {notes}
{charts}
        <p class="footnote">{t(p['foot'])}</p>
      </article>
    </details>"""

def row(proj):
    pid,category,year,title,desc=proj
    return f'<details class="row" data-group="{category}" id="{pid}"><summary><time>{year}</time><span>{t(title)}</span>{icon("plus")}</summary><p>{t(desc)}</p></details>'

def page():
    code = ('zh-CN','en')[lang]
    other = ('en.html','index.html')[lang]
    interests = t('机器人 · 飞行器 · 材料科学', 'Robotics · Flight · Materials')
    title = t('刘正 Zheng Liu', 'Zheng Liu 刘正') + ' · ' + interests
    description = t(
        '刘正的机器人系统研发与材料研究项目，涵盖机构设计、嵌入式控制、机器人学习与实机部署、无人机视觉跟踪、CAD 曲面重建和复合材料传热。',
        'Zheng Liu’s projects span mechanism design, embedded control, robot learning and deployment, UAV tracking, CAD reconstruction and heat transfer in composites.')
    bio = t(
        '大学里，我学的是材料科学，也带着航模队设计和试飞无人机。现在，我给轮腿机器人设计连杆、写平衡控制程序，也在研究人形机器人怎样才能更快地学会走路。',
        'I studied materials science and led my university’s model aircraft team, where I designed and flew drones. These days I design linkages and write code to keep wheel-legged robots balanced. I’m also exploring how humanoids can learn to walk with less practice.')
    nav = ''.join(f'<a href="#{k}">{t(v)}</a>' for k,v in [('projects',('项目经历','Projects')),('awards',('成果与荣誉','Recognition')),('about',('关于我','About'))])
    nav = nav.replace('</a>', f'</a><a href="{t("workflows.html","workflows-en.html")}">{t("AI 工作流","AI Workflows")}</a>', 1)
    brief = {'all':('全部','All'), 'robotics':('机器人','Robotics'), 'vision':('无人机','UAVs'), 'materials':('材料','Materials'), 'design':('工程设计','Design')}
    filters = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}" aria-label="{t(v)}"><span>{t(v)}</span><span>{t(brief[k])}</span></button>' for k,v in categories.items())
    figures = [
        ('wheel/s-face','wheel',('轮腿机器人 · 研发历程','Wheel-legged robots')),
        ('vision','uav',('视觉跟随无人机','Tracking UAV')),
        ('bn','epoxy',('氮化硼晶格','Boron nitride lattice')),
    ]
    slides = ''
    for i,(image,pid,label) in enumerate(figures):
        hidden = ' hidden' if i else ''
        link = t('wheel.html','wheel-en.html') if pid == 'wheel' else '#' + pid
        slides += f"""<div class="figure" data-title="{t(label)}" data-kind="{t('装配渲染','CAD render') if not i else t('概念图','Concept')}"{hidden}>
              <a class="model" href="{link}" aria-label="{t(label)} · {t('查看项目','Open project')}"><img src="images/{image}.webp" alt="{t(label)} · {t('装配渲染','CAD render') if not i else t('概念示意','Concept render')}" {'fetchpriority="high"' if not i else 'loading="lazy"'}></a>
            </div>"""
    awards = ''.join(f'<li><time>{year}</time><span>{t(label)}</span></li>' for year,label in honors)
    degrees = ''.join(f'<div class="degree"><time>{date}</time><h4>{t(school)}</h4><p>{t(degree)}</p></div>' for date,school,degree in schools)
    tech = ''.join(f'<div><dt>{t(section)}</dt><dd>{t(text)}</dd></div>' for section,text in skills)
    return f"""<!doctype html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="author" content="Zheng Liu">
  <meta name="theme-color" content="#ffffff">
  <link rel="canonical" href="{site}{'en.html' if lang else ''}">
  <link rel="alternate" hreflang="zh-CN" href="{site}">
  <link rel="alternate" hreflang="en" href="{site}en.html">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{site}images/wheel/s-face.webp">
  <meta property="og:type" content="website">
  <link rel="icon" href="favicon.svg?v=10" type="image/svg+xml">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=10">
  <link rel="stylesheet" href="style.css?v=3">
  <script src="main.js?v=2" defer></script>
</head>
<body id="top">
  <a class="skip" href="#projects">{t('跳至项目','Skip to projects')}</a>
  <header>
    <div class="wrap nav">
      <a href="#top" class="brand"><img width="54" height="28" src="mark.svg?v=10" alt="">Zheng Liu</a>
      <nav aria-label="{t('主导航','Main')}">{nav}</nav>
      <div class="actions">
        <a id="language" href="{other}" hreflang="{t('en','zh-CN')}" lang="{t('en','zh-CN')}" aria-label="{t('English version','中文页面')}">{t('EN','中文')}</a>
        <a class="social" href="{github}" target="_blank" rel="noopener" aria-label="GitHub">{icon('github')}<span>GitHub</span>{icon('external')}</a>
      </div>
    </div>
  </header>
  <main>
    <div class="hero">
      <div class="wrap intro">
        <div class="identity">
          <p class="eyebrow">{interests}</p>
          <h1>{t('刘正','Zheng Liu')} <span>{t('Zheng Liu','刘正')}</span></h1>
          <p class="bio">{bio}</p>
          <div class="links">
            <a class="primary" href="#projects">{t('浏览项目','View projects')} {icon('down')}</a>
            <a class="secondary" href="mailto:{email}">{icon('mail')} {t('邮件联系','Email me')}</a>
          </div>
        </div>
        <div class="showcase" role="group" aria-label="{t('项目展示图','Project views')}">
          <div class="stage">{slides}</div>
          <div class="controls">
            <div class="caption" aria-live="polite" aria-atomic="true"><span class="count">01 / 03</span><a class="label" href="{t('wheel.html','wheel-en.html')}">{t(figures[0][2])}</a><span class="concept">{t('装配渲染','CAD render')}</span></div>
            <div class="arrows" hidden>
              <button type="button" data-direction="-1" aria-label="{t('上一张图','Previous illustration')}">{icon('prev')}</button>
              <button type="button" data-direction="1" aria-label="{t('下一张图','Next illustration')}">{icon('next')}</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    <section id="projects" class="wrap">
      <div class="section-head">
        <h2>{t('项目经历','Projects')}</h2>
        <div class="filters" role="group" aria-label="{t('筛选项目','Filter projects')}" hidden>{filters}</div>
      </div>
{feature(lang)}
      <div class="grid">{''.join(project(p) for p in projects)}
      </div>
      <p class="art-note">{t('轮腿机器人取自实际装配模型，其余配图为三维概念示意。','Wheel-legged robots are rendered from CAD assemblies. Other illustrations are concept renders.')}</p>
      <div class="earlier">
        <h3>{t('早期项目与团队实践','Earlier projects & team experience')}</h3>
        {''.join(row(proj) for proj in early)}
      </div>
    </section>
    <section id="awards" class="wrap split">
      <h2>{t('成果与荣誉','Recognition')}</h2>
      <div>
        <h3>{t('学术投稿','Manuscript')}</h3>
        <a class="patent study" href="#wave"><span>WAVE: World Model-Guided Adaptive Exploration for Deep Reinforcement Learning {icon('external')}</span>
          <small>{t('已投稿至 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)','Submitted to the IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)')}</small>
        </a>
        <h3>{t('发明专利申请','Patent application')}</h3>
        <a class="patent" target="_blank" rel="noopener" href="https://patents.google.com/patent/CN117991782A/{t('zh','en')}">
          <span>{t('基于无人机的抗疫物资运输系统及方法','UAV-based system and method for delivering epidemic control supplies')} {icon('external')}</span>
          <small>CN117991782A · {t('共同发明人 · 2024 年 5 月 7 日公开','Co-inventor · Application published May 7, 2024')}</small>
        </a>
        <h3>{t('奖学金与竞赛荣誉','Scholarships & honors')}</h3>
        <ul class="awards">{awards}</ul>
      </div>
    </section>
    <section id="about" class="wrap split">
      <h2>{t('关于我','About me')}</h2>
      <div>
        <h3>{t('最近在做什么','What I’m working on')}</h3>
        <div class="degree current-work">
          <time>{t('2026.08 至今','Aug 2026 – present')}</time>
          <p>{t('做轮腿机器人时，我先在仿真里检查腿部机构的运动轨迹，再到样机上调试平衡控制器、部署强化学习策略。','For my wheel-legged robot, I check how the legs move in simulation, then tune the balance controller and deploy a learned policy on the prototype.')}</p>
          <p>{t('做无人机视觉跟随时，我遇到一个问题。画面里的人变小了，是走远了，还是坐下了？我用人体关键点估算肩宽，观察它与检测框高度的比例怎样随姿态变化。','While working on drone tracking, I ran into a question. If someone looks smaller in the frame, did they walk away or sit down? I used body keypoints to estimate shoulder width and tracked how its ratio to the bounding box height changed with posture.')}</p>
          <p>{t('我还用 Python 和 C# 写了工具，把三维扫描网格重建为 Fusion 360 和 SOLIDWORKS 中的原生曲面。','I also wrote tools in Python and C# to turn 3D scans into native surfaces in Fusion 360 and SOLIDWORKS.')}</p>
        </div>
        <h3>{t('教育背景','Education')}</h3>
        <div class="schools">{degrees}</div>
        <h3>{t('专业技能','Technical expertise')}</h3>
        <dl class="skills">{tech}</dl>
        <h3>{t('联系我','Contact')}</h3>
        <div class="contact"><a href="mailto:{email}">{email}</a>
          <button type="button" id="copy" hidden aria-label="{t('复制邮箱','Copy email')}">{icon('copy')}</button>
          <span role="status"></span>
        </div>
      </div>
    </section>
  </main>
  <footer class="wrap">
    <span>© 2026 Zheng Liu</span>
    <a href="{github}">{icon('github')} GitHub</a>
    <a href="#top">{t('回到顶部','Back to top')}{icon('up')}</a>
  </footer>
  <dialog><button type="button" class="close" aria-label="{t('关闭项目详情','Close project details')}" autofocus>{icon('close')}</button></dialog>
</body>
</html>"""

if __name__ == '__main__':
    from skill_page import skill_page
    from workflows import overview, legacy
    for lang, filename in enumerate(['index.html','en.html']):
        home = page()
        for path, html in (
            (filename, home),
            (t('workflows.html','workflows-en.html'), overview(home, lang, site, icon)),
            (t('library.html','library-en.html'), skill_page(home, lang, site)),
            (t('skills.html','skills-en.html'), legacy(lang)),
        ):
            (base / path).write_text(html, encoding='utf-8', newline='\n')
        story = t('wheel.html', 'wheel-en.html')
        (base / story).write_text(wheel_page(lang, site), encoding='utf-8', newline='\n')
