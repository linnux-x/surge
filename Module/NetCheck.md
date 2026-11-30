# 网络检测合集（NetCheck）

安装地址：

```text
https://raw.githubusercontent.com/linnux-x/surge/main/Module/NetCheck.sgmodule
```

一个脚本提供三个入口，均**不需要 MITM**：

- `NetCheck-Info`（「网络信息」面板，默认每 `600` 秒刷新）：显示本地出口 IP、代理入口、落地 IP、IP 纯净度与属性（IPPure）、ASN 归属及当前命中的 Surge 策略。
- `NetCheck-Unlock`（「解锁检测」面板，默认每 `1800` 秒刷新）：检测 YouTube Premium、Netflix、Disney+、ChatGPT、Claude、Gemini（每次约下载 2–3 MB；台湾地区以 `🌏` 加注 `（台湾）`）。
- `netcheck-event`（`network-changed` 事件脚本）：对比最近一次记录的本地与落地 IP，有变化且开启 `Notify=true` 时才推送通知。

## 参数说明

- `Proxy`：落地 IP 与解锁检测使用的策略或策略组，默认 `跟随规则`（按 Surge 分流规则走）。
- `StreamingProxy`：仅覆写 YouTube、Netflix、Disney+ 检测策略，默认 `同Proxy`。
- `AIProxy`：仅覆写 ChatGPT、Claude、Gemini 检测策略，默认 `同Proxy`。
- `MaskIP`：面板与通知中的 IP 打码开关，默认 `true`。
- `ShowLAN`：在「网络信息」中显示局域网 IP 与 Wi-Fi SSID，默认 `false`。
- `Notify`：网络变化且 IP 改变时推送系统通知，默认 `false`。

## 数据来源与说明

本地出口依次尝试平安、Bilibili 与 IPIP 接口（均强制走 `DIRECT`）；落地 IP 优先查询 IPPure，不可用时回退至 `ipwho.is`（不显示纯净度评分）；ASN 归属通过 Surge 内置 `$utils.ipaso` 本地解析；面板内的代理入口与策略来自 Surge 最近请求记录的精确主机匹配。

本地离线验证：

```sh
node tests/test_net_check.js
python3 scripts/pipeline.py verify --ci
```
