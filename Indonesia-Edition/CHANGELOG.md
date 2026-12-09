# Changelog

## Unreleased · Human photorealism default · 2026-12-09

- Added a reusable human-photography standard for Indonesia Edition image generation: natural skin texture, believable facial proportions, realistic hair strands, authentic poses, coherent camera/lighting and restrained commercial retouching.
- Set a hard default: human characters must be photorealistic; anime, manga, cartoon, illustrated, cel-shaded, chibi, doll-like and CGI human characters are prohibited unless the user explicitly requests that style in the prompt for the current asset.
- Clarified that an anime/cartoon reference image or historical project context does not count as permission, and that an explicit exception applies only to the requested asset.
- Updated the 04 Product Image Agent Skill, README, system prompt and prompt generator; added a shared reference and the Indonesia Edition-wide visual guardrail.

## Unreleased · Shampoo 9-image framework · 2026-12-06

- Added a reusable shampoo-specific nine-image main-gallery playbook for Indonesia: product/brand hero, oil-control problem/solution, verified three-layer formula mechanism, ingredient value, fragrance experience, brand/formula/R&D story, texture/foam, usage and target-user lifestyle.
- Added evidence gates for formula technology, INCI/ingredients, fragrance notes, R&D provenance and cosmetic efficacy claims.
- Required independent visual subjects and distinct compositions; the product bottle and all SKU sizes are not forced into every image.
- Preserved the generic 1–9 framework for non-shampoo products and kept the shampoo sequence as a category-specific route.
- Based the bibi reference notes on the supplied visual set without treating artwork text as verified product evidence.


## 0.5.1 · Complete Indonesia Edition import · 2026-12-04

- Integrated the complete seven-agent prompts, Skills, templates, scripts, references and synthetic fixtures into the independently maintained Indonesia Edition.
- Preserved Brazil-only examples, platform reference cards and image test assets under `Legacy/Brazil/`.
- Kept account-specific fee inputs explicit; this release is not approved for production fee calculations until seller-account values are verified.


## 0.5.0 · Indonesia Edition · 2026-12-04

- Set the active marketplace scope to Shopee Indonesia (`shopee_id`) and TikTok Shop Indonesia (`tiktok_shop_id`).
- Set buyer-facing default to Bahasa Indonesia and currency/number locale to IDR / `id-ID`.
- Added shared locale-aware IDR number parsing and Indonesia export aliases.
- Disabled silent revenue imputation unless `--estimate-revenue` is explicitly passed.
- Replaced Brazil fee presets with account/category-specific Indonesia inputs; Shopee order fee is represented as Rp 1,250 per completed transaction and category commission remains user-supplied.
- Added TikTok Creator/Affiliate Commission as a separate input and required missing platform fee/tax inputs.
- Replaced Brazil title/image/video thresholds with configurable values that must be verified in Seller Center.
- Archived original Brazil examples, test images and platform reference cards under `Legacy/Brazil/`.
- Added Indonesian synthetic test fixtures and regression tests (synthetic data is not market evidence).

---

## Previous releases · Pre-Indonesia Edition

以下为迁移前的历史记录；其中巴西市场费率、平台规则和示例仅保留作版本溯源。

---

## [v0.3] — 2026-10-13

补齐 **分析簇（前置链路）**：01 市场分析、02 产品策略。**7 个 Agent 模块全部完成。**

本次还落地了三项此前标记为"待确认"的决策，并新增差异登记文档。

### 决策确认

| # | 事项 | 结论 |
|---|---|---|
| 1 | **Agent 编号重排** | ✅ **接受**。按工作簇：`01-02` 分析簇 → `03-04-05` 创意簇 → `06-07` 运营簇 |
| 2 | **SOP 的「9 图生成逻辑」原始清单** | ✅ **采用本仓库推导的 9 图框架**，不再等待原文。推导逻辑（三步）已写入 [`04 README`](./Agents/04_Product_Image_Agent/README.md) 第二节 |
| 3 | **SOP 灰产部分是否留附录** | ✅ **留，但做成"登记表"而非"操作指南"**。见下方新增文档 |

### 新增文档

#### `docs/05_SOP_Gap_Register.md` — SOP 差异登记表

登记原始 SOP 中未实现的内容：**原始提及了什么 → 为什么未实现 → 是否有合规替代 → 替代落在哪**。

- 覆盖 10 项，分三类：数据与评价类 / 内容与参数类 / 运营节奏类
- 另列出本仓库做的 **7 处"加法"**（SOP 没有、我们补的）
- 同时给出使用者的自查方法（三个问题判断某个动作是否该做）

> ⚠️ **安全设计决策**：本文档只登记到"**结论层级**"，**不复述操作细节**。
> 原因：开源仓库含违规操作指引会被平台风控识别，也会让使用者连带受损。**登记的目的是透明，不是传播。**

### 新增模块

#### `Agents/01_Market_Research_Agent`

⚠️ **这个模块和前面五个不一样：它带脚本。**

之前的判断是"01 的瓶颈在数据获取，不在 Prompt"。既然认了这个判断，就把脚本一起做了——否则只是把坑留给了使用者。

| 文件 | 内容 |
|---|---|
| `Agents/01_Market_Research_Agent/scripts/shaduola_parser.py` | 采集并标准化竞品数据 |
| `Agents/01_Market_Research_Agent/scripts/market_metrics.py` | 计算市场指标 |
| `Agents/01_Market_Research_Agent/templates/market_research_output.md` | 市场报告输出模板 |

### 新增设计机制

| 机制 | 说明 |
|---|---|
| **模块间通信契约** | 03 → 04/05 通过 `product_brief` 传递结构化字段，防止信息损耗 |
| **阻塞字段** | `core_selling_point` / `forbidden_words` 等为空时，下游模块必须报错，不得推测 |
| **中文/母语分离** | 买家可见文本用目标市场母语，内部备注用中文，Prompt 强制区分 |
| **参数唯一来源** | 所有输出中的数值必须溯源到 `spec_table`，否则删除并记录 `[PARAM_DROPPED]` |
| **强制输出合规扫描区块** | 无命中时也必须写"无命中"，以确认扫描确实执行 |
| **负面 Prompt 作为合规工具** | 不防水产品的场景图负面词必含 `rain, water, swimming pool` |

### 合规处理

原始 SOP 中以下内容**未搬运、未实现**，并给出合规替代：

| SOP 原始表述 | 处理 |
|---|---|
| 刷单 / 测评 / 建虚假 SKU 规避风控 | ❌ 移除 → 真实低价促销 + 非公开优惠券 + 官方邀评 |
| 组织给竞品上差评 | ❌ 移除 → 竞品差评归因 → 己方防御性说明 |
| "可控范围内虚假宣传" | ❌ 移除 → 卖点真实化映射表 |
| 优惠券诱导评价 / 改图片 MD5 | ❌ 移除 → 官方邀评通道 |
| 参数虚标后解释为"说明书打包错了" | ❌ 移除 → 参数三处一致性校验 |

详见 [`docs/03_Compliance_Guard.md`](./docs/03_Compliance_Guard.md)。

### 已知问题

| # | 问题 | 状态 |
|---|---|---|
| 1 | SOP 的「9 张电商图片生成逻辑」具体清单在 PDF 中为图片形式，文本提取未能还原；当前 9 图框架为基于详情页结构的**推导版** | 待 SOP 作者补充后校准 |
| 2 | SOP 原文写详情页"8 个部分"但只列出 7 项 | 本仓库按 7 段执行，待确认 |
| 3 | 平台字数 / 字段规则为编写时公开规则，可能滞后 | 已在多处标注"发布前复核" |
| 4 | `Examples/02_Thermal_Bag` 中同时改动了主图与标题，无法归因 | 已在案例内明确标注为方法论瑕疵并给出分步方案 |

---

## 待发布

### v0.2（计划）

- `06 Advertising Optimization Agent`：四类漏斗诊断 + 基准线校验 + 预算节律
- `07 Review Analysis Agent`：评论归因 + 误解型差评识别 → 详情页修补建议

### v0.3（计划）

- `01 Market Research Agent`：需先解决数据获取（解析脚本 + 指标计算）
- `02 Product Strategy Agent`：依赖 01

详见 [`ROADMAP.md`](./ROADMAP.md)。
