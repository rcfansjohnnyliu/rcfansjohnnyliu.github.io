"""Overview and shared navigation for the public workflow pages."""
from html import escape
from brand import icon_links, share


def page_parts(home, lang, section):
    def file(name, language):
        return name + ('-en' if language else '') + '.html'

    back = 'en.html' if lang else 'index.html'
    header = home[home.index('<header>'):home.index('</header>') + 9]
    header = header.replace('href="#top"', f'href="{back}"').replace('href="#', f'href="{back}#')
    current = 'page' if section == 'workflows' else 'true'
    header = header.replace(f'href="{file("workflows",lang)}"', f'href="{file("workflows",lang)}" aria-current="{current}"')
    other_home = 'index.html' if lang else 'en.html'
    header = header.replace(f'id="language" href="{other_home}"', f'id="language" href="{file(section,1-lang)}"')
    footer = home[home.index('<footer'):home.index('</footer>')+9]
    return header, footer, icon_links


# Each option is a project directory, not a global installation.
TOOLS = [
    ('Codex', '.agents/skills/', 'https://developers.openai.com/codex/skills/'),
    ('Claude Code', '.claude/skills/', 'https://code.claude.com/docs/en/skills'),
    ('Qwen Code', '.qwen/skills/', 'https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/'),
    ('Kimi Code CLI', '.kimi-code/skills/', 'https://www.kimi.com/code/docs/kimi-code-cli/customization/skills.html'),
    ('Gemini CLI', '.gemini/skills/', 'https://geminicli.com/docs/cli/skills/'),
]


def demo_carousel(lang, library, icon):
    def t(zh, en):
        return escape((zh, en)[lang])

    examples = [
        ('cad', t('机械设计','CAD'), t('加宽安装板，孔心距板边保持 8 mm','Keep bolt centres 8 mm from the edges'),
         library+'#parametric-part-design', t('板宽','Plate width'), [('80','80 mm'),('100','100 mm')]),
        ('robot', t('机器人','Robotics'), t('加大负载，关节电机会过载吗？','Can the joint handle more load?'),
         library+'#joint-actuator-sizing', t('负载','Load'), [('100',t('原负载','Base')),('120',t('加重 20%','+20%'))]),
        ('pcb', 'PCB', t('示例规则 · 走线间距至少 0.20 mm','Example rule · 0.20 mm minimum gap'),
         'catalog.html#kicad', t('走线净距','Trace clearance'), [('0.12','0.12 mm'),('0.24','0.24 mm')]),
        ('research', t('科研','Research'), t('论文和复现实验能直接比较吗？','Can we compare the two runs?'),
         library+'#scientific-literature-research', t('复现环境','Test terrain'), [('slope',t('坡道','Slope')),('flat',t('平地','Flat'))]),
        ('ui', 'UI', t('轮足机器人手机地面站','Mobile robot controller'),
         library+'#brief-to-ui', t('界面','Screen'), [('drive',t('操控','Drive')),('status',t('状态','Status'))])
    ]
    screens = {
        'ui': f"""<img src="demos/brief-to-ui/drive.jpg" alt="{t('双摇杆操控页','Twin-stick controller')}">
            <div><strong>{t('简绘 UI','Brief to UI')}</strong>
              <p></p>
              <a href="demos/brief-to-ui/">{t('打开交互演示','Try demo (中文)')} →</a>
            </div>""",
        'cad': f"""<canvas id="plate-preview" role="img" aria-label="{t('电机安装板','Motor mount')}"></canvas>""",
        'robot': f"""<img src="images/wheel/s-stand.webp" alt="{t('轮腿机器人侧视图','Wheel-legged robot in side view')}">
            <div class="torque">
              <div class="torque-title">{t('连续扭矩使用率','Continuous torque used')}</div>
              <div class="duty"><div>600 rpm<b></b></div><div class="meter"><i></i></div></div>
              <div class="duty"><div>1200 rpm<b></b></div><div class="meter"><i></i></div></div>
              <p>{t('示例工况 · 100% 为连续上限','Example · 100% is the limit')}</p>
            </div>""",
        'pcb': f"""<canvas id="pcb-preview" role="img" aria-label="{t('两条相邻的 PCB 走线','Clearance between two PCB traces')}"></canvas>""",
        'research': f"""<table class="study">
              <caption>{t('示例数据 · 机器人行走测试','Sample data · Robot walking test')}</caption>
              <thead><tr><th scope="col">{t('评测条件','Test setup')}</th><th scope="col">{t('原论文','Paper')}</th><th scope="col">{t('复现实验','Replication')}</th></tr></thead>
              <tbody>
                <tr><th scope="row">{t('机器人型号','Robot')}</th><td>R2</td><td>R2</td></tr>
                <tr><th scope="row">{t('试验次数','Trials')}</th><td>100</td><td>100</td></tr>
                <tr class="terrain"><th scope="row">{t('测试地形','Terrain')}</th><td>{t('平地','Flat')}</td><td></td></tr>
                <tr><th scope="row">{t('成功率','Success rate')}</th><td>94%</td><td id="repeat-score"></td></tr>
              </tbody>
            </table>"""
    }
    nav, panels = [], []
    for i,(key,label,title,link,setting,choices) in enumerate(examples):
        active = 'true' if not i else 'false'
        nav.append(f'<button type="button" data-demo="{key}" aria-pressed="{active}" aria-controls="demo-{key}">{label}</button>')
        field = 'width' if key == 'cad' else key
        options = ''.join(f'<button type="button" data-{field}="{value}" aria-pressed="{str(j==0).lower()}">{text}</button>' for j,(value,text) in enumerate(choices))
        result = f"""{t('横向孔距','Bolt spacing')} <output id="bolt-spacing">64 mm</output>""" if key=='cad' else '<output></output>'
        more = t('第三方指南','Guide (中文)') if key=='pcb' else t('查看技能','Details')
        panels.append(f"""<div class="wf-panel" id="demo-{key}" aria-label="{label}" role="group"{' hidden' if i else ''}>
          <div class="wf-subject"><span>{title}</span><a href="{link}">{more} {icon('next')}</a></div>
          <div class="wf-viewport">{screens[key]}</div>
          <div class="wf-values">
            <div role="group" aria-label="{setting}">{options}</div>
            <span>{result}</span>
          </div>
        </div>""")
    return f"""<figure class="wf-example" aria-label="{t('交互演示','Interactive examples')}">
        <figcaption>
          <div class="wf-tabs" role="group" aria-label="{t('演示领域','Demo categories')}">{''.join(nav)}</div>
          <div class="arrows">
            <button type="button" data-direction="-1" aria-label="{t('上一个演示','Previous example')}">{icon('prev')}</button>
            <button type="button" data-direction="1" aria-label="{t('下一个演示','Next example')}">{icon('next')}</button>
          </div>
        </figcaption>
        {''.join(panels)}
        <span id="demo-status" role="status"></span>
      </figure>"""


def overview(home, lang, site, icon):
    def t(zh, en):
        return escape((zh, en)[lang])

    header,footer,icons = page_parts(home,lang,'workflows')
    page = t('workflows.html','workflows-en.html')
    library = t('library.html','library-en.html')
    name = t('AI 工作流','AI Workflows')
    title = name + t(' · 刘正',' · Zheng Liu')
    intro = t('我开发和改进的 AI 技能，以及常用的第三方工具指南，都可以在这里按任务查找。',
              'Explore workflows I’ve built or extended, plus guides to third-party tools I use.')
    tools = ''.join(f'<option value="{path}" data-doc="{url}">{label}</option>' for label,path,url in TOOLS)
    return f"""<!doctype html>
<html lang="{t('zh-CN','en')}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{intro}">
  <link rel="canonical" href="{site}{page}">
  <link rel="alternate" hreflang="zh-CN" href="{site}workflows.html">
  <link rel="alternate" hreflang="en" href="{site}workflows-en.html">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{intro}">
{share(site, 'workflows', title)}
{icons}
  <link rel="stylesheet" href="style.css?v=04c">
  <link rel="stylesheet" href="workflows.css?v=4">
  <script src="skills.js?v=3" defer></script>
  <script src="workflows.js?v=4" defer></script>
</head>
<body id="top">
  <a class="skip" href="{library}">{t('跳到工作流目录','Skip to the workflow library')}</a>
  {header}
  <main>
    <div class="hero">
      <div class="wrap wf-intro">
        <div class="wf-copy">
          <h1>{name}</h1>
          <p class="bio">{intro}</p>
          <p class="wf-platforms">{t('用 Codex、Claude Code、Qwen Code、Kimi Code CLI 等 AI 助手改零件、选电机、检查 PCB，或核对论文里的实验结果。',
            'Use Codex, Claude Code, Qwen Code or Kimi Code CLI to model parts, size motors, check PCB layouts or compare research results.')}</p>
          <div class="links">
            <a class="primary" href="{library}">{t('我的工作流','My workflows')}{icon('next')}</a>
            <a class="secondary" href="catalog.html">{t('全部工具与指南','All tools (中文)')}</a>
          </div>
          <p class="wf-new"><a href="{library}#brief-to-ui">{t('简绘 UI · 轮足机器人手机地面站','Brief to UI · Mobile robot controller')} →</a></p>
        </div>
        {demo_carousel(lang,library,icon)}
      </div>
    </div>
    <section class="wrap wf-steps" id="setup" aria-labelledby="setup-title">
      <h2 id="setup-title">{t('从下载到使用','Getting started')}</h2>
      <ol>
        <li>
          <h3>{t('按任务选一个技能','Choose a task')}</h3>
          <p>{t('比如要改电机支架，可以先看','For example, to resize a motor mount, open ')}<a href="{library}#parametric-part-design">{t('「改板宽时保持孔到边的距离」','Keep hole offsets fixed')}</a>{t('，核对需要的尺寸，再下载。',' and check the required dimensions before downloading.')}</p>
        </li>
        <li>
          <h3>{t('放进你的项目','Add it to your project')}</h3>
          <p>{t('选择 AI 助手，复制安装路径。在项目根目录下找到或新建这个目录，放入解压后的技能文件夹。','Select your assistant. Copy the path and put the unzipped folder there, relative to your project root.')}</p>
          <div class="wf-install">
            <select id="assistant" aria-label="{t('选择 AI 助手','Choose an AI assistant')}">{tools}</select>
            <button type="button" id="copy-location">{icon('copy')}{t('复制路径','Copy path')}</button>
          </div>
          <p class="wf-help"><a href="{TOOLS[0][2]}" id="docs" target="_blank" rel="noopener">{t('Codex 官方说明','Codex documentation')} ↗</a><span role="status" id="copy-result"></span></p>
        </li>
        <li>
          <h3>{t('用自己的数据试一次','Try it with your data')}</h3>
          <p>{t('重新打开项目，附上零件图，告诉助手「把板宽从 80 改成 100 毫米，保持孔边距，算出新的横向孔距。」',
             'Reopen your project, attach the drawing and ask “Widen the plate from 80 to 100 mm. Keep the edge offsets and calculate the new bolt spacing.”')}</p>
          <a class="wf-try" href="{library}#workbench/cad">{t('试试交互演示','Try the interactive example')} {icon('next')}</a>
        </li>
      </ol>
      <p class="wf-note">{t('我的工作流包含个人开发和扩展的工具。完整目录还收录了 PCB、办公、开发等第三方工具的使用指南。部分任务需要另装 CAD 软件、插件或脚本依赖。','My workflows include tools I built or extended. The full catalog also has guides to third-party tools for PCB design, office work and development. Some tasks require CAD software, plugins or script dependencies.')}</p>
    </section>
  </main>
  {footer}
</body>
</html>"""


def legacy(lang):
    """Preserve previously published links, including searches and example URLs."""
    start, library = ('workflows-en.html','library-en.html') if lang else ('workflows.html','library.html')
    name = 'AI Workflows' if lang else 'AI 工作流'
    return f"""<!doctype html>
<html lang="{'en' if lang else 'zh-CN'}">
<head>
  <meta charset="utf-8">
  <title>{name}</title>
{icon_links}
  <link rel="canonical" href="{start}">
  <script>location.replace((location.hash ? '{library}' : '{start}') + location.search + location.hash)</script>
</head>
<body><a href="{start}">{name}</a></body>
</html>"""
