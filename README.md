# Mi-Personal-Rules

个人自用全平台代理分流规则仓库，覆盖 **iOS / macOS / Android / Windows** 主流代理客户端

## 目录结构

```text
Mi-Personal-Rules/
├── source/                 # 统一源规则（只需维护这里，自动同步到下方各客户端）
├── rules/
│   ├── Loon/               # [iOS / macOS / tvOS] Loon (.list)
│   ├── Surge/              # [iOS / macOS / tvOS] Surge (.list)
│   ├── Shadowrocket/       # [iOS / macOS] 小火箭 (.list)
│   ├── QuantumultX/        # [iOS / macOS] 圈X (.list，HOST-* 语法)
│   ├── Stash/              # [iOS / macOS / tvOS] Stash (.yaml)
│   ├── Egern/              # [iOS / macOS / tvOS] Egern (.yaml)
│   ├── Surfboard/          # [Android] Surfboard (.list)
│   ├── NekoBox/            # [Android / Windows] NekoBox / Throne / NekoRay (.json)
│   ├── Clash/              # [Windows / macOS / Android / iOS] Clash Verge / FlClash / CMFA / ClashX / ClashMi (.yaml)
│   ├── Mihomo/             # [Windows / macOS / Android / 路由器] Mihomo Party (Sparkle) / Clash.Meta / OpenClash (.yaml)
│   ├── SingBox/            # [iOS / Android / Windows / macOS] SFI / SFA / SFW / Karing / Hiddify / GUI.for.SingBox (.json)
│   └── V2Ray/              # [Windows / macOS / Android / iOS] v2rayN / v2rayNG / V2Box / Xray (.json)
└── scripts/
    └── build.py            # 格式转换脚本（从 source 一键生成全平台规则）
```

## 按系统快速查找对应目录

### iOS / iPadOS / tvOS
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Loon** | `rules/Loon/` | `.list`（经典语法） |
| **Surge** | `rules/Surge/` | `.list`（经典语法） |
| **Shadowrocket（小火箭）** | `rules/Shadowrocket/` | `.list`（经典语法） |
| **Quantumult X（圈X）** | `rules/QuantumultX/` | `.list`（`HOST-*` 语法） |
| **Stash** | `rules/Stash/` 或 `rules/Clash/` | `.yaml` |
| **Egern** | `rules/Egern/` | `.yaml`（原生 `rule_set`） |
| **sing-box (SFI) / Karing / Hiddify** | `rules/SingBox/` | `.json` |
| **ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **V2Box** | `rules/V2Ray/` | `.json` |

### Android
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surfboard** | `rules/Surfboard/` | `.list`（经典语法） |
| **Clash Meta for Android (CMFA) / FlClash / ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **NekoBox for Android** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` |
| **sing-box (SFA) / Karing / Hiddify** | `rules/SingBox/` | `.json` |
| **v2rayNG** | `rules/V2Ray/` | `.json` |

### Windows
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Clash Verge Rev / Clash Nyanpasu / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.json` |
| **GUI.for.SingBox / Karing / Hiddify** | `rules/SingBox/` | `.json` |
| **Throne / NekoRay** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` |

### macOS
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surge for Mac / Loon / Stash / Egern** | 对应 `rules/Surge/`、`Loon/`、`Stash/`、`Egern/` | `.list` / `.yaml` |
| **Clash Verge Rev / ClashX Meta / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` |
| **sing-box (SFW) / Karing / Hiddify** | `rules/SingBox/` | `.json` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.json` |
