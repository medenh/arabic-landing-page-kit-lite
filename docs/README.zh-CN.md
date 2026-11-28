# Arabic Landing Page Kit Lite

[English](../README.md) · [العربية](README.ar.md) · [Español](README.es.md) · **简体中文**

这是一个免费、可编辑的阿拉伯语 RTL 服务企业落地页起步工具。你可以在自己的电脑上，把简短的 JSON 业务说明生成静态网页，也可以通过附带的技能在 Codex 或 Claude Code 中使用它。

**[项目指南（英文）](https://medenh.github.io/arabic-landing-page-kit-lite/) · [阿拉伯语演示](https://medenh.github.io/arabic-landing-page-kit-lite/demo/) · [免费下载 Lite（ZIP）](https://github.com/medenh/arabic-landing-page-kit-lite/archive/refs/heads/main.zip)**

Lite 包含一个响应式设计、Python 生成器和虚构业务示例。**生成的网页仍然是阿拉伯语页面**；四种语言的文档用于介绍工具，并不代表提供四种语言的网页模板。

![阿拉伯语桌面端示例](images/demo-desktop.jpg)

[查看移动端示例](images/demo-mobile.jpg) · [在本地打开附带网页](../skills/arabic-landing-page-kit-lite/examples/ready-site/index.html)

## 本地试用

下载或克隆此仓库，在仓库根目录打开终端。需要 Python 3.9 或更高版本，以及现代浏览器。生成器只使用 Python 标准库，无需安装依赖包或提供 API 密钥。

```sh
python3 skills/arabic-landing-page-kit-lite/scripts/build_page.py --brief skills/arabic-landing-page-kit-lite/examples/brief.json --output work/my-page
```

在浏览器中打开 `work/my-page/index.html`。输出目录必须是新目录，生成器不会覆盖现有目录。复制并修改[示例业务说明](../skills/arabic-landing-page-kit-lite/examples/brief.json)，再生成另一个目录。请将生成的 HTML、CSS 和 JavaScript 文件保存在一起。

页面包括首屏介绍、1–6 项服务、1–4 个流程步骤，以及联系需求预览表单。表单会验证输入，并允许访客在本地复制或下载需求；它不会发送消息，也不包含后端、CRM 或客户数据库。示例业务是虚构的，作为作品样本展示时应保留演示说明。

## 使用技能

将 **完整的** [`skills/arabic-landing-page-kit-lite`](../skills/arabic-landing-page-kit-lite) 文件夹复制到自己项目中的相应位置：

| 环境 | 安装位置 | 调用方式 |
|---|---|---|
| Codex | `.agents/skills/arabic-landing-page-kit-lite/` | `$arabic-landing-page-kit-lite` |
| Claude Code | `.claude/skills/arabic-landing-page-kit-lite/` | `/arabic-landing-page-kit-lite` |

示例请求：“使用此技能，根据我提供的业务说明，为服务企业制作阿拉伯语网页。不要编造宣传内容，并解释本地联系预览功能。”AI 助手的访问权限或订阅需要另行准备；不使用 AI 订阅也能运行生成器。

## Lite 与完整版

| | 免费 Lite | 完整版 1.2 |
|---|---|---|
| 设计 | 一个新编写的阿拉伯语 RTL 起步设计 | Stone、Ink、Studio 三种主题 |
| 工作流程 | 简短业务说明和本地生成器 | 扩展业务说明、生成器和验证工具 |
| 资源 | 虚构示例及本仓库文档 | 更多示例、参考指南和附带素材 |
| 联系方式 | 仅本地预览 | 预览及可配置的联系目标 |

[在 Gumroad 购买完整 Arabic Landing Page Kit](https://ahmediscape.gumroad.com/l/arabic-landing-page-kit?utm_source=github&utm_medium=repository&utm_campaign=lite&utm_content=readme_zh_cn)：**Single 为 49 美元**，供一名指定用户使用；**Agency 为 149 美元**，供同一个购买机构内最多五名内部用户使用。两种付费版本的功能文件相同，并可根据附带的商业许可向客户交付完成的网站。

**另一个免费项目：**[Google Ads Workflow Kit Lite](https://github.com/medenh/google-ads-workflow-kit-lite) 提供手动搜索字词审核技能和虚构的完整示例。

## 许可

此 Lite 仓库采用 [MIT 许可](../LICENSE)，保留必要声明即可进行商业使用。付费完整版使用独立的商业许可，购买并非使用 Lite 的前提。两个版本均不包含托管服务、域名或 AI 订阅，也不承诺商业成果。发布客户网站前，请检查实际内容和联系设置。
