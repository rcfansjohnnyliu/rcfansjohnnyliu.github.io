"""Overview and shared navigation for the public workflow pages."""
from html import escape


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
    icons = '\n'.join(line for line in home.splitlines() if 'rel="icon"' in line or 'rel="apple-touch-icon"' in line)
    return header, footer, icons


# Each option is a project directory, not a global installation.
TOOLS = [
    ('Codex', '.agents/skills/', 'https://developers.openai.com/codex/skills/'),
    ('Claude Code', '.claude/skills/', 'https://code.claude.com/docs/en/skills'),
    ('Qwen Code', '.qwen/skills/', 'https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/'),
    ('Kimi Code CLI', '.kimi-code/skills/', 'https://www.kimi.com/code/docs/kimi-code-cli/customization/skills.html'),
    ('Gemini CLI', '.gemini/skills/', 'https://geminicli.com/docs/cli/skills/'),
]


def overview(home, lang, site, icon):
    def t(zh, en):
        return escape((zh, en)[lang])

    header,footer,icons = page_parts(home,lang,'workflows')
    page = t('workflows.html','workflows-en.html')
    library = t('library.html','library-en.html')
    name = t('AI 工作流','AI Workflows')
    title = name + t(' · 刘正',' · Zheng Liu')
    intro = t('我把画零件、调试机器人、核对论文数据时常用的步骤和脚本，做成了可下载的工作流。',
              'Download the workflows I use to model parts, debug robots and compare experimental results across papers.')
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
  <meta property="og:image" content="{site}images/skills.png">
{icons}
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="workflows.css">
  <script src="skills.js?v=2" defer></script>
  <script src="workflows.js" defer></script>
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
          <p class="wf-platforms">{t('装进 Codex、Claude Code、Qwen Code、Kimi Code CLI 等 AI 助手后，就能让它按图纸计算孔距，或根据运行日志排查故障。',
            'Add them to Codex, Claude Code, Qwen Code or Kimi Code CLI. Run the same checks on a new drawing or log without rewriting the instructions.')}</p>
          <div class="links">
            <a class="primary" href="{library}">{t('我的工作流','My workflows')}{icon('next')}</a>
            <a class="secondary" href="catalog.html">{t('全部工具与指南','All tools (中文)')}</a>
          </div>
        </div>
        <figure class="wf-example" aria-labelledby="example-title">
          <figcaption id="example-title">{t('改变板宽，孔心始终距板边 8 mm','Keep bolt centres 8 mm from the edges')}</figcaption>
          <div class="wf-viewport">
            <canvas role="img" aria-label="{t('带四个安装孔和一个中心孔的电机安装板','Motor mount with four bolt holes and a central bore')}"></canvas>
          </div>
          <div class="wf-values">
            <div role="group" aria-label="{t('切换板宽','Change plate width')}">
              <button type="button" data-width="80" aria-pressed="true">80 mm</button>
              <button type="button" data-width="100" aria-pressed="false">100 mm</button>
            </div>
            <span>{t('横向孔距','Bolt spacing')} <output id="bolt-spacing">64 mm</output></span>
          </div>
        </figure>
      </div>
    </div>
    <section class="wrap wf-steps" id="setup" aria-labelledby="setup-title">
      <h2 id="setup-title">{t('从下载到使用','Getting started')}</h2>
      <ol>
        <li>
          <h3>{t('按任务选一个工作流','Choose a task')}</h3>
          <p>{t('比如要改电机支架，可以先看','For example, to resize a motor mount, open ')}<a href="{library}#parametric-part-design">{t('「改板宽时保持孔到边的距离」','Keep hole offsets fixed')}</a>{t('，核对需要的尺寸，再下载。',' and check the required dimensions before downloading.')}</p>
        </li>
        <li>
          <h3>{t('放进你的项目','Add it to your project')}</h3>
          <p>{t('选择 AI 助手，复制安装路径。在项目根目录下找到或新建这个目录，放入解压后的工作流文件夹。','Select your assistant. Copy the path and put the unzipped folder there, relative to your project root.')}</p>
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
  <link rel="canonical" href="{start}">
  <script>location.replace((location.hash ? '{library}' : '{start}') + location.search + location.hash)</script>
</head>
<body><a href="{start}">{name}</a></body>
</html>"""
