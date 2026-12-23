# Mi-Personal-Rules

个人自用全平台代理分流规则仓库，覆盖 **iOS / macOS / Android / Windows** 主流代理客户端

## 目录结构

```text
Mi-Personal-Rules/
├── source/                 # 统一源规则（以后只需维护这里，同步到下方各客户端）
│   ├── app/                # 按具体应用、游戏或地区独立分流
│   ├── direct/             # 个人补充直连
│   ├── proxy/              # 个人补充代理
│   └── reject/             # 个人补充拦截 / 去广告
├── rules/
│   ├── Loon/               # [iOS / macOS / tvOS] Loon (.list)
│   ├── Surge/              # [iOS / macOS / tvOS] Surge (.list / DOMAIN-SET)
│   ├── Shadowrocket/       # [iOS / macOS] 小火箭 (.list)
│   ├── QuantumultX/        # [iOS / macOS] 圈X (.list，HOST-* 语法)
│   ├── Stash/              # [iOS / macOS / tvOS] Stash (.yaml / .list)
│   ├── Egern/              # [iOS / macOS / tvOS] Egern (.yaml / .list)
│   ├── Surfboard/          # [Android] Surfboard (.list)
│   ├── NekoBox/            # [Android / Windows] NekoBox / Throne / NekoRay (.json / .srs)
│   ├── Clash/              # [Windows / macOS / Android / iOS] Clash Verge / FlClash / CMFA / ClashX / ClashMi (.yaml)
│   ├── Mihomo/             # [Windows / macOS / Android / 路由器] Mihomo Party (Sparkle) / Clash.Meta / OpenClash (.yaml / .mrs)
│   ├── SingBox/            # [iOS / Android / Windows / macOS] SFI / SFA / SFW / Karing / Hiddify / GUI.for.SingBox (.json / .srs)
│   └── V2Ray/              # [Windows / macOS / Android / iOS] v2rayN / v2rayNG / V2Box / Xray (.txt / .json)
└── scripts/                # 预留：自动转换脚本（从 source 一键生成全平台格式）
```

> 每个客户端目录下均统一包含 `app/`、`direct/`、`proxy/`、`reject/` 四个分类子目录

## 按系统快速查找对应目录

### iOS / iPadOS / tvOS
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Loon** | `rules/Loon/` | `.list`（经典语法） |
| **Surge** | `rules/Surge/` | `.list` / `DOMAIN-SET` |
| **Shadowrocket（小火箭）** | `rules/Shadowrocket/` | `.list`（经典语法） |
| **Quantumult X（圈X）** | `rules/QuantumultX/` | `.list`（`HOST-*` 语法） |
| **Stash** | `rules/Stash/` 或 `rules/Clash/` | `.yaml` / `.list` |
| **Egern** | `rules/Egern/` 或 `rules/Clash/` | `.yaml` / `.list` |
| **sing-box (SFI) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` / `.mrs` |
| **V2Box** | `rules/V2Ray/` | `.txt` / `.json` |

### Android
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surfboard** | `rules/Surfboard/` | `.list`（经典语法） |
| **Clash Meta for Android (CMFA) / FlClash / ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` / `.mrs` |
| **NekoBox for Android** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` / `.srs` |
| **sing-box (SFA) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **v2rayNG** | `rules/V2Ray/` | `.txt` / `.json` |

### Windows
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Clash Verge Rev / Clash Nyanpasu / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` / `.mrs` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` / `.mrs` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.txt` / `.json` / `.srs` |
| **GUI.for.SingBox / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **Throne / NekoRay** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` / `.srs` |

### macOS
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surge for Mac / Loon / Stash / Egern** | 对应 `rules/Surge/`、`Loon/`、`Stash/`、`Egern/` | `.list` / `.yaml` |
| **Clash Verge Rev / ClashX Meta / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` / `.mrs` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` / `.mrs` |
| **sing-box (SFW) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.txt` / `.json` / `.srs` |

## 分类

* **`app/`**：按单个应用、游戏或特定地区独立拆分的规则，方便绑定到指定策略组或节点
* **`direct/`**：个人补充直连规则，防止国内服务或国服应用被误代理（建议置顶）
* **`proxy/`**：个人补充代理规则，修补第三方规则集遗漏的海外域名
* **`reject/`**：个人补充拦截与去广告规则
