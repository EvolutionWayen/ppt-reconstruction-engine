# Visual Case Acquisition & Annotation｜视觉案例采集与标注协议

**目的**：把公开案例转化为可检索、可比较、可复现、可评测的设计知识。案例链接不是视觉样本；只有完成来源核验、页面级观察和结构化标注，才算进入可学习样本集。

## 1. 样本状态机

`DISCOVERED → SOURCE_VERIFIED → RIGHTS_CLASSIFIED → VISUAL_REVIEWED → ANNOTATED → QA_PASSED → ACTIVE`

异常状态：
- `BLOCKED_RIGHTS`：版权/许可不明确，允许保留链接，不允许本地存图。
- `SOURCE_UNAVAILABLE`：原始页面不可访问或内容已失效。
- `INSUFFICIENT_EVIDENCE`：只有项目介绍，没有足够的页面图像用于视觉分析。
- `REJECTED_DUPLICATE`：重复项目或重复页面。

禁止跳级：未进行页面视觉检查，不得将页面特征标为 OBSERVED；只有媒体报道或项目介绍时，只能记录 SOURCE_FACT / REPORTED，不得伪装成逐页观察。

## 2. 来源分级

| source_type | 定义 | 采集策略 |
|---|---|---|
| official | 创作者/设计机构官网作品页 | 优先作为项目事实来源；检查版权声明 |
| creator | 创作者本人账号、作品页、视频 | 优先用于风格研究；尊重平台和作者许可 |
| institution | 高校、政府、企业官方活动记录 | 证明活动/培训事实，不自动证明作品页面细节 |
| media | 正规媒体报道、访谈 | 作为背景和方法论证据，不代替原作 |
| repost | 转载/聚合页 | 回溯原作者；无法回溯时降低可信度 |
| public_file | 公开 PDF/演示文件 | 核验文件来源、授权和页面是否可访问 |

来源可靠性与视觉证据强度分开评级。官方项目页不意味着已经看过完整 PPT。

## 3. 版权与素材采集规则

- 默认 `link_only`：仅记录 URL、标题、作者、访问日期和研究笔记。
- `permission_required`：作品页面或图片明确声明版权，或许可范围不清；不得复制进仓库、训练集或对外素材包。
- `licensed`：必须记录许可名称、许可 URL、适用范围、署名要求、修改/再分发限制。
- `public_domain`：必须有可靠依据证明公有领域状态，不能仅凭“网上可见”判断。
- 用户上传的图片也不自动意味着拥有再分发权；仅在用户明确授权其用于该项目时按授权范围处理。
- 仅保存自制复现图、明确许可的素材、合法开放许可素材或作者书面授权素材。
- 每个本地素材必须有来源和许可文件；素材缺少许可记录时，CI/QA 应阻止其进入 ACTIVE 集合。

## 4. 页面级标注工作流

### Step A｜项目级元数据
记录作者/机构、项目名、行业、演示场景、年份、原始 URL、来源类型、访问日期、版权状态、是否能看到真实页面。

### Step B｜页面级拆分
逐张页面标注，不要用一条项目级描述代替所有页面。页面角色枚举：
- cover / agenda / section_divider / thesis / comparison
- process / timeline / framework / data / chart / table
- product_hero / feature_explainer / case_story / quote
- image_text / tutorial / summary / appendix / unknown

### Step C｜观察与推断分离
- OBSERVED：截图中可直接看见的事实，如标题在左上、主图占比大、三列布局。
- INFERRED：从多个观察推断的规则，如“主图承担情绪建立，标题负责观点锚定”。
- PROPOSED：引擎建议采用的规则，不得写成作者原话。
- UNKNOWN：无法判断的信息，例如字体名称、原始网格尺寸、动画时间轴。

### Step D｜视觉变量
至少检查：
1. composition：构图与重心
2. grid：列数、边距、对齐基线
3. hierarchy：标题/正文/注释层级
4. typography：字体类别、字重、字号关系、行距
5. color：背景、主色、强调色、对比关系
6. imagery：图片类型、裁切、主体位置、图文关系
7. shape_line：几何形状、线条、描边、圆角
8. depth_effect：阴影、渐变、透明度、3D/景深
9. density_whitespace：信息密度与留白
10. rhythm：页面在整套叙事中的节奏
11. data_encoding：数据图形和语义匹配
12. motion：只有视频/动画可观察时记录；静态图不得推断动画

### Step E｜参数化
可量化的尺寸尽量归一化到画布宽高百分比；颜色使用 HEX；字体名称不确定时只标记类别，不猜字体；置信度使用 high / medium / low。

## 5. QA 准入门槛

进入 ACTIVE 至少满足：
- source_url 可打开，source_type 和 accessed_at 已记录。
- rights_status 已分类；若有本地文件，许可记录齐全。
- 至少一张页面有页面角色和页面级标注。
- OBSERVED 与 INFERRED 分栏，不混写。
- 至少 8 个视觉维度已检查；不适用项明确写 N/A。
- 每条关键观察带 evidence_locator（页码、截图 ID、视频时间戳或页面区域）。
- 推断规则带置信度与依据。
- 重复样本检查完成。
- 复现任务使用原创内容与资产。

只有项目介绍、无可见页面的案例可进入 SOURCE_INDEX，不可进入 VISUAL_ACTIVE。

## 6. 风格参数提炼

单个页面只能提供局部线索。风格级规则应由多个页面/多个项目交叉验证：
- 单页观察：只能形成候选 token。
- 同项目 3–5 页：可以形成项目内一致性假设。
- 同作者/机构多个项目：可以形成风格倾向。
- 跨项目且跨页面角色复现：才可升级为稳定策略。
- 不同来源冲突时，保留例外，不强行平均成统一模板。

## 7. 页面复现任务

每个 ACTIVE 案例至少生成一个 reproduction brief：
- 原始案例研究目标（抽象方法）
- 全新内容与业务场景
- 禁止复用的专有资产
- 必须复现的抽象变量
- 可自由变化的变量
- 输出格式与页面尺寸
- 评价维度：信息表达、层级、构图、风格一致性、技术质量、可编辑性

## 8. 文件组织约定

```text
assets/cases/
  <case_id>/
    README.md              # case metadata + research notes
    LICENSE.md             # permission/license evidence
    source/                # only permitted source assets
    annotations/
      page-001.json
      page-002.json
    reproductions/
      brief.md
      output.pptx
      render/
```

没有授权的案例只保留在 registry 和 catalog 中，不创建 source/ 截图文件夹。

## 9. 当前仓库状态说明

当前已有案例主要是 SOURCE_INDEX 和分析入口。新增本协议后，不代表已有所有案例都完成逐页截图检查。逐页标注、许可确认、复现 PPTX 和渲染评测，必须在完成后分别更新状态，不得提前宣称已完成。
