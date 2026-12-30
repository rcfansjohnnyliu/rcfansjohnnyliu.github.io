"""Build the public gallery from reviewed, bilingual descriptions only."""
import json
from html import escape
from pathlib import Path


def skill_page(home, lang, site):
    def t(cn, en):
        return (cn, en)[lang]

    data = json.loads(Path(__file__).with_name('skills.json').read_text(encoding='utf-8'))
    filename = t('skills.html', 'skills-en.html')
    other = t('skills-en.html', 'skills.html')
    back = t('index.html', 'en.html')
    header = home[home.index('<header>'):home.index('</header>') + 9]
    header = header.replace('href="#top"', f'href="{back}"').replace('href="#', f'href="{back}#')
    header = header.replace(f'href="{filename}"', f'href="{filename}" aria-current="page"')
    header = header.replace(f'id="language" href="{t("en.html","index.html")}"', f'id="language" href="{other}"')
    footer = home[home.index('<footer'):home.index('</footer>')+9]
    title = t('Skills 作品展示 · 刘正', 'Skills · Zheng Liu')
    intro = t('我把设计和调试中常做的检查整理成 AI 工作流。试着改一改安装板孔径，或找出关节扭矩余量最小的工况。',
              'From mounting holes to joint torque, these are the AI workflows I use to check designs and debug robots.')
    groups = {'cad':t('机械设计与 CAD','Mechanical design & CAD'), 'robot':t('机器人调试','Robotics'),
              'writing':t('创意写作','Writing'), 'ext':t('二次开发','Extensions')}
    nf = sum(r['group'] == 'ext' for r in data)
    def choice(key, label, count):
        return f'<button type="button" data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{label} <span>{count}</span></button>'
    filters = choice('all',t('全部','All'),len(data)) + choice('own',t('个人自建','My workflows'),len(data)-nf) + choice('ext',groups['ext'],nf)

    def entry(r):
        name, kind = r['id'],r['group']
        extension = kind == 'ext'
        summary, label, prompt = [escape(r[k][lang]) for k in ('summary','title','prompt')]
        sample = ''
        if r.get('sample'):
            sample = f'<p class="sample"><b>{t("合成样例运行结果","Synthetic test result")}</b> {escape(r["sample"][lang])}</p>'
        link = ''
        if name in ('parametric-part-design','joint-actuator-sizing'):
            link = f'<a href="#workbench" data-open="{("cad" if kind=="cad" else "drive")}">{t("打开交互示例","Open interactive example")} ↑</a>'
        source = 'codex-engineering:' + name if extension else name
        return f"""<details id="{name}">
          <summary><strong>{label}</strong><code>{source}</code></summary>
          <div class="entry"><div><h4>{t('我的改动','My changes') if extension else t('适用场景','When to use it')}</h4>
            <p>{summary}</p>{sample}{link}</div>
            <div class="request"><h4>{t('示例请求','Example request')}</h4><p>{prompt}</p>
            <div><button type="button" data-copy hidden>{t('复制示例','Copy request')}</button>
            <a href="#{name}">{t('直达链接','Permalink')}</a><span role="status"></span></div></div>
          </div></details>"""

    blocks = ''
    for key,label in groups.items():
        part = [r for r in data if r['group']==key]
        notes = {'ext':t('我在 codex-engineering 的六个现有技能中加入了专项检查。下方只介绍我补充的部分。',
                         'I added checks to six existing codex-engineering skills. The descriptions cover my additions.'),
                 'robot':t('这些离线检查器的选题参考了 LocoWiki。下方结果来自合成输入。','LocoWiki informed the choice of topics for these offline checkers. Results use synthetic inputs.'),
                 'cad':t('从 CAD Engineering Agent 的任务分解、原生建模到交付复核，以及单独的外壳设计流程。',
                         'Workflows for CAD Engineering Agent, from task planning to native builds and verification, plus enclosure design.')}
        note = notes.get(key,'').replace('LocoWiki','<a href="https://github.com/LocoWiki/LocoWiki/tree/646fad790c1a9e5990bd6a8ae722c7370ec9feff">LocoWiki</a>')
        blocks += f"""<div class="family" data-kind="{key}"><div><h3>{label} <small>{len(part):02}</small></h3>
          <p>{note}</p></div><div>{''.join(map(entry,part))}</div></div>"""

    def slider(id_, label, low, high, value, unit):
        return f"""<label>{label}<output for="{id_}">{value}{unit}</output>
          <input type="range" id="{id_}" min="{low}" max="{high}" value="{value}" data-unit="{unit}"></label>"""

    plate = slider('width',t('板宽','Width'),65,105,80,' mm') + slider('bore',t('中心孔径','Bore'),12,34,22,' mm')
    motor = slider('gear',t('减速比','Reduction'),4,10,6,' ∶ 1') + slider('load',t('输出负载','Output load'),70,140,100,'%')
    return f"""<!doctype html>
<html lang="{t('zh-CN','en')}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{intro}">
  <link rel="canonical" href="{site}{filename}">
  <link rel="alternate" hreflang="zh-CN" href="{site}skills.html">
  <link rel="alternate" hreflang="en" href="{site}skills-en.html">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{intro}">
  <meta property="og:image" content="{site}images/skills.png">
  <link rel="icon" href="favicon.svg?v=5" type="image/svg+xml">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=5">
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="skills.css">
  <script src="skills.js" defer></script>
</head>
<body id="top">
  <a class="skip" href="#library">{t('跳到作品目录','Skip to the library')}</a>
  {header}
  <main class="wrap">
    <div class="s-intro"><div><h1>Skills</h1><p>{intro}</p></div>
      <a href="#library">{t('浏览全部','Browse all')} {len(data)} {t('项','workflows')} ↓</a></div>
    <div id="workbench" hidden>
      <div class="switch"><div role="group" aria-label="{t('交互示例','Interactive examples')}">
        <button data-mode="cad" aria-pressed="true">{t('参数化设计','Part design')}</button>
        <button data-mode="drive" aria-pressed="false">{t('执行器选型','Actuator sizing')}</button></div>
        <button id="reset">{t('重置参数','Reset')}</button></div>
      <div class="bench">
        <div class="viewer">
          <canvas role="img"></canvas>
          <button id="pose" aria-pressed="false">{t('俯视图','Top view')}</button>
        </div>
        <div class="settings">
          <div id="cad"><h2>{t('电机安装板','Motor mount')}</h2>
            <p>{t('调整板宽，四个安装孔始终距相邻两边 8 mm。','Change the width. Bolt centres stay 8 mm from both adjacent edges.')}</p>
            {plate}</div>
          <div id="drive" hidden><h2>{t('关节扭矩余量','Joint torque margin')}</h2>
            <p>{t('两段工况共用一条电机曲线。改变减速比，观察哪个点先超过连续扭矩。','Two duty points share one motor curve. Change gearing to see which one crosses the continuous rating first.')}</p>
            {motor}</div>
          <div class="computed" aria-live="polite"><span></span><strong></strong><p></p></div>
        </div>
      </div>
    </div>
    <p class="fine" hidden>{t('浏览器交互示例采用合成参数。几何与扭矩在本地计算，未做热验证或实机测试。',
        'Interactive browser examples use synthetic inputs. Geometry and torque are calculated locally. Thermal and hardware tests are outside the demo.')}</p>
    <section id="library">
      <h2>{t('作品目录','Skill library')}</h2>
      <p>{t('展开条目查看用途和示例。启用相应技能后，提供示例中提到的资料，再发送请求。','Open a workflow to see an example. Enable the corresponding skill and attach the referenced files before sending the request.')}</p>
      <div class="find" hidden><div class="picks" role="group" aria-label="{t('作品来源','Origin')}">{filters}</div>
        <input type="search" id="query" aria-label="{t('搜索作品','Search workflows')}" placeholder="{t('搜索名称、用途或关键词','Search workflows')}"></div>
      <p id="none" role="status" hidden>{t('没有匹配的作品。请换个关键词或选择全部。','No matches. Try a different keyword or select All.')}</p>
      {blocks}
    </section>
  </main>
  {footer}
</body>
</html>"""
