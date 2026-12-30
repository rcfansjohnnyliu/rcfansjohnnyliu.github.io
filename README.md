# 刘正 · Zheng Liu

[中文主页](https://rcfansjohnnyliu.github.io/) · [English portfolio](https://rcfansjohnnyliu.github.io/en.html)

My projects in robotics, computer vision, engineering design and materials science. The illustrations are original concept renders.

## Selected work

- [WAVE and humanoid reinforcement learning](https://rcfansjohnnyliu.github.io/en.html#wave)
- [Indoor UAV tracking](https://rcfansjohnnyliu.github.io/en.html#uav)
- [Boron nitride–epoxy composites](https://rcfansjohnnyliu.github.io/en.html#epoxy)
- [Wheel-legged robots](https://rcfansjohnnyliu.github.io/en.html#wheel)
- [CAD reconstruction from 3D scans](https://rcfansjohnnyliu.github.io/en.html#cad)
- [Alloy design for magnetic cooling](https://rcfansjohnnyliu.github.io/en.html#alloy)

## Editing the site

Both language versions are static HTML. Edit the paired translations and data in `src/projects.py` and `src/profile.py`. The page template and navigation live in `src/build.py`.

Run the following commands from the repository root using Python 3.10 or newer.

```sh
python -B src/build.py
python -m http.server 8000 --bind 127.0.0.1
```

Check both pages in the local preview. Commit the generated HTML with the source changes and push to `main` to update GitHub Pages.
