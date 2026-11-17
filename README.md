# Peng Hao 个人主页

中日英三语的个人主页，纯静态单页，通过 GitHub Pages 发布。

站点地址：https://phaooo.github.io/

## 项目信息

- 形式：单个 HTML 页面加一个图片文件夹，无需构建、无依赖
- 语言：英文 / 日文 / 中文，首次访问按浏览器语言自动选择，之后记住访客的选择
- 主题：浅色 / 深色，默认跟随系统，右上角可切换；首屏和页脚的联系区在两种主题下都保持深色底
- 部署：GitHub Pages（Deploy from a branch → `main` / `root`）
- 字体：Google Fonts（运行时按需加载）：Archivo（西文，标题用加宽加粗的字形）、Noto Sans SC / JP（中日文）、STIX Two Text（公式与物理量符号）
- 访问统计：GoatCounter（`index.html` 末尾的脚本）

## 页面结构

| 区块 | 内容 |
| --- | --- |
| 首屏 | 整屏铺满的可交互 Fig. 1：MP×2CR 反交叉吸收谱。姓名和研究简介排在谱图左上方的空白区，底部一条仪表栏放耦合强度滑块（g/ω₀）和读数；窄屏下谱图在上、文字在下 |
| 亮点 | 修士研究、学部研究、CycleSafe 三张卡片 |
| 自我介绍 | 简历要点、语言、兴趣照片 |
| 研究 | 研究简介、检测原理概念图（Fig. 2）、两种激发的动画图解（Fig. 3）、超强耦合刻度尺、待解问题与研究目标、学部研究（Fig. 4） |
| 项目 | CycleSafe 案例、Geophoto 专题区块（深色底，链接到 `geophoto/` 下的完整介绍页），以及其他项目卡片 |
| 经历 / 技能 / 联系 | 时间线、技能分组、邮箱与东京当前时间 |

## 设计

- 首屏即测量：吸收谱铺满整个首屏，页面加载时耦合强度从 0 升到 0.12，两条交叉的线分开成反交叉。
- 配色取自研究对象：深夜蓝（低温恒温器）、金（Au 电极 / 2CR）、青（磁等离激元 MP），颜色都定义在 `index.html` 的 `<style>` 开头（`:root` 为浅色，`[data-theme="dark"]` 为深色，`.night` 为首屏和联系区的深色底）。
- 首屏谱图显示的频率范围在脚本里的 `F0` / `F1`（Fig. 1 部分），调整它可以改变两条分支在画面中的位置。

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
| 其他项目卡片 | `PROJECTS` |
| 经历时间线 | `TIMELINE` |
| 技能分组 | `TOOLBOX` |

换图片：替换 `img/` 里的同名文件即可；新增图片时同时修改 `index.html` 里对应的 `src`。

## Geophoto 介绍页

`geophoto/` 是 app Geophoto 的介绍页，随主页一起发布在 <https://phaooo.github.io/geophoto/>，样式沿用主页的设计（深色底、Archivo、金色按钮）。主页「项目」里的 Geophoto 区块用的就是这个文件夹里的成图，并按主页当前语言链接到对应的页面。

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
- 之前的"全息名片"版本保存在 git 历史中（提交 `dded16b`），改版前的"研究笔记"版式是提交 `f9ea2e3`，需要时可以取回。
