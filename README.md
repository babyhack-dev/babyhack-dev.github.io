# VoiceIME 官网

macOS 菜单栏工作台的静态产品页。正式首页为 `index.html`，线上站点使用 CNAME 中的自定义域名。没有构建工具或第三方追踪脚本。

- `assets/workspace/`：4.0 首页样式、产品图标、明暗工作台及屏幕提取实拍。素材由主仓库的合成报价单和真实原生视图生成，不使用用户截图。
- `downloads/`：当前已发布版本安装包和版本信息；历史归档由主仓库的 GitHub Releases 保留。
- `_release-pages/v<version>.html`：**可选**的待发行首页。提交模板不会替换线上首页；主仓库的 `build/release.sh` 在成功上传该版本 Release 后原子同步首页、安装包和元数据，并移除已消费的模板。

## 检查与预览

在站点根目录运行 `python3 -m http.server 8000 --bind 127.0.0.1`；模板也可以直接从同一站点根路径预览。使用 `python3 scripts/check_home.py _release-pages/v4.0.0.html` 检查待发布页。4.0 及以后版本同步完毕后，用 `python3 scripts/check_home.py --published` 校验首页锚点、图片、版本、包大小和 SHA-256。

正式发布后还应访问线上首页和 `/downloads/latest.json`，实际下载公网 ZIP 并比较 SHA-256。本地页面验证不代表已发布。
