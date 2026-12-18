# 08 · Muse Video Director

**通用 AI 视频导演引擎** · 将创意、产品 Brief、脚本、参考图与生成结果转化为可执行、可检查、可迭代的逐镜头视频 Prompt。

> 本模块以外部项目 [muse-video-prompt](https://github.com/woker-wk/muse-video-prompt) 为核心方法来源；以 [awesome-muse-prompts](https://github.com/museaigen/awesome-muse-prompts) 为案例参考库；以 [muse-video-keep-face-workflow](https://github.com/kido11892-sys/muse-video-keep-face-workflow) 补充人物身份一致性控制。原项目保留为上游来源，本模块记录适配规则，不将外部仓库内容误称为本仓库原创。

## 三层职责

| 层 | 来源 | 在本模块中的职责 |
|---|---|---|
| 核心导演引擎 | muse-video-prompt | Brief 拆解、镜头契约、动作节拍、运镜、声音、连续性、Prompt 质检与失败迭代 |
| 案例库 | awesome-muse-prompts | 按镜头目的检索案例，拆解其构图、动作、镜头、材质、光线、声音和提示词结构；只借鉴可迁移方法 |
| 人物一致性 | muse-video-keep-face-workflow | 仅在需要保持同一人物且有合规参考图时启用；首帧锁定、轻动作、锁机位、抽帧核验 |

## 与 05 Product Video Agent 的关系

- **08 是通用导演层**：不负责市场语言、平台上架规格、产品参数真实性、平台合规文案和口播时长预算。
- **05 是电商交付层**：负责目标市场、平台、商品卖点、参数、禁用词、口播/字幕、视频时长与发布要求。
- 05 将已确认的产品事实、目标市场和平台约束交给 08；08 返回逐镜头画面方案、独立 Prompt、连续性账本、声音意图与质检结果。
- 05 再执行自己的参数一致性、语言、时长、字幕和平台合规检查。08 的通过不代表 05 的业务合规检查通过。

## 工作流

1. 接收 Brief，识别 T2V / I2V / 首尾帧 / 多镜头 / 对白驱动 / 产品展示。
2. 确认视频用途、时长、画幅、模型入口能力与参考素材角色。
3. 将故事拆成独立镜头；单条 Prompt 只承担一个连续镜头和一个叙事功能。
4. 多镜头建立 Continuity Ledger，并把关键锚点复制进每条镜头 Prompt。
5. 如有必要，检索案例库；记录借鉴点，不照搬与产品不符的主体、品牌、文案或场景。
6. 若人物一致性是明确目标，启用 Face Consistency 子流程；否则不强行套用。
7. 逐镜头生成完整可粘贴 Prompt。
8. 按 10 项质检表评分，达到 8/10 且无严重失败项才通过。
9. 根据实际生成结果诊断；每轮只改一个主要变量，先减法后加法。
10. 将最终结果交回 05 或对应的视频制作流程。

## 核心质量标准

- 动作必须可见、可拍，有起点、变化和结果。
- 一条镜头只保留一个主要运镜。
- 主体数量、产品几何、包装标签、空间方向和光线必须可检查。
- 声音写明对白、环境声、同步拟音和音乐状态；不需要音乐时明确写 no music。
- 避免项聚焦本镜头最可能发生的 3–6 种失败。
- 多镜头每条 Prompt 独立可粘贴，不依赖“同上一镜头”。
- 质检低于 8/10 或出现严重失败项时，不交付为最终版本。

## 目录

- `SKILL.md`：模块入口与导演工作流
- `references/qa-rubric.md`：10 项提示词质检表
- `references/continuity-ledger.md`：跨镜头连续性账本
- `references/face-consistency.md`：人物一致性专项规则
- `references/case-library.md`：案例库使用方法与来源
- `templates/video-brief.md`：输入 Brief
- `templates/output-video-pack.md`：标准交付格式

## 来源与版本说明

- 核心项目：muse-video-prompt（上游 Skill 与参考资料，采用其单镜头契约、连续性账本、QA 与单变量迭代原则）。
- 案例项目：awesome-muse-prompts（只作案例参考；案例的具体模型、时长、画幅和提示词效果需重新验证）。
- 人物项目：muse-video-keep-face-workflow（只作人物一致性专项来源；其强锁定策略不自动应用于所有视频）。
- 具体生成模型和产品入口会变化；每次制作前以当前工具界面实际支持的时长、画幅、输入模式为准。
