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
    intro = t('按使用场景选择并下载我的机械设计、机器人调试、研究和写作技能。',
              'From mounting holes to joint torque, these are the AI workflows I use to check designs and debug robots.')
    catalog = {
        'mechanical': (('机械与 CAD','Mechanical design & CAD'),('量尺寸、画零件、检查装配','Measure, model and check assemblies'), {
            'measure':(('从照片、扫描件或图纸量尺寸','Recover dimensions'),('估孔距、比实测、查安装图','Photos, scans, drawings and motor specs')),
            'design':(('设计机构、支架与外壳','Plan a mechanism or enclosure'),('选传动、看干涉、留拆装空间','Compare drives and check clearances')),
            'model':(('生成可编辑的三维模型','Build editable parts'),('参数化零件、Fusion 和 SOLIDWORKS','Parametric parts, Fusion and SOLIDWORKS')),
            'check':(('复查尺寸和交付文件','Inspect before delivery'),('查孔位、比版本、整理交付包','Hole checks, exports and file versions'))}),
        'robot': (('机器人与控制','Robotics & control'),('选电机、查运动异常、对比仿真和实机','Size motors and diagnose motion or simulation issues'), {
            'actuator':(('挑选和测试电机','Choose and test motors'),('看扭矩余量，查动作延迟','Check torque margin and lag')),
            'motion':(('排查运动异常','Diagnose motion issues'),('走路拖脚、抓取失败、航线偏差','Late contacts, failed lifts and path drift')),
            'sim':(('核对仿真、训练与部署','Check simulation and deployment'),('查模型差异、训练波动和部署偏航','Model differences, training and drift'))}),
        'hardware': (('传感器与通信','Sensors & communications'),('查消息丢失、测力漂移、点云重影','Investigate missing messages, force offsets or LiDAR timing'),{'sensors':(('',''),('',''))}),
        'research': (('研究与写作','Research & writing'),('比论文复现结果、核对赛规、写短篇','Compare papers, review rules or write a story'),{'other':(('',''),('',''))})
    }
    areas={a:dict(title=t(*title_),desc=t(*desc),topics={k:dict(title=t(*v[0]),desc=t(*v[1])) for k,v in topics.items()}) for a,(title_,desc,topics) in catalog.items()}
    packs=json.loads(Path(__file__).with_name('packages.json').read_text('utf8'))
    cards=[]
    assert set(packs)=={r['id'] for r in data}
    for r in data:
        name=r['id']
        added=r['group']=='ext'
        install=t('解压后，将同名文件夹放进项目的 .agents/skills/ 目录。用 Codex 重新打开项目，提供上面的材料，再发送示例。','Unzip the folder into .agents/skills/ in your project. Reopen the project in Codex, attach the inputs and try the example.')
        card={k:r[k] for k in ('id','area','topic','tags','package')}
        if r['area']=='mechanical' and name!='product-enclosure-design':
            install+=t(' 执行建模命令还需配置 CAD 运行环境。',' CAD commands require the additional runtime.')
            card['runtime']='https://github.com/rcfansjohnnyliu/skills/blob/main/README_M2.md'
        card.update(packs[name])
        card.update(title=r['title'][lang],task=r['task'][lang],input=r['needs'][lang],
                    name=('codex-engineering:' if added else '')+name,kind='extension' if added else 'self',
                    benefit=r['summary'][lang],prompt=r['prompt'][lang],install=install,
                    sample=(r.get('sample') or ['',''])[lang],loco=r['group'] in ('robot','ext'),
                    link='https://github.com/rcfansjohnnyliu/skills/tree/main/.agents/skills/'+r['package'],
                    credit=t('个人自建','My workflow'))
        cards.append(card)
    script_data=json.dumps(dict(areas=areas,items=cards),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    menu=Path(__file__).with_name('menu.html').read_text('utf8')
    extra='<a href="catalog.html#pcb">'+t('PCB 与电子工具 →','PCB & electronics (中文) →')+'</a><a href="catalog.html">'+t('浏览全部工具 →','All tools (中文) →')+'</a><a href="https://github.com/rcfansjohnnyliu/skills">GitHub ↗</a>'
    menu=menu.replace('%%SEARCH%%',t('搜索技能','Search skills')).replace('%%HINT%%',t('搜任务，例如孔距、电机、写故事','Search tasks, e.g. motor or CAD')).replace('%%EXTRA%%',extra)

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
  <link rel="icon" href="favicon.svg?v=10" type="image/svg+xml">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png?v=10">
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="skills.css">
  <script src="skills.js" defer></script>
  <script src="skill-menu.js" defer></script>
</head>
<body id="top">
  <a class="skip" href="#library">{t('跳到作品目录','Skip to the library')}</a>
  {header}
  <main class="wrap">
    {menu}
    <script id="skill-data" type="application/json">{script_data}</script>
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
  </main>
  {footer}
</body>
</html>"""
