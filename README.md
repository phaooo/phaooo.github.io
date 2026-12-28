# Peng Hao 个人主页

中日英三语的个人主页，纯静态单页，通过 GitHub Pages 发布。

站点地址：https://phaooo.github.io/

## 项目信息

- 形式：单个 HTML 页面加一个图片文件夹，无需构建、无依赖
- 语言：英文 / 日文 / 中文，首次访问按浏览器语言自动选择，之后记住访客的选择
- 主题：浅色 / 深色，默认跟随系统，右上角可切换
- 部署：GitHub Pages（Deploy from a branch → `main` / `root`）
- 字体：Google Fonts（运行时按需加载）：Funnel Display（标题）、Funnel Sans（正文）、Noto Sans SC / JP（中日文）、STIX Two Text（公式与物理量符号）
- 访问统计：都不使用 cookie，只在主页上，`geophoto/` 里没有
  - Umami（`<head>` 里的脚本）：按匿名访客查看，另外记录看到的区块、滑块、链接点击和停留时间，事件列表在脚本末尾的 "visit events for Umami"
  - GoatCounter（`index.html` 末尾的脚本）：长期总访问量
  - 不统计自己的访问：在自己的浏览器里打开一次 <https://phaooo.github.io/#no-count>，再打开一次恢复

## 页面结构

| 区块 | 内容 |
| --- | --- |
| 首屏 | 姓名、研究简介，和可交互的 Fig. 1：按磁场堆叠的吸收谱，显示 MP×2CR 反交叉。底部一条放耦合强度滑块（g/ω₀）和读数 |
| 近况 `#now` | 仿真、加工、测量三项的当前进展，带更新月份 |
| 研究 `#research` | 研究简介、检测原理概念图（Fig. 2）、两种激发的动画图解（Fig. 3） |
| 栅压 `#r-question` | 已知与未知，可交互的 Fig. 4：量子点接触周围的电子密度，之后是研究目标 |
| 学部研究 `#earlier` | InP 激光器散热（Fig. 5） |
| 项目 `#projects`、`#geophoto` | CycleSafe、其他项目、Geophoto（链接到 `geophoto/` 下的完整介绍页） |
| 关于 `#about` | 自我介绍、兴趣照片、经历时间线、技能 |
| 联系 `#contact` | 邮箱、东京当前时间、GitHub 与 LinkedIn |

## 设计

- 配色来自光刻用的黄光室：黄色做底，黑色画图，紫色（黄光室里要避开的曝光波段）只用于 2CR、栅极区域和少量强调。颜色都定义在 `index.html` 的 `<style>` 开头，`:root` 为浅色，`[data-theme="dark"]` 为深色。
- Fig. 1 显示的频率范围是脚本里的 `F0` / `F1`。Fig. 4 使用公开的表面栅极电势公式和示意尺寸，不含实际器件参数。
- 未发表的研究结果、器件照片、版图和详细工艺不放在这个网站上。

## 文件结构

- `index.html`：页面本体，样式、脚本和三语文案都在这一个文件里
- `img/`：页面用到的照片和图表（WebP，已压缩并去除 EXIF 等元数据）
- `photo.jpg`：分享缩略图（og:image）和 iOS 主屏图标
- `geophoto/`：Geophoto 的介绍页和隐私声明（见下文「Geophoto 介绍页」）
- `build_geophoto.py`：生成 `geophoto/` 里六个页面的脚本
- `.nojekyll`：让 GitHub Pages 直接按原样提供文件，不经过 Jekyll 处理

## 修改内容

所有文字都在 `index.html` 底部脚本开头的 **CONTENT** 区，每条文案都有 `en` / `ja` / `zh` 三个版本：

| 想改的内容 | 位置 |
| --- | --- |
| 邮箱 | `SITE.email`（运行时拼接，避免被简单的爬虫抓取） |
| GitHub、LinkedIn、researchmap 等链接 | `SITE.links`，填上 `url` 才会显示 |
| CycleSafe 的代码链接 | `SITE.cycleSafeCode` |
| 各区块文案、标题、图注 | `T`（键名与 HTML 里的 `data-t` / `data-th` 对应；`data-th` 的文案可以含 `<i>`、`<sub>` 等简单标签） |
| Geophoto 区块的文案 | `T` 里以 `geo.` 开头的条目（与 `build_geophoto.py` 里的介绍页文案保持一致） |
| 近况 | `T` 里以 `now.` 开头的条目，更新时同时改 `now.date` |
| 其他项目 | `PROJECTS` |
| 经历时间线 | `TIMELINE` |
| 技能分组 | `TOOLBOX` |

换图片：替换 `img/` 里的同名文件即可；新增图片时同时修改 `index.html` 里对应的 `src`。

## Geophoto 介绍页

`geophoto/` 是 app Geophoto 的介绍页，随主页一起发布在 <https://phaooo.github.io/geophoto/>，样式沿用 2026 年 11 月版主页的设计（深色底、Archivo、金色按钮）。主页「项目」里的 Geophoto 区块用的就是这个文件夹里的成图，并按主页当前语言链接到对应的页面。

```
geophoto/
├── index.html         English（默认页）
├── zh.html            简体中文
├── ja.html            日本語
├── privacy.html       Privacy Policy（English）
├── privacy-zh.html    隐私声明（简体中文）
├── privacy-ja.html    プライバシーポリシー（日本語）
└── assets/
    ├── style.css
    ├── site.js
    ├── fonts/archivo.woff2   Archivo（SIL Open Font License 1.1），放在本站，不走 Google Fonts
    ├── icon-64.png / icon-128.png / icon-180.png / icon-256.png
    ├── og.jpg                分享预览图（1200×630）
    └── img/{zh,en,ja}/       十二个模板的成图 + 一张编辑器截图，每种语言一套
```

- 这六个页面没有外部字体或脚本，也没有统计代码（主页的 GoatCounter 不在这里）。
- 语言：每种语言是一个独立页面，右上角切换。`index.html` 是英文；第一次来的访客如果浏览器语言是中文或日文，会被带到 `zh.html` / `ja.html`，自己选过语言之后以所选为准（`localStorage` 的 `geophoto.lang`）。从主页点进来时沿用主页当前的语言，点左上角的 PH 回主页时也会带上这一页的语言。
- 隐私声明页不做自动跳转，可以分别填进 App Store Connect 对应语言的「隐私政策网址」：
  - English → `https://phaooo.github.io/geophoto/privacy.html`
  - 简体中文 → `https://phaooo.github.io/geophoto/privacy-zh.html`
  - 日本語 → `https://phaooo.github.io/geophoto/privacy-ja.html`
- 上架之后：打开 `geophoto/assets/site.js`，把第一行的 `APP_STORE_URL` 填上 App Store 链接，三种语言页面上的「即将登陆 App Store」就会变成下载按钮。主页区块里的「即将登陆 App Store」标记在 `index.html` 的 `geo.soon`，届时一并改掉。
- 改文案：三种语言的全部文案（介绍页和隐私声明）都在 `build_geophoto.py` 里，改完运行 `python3 build_geophoto.py`（只用标准库，Python 3.9 以上）重新生成六个页面。不要直接改 `.html`，下次生成会被覆盖。`assets/style.css` 和 `assets/site.js` 是手写的，直接改。隐私声明有实质变化时，同时改脚本顶部的 `UPDATED`；联系邮箱是 `CONTACT`，正式网址是 `BASE_URL`。
- 图片来源：模板成图是 app 自己渲染的（DEBUG 构建加 `--template-gallery` 启动参数，分别用 `-AppleLanguages "(en)" -AppleLocale en_US` / `"(ja)" … ja_JP` 和默认的中文各跑一遍，从 app 容器的 `tmp/gallery/` 里取 `<模板>-<照片>.png`，缩到 640×800 存成 JPEG），用的是工程里 `Geophoto/SamplePhotos/` 的三张示例照片。示例的地名在 `PreviewSamples.place` 里写死成中文，出英文、日文图时临时改成了对应语言的地名，这个改动没有提交。编辑器截图是模拟器（iPhone 18 Pro Max）里 `--open-sample urayasu --pane template` 的截图。图标是 `ictool` 从 `Geophoto/AppIcon.icon` 导出的。

## 本地预览

直接用浏览器打开 `index.html`。字体需要联网加载，离线时会退回系统字体，其余功能都能使用。Geophoto 的页面要通过本地服务器看（`python3 -m http.server 8000`，然后打开 <http://localhost:8000/geophoto/>），直接双击打开时字体文件可能加载不了。

## 发布

1. 修改文件。
2. 提交并推送到 `main`：

   ```bash
   git add -A
   git commit -m "说明你的改动"
   git push
   ```

3. 推送后 GitHub Pages 会自动重新部署，约 1–2 分钟生效，网址不变。

## 维护备忘

- 网页标签页标题和分享信息在 `<head>` 里（`<title>`、`og:*`）。
- 之前的"全息名片"版本保存在 git 历史中（提交 `dded16b`），更早的"研究笔记"版式是提交 `f9ea2e3`，深蓝首屏的 11 月版是提交 `6f3e0a5`，需要时可以取回。
