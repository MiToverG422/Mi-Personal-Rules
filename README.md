# Mi-Personal-Rules

mi 的个人自用跨平台代理分流规则仓库，覆盖 **iOS / Android / Windows** 主流代理客户端。

> 当前仅初始化了目录结构，尚未添加具体规则。

## 目录结构

```text
Mi-Personal-Rules/
├── rules/
│   ├── classical/          # 通用经典 .list 格式
│   │   ├── app/            # 按具体应用或地区独立分流
│   │   ├── direct/         # 个人补充直连
│   │   ├── proxy/          # 个人补充代理
│   │   └── reject/         # 个人补充拦截 / 去广告
│   ├── clash/              # Clash / Mihomo 格式（.yaml / .mrs）
│   │   ├── app/
│   │   ├── direct/
│   │   ├── proxy/
│   │   └── reject/
│   ├── sing-box/           # Sing-box 格式（.json / .srs）
│   │   ├── app/
│   │   ├── direct/
│   │   ├── proxy/
│   │   └── reject/
│   └── quantumultx/        # Quantumult X 专用格式（.list，HOST-* 语法）
│       ├── app/
│       ├── direct/
│       ├── proxy/
│       └── reject/
└── scripts/                # 预留：后续可放置多格式自动转换脚本
```

## 各目录支持的平台与客户端

| 目录 | 规则格式 | 适用平台与常见客户端 |
| :--- | :--- | :--- |
| `rules/classical/` | `.list`（`DOMAIN-*` / `IP-CIDR`） | **iOS**：Loon、Surge、Shadowrocket、Stash<br>**Android**：Surfboard<br>**通用**：支持文本格式规则集的 Mihomo 客户端 |
| `rules/clash/` | `.yaml` / `.mrs` | **Windows**：Clash Verge Rev、Mihomo Party (Sparkle)、Clash Nyanpasu、FlClash<br>**Android**：Clash Meta for Android (CMFA)、FlClash<br>**iOS**：Stash、Egern |
| `rules/sing-box/` | `.json` / `.srs` | **Windows**：v2rayN、GUI.for.SingBox、Throne / NekoRay、Karing、Hiddify<br>**Android**：sing-box (SFA)、v2rayNG、NekoBox、Karing、Hiddify<br>**iOS**：sing-box (SFI)、Karing、Hiddify |
| `rules/quantumultx/` | `.list`（`HOST-*` / `IP-CIDR`） | **iOS**：Quantumult X（圈X） |

## 分类约定

* **`app/`**：按单个应用、游戏或特定地区独立拆分的规则，方便绑定到指定节点或策略组。
* **`direct/`**：个人补充直连规则，用于防止国内服务或国服应用被误代理（建议在客户端中置顶）。
* **`proxy/`**：个人补充代理规则，用于修补通用规则集遗漏的海外域名。
* **`reject/`**：个人补充拦截与去广告规则。

## 后续维护建议

建议以 `rules/classical/` 作为主维护源；后续规则变多时，可在 `scripts/` 中添加转换脚本并配合 GitHub Actions，实现“改一份规则，自动同步生成 Clash / Sing-box / Quantumult X 全平台格式”。
