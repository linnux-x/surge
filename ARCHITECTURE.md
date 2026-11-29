# 架构、风险与行为保持重构

审查日期：2026-09-27；修复验收：2026-09-28；基线：`716da36709816751da26abd22a400ea650956ba9`（PR #47）。
范围：规则生成、增量探测、校验、来源记录、发布门禁和测试（Clash 镜像已于 2026-11-02 移除，仅保留 Surge 规则）。
外部调度由 Hermes 每天北京时间 05:00 负责；运行态检查单独保存于本地，不将私有路径或设备配置写进公开仓库。

## 架构与数据流

这是一个以文件为接口的规则构建与分发流水线，没有常驻后端或数据库。
核心脚本使用 Python 3.10+ 标准库，生成器通过 curl 下载，发布依赖 Git 和 GitHub CLI。
35 个规则集，其中 30 个共享 43 个上游 URL、5 个由 `Rule/Manual` 独立维护（2026-11-02 China_IP 改为 Loyalsoldier 单源；2026-11-01 新增 Sukka 港台日美四份地区流媒体与全量 stream；2026-10-30 移除全覆盖的 SukkaW Telegram IP；下文验证记录保留当时的数字）；`Rule/*.list` 和公开配置路径是下游契约。

`pipeline.py` 按下图顺序编排探测、生成与派生产物，CI 与每日任务均通过它运行。

```mermaid
flowchart TD
    S[sources.py 上游规格与依赖] --> U[check_upstream_updates.py 并发探测]
    U --> N[候选 source state 与变更摘要]
    N --> G[generate_rules.py 按规格顺序生成]
    M[Rule/Manual 追加与排除] --> G
    T[source_transforms.py 清洗转换与护栏] --> G
    C[cidr_rules.py CIDR 覆盖] --> G
    C --> V[rule_validator.py 语法与策略校验]
    G --> R[Rule/*.list 与 Global 裁剪]
    R --> MF[manifest.py 来源索引与差异]
    MF --> RC[generate_receipt.py 哈希收据]
    R --> V
    R --> RT[路由测试与联网审计]
    D[DNS Mapping 同步与校验] --> REVIEW[Agent 审阅]
    V --> REVIEW
    RT --> REVIEW
    RC --> REVIEW
    REVIEW --> PR[PR 与 exact head SHA CI]
    PR --> MAIN[main Raw URL 分发]
```

日常 Hermes 任务调用 `pipeline.py build --from-upstream` 与 `verify --online`，审阅通过后用 `promote-state` 提升候选状态，再创建 PR；分支、PR 与合并仍由任务编排。
GitHub Actions 的 `auto-rules.yml` 只有手动入口：dry-run 生成完整快照，
`reviewed_release.py` 按 repository、base SHA、run ID 和内容哈希恢复已审阅产物后发布。
CI 检查语法、策略、收据、单元测试和路由结果；生产任务健康不能由 CI 或调度启用状态代替。

| 组件 | 职责与接口 |
|---|---|
| `automation_preflight.py` | 外部调度前的工作区/状态路径检查与备用失败收据；不负责发布或断言维护成功 |
| `sources.py` | `_SOURCES` 派生 `RULE_SPECS` 与 `SOURCE_URL_MAP`；集中声明 Global 裁剪来源与仅触发重建的额外依赖 |
| `check_upstream_updates.py` | 8 线程探测，HEAD → Range GET → full GET；stdout 输出 `rulesets` 等摘要，`--state-out` 单独写 URL 索引候选状态 |
| `source_transforms.py` / `speedtest_sources.py` | 清洗、六种格式转换、精确排除和项目护栏；测速按来源国家/省份字段分类 |
| `generate_rules.py` | Manual 优先、上游顺序合并、去重、域名/CIDR 裁剪、校验与单文件替换；最后裁剪 Global |
| `source_cache.py` | 仓库外上游原始快照缓存；`Rule/.sources/*.json` 按转换后 SHA-256 固定每个规则集的输入，`--offline` 据此精确重建 |
| `pipeline.py` | 确定性运行器：`upstream`（不可达即失败）、`build`（规则变化时才按序更新派生产物）、`verify`（与 CI 相同，收据检查只读）、`promote-state` |
| `cidr_rules.py` | 无 I/O 的 CIDR 覆盖检测与行裁剪，生成与校验共用；按地址族和完整选项组合分组 |
| `rule_validator.py` / `policy.py` | 共用语法校验和项目策略；保留错误顺序、行号及严格阻断语义 |
| `manifest.py` / `generate_receipt.py` | 稳定 ID、最先保留来源、增删差异、内容哈希与兼容统计 |
| `audit_rules.py` / `audit_upstream_sources.py` | 当前可达性、共享基础设施、数量检查与来源贡献；来源覆盖不能证明实际流量收益 |
| `reviewed_release.py` | 审阅快照捕获与恢复；限定路径、拒绝符号链接、验证哈希与提交身份 |
| 辅助脚本 | `ios_privacy_to_surge.py`、`download_cn_candidates.py`、入口回放和跨文件冲突分析，不属于日常主链路 |

## 行为契约

- Manual 不受上游 exclude 文件过滤；exclude 精确匹配，去重保留最先出现的文本及来源。
- `Rule/.sources/<name>.json` 只在规则文件内容变化时随之更新，缺失时回填；内容不变时不移动固定的快照。`--offline` 不访问网络，缺快照即失败；校验器要求记录与 `sources.py` 的来源一致（2026-11-02 起）。
- 重新生成后若只有 `# UPDATED:` 头部不同，保留已发布文件原字节；`UPDATED` 表示正文最后一次变化的时间（2026-11-02 起）。
- 生成顺序仍来自 `RULE_SPECS`，不依赖集合迭代顺序；空增量选择不生成规则。
- 29 个规则集参与 Global 精确文本裁剪；`Apple_CN.list` 额外触发重建，但不参与裁剪。两者不可直接合并成同一语义。
- CIDR 仅在严格父子网段且选项完全相同的情况下裁剪；等价网段、不同选项、重复选项和非法输入保持原行为。
- `no-resolve` 影响 DNS 求值，first-match 顺序影响最终策略，均不能作为格式噪声删除。依据：[官方 IP 规则](https://manual.nssurge.com/rules/ip.html)、[规则求值顺序](https://manual.nssurge.com/rules/overview.html)。
- 保留 `prune_redundant_cidr(Path)` 兼容入口、日志和返回值；生成过程改用内存行列表，仍保留临时文件验证后替换、文件权限和失败清理。

## 优先级问题与重构计划

| 优先级 / 状态 | 问题、影响与证据 | 处理 / 验收 |
|---|---|---|
| P2，已完成 | 生成器与校验器重复枚举每个 CIDR 的全部祖先前缀，语义易漂移；每条 IPv6 最多构造 128 个父网段 | 共用 `redundant_cidr_indices`，只检查该地址族和选项组合实际存在的前缀；边界基线、独立 pairwise oracle 和真实规则对照一致 |
| P2，已完成 | 生成器为 CIDR 裁剪先写临时文件，再读、可能重写、再次读 | 改为 `prune_cidr_lines`，最终文件只写一次；保留空内容及 Unicode 分行行为、权限、替换失败后原文件 |
| P2，已完成 | Global 依赖在探测器/生成器重复展开，实际裁剪另有一份名单 | 单一声明与展开函数；全部 41 个源、26 个规则集、配置先后顺序及 Apple_CN 例外均测试 |
| P2，已完成 | README、脚本说明与事实来源仍称 Codex 调度 | 改为 Hermes 所有权；频率与当前运行健康以外部调度配置及带时间的执行证据为准 |
| P2，已完成 | 风险 `DOMAIN-KEYWORD` 清单在 `rule_validator.py` 与 `validate_override_manifest.py` 各有一份，且未覆盖短子串；`siri`、`gmail`、`1drv` 曾把国内域名劫持到代理组 | 合并为 `policy.RISKY_DOMAIN_KEYWORDS` 与 `is_risky_domain_keyword()`，≤4 字符关键词默认视为风险，已审阅的短词显式列出；Manual 只对 include 要求条目级审批；`test_keyword_policy.py` 与新增路由用例覆盖 |
| P2，部分完成 | 单文件替换不是整批事务；中途失败可能留下部分新 Rule、Global、manifest、Clash，`restore` 也逐文件写入 | **已完成**：`generate_rules.py` 在临时目录生成并校验全部 `Rule/*.list`（含 Global 裁剪），再经 `file_batch.publish_files` 整批发布，替换失败按备份回滚并保留恢复清单；`reviewed_release.py restore` 同样整批发布；`test_file_batch.py`、`test_generation_safety.py` 覆盖后序文件失败、Global 校验失败与回滚失败。**仍待处理**：manifest、收据由独立脚本依次写入，不在同一批次内 |
| P2，部分完成 | 网络门禁和发布次序大量依赖外部 Agent 提示词；上游探测即使部分不可达也可返回 0，stdout 与候选状态是不同结构 | **已完成**：任一上游不可达时 `check_upstream_updates.py` 返回 1、`status=failed` 且拒绝写候选状态；`automation_preflight.py` 提供前置检查与备用失败收据。**已完成（2026-11-02）**：`pipeline.py` 封装上游门禁、生成→manifest→diff→收据的固定顺序、CI 检查与候选状态提升，CI 与 `auto-rules.yml` 改为调用它。**仍待处理**：锁、分支/PR/合并仍由 Hermes 编排 |
| P3，部分完成 | 生成器用相对工作目录，其他脚本多根据 `__file__` 定位；库函数仍有 `sys.exit` 与日志副作用 | **已完成**：`generate_rules.py`、`generate_clash_rules.py` 改为按 `__file__` 定位仓库根目录，Clash 头部路径保持仓库相对；`test_generator_root.py` 从临时目录执行，验证不在调用方目录创建文件且 `--check` 结果不变。**已完成（2026-11-02）**：`generate_rules.py` 校验失败改抛 `RuleValidationError`，由 `main()` 返回退出码 1；`process_rule` / Global 裁剪显式接收目标目录与离线标志，不再在运行中替换模块全局 `RULE_DIR` |
| P3，部分完成（生成器与收据已改用 `rule_validator.non_comment_rules`） | 多处各自解析注释/规则，路由模拟只覆盖部分客户端行为；语法白名单不能代表全部新版本 Surge 能力 | 按原文、顺序、选项建立共享解析接口；新增语法作为独立行为变化审阅，不能借重构放宽策略 |
| P3，待测量 | 生成与在线审计分别下载，生成按源串行；跨阶段内容可能变动 | 先记录下载与 CPU 耗时，再考虑同运行的来源快照；不能用本地 CPU 改善推断端到端耗时 |

执行顺序：共用纯函数与依赖声明（已完成）→ 规则整批 staging（已完成，派生产物待纳入）→ 确定性运行器与失败收据（前置检查已完成）→ 根目录（已完成）/ 解析接口（待处理）。
表格状态复核：2026-10-30。
各阶段独立验证，不改变上游作者、地域分类、策略归属或公开分发路径。

## 已完成的验证

以下为 2026-09 那次重构的记录，其中 Clash 相关条目反映当时状态。

- 改动前：57 项单元测试、132 项路由测试通过；改动后：69 项单元测试、132 项路由测试通过。
- `fixtures/cidr-baseline.json` 在修改前从 `716da36` 采集 12 类输入的文件字节、日志、错误文本与依赖集合，不由新实现重录。
- 新增用例覆盖 IPv4/IPv6、/0、主机路由、选项组合、错误行号、不改输入、权限和替换失败；600 个带固定种子的网段条目由独立两两 `subnet_of` 判据对照。
- `compare_pipeline_baseline.py` 从 Git 读取旧版 Python 脚本，在两个独立进程中对当前 26 份真实规则离线回放，比较完整文本、诊断、源规格及最终 Global 裁剪；另测空内容和 Unicode 分行，全部相同。
- 该次离线回放 2.374 秒 → 1.802 秒，仅为一次本机观测，包含本地生成与校验，不含网络和发布，不作为稳定性能承诺。
- 完整仓库校验及 `--ci`、Clash 镜像检查均通过；在线审计 41 个来源，0 ERROR、0 WARN、6 INFO，均为既有服务域名的共享基础设施提示。
- 自动化前置检查新增真实临时 Git、原子替换、权限失败、备用收据和旧调度器冲突测试；私有路径适配器单独部署。
- `Rule/`、`clash/`、`Module/`、`Conf/` 未改，规则没有移动或删除。收据仅更新 `sources.py` 源文件哈希，规则与来源 URL 均未变。
- 验证是本地证据。远端发布须单独核对新提交 CI，不能沿用基线提交的远端 CI 当作新代码 CI；测试也不替代真实客户端 DNS/ASN/进程/SNI 验收。

```bash
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B tests/compare_pipeline_baseline.py
python3 -B scripts/test_routing_order.py
python3 -B scripts/validate_surge_repo.py
python3 -B scripts/validate_surge_repo.py --ci
python3 -B scripts/generate_receipt.py
git diff --check
python3 -B scripts/audit_rules.py
```

旧/新对照需要本地 Git 中有基线提交（浅克隆需先取得该提交），只在临时目录回放并自动清理；不会下载上游或改写公开规则。
