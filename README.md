# Mi-Personal-Rules

个人自用全平台代理分流规则仓库，覆盖 **iOS / macOS / Android / Windows** 主流代理客户端

## 当前规则清单

<!-- RULES_TABLE_START -->
| 规则名 | 说明 | 推荐策略 | 条数 | 源文件 |
| :--- | :--- | :--- | :---: | :--- |
| `ArknightsCN` | 明日方舟国服 | `DIRECT`（直连） | 7 | [ArknightsCN.list](source/ArknightsCN.list) |
| `ArknightsJP` | 明日方舟日服 | 代理 / 对应地区节点 | 3 | [ArknightsJP.list](source/ArknightsJP.list) |
| `ArknightsTW` | 明日方舟台服 | 代理 / 对应地区节点 | 6 | [ArknightsTW.list](source/ArknightsTW.list) |
| `ClashRoyaleCN` | 皇室战争国服 | `DIRECT`（直连） | 3 | [ClashRoyaleCN.list](source/ClashRoyaleCN.list) |
| `EndfieldCN` | 明日方舟：终末地国服 | `DIRECT`（直连） | 3 | [EndfieldCN.list](source/EndfieldCN.list) |
| `EndfieldGlobal` | 明日方舟：终末地国际服 | 代理 / 对应地区节点 | 3 | [EndfieldGlobal.list](source/EndfieldGlobal.list) |
| `Gryphline` | 鹰角海外 GRYPHLINE 平台 | 代理 / 对应地区节点 | 4 | [Gryphline.list](source/Gryphline.list) |
| `Hypergryph` | 鹰角网络国服平台 | `DIRECT`（直连） | 4 | [Hypergryph.list](source/Hypergryph.list) |
| `SilverPalaceCN` | 白银之城国服 | `DIRECT`（直连） | 2 | [SilverPalaceCN.list](source/SilverPalaceCN.list) |
| `SilverPalaceGlobal` | 白银之城国际服 | 代理 / 对应地区节点 | 2 | [SilverPalaceGlobal.list](source/SilverPalaceGlobal.list) |
| `Skland` | 鹰角国服社区森空岛 | `DIRECT`（直连） | 2 | [Skland.list](source/Skland.list) |
| `Skport` | 鹰角海外社区 SKPORT | 代理 / 对应地区节点 | 1 | [Skport.list](source/Skport.list) |
| `SupercellCN` | Supercell 国服平台 | `DIRECT`（直连） | 2 | [SupercellCN.list](source/SupercellCN.list) |
| `YostarJP` | 悠星日服 | 代理 / 对应地区节点 | 2 | [YostarJP.list](source/YostarJP.list) |
<!-- RULES_TABLE_END -->

## 规则排序建议

1. **去广告 / 拦截规则**（最顶，防止放行游戏埋点）
2. **国服游戏专属**（`ArknightsCN`、`EndfieldCN`、`ClashRoyaleCN`、`SilverPalaceCN` → `DIRECT`）
3. **国服平台兜底**（`Hypergryph`、`SupercellCN`、`Skland` → `DIRECT`）
4. **外服游戏专属**（`ArknightsTW`、`ArknightsJP`、`EndfieldGlobal`、`SilverPalaceGlobal` → 各自地区节点）
5. **外服平台兜底**（`Gryphline`、`YostarJP`、`Skport` → 代理节点）
6. **第三方通用规则集** → `GEOIP,CN,DIRECT` → `FINAL`

## 目录结构

```text
Mi-Personal-Rules/
├── source/                 # 统一源规则（只需编辑这里，GitHub Actions 自动同步全平台）
├── rules/
│   ├── Loon/               # [iOS / macOS / tvOS] Loon (.list)
│   ├── Surge/              # [iOS / macOS / tvOS] Surge (.list)
│   ├── Shadowrocket/       # [iOS / macOS] 小火箭 (.list)
│   ├── QuantumultX/        # [iOS / macOS] 圈X (.list，HOST-* 语法)
│   ├── Stash/              # [iOS / macOS / tvOS] Stash (.yaml)
│   ├── Egern/              # [iOS / macOS / tvOS] Egern (.yaml)
│   ├── Surfboard/          # [Android] Surfboard (.list)
│   ├── NekoBox/            # [Android / Windows] NekoBox / Throne / NekoRay (.json / .srs)
│   ├── Clash/              # [Windows / macOS / Android / iOS] Clash Verge / FlClash / CMFA / ClashX / ClashMi (.yaml)
│   ├── Mihomo/             # [Windows / macOS / Android / 路由器] Mihomo Party (Sparkle) / Clash.Meta / OpenClash (.yaml)
│   ├── SingBox/            # [iOS / Android / Windows / macOS] SFI / SFA / SFW / Karing / Hiddify / GUI.for.SingBox (.json / .srs)
│   └── V2Ray/              # [Windows / macOS / Android / iOS] v2rayN / v2rayNG / V2Box / Xray (.json)
└── scripts/
    └── build.py            # 格式转换脚本（支持自动清理旧文件、编译 .srs、更新 README）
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
| **sing-box (SFI) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **V2Box** | `rules/V2Ray/` | `.json` |

### Android
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surfboard** | `rules/Surfboard/` | `.list`（经典语法） |
| **Clash Meta for Android (CMFA) / FlClash / ClashMi** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **NekoBox for Android** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` / `.srs` |
| **sing-box (SFA) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **v2rayNG** | `rules/V2Ray/` | `.json` |

### Windows
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Clash Verge Rev / Clash Nyanpasu / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.json` / `.srs` |
| **GUI.for.SingBox / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **Throne / NekoRay** | `rules/NekoBox/` 或 `rules/SingBox/` | `.json` / `.srs` |

### macOS
| 客户端 | 推荐目录 | 规则格式 |
| :--- | :--- | :--- |
| **Surge for Mac / Loon / Stash / Egern** | 对应 `rules/Surge/`、`Loon/`、`Stash/`、`Egern/` | `.list` / `.yaml` |
| **Clash Verge Rev / ClashX Meta / FlClash** | `rules/Clash/` 或 `rules/Mihomo/` | `.yaml` |
| **Mihomo Party (Sparkle)** | `rules/Mihomo/` | `.yaml` |
| **sing-box (SFW) / Karing / Hiddify** | `rules/SingBox/` | `.json` / `.srs` |
| **v2rayN** | `rules/V2Ray/` 或 `rules/SingBox/` | `.json` / `.srs` |
