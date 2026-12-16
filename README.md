# Surge 规则仓库

聚合上游规则，生成 Surge 规则集，通过来源索引、规则校验、联网审计和 CI 发布。

[![CI](https://github.com/linnux-x/surge/actions/workflows/ci.yml/badge.svg)](https://github.com/linnux-x/surge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## 当前运行方式

- 35 个 Surge 规则集（30 个含上游来源、5 个手工维护），来源规格由 [sources.py](scripts/sources.py) 统一定义；当前来源数量与归属见生成收据。
- 维护者本机 **Hermes** 每天北京时间 **05:00** 调用 [`scripts/pipeline.py`](scripts/pipeline.py) 更新规则，并保留 Agent 审阅。实际频率与运行健康以调度配置和执行证据为准，归属见 [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md)。
- 更新经分支和 PR 发布，精确提交的 CI 通过后合并 `main`。GitHub Actions 提供手动全量生成和已审阅产物发布。
- Python 脚本无需第三方 Python 包；本地完整流程需要 **Python 3.10+、curl、Git**，向 GitHub 发布还需已认证的 **GitHub CLI**。
- 当前规则数、规则类型和来源归属见 [生成收据](scripts/generation_receipt.md)，最新增删见 [差异报告](scripts/diff_report.md)。

## 使用规则

在已有 Surge 配置的 `[Rule]` 段添加规则；`PROXY` 请替换为你已有的代理策略名：

```ini
RULE-SET,https://raw.githubusercontent.com/linnux-x/surge/main/Rule/AI.list,PROXY
RULE-SET,https://raw.githubusercontent.com/linnux-x/surge/main/Rule/China.list,DIRECT
```

规则按 first-match 顺序匹配。完整加载顺序以 [Conf/Linnux.conf](Conf/Linnux.conf) 为准：
微信、测速、Apple AI、AI 等专用服务在前，Global、China、LAN、China IP 和 FINAL 在后。
四份地区流媒体（港、台、日、美）先于 `ChinaMedia` 与 `GlobalMedia`，全球通用的流媒体仍归各自专属规则或 `GlobalMedia`；
其中 `Speedtest_China` 先于 `Speedtest`，`AppleMedia` 先于 `Apple_CN` 和 `Apple` 并使用 `GlobalMedia` 策略，下载和游戏先于宽泛 Microsoft 规则。

`Download` 平时可选 `DIRECT`，需要时手动切换代理。下载规则按目的地址分类，GitHub、Docker Hub、PyPI 等已验证直连不稳的源沿用各自的 CDN 或 Global 策略。

### 使用完整配置示例

1. 导入下方地址，在 Surge 中复制为普通配置，解除整份配置的托管更新。
2. 在副本的 `[Proxy Group]` 中，将 `✈️ 我的节点` 的 `policy-path=你的订阅地址` 改为自己的订阅。
3. 远程 `RULE-SET` 继续独立更新；副本中的整份配置与策略组由你维护。

```text
https://raw.githubusercontent.com/linnux-x/surge/main/Conf/Linnux.conf
```

托管配置不能直接本地编辑，见 [Surge 配置说明](https://manual.nssurge.com/profile/format.html)。
示例使用 `extended-matching` 等功能，导入时应按客户端提示检查兼容性；本仓库的模拟测试不等于所有客户端版本的实机验证。
首次导入需能访问 GitHub Raw。托管头使用 `interval=86400`，未开启 strict，更新失败时客户端可继续使用旧配置。
真实订阅、节点凭据和设备配置不在本仓库，边界见 [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md)。

`Rule/*.list` 和 `Conf/Linnux.conf` 的公开路径是下游契约，不随内部整理迁移。

## 规则列表

| 规则文件 | 上游来源 | 说明 |
|---------|---------|------|
| 🚫 AdBlock.list | 手工维护 | 实测到的纯广告投放域名小名单；`REJECT,pre-matching`，不收录归因、风控、跳转、崩溃上报 |
| 🤖 Claude.list | 手工维护 | 独立订阅兼容列表，默认配置已统一由 AI 处理 |
| 📱 AI.list | 2 源 | 包含 Gemini、Claude、Anthropic AS399358 及其他海外 AI 服务，排除国内产品与国内区域端点 |
| 🎙️ AI_Voice_IP.list | 1 源 | OpenAI ChatGPT Voice UDP 3478 专用纯 IP 段，配合 `AND+RULE-SET` 短路匹配 |
| 🍎 Apple.list | 手工维护 | Apple 核心服务域名与自有 IP 段（精简版，剔除千余条长尾商标保护域） |
| 🍎 Apple_AI.list | 1 源 | Apple Intelligence、Siri 与相关中继 |
| 🍎 Apple_CN.list | 2 源 | Apple 中国区 CDN 直连 |
| 🍎 AppleMedia.list | 手工维护 | Apple TV 播放与 Apple News 专属端点 |
| 💰 Binance.list | 手工维护 | Binance Global 官网、交易 API、行情和静态资源，可单独启用 |
| 📦 CDN.list | SukkaW | CDN、静态资源、下载资源 |
| 🏠 China.list | 3 源 | 中国大陆直连域名（domain-only） |
| 🌐 China_IP.list | 1 源 | 中国大陆 IP 回退（不加 no-resolve） |
| 🌏 InternationalMedia.list | 手工维护 | 国际版 BiliBili 和爱奇艺，优先于地区和大陆规则 |
| 📺 ChinaMedia.list | blackmatrix7 | 中国媒体服务 |
| 🏰 Disney.list | blackmatrix7 | Disney+ |
| ⬇️ Download.list | 1 源 | 核心软件包与游戏 CDN 下载（精简版） |
| 🎮 Game.list | blackmatrix7 | 游戏平台与服务 |
| 🌍 Global.list | blackmatrix7 | 通用海外/代理域名 |
| 🎬 GlobalMedia.list | 2 源 | 全部流媒体兜底（含 Sukka 全量 stream；剔除离散 CDN IP 段） |
| 🔍 Google.list | blackmatrix7 | Google 服务（不含 YouTube） |
| 🪟 Microsoft.list | blackmatrix7 | Microsoft 服务（不含 GitHub） |
| 🪟 Microsoft_CDN.list | SukkaW | MS CDN 直连 |
| 🎥 Netflix.list | blackmatrix7 | Netflix |
| 💰 PayPal.list | blackmatrix7 | PayPal |
| 💬 SocialMedia.list | 4 源 | 社交媒体聚合（海外平台） |
| ⚡ Speedtest_China.list | Sukka 官方服务器数据 · spiritLHLS | 按明确大陆地区字段筛选测速主机并直连 |
| ⚡ Speedtest.list | 1 源 | 国际测速主域与专属测速服务（精简版，移除千余条单节点列表） |
| 🎧 Spotify.list | blackmatrix7 | Spotify 音乐服务 |
| 🇭🇰 HKMedia.list | SukkaW | 香港地区流媒体（Viu、myTV SUPER 等）及原本经香港组的 HBO Asia 旧端点 |
| 🇨🇳 TWMedia.list | SukkaW | 台湾地区限定流媒体（KKTV、动画疯等） |
| 🇯🇵 JPMedia.list | SukkaW | 日本地区限定流媒体（DMM、AbemaTV 等） |
| 🇺🇸 USMedia.list | SukkaW | 美国地区限定流媒体（Hulu、Paramount+ 等） |
| ✈️ Telegram.list | 2 源 | 服务域名、Telegram 官方 CIDR、Mac 客户端进程 |
| 🎵 TikTok.list | blackmatrix7 | TikTok |
| 💚 WeChat.list | blackmatrix7 | 微信相关服务 |
| ▶️ YouTube.list | blackmatrix7 | YouTube 与 YouTube Music |

多数规则集另有 `Rule/Manual/<名称>.txt` 追加与 `<名称>.exclude.txt` 排除，Manual 优先于上游，见 [Rule/Manual/README.md](Rule/Manual/README.md)。

`Binance.list` 可通过 `Conf/Linnux.conf` 中标注的位置启用。在自定义配置中，将以下条目放在 `Global.list` 之前，并将 `Binance` 定义为手选策略组。

```ini
RULE-SET,https://raw.githubusercontent.com/linnux-x/surge/main/Rule/Binance.list,Binance,extended-matching
```

## 测速来源与覆盖

- `Speedtest.list`：Sukka 的通用测速服务域名列表与本地 nperf.com 等规则。
- `Speedtest_China.list`：同一 Sukka 数据中 `cc=CN` 且 `country=China` 的主机，再由 spiritLHLS 的大陆省份 CSV 补充。
- FAST.com 的页面、API 和测速数据统一使用 Netflix 出口。未启用 `Netflix.list` 时由 `GlobalMedia.list` 接管。
- Sukka 官方 JSON 一次下载、分别生成两份列表；JSON 更新会触发两份规则和 Global 重建，CSV 更新会触发大陆规则和 Global 重建。
- 两份来源都不是全球测速节点全集；未覆盖的节点由后续规则匹配。

规则数量随更新变化，以生成收据为准；来源选型依据见 [测速替换审计](audits/speedtest-replacement-2026-09-08.md)。
地区分类依赖上游标签，不凭域名后缀推测，也不将香港、澳门、台湾记录归入大陆直连。

## 更新与发布

### 每日更新

```text
pipeline.py build --from-upstream   上游探测 → 受影响规则重建 → manifest / diff / 收据
pipeline.py verify --online         不变量、收据、单元与路由测试、联网审计
Agent 审阅 → pipeline.py promote-state → PR → exact-SHA CI → 合并 main
```

上游按 ETag / Last-Modified 判断变化；每日任务要求所有来源可达且都有可比较指纹，否则本轮不生成并记为失败。
上游失败或格式异常不会用空结果替换规则；正文未变的规则集保持原字节，不产生只改时间戳的提交。
每个规则集的上游输入固定在 `Rule/.sources/<名称>.json`。只改 `Rule/Manual/` 时用
`python3 scripts/pipeline.py build --offline --rulesets <名称>.list` 按固定输入离线重建，不带入上游变化。

### 手动全量审阅

在 GitHub Actions 选择 `Auto-Surge-Rules`，设置 `dry_run=true`；或使用：

```bash
gh workflow run auto-rules.yml --repo linnux-x/surge --ref main -f dry_run=true
```

此运行生成全部规则、同步 DNS Mapping 模块，并上传完整 `reviewed-release` 快照，不提交规则。
审查生成结果、manifest 差异和联网审计后，发布运行必须提供：

- `dry_run=false`
- `manual_audit_confirmed=true`
- `reviewed_run_id`：刚审查过的成功 dry-run ID

发布恢复该次审阅的确切文件，不再重新下载上游。仓库、运行 ID、基础提交和内容哈希必须匹配；
主线已变化或产物失效时重新生成并审阅。完整操作见 [CONTRIBUTING.md](CONTRIBUTING.md)。
Fork 用户先按贡献指南修改仓库限制及自己的调度方式，不要直接对本仓库发起更新。

## 本地验证

```bash
python3 scripts/pipeline.py verify
```

它依次运行仓库不变量校验、收据一致性（只读）、单元测试、路由测试和 `git diff --check`，与 CI 相同。
生成规则后、提交前还必须加上联网审计：

```bash
python3 scripts/pipeline.py verify --online
```

ERROR 阻断流程，WARN 不直接改变脚本退出码但需要审阅，INFO 记录供复核。
路由测试同时断言规则文件与目标策略；不模拟 DNS、ASN、进程或 SNI/HTTP Host，也不证明测速服务器在线。

## Surge 模块

| 模块 | 说明 |
|---|---|
| [NetCheck.sgmodule](Module/NetCheck.sgmodule) | 网络信息、流媒体/AI 解锁检测与切网通知合集，无 MITM，详见 [Module/NetCheck.md](Module/NetCheck.md) |
| [RouteTrace.sgmodule](Module/RouteTrace.sgmodule) | Looking Glass 参考路由追踪面板（Globalping MTR），详见 [Module/RouteTrace.md](Module/RouteTrace.md) |
| [AuditedModules.md](Module/AuditedModules.md) | 经审计改写的 4 个实用模块（京东比价、Telegram 跳转、po0 防火墙加白、Reddit 自动翻译） |
| [Linnux.sgmodule](Module/Linnux.sgmodule) | `g.cn` / `google.cn` 307 重定向至 `www.google.com` 与扫描全能王脚本（需启用 MITM） |
| [DNS-Mapping.sgmodule](Module/DNS-Mapping.sgmodule) | 同步自上游的 `[Host]` DNS 映射模块，由 CI 与 [validate_dns_module.py](scripts/validate_dns_module.py) 校验格式 |

## 自定义与维护

| 入口 | 职责 |
|---|---|
| [Rule/Manual/README.md](Rule/Manual/README.md) | 追加规则、显式类型排除、公开 override 合同 |
| [scripts/README.md](scripts/README.md) | 生成脚本、来源审计、测速格式转换和发布快照 |
| [tests/README.md](tests/README.md) | 路由测试及预期策略 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | PR、全量审阅与 Fork 适配 |
| [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) | 公私边界与下游 URL 契约 |
| [audits/](audits/) | 标注日期和基线的审计记录，历史记录不代表当前状态 |

## 上游与致谢

| 来源 | 项目 |
|---|---|
| blackmatrix7 | [ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) |
| Loyalsoldier | [surge-rules](https://github.com/Loyalsoldier/surge-rules) |
| SukkaW / SukkaLab | [Surge](https://github.com/SukkaW/Surge)、[测速服务器采集](https://github.com/SukkaW/speedtest-net-servers)、[官方数据分发](https://github.com/SukkaLab/speedtest-net-servers-dist) |
| Rabbit-Spec | [Surge](https://github.com/Rabbit-Spec/Surge)，同时参考其工作流设计 |
| RocM301 | [Apple-Rule](https://github.com/RocM301/Apple-Rule) |
| spiritLHLS | [speedtest.cn-CN-ID](https://github.com/spiritLHLS/speedtest.cn-CN-ID) |
| Telegram | [官方 CIDR](https://core.telegram.org/resources/cidr.txt) |

本仓库代码许可证见 [LICENSE](LICENSE)；引用的上游内容仍应遵守各来源声明。

架构、数据流、重构优先级和行为保持测试见 [架构说明](ARCHITECTURE.md)。

### 独立推送分流

如需独立控制 APNs，请在 AppleMedia 之后、Apple_CN 和 Apple 之前引用 [Apple_Push.list](Rule/Custom/Apple_Push.list)，指向自己的推送策略组。该表包含初始化主机、调度别名和 Apple 地址范围内的 TCP 5223。仅订阅 GlobalMedia 的用户如需 Netflix 专用 ASN，请同时引用 Netflix.list。
