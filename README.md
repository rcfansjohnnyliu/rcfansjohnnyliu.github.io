# <img src="images/brand/04c.png" width="38" height="38" alt="" align="center"> 刘正 · Zheng Liu

[中文主页](https://rcfansjohnnyliu.github.io/) · [English portfolio](https://rcfansjohnnyliu.github.io/en.html)

My projects in robotics, computer vision, engineering design and materials science. Wheel-legged robot views come from CAD assemblies. Other illustrations are concept renders.

## Selected work

- [WAVE and humanoid reinforcement learning](https://rcfansjohnnyliu.github.io/en.html#wave)
- [Indoor UAV tracking](https://rcfansjohnnyliu.github.io/en.html#uav)
- [Boron nitride–epoxy composites](https://rcfansjohnnyliu.github.io/en.html#epoxy)
- [轮腿机器人研发历程](https://rcfansjohnnyliu.github.io/wheel.html) · [Wheel-legged robot design journal](https://rcfansjohnnyliu.github.io/wheel-en.html)
- [CAD reconstruction from 3D scans](https://rcfansjohnnyliu.github.io/en.html#cad)
- [Alloy design for magnetic cooling](https://rcfansjohnnyliu.github.io/en.html#alloy)

## Editing the site

Both language versions are static HTML. Edit the journal in `src/wheel_story.py` and its template in `src/wheel.py`. Only approved exterior views go in `images/wheel/`. Edit the paired translations and data in `src/projects.py` and `src/profile.py`. The page template and navigation live in `src/build.py`.

Run the following commands from the repository root using Python 3.10 or newer.

```sh
python -B src/build.py
python -m http.server 8000 --bind 127.0.0.1
```

Check both pages in the local preview. Commit the generated HTML with the source changes and push to `main` to update GitHub Pages.

## AI 工作流

[总览](https://rcfansjohnnyliu.github.io/workflows.html) · [English](https://rcfansjohnnyliu.github.io/workflows-en.html) · [个人工作流](https://rcfansjohnnyliu.github.io/library.html) · [全部工具与指南](https://rcfansjohnnyliu.github.io/catalog.html) · [公开下载仓库](https://github.com/rcfansjohnnyliu/skills)

总览支持点击分类、左右箭头、方向键和触屏轻扫。五个示例分别展示安装板孔距、关节扭矩余量、PCB 走线净距、论文复现条件和机器人手机地面站。选定助手后可以复制项目安装路径或查看官方文档。修改 `src/workflows.py` 可更新中英文总览及助手选项。旧的 `skills.html` 和 `skills-en.html` 保留作跳转，带有分类、搜索或条目标识的链接会直接进入对应目录。

[简绘 UI](https://rcfansjohnnyliu.github.io/library.html#brief-to-ui) · [试用轮足机器人手机地面站](https://rcfansjohnnyliu.github.io/demos/brief-to-ui/)。演示在 `demos/brief-to-ui/`，使用双摇杆和模拟读数。外观帧保存在 `poses.js`，无需读取装配模型或连接硬件。更新网页时同步公开技能库里的离线演示包。

编辑 `src/skills.json` 中的双语简介、示例请求与可选的合成样例结果。每项使用稳定的英文标识作为直达链接。扩展项归入 `ext`，只描述自行添加的内容并保留上游名称。执行 `python -B src/build.py` 更新中英文主页、工作流总览和个人作品页。

个人作品页只列自建技能与个人扩展。按领域选择任务，也可以直接搜索。交互示例可从参数化零件和电机选型的详情打开。单项下载使用 `src/packages.json` 中的 ZIP 数据，解压后可查看文件。

`catalog.html` 是公开技能仓库的独立目录，包含 PCB 等上游工具的使用指南和来源。发布新版下载包时一同更新单项 ZIP、目录以及 `skill-menu.js`，保留各项的固定链接。目录内嵌与个人作品页相同的导航脚本和菜单样式，以便离线浏览。返回操作优先恢复搜索结果和已展开列表的位置，直达链接按目录层级返回。

`skills.js` 在浏览器本地绘制安装板和扭矩曲线。体积按矩形板减去一个中心孔与四个角孔计算。扭矩示例采用 90% 效率，输出转速为 100 和 200 rpm，标称输出扭矩为 3 和 4 N·m。按减速比换算到电机轴后，对连续扭矩曲线分段线性插值。页面不调用 CAD 软件，也不连接硬件。

总览的机器人图取自轮腿机器人设计记录，扭矩演示在 6 倍减速比下使用示例负载。PCB 演示按示例项目的 0.20 mm 规则比较两条平行走线。论文对比使用虚构测试数据，变换地形时切换到另一组试验结果。
