# 11 · 高定 PPT 全链路设计逻辑与可量化工程体系（v2）

> **定位**：本仓高定 PPT 编辑台的**最高设计逻辑总纲与可量化工程规范**（在 [10 · 分层设计与重构工程体系（v1）](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/docs/10-%E9%AB%98%E5%AE%9APPT%E5%88%86%E5%B1%82%E8%AE%BE%E8%AE%A1%E4%B8%8E%E9%87%8D%E6%9E%84%E5%B7%A5%E7%A8%8B%E4%BD%93%E7%B3%BB_20261206-2126.md) 保留存档基础上全面升级）。  
> **升级动因**：忠利集团英文双案例（[Case 1](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/02-do/generali-cases_20261206-2139/Generali_Group_Corporate_Intro_Case1_20261206-2139.pptx) / [Case 2](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/02-do/generali-cases_20261206-2139/Generali_Group_Recomposition_StressTest_Case2_20261206-2139.pptx)）虽已跑通 0 P0 与 OOXML 分层，但仍暴露出**全英文未适配中文、高信息密度缺失、缺乏真实品牌主体视觉拆解、前置信息提取/逻辑梳理未成体系、规范尚停留在 Markdown** 五大短板；本版同时融合公开 Pitch 标杆真机实测（`wow-clients-at-every-step-byyhbz` 8 页）与仓库 Schema 审计结论，直接升级为**四阶段前置逻辑 × 三维空间层次 × 三档中文密度 × 机器可执行 JSON 技术合同**。

---

## 0. 核心升级结论与仓库现状诊断

### 0.1 仓库现有量化底座的 4 个真实断层

通过核查仓库当前源码与 Schema（不凭猜测），现有工程虽然在可编辑性与结构校验上打下了 `1,624 passed` 基础，但存在以下 4 个明确断层导致无法自动产出"超越 Pitch 10× 的中文高定报告"：

1. **信息密度意图是"假门控"**：[`page-intent.schema.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/page-intent.schema.json#L61-L70) 中 `density_target`（`low / medium / high`）已明确标注"全库没有任何读取方，不驱动任何判定"；导致中文高密报告无字数、块数、三明治结构和留白下限约束。
2. **逻辑关系与原生图表覆盖缺口过大**：[`relation-vocab.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/relation-vocab.json) 定义了 17 类逻辑关系（16 类关系 + `single_focus`），但在 [`expression-matrix.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/expression-matrix.json) 与 [`relation_layout.py`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/layouts/relation_layout.py) 中，仅有 `8` 类达到 `exact`、`1` 类 `partial`（`swimlane_handoff`），多达 **`8` 类为 `none`**（汇聚、分流、循环飞轮、依赖网络、层级架构、反馈闭环、现状到目标、价值链）；[`expression-vocab.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/expression-vocab.json) 中 27 种表现形式有 **17 种标记 `supported: false`**（含 `8` 种图表与 `9` 种图示）。
3. **风格包缺少物理光影与空间材质 Token**：[`style-pack.schema.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/style-pack.schema.json#L5) 已证实 143 套风格包实为"143 套配色 + 1 套版式参数"，且缺少前/中/后景层次、缩比阴影、顶光描边、圆角分级与图文溶图规则。
4. **审片口径未覆盖中文高密与主体视觉真实性**：[`taste.py`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/review/checkers/taste.py#L4-L27) 是基于英文 Pitch 阈值映射的代理指标，尚无"空槽数 = 0"、"中文高密三明治完整性"、"真实主体地标/实物拆解绑定"等机器门禁。

### 0.2 v2 总体设计公式（前期逻辑 × 立体景深 × 可量化工艺）

```
超越 Pitch 10× 的高定 PPT 系统（v2）
= 前置四阶段认知工程（内容取舍 -> 17类逻辑路由 -> 零空槽槽位自适应 -> 真实主体锚定）
× 三维空间叠层语法（后景Z0天幕 / 中景Z1-Z2质感舞台 / 前景Z3-Z4破框浮出与高对比结论）
× 场景密度双轨引擎（L1演讲冲击 / L2商务标准 / L3麦肯锡式中文高信息密度三明治）
× 机器可量化规范合同（studio/specs/*.json + 10项自动化视觉/工艺门禁 + 实践论闭环）
```

---

## 1. Pitch 标杆真机实测拆解（`wow-clients-at-every-step-byyhbz` 8 页剖析）

为避免停留在抽象理论，本轮通过 Orca 内嵌浏览器打开 Wayen 指定的公开链接 `https://pitch.com/v/wow-clients-at-every-step-byyhbz`，抓取全部 8 页实机渲染截图与 `1920×1080` 原生画布 CSS 样式遥测数据，已永久归档至本仓库标杆样本库：

- 实测截图集：[slide_01.png](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_01.png) ～ [slide_08.png](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_08.png)
- 精确遥测 JSON：[telemetry.json](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/telemetry.json)

### 1.1 为什么 Pitch 这套作品看着"极精致、有空气感"（CSS → DrawingML 定量破译）

| 视觉细节维度 | Pitch 实机 CSS 实测值（`@1920×1080`） | 换算到 PPT `960×540pt` / OOXML 参数（`1px = 0.5pt = 6350 EMU`） | 背后美学原理 |
|---|---|---|---|
| **悬空阴影 (`outer-image-wrapper`)** | S04/05/07/08 一致使用 `filter: drop-shadow(rgba(0,0,0,0.2) 4px 8px 12px)`；外围卡片 `box-shadow: none` | `dist=56800`（4.47pt）、`dir=3806000`（63.4° 偏右下顶光）、`blurRad=152400`（12pt 羽化）、`alpha=20000`（20%） | 阴影只打在真实前景图卡/产品样机轮廓上，不加多余外灰框，避免"边框+阴影双层脏噪" |
| **克制圆角阶梯** | 小图卡/视频窗 **`5px`**（S07/S08）、中浮出主卡 **`10px`**（S04）、大 Bento / 背景遮罩 **`20px`**（S07） | 微卡片 `2.5pt`（`adj 1500–2829`）、标准卡 `5.0pt`（`2830–5000`）、Bento `10.0pt`（`5000–8038`）；严禁 Office 默认钝圆角 `16667` | 圆角随卡片物理尺寸等比缩放，越小越利落，越大越柔和 |
| **冷灰微底衬白卡** | 内页背景全用 **`#F6F6F9`** 极浅冷灰，而非 `#FFFFFF`；Bento 区块用 **`#EAEBEF`** + 纯白前景卡 | 画布底 `#F6F6F9`、次级块 `#EAEBEF`、前景交互层 `#FFFFFF` | 无需画深色边框即可靠 3%–5% 明度差让白色前景自动"浮起来" |
| **智能让位发丝轨** | 顶部 `y=100px`、底部 `y=1008px`，高度 `2px`、`opacity=0.3`；S03/06/08 遇到右侧图片舞台时截断为 `w=978px` | 顶部 `y=50pt`、底部 `y=504pt`、`1pt` 线宽、`alpha=30000`；遇局部舞台主动收口不贯穿穿过主视觉 | 全页建立出版物编辑框秩序，同时给视觉舞台留出干净呼吸口 |
| **极端字阶与疏密行距** | `Lexend Bold`: `240px`（封面）/ `72px`（页标题）/ `32px`（卡片副题）；`Poppins Light/Regular`: `24px`（正文）/ `20px`（页眉脚）。标题行距 `79.2/72 = 1.10`，正文行距 **`43.2/24 = 1.80`** | 标题紧密紧凑（`1.05–1.15`）如雕塑，正文极度宽松（中文建议 `1.35–1.55`），每段最多 2–3 处关键词局部加粗（S03/04/07） | 用行距反差和字重对比建立"扫视锚点"，减少读者认知摩擦 |
| **图片裁切、遮罩与渐变文字** | `image-color-mask` 矢量遮罩着色 + `background-clip: text` 纵向透明度渐变（S01 `"every client"` 顶部实白→底部 25% 透明白）；S07 底图刻意超画布大尺幅出血（`3556×1896` 裁入 `20px` Bento 框） | 对应我方 `a:gradFill` 渐变溶图、[`studio/geometry`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/geometry/__init__.py) `custgeom` 矢量化透视与高裁切焦点大图 | 让文字、图形、摄影共享同一光照方向与空气层 |

### 1.2 从 Pitch 8 页提炼的 5 种"前 / 中 / 后景图文协同空间原型"（`P1–P5`）

1. **`P1` 破框跨界左右分栏（S03）[slide_03](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_03.png)**：后景 Z0 是 `#F6F6F9` 配半幅让位发丝轨，右半中景 Z1 压入 recessed 紫色 3D 背景舞台，前景 Z3 白色界面样机向左**突破舞台内边缘约 8%**，制造前后景交错纵深。
2. **`P2` 横幅舞台向上破框矗立（S04）[slide_04](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_04.png)**：中景横向彩条只占上部 `y=11%–55%`，前景白色 `10px` 圆角主卡从 `y=1.8%` 向上破顶、底部精准坐落在中线分隔线，下区按 `30% 大标题 + 65% 说明` 严格锁边对齐。
3. **`P3` 无外框纯阴影悬浮三联（S05）[slide_05](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_05.png)**：并列 3 组产品展示**绝不用 3 个灰框套死**，而是直接让 3 张样机图凭 `pitch_soft_float` 悬浮在 `#F6F6F9` 之上，下方紧跟紫色小标题 + 轻体说明。
4. **`P4` 叠层渐变 × 放大局部浮出拆解（S06）[slide_06](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_06.png)**：**与 Wayen 提到的"摩托车减震实景拆解"在工程原理上完全同构！** 左侧后景舞台之上叠放半透卡片层，主窗体向下渐隐融合，其中一条关键功能条（`Allow duplication`）**放大至 ~1.15× 并施加深 4 倍的高层浮雕阴影向右侧破框弹出**，强力聚焦核心机制。
5. **`P5` 不对称 Bento 栅格嵌套景深（S07/S08）[slide_07](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_07.png) / [slide_08](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_08.png)**：S07 在 `4×2` 非对称 Bento 中用 1 块纯品牌紫白字砖块强锁定第一眼焦点，右侧长卡内再嵌套小紫色块 + 悬浮带阴影数据窗口；S08 右侧三层紫色背景带托起 3 组倾斜/缩略图卡。

### 1.3 Pitch 这套官方样稿自身也暴露的 2 处硬伤与我方"10× 超越路径"

不盲从任何大厂模板：实测截图清楚证明了 Pitch 这份官方 deck 本身有 2 处可读性事故和 3 项场景局限：

- **Pitch 实测硬伤 1（S01 对比度极低）[slide_01](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_01.png)**：亮紫渐变背景直接放深灰小字副标题与页脚 `rgb(84,84,100)`，对比度严重不足，阅读吃力。
- **Pitch 实测硬伤 2（S02 白字配极浅灰底几乎消失）[slide_02](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/slide_02.png)**：`rgb(255,255,255)` 标题与正文直接叠在 `#F6F6F9` 上（原渐变深紫背景失效/缺失），肉眼几乎看不清字！**这反向印证了我方 `polarity_lock + WCAG ≥ 4.5:1` 自动化对比度门禁的决定性价值。**
- **Pitch 3 大局限 vs 我方 10× 超越点**：
  1. **只服务欧美低密度展示，缺中文高密度报告体系** → 我方补齐 `L3` 中文高密咨询三明治引擎（180–350 字 + 复合数据与图示，严守最小 `12pt` 与 `18%–28%` 有序留白）；
  2. **缺前置内容逻辑链，AI 常强塞模板留空位** → 我方内置四阶段前置流水线与 `logic_visual_matrix.json`，**严格零空槽、零重复句**；
  3. **缺原生数据引擎与主体实证解剖** → 我方输出 **100% 原生可编辑 `.xlsx` 图表 + `studio/geometry` 矢量布尔镂空 + 真实地标/实物 P4 局部拆解标注**。

---

## 2. 四阶段前置设计工程流水线（"前期逻辑比美化重要 100 倍"）

面向任何商业命题或长文档，**严禁一上来就挑模板画框**。必须严格按 Stage 1 → Stage 4 依次穿透，前 3 阶段均沉淀为结构化 JSON 中间件，经检验合格后才进入 Stage 4 渲染：

### Stage 1 · 信息提取与取舍（Content Architect）

吸收 **Barbara Minto 金字塔原理（SCQA + 结论先行 + MECE）** 与国内实战派"三层剥离法"：

1. **三阶受众裁决（留什么、砍什么）**：
   - **L1 核心断言层（进 Action Title + Hero 数字）**：本页唯一必须让高管 3 秒记住的判断句（禁止"公司简介/财务情况"类名词标题），例如 `"2025 总保费稳增至 981 亿欧元，产险综合成本率优化 1.4 个百分点驱动净利跃升 14.5%"`。
   - **L2 结构支撑层（进页面主视觉与组块）**：2–5 组相互独立、完全穷尽（MECE）的数据指标、因果抓手或机构/产品实体；每条正文提炼为 **"≤8 字加粗前置短语 + 量化事实（≤3 行）"**，严格绑定真实台账数字。
   - **L3 口播备注层（踢出页面进 Speaker Notes）**：过渡寒暄、背景赘述、重复修饰语一律移入演说备注或删减；**严禁出现忠利 Case 中已发现的副标题/正文/底栏同一句复读，也不允许结尾出现"plan."式单字孤尾。**

### Stage 2 · 逻辑关系分类与零空槽路由（Logic Classifier）

先判定页面内在逻辑关系（强制映射至 [`relation-vocab.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/relation-vocab.json) 的 17 类受控词表），再查 [`logic_visual_matrix.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/specs/logic_visual_matrix.json) 决定视觉载体，彻底杜绝"照搬现成图示导致中间空框、缺字或乱用圆角矩形"：

1. **数量驱动图示，严禁图示绑架数量**：若 Stage 1 提取了 `3` 个业务支柱，版面就只能生成 `3` 个实体；绝不为了套 4 椭圆或 6 节点模板而强留空位或凑废话（`empty_slot_tolerance = 0`）。
2. **补齐仓库 8 类 `none` + 1 类 `partial` 关系与 8 类原生图表**：`logic_visual_matrix.json` 已逐行把 17 类关系映射到 Wave A `studio/composer/` 原生拓扑算子与 `.xlsx` 图表组合（例如：`flywheel_loop` 调用 `ring_layout` 动态生成 N 环 + 切向驱动弧；`gap_bridge` 生成阶梯增量化柱图；`value_chain` 生成 Porter 顶部支撑横梁 + N 节 Chevron 箭头；`converging_forces / diverging_paths` 生成向心汇流/扇形分流拓扑）。

### Stage 3 · 三维空间层次 × 中文三档信息密度 × 真实主体视觉协议

在确定内容与逻辑后、美化着色前，先行排布 **"前 / 中 / 后景三维空间关系"** 与 **"中文信息密度档位"**，并锁死 **主体真实视觉证据**：

1. **中文场景三档密度工程标准（落地至 [`density_profiles.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/specs/density_profiles.json)）**：

| 密度档位 | 对应 `density_target` | 单页中文字数 | 目标留白率 | 视觉组块数 / 最小字号 | 典型版面与节奏定位 |
|---|---|---|---|---|---|
| **L1 演讲冲击型** | `low` | `12–65 字` | `45%–68%` | `≤2 组块` / `正文 16–24pt` | 封面、章节转折、核心数字宣言、实景大图页 |
| **L2 商务汇报型** | `medium` | `75–170 字` | `30%–45%` | `2–4 组块` / `正文 13–16pt` | Pitch `P1–P5` 空间原型、3 栏产品浮雕、P4 实物/架构局部拆解页 |
| **L3 中文高密咨询报告型** | `high` | **`180–360 字`** | **`18%–30%`** | `3–5 MECE 组块` / **`硬下限 ≥12pt`** | 麦肯锡/BCG **三明治结构 (`P6`)**：顶 Action Title → 中复合内容区（**必须包含原生图表 / 三线表 / 逻辑拓扑 / 实景标注至少 1 项**，禁全屏纯文字砖）→ 底量化 Takeaway 与真实来源行 |

   - **节奏熔断律**：整本 Deck 绝不连续超过 `2` 页 `L3` 高密页，必须由 `L1` 或 `L2` 视觉锚点页调节呼吸；相同空间原型不连续超过 `2` 页。
   - **禁止缩字号硬塞**：出现溢出时，强制按 `精简文案 → 拓宽网格 → 升级版式/升密分栏 → 拆分两页` 顺序处置，禁止调小字号至 `<12pt`。

2. **主体真实视觉铁律（Authentic Subject Visual Gate）**：
   - **严禁泛用万能素材**：封面、概览和实证页禁止随意抓一张普通写字楼/阶梯/握手充数。必须检索或生成**与目标主体强绑定的地标、图腾、官网实景或实物结构解剖**，并用 `P4 叠层局部浮出标注` 做深度拆解。
   - **以中文《忠利集团》为例的主体视觉清单（已核实真实素材指向）**：
     - 品牌图腾：**威尼斯圣马可飞狮（Winged Lion of Saint Mark）** 与红盾基因；
     - 总部与地标：**扎哈·哈迪德设计 170 米米兰 CityLife 忠利大厦（Torre Generali / "Lo Storto"）**、**威尼斯圣马可广场旧行政官邸（Procuratie Vecchie / 人类安全网基金会全球总部）**、**的里雅斯特历史总部**；
     - 实景拆解与中国本地业务：**"全球总部+中国双擎"建筑与业务解剖图（P4 浮出拆解 `2002 中意人寿 × 2007→控股强化 中意财险`）**，将抽象的集团履历变成可看、可拆、有证据支撑的实证视觉。

### Stage 4 · 可量化美化、DrawingML 三铁律与 Pitch 级原地重构

最后一步才将前三阶段的逻辑骨架注入材质、光影与品牌基因：

1. **三平面分层渲染规则**：背景层（`#F6F6F9` 浅灰底或深靛渐变底 + 让位发丝轨）→ 中景舞台层（Recessed 图文舞台、[`studio/geometry`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/geometry/__init__.py) 原生布尔镂空或 `P4` 渐隐融合卡）→ 前景聚焦层（`pitch_soft_float` / `hero_diffused_float` 悬浮实证、高光单柱原生图表、强对比 Action Title）。
2. **忠利双案例实测锁定的 3 条 OOXML 工程硬铁律（已写入 `craft_tokens.json`）**：
   - **铁律 1 清理默认幽灵阴影**：使用 `flat_diagram` 时必须显式置 `<p:style><a:effectRef idx="0">` + `<a:effectLst/>`，剥除 `python-pptx` 自动注入的 `effectRef idx="2"` 脏影；
   - **铁律 2 严格 `<p:spPr>` 子元素顺序**：必须严守 `a:xfrm → a:prstGeom/custGeom → Fill → a:ln → a:effectLst`，否则透明叠层会被编辑器静默丢弃；
   - **铁律 3 原生图表数据标签与着色链**：`<c:dLbls>` 必须写在每条 `<c:ser>` 内部且先于 `<c:cat>`；多柱同系列高光聚焦必须置 `<c:varyColors val="0"/>` + `</c:tx>` 后的 `<c:spPr>` + 逐点 `<c:dPt>`。
3. **七维 `TemplateDNA` 与 `BrandConstraint` 5 大原地重构算子**：沿用并强化 [v1 规范 §3](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/docs/10-%E9%AB%98%E5%AE%9APPT%E5%88%86%E5%B1%82%E8%AE%BE%E8%AE%A1%E4%B8%8E%E9%87%8D%E6%9E%84%E5%B7%A5%E7%A8%8B%E4%BD%93%E7%B3%BB_20261206-2126.md#L120-L155)，并在同一份品牌约束（极性/色盘/圆角/阴影/字体）下用 [`studio/layout_ops/`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/layout_ops/__init__.py) 完成 `slot_prune`（删空槽）、`item_count_reflow`（N 项重构）与 `layout_remix`（Bento ↔ 左右破框 ↔ 三明治跨原型变阵）。

---

## 3. 从 `.md` 到机器可量化规范体系（可执行技术合同）

**只有可衡量、可被脚本校验的标准，才能保证每次生成的质量下限稳定。** 本轮已同步将核心审美与工程规律沉淀为 **3 份机器可读 JSON 技术合同**（位于 `studio/specs/`），并将驱动下一阶段 `studio/composer/` 与自动化校验脚本：

### 3.1 已落盘的三大机器规范文件

| 规范文件 | 版本与职责 | 核心量化字段示例 | 对接仓库既有组件 |
|---|---|---|---|
| **[craft_tokens.json](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/specs/craft_tokens.json)** | `craft-tokens-v1` · 物理光影、圆角、对比度与空间原型合同 | `pitch_soft_float` (`dist=56800, dir=3806000, blurRad=152400, alpha=20000`)、`hero_diffused_float` (`sx/sy=80000–92000`)、圆角 `2.5/5.0/10.0pt`、`#F6F6F9` 底与 `P1–P6` 三平面规范、3 条 OOXML 硬铁律 | [`design_ir_builder.py`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/compile/design_ir_builder.py)（单一真源 `TYPE_SCALE`）及 4 个 [`design_systems/contracts`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/design_systems/contracts/editorial_boardroom.json) |
| **[density_profiles.json](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/specs/density_profiles.json)** | `density-profiles-v1` · 中文 L1/L2/L3 密度预算与防空洞门禁 | L3 高密 `180–360 字` / `18%–30% 留白` / `≥12pt` / 三明治必需结构、`empty_slot_tolerance=0`、`max_consecutive_l3=2`、`subject_authentic_visual_gate=true` | 激活 [`page-intent.schema.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/page-intent.schema.json) 中原悬空的 `density_target` |
| **[logic_visual_matrix.json](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/specs/logic_visual_matrix.json)** | `logic-visual-matrix-v1` · 17 类逻辑全量按密度路由矩阵 | 17/17 词表对齐；逐行定义 `L1 / L2 / L3` 视觉载具、`native_chart_pairings`、Wave A `target_composer_operator` 与 `anti_patterns` | 100% 对齐 [`relation-vocab.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/relation-vocab.json)、[`expression-matrix.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/expression-matrix.json) 与 [`relation-group-rules.json`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/schemas/relation-group-rules.json) |

### 3.2 `studio/composer/` 全链路架构与 10 项机器验收门禁

```mermaid
flowchart LR
  S1["Stage 1: content_architect (内容提取/三层剥离/台账绑定)"] --> S2["Stage 2: logic_classifier (17类关系判定 + 零空槽N检查)"]
  S2 --> S3["Stage 3: spatial_planner (L1/L2/L3密度 × P1-P6三平面 × 主体视觉锚)"]
  S3 --> S4["Stage 4: layered_builder + ooxml_effects (DrawingML光影/布尔镂空/原生图表)"]
  S4 --> V["quant_validator (10项机器定量门禁 + 既有14审查器)"]
  V -->|"任一P0失败 -> 自动定向重排"| S3
  V -->|"全部0 P0"| R["隔离端口 1920x1080 终审截图 -> 实践论反哺 specs"]
```

- **Wave A 将新建的 `studio/composer/quant_validator.py` 自动化门禁清单（10 项可机器定量拦截的硬指标，绝不靠人眼碰运气）**：
  1. **空槽为零 (`empty_slot_count == 0`)**：存在空椭圆、空卡片、占位假字 → `P0`；
  2. **字号与可读底线**：中文正文/表注 `< 12.0pt` 警告、`< 10.5pt` 阻断；所有字号必须命中 `TYPE_SCALE`；
  3. **对比度与极性锁 (`polarity_lock`)**：扫描前景文字色 vs 下层背景/遮罩实际合成亮度比，正文 `< 4.5:1` / 大字 `< 3.0:1`（即直接拦截 Pitch S01/S02 类故障）→ `P0`；
  4. **密度区间合规**：L1/L2/L3 实际中文字数、估算留白占比、区块数超标或 L3 连续超过 2 页 → `P1/P0`；
  5. **L3 咨询三明治完整性**：`density_target == "high"` 时必须同时具备行动结论标题、至少 1 个数据图表/三线表/逻辑图/实景拆解、底部来源落点；禁止高密页全由纯文字框构成；
  6. **逻辑图元匹配校验**：`visual_job.relation` 对应的节点数必须严格落在 `relation-group-rules.json` 且与输入论点数完全相等；
  7. **OOXML 硬工艺巡检**：禁止默认 `roundRect adj=16667`、禁止未清 `flat_diagram` 幽灵阴影（`effectRef idx=2`）、严格校验 `<p:spPr>` 子元素顺序与 `<c:dLbls>/<c:varyColors>` 顺序；
  8. **去同质化与复读拦截**：相邻 `>2` 页同一版式原型、或同页标题/副标题/正文重复同一结论句（文本相似度超阈值）→ 阻断；
  9. **主体专属视觉锚定校验**：封面/核心概览/实证页必须引用项目级 `subject_visual_anchors` 已登记资产（或 `studio/geometry` 真布尔镂空），禁止缺席或泛用未登记图；
  10. **可编辑性与零污染校验**：原生 `.xlsx` 图表可编辑、零 `Microsoft YaHei`、零内部枚举词外泄、零悬空 OOXML 关系（沿用 [`editability_audit.py`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/review/editability_audit.py) 与 [`dual_score.py`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/review/dual_score.py) 审片/交付双分隔离输出）。

### 3.3 视觉标杆参照库规范（Verified Reference Bank）

每类标杆必须同步沉淀"截图视觉证明 + 可提取参数 JSON + 正反诊断标签"，现有首批已归档：
- **Pitch 公开标杆真机遥测库**：[`pitch-specimen_20261206-2215/`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/01-plan/pitch-specimen_20261206-2215/telemetry.json)（8 张 PNG + 全 CSS 遥测，明确标记 S03–S08 为图文阴影正例，S01/S02 为对比度反面教材）；
- **本地商业定制与忠利阶段性样本库**：[v1 规范 §4 实证图集](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/docs/10-%E9%AB%98%E5%AE%9APPT%E5%88%86%E5%B1%82%E8%AE%BE%E8%AE%A1%E4%B8%8E%E9%87%8D%E6%9E%84%E5%B7%A5%E7%A8%8B%E4%BD%93%E7%B3%BB_20261206-2126.md#L173-L201) + [`generali-cases_20261206-2139/`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/.pdca/20261206-1513-l3-%E9%AB%98%E5%AE%9Appt%E5%BC%95%E6%93%8E%E9%98%B6%E6%AE%B50%E4%B8%8E%E9%98%B6%E6%AE%B51/02-do/generali-cases_20261206-2139/audit_summary.json)（Case 1 封面溢出/标题断行等曾踩过的坑及其 13 张修复后 1920×1080 终审图）。

---

## 4. 《实践论》螺旋进化闭环治理机制（永久工作飞轮）

遵照 Wayen 提出的《实践论》螺旋上升要求——**理论指导实践，实践检验并反哺修订理论与量化脚本**，今后每一轮重大主题或新版式探索严格走以下 6 步，禁止跳过第 5、6 步：

1. **① 理论假设与前置拆解**：根据场景与真实内容完成 Stage 1–3 设计合同，提出明确的设计假设（例如："L3 中文高密咨询页在 240 字 + 原生图表下仍可保持 `≥12pt` 与 `22%` 有序留白"）；
2. **② 外部标杆与专家方法对表**：对照咨询规范（Minto/Tufte/Knaflic）、Pitch 真机遥测及已验证标杆检查是否存在盲区；
3. **③ 机器规范落盘**：将新规律先行固化为 `studio/specs/*.json` 阈值或 `studio/composer/` 算子参数；
4. **④ 实战 Case 压力测试**：用隔离引擎（独立端口 `39260–39289`、临时 HOME，严禁触碰 `39200`）真跑高难度商业主题成品 `.pptx`；
5. **⑤ 机械门禁 + 视觉逐页诊断**：同时执行 `14+1 审查`、`quant_validator` 与全页 `1920×1080` `slidep screenshot --from-disk` 终审，客观打分并暴露具体缺陷；
6. **⑥ 反向修订理论与工程底座**：把踩出的每条 OOXML/排版/视觉教训写成确定性防错规则反哺回 `studio/specs/` 与本文档（**本轮第 1 次完整闭环已验证**：W7 失败样本 → `docs/10` v1 → 忠利英文双案例踩出 3 条 OOXML 真值 + 中文高密与主体视觉缺口 → Pitch 公开 deck 实机拆解 → 升维成今日 v2 + `studio/specs/*.json`）。

---

## 5. 下一阶段推进蓝图（待 Wayen 审核确认后启动执行）

一旦 Wayen 审阅通过本《v2 设计逻辑框架与可量化工程体系》，立即分两波次推进落地：

### 5.1 Wave A · 机器引擎与自动化校验实现（`studio/composer/`，通过 Orca `aug` 派发并保 1,624 基线全绿）

- 新建 `studio/composer/` 核心模块（规划范围，待批准后创建）：
  - `content_architect.py`（Stage 1 三层剥离 + Action Title 与台账校验）
  - `logic_classifier.py`（读取 `logic_visual_matrix.json`，实现 Stage 2 17 类逻辑关系自适应分派，补齐 8 类 `none` 关系拓扑 + `swimlane_handoff`）
  - `ooxml_effects.py`（封装 3 条 OOXML 铁律 + `pitch_soft_float` / `hero_diffused_float` / `dark_glass_specular` / `flat_diagram` / 智能截断发丝轨）
  - `layered_builder.py`（落地 `P1–P6` 前/中/后景三维原语与 `density_profiles.json` L1/L2/L3 渲染引擎，含 `P4` 实景放大浮出拆解组件）
  - `recompose.py`（基于 [`studio/layout_ops/`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/layout_ops/__init__.py) 与 `TemplateDNA` 实现 `slot_prune` / `item_count_reflow` / `layout_remix`）
  - `quant_validator.py`（实施 §3.2 的 10 项机器定量拦截 + 回归单测）。

### 5.2 Wave B · Case 3 实战：《忠利集团公司介绍》中文高信息密度 × 真实主体视觉旗舰版（10 页全中文）

全部使用已核实的忠利集团真实数据（1831 年创立于的里雅斯特、2025 总保费 `€981 亿`、营业利润 `€80.04 亿`、调整后净利润 `€43.15 亿`、AUM `€9,000 亿`、偿付能力充足率 `219%`、产险综合成本率 `92.6%`、"终身伙伴 27"战略与 `8–10% EPS CAGR`、`>€110 亿` 现金流及中意人寿/中意财险真实沿革），**严格执行一页一逻辑、无一页空框、全中文高定节奏**：

| 页码 | 页面主题（中文行动标题骨架） | 密度档位 | 逻辑关系 (`relation`) | 空间原型与视觉/数据亮点 |
|---|---|---|---|---|
| **01** | 忠利集团（Generali）：跨越近两世纪的全球保险与资管巨擘 | `L1` | `single_focus` | 定制无字 **扎哈米兰忠利大厦（Torre Generali）+ 圣马可飞狮剪影意象** 全幅底 + 渐隐溶图 + [`studio/geometry`](file:///Volumes/workBuddy/演示/Workbuddy%20PPT%E7%BC%96%E8%BE%91%E5%99%A8/studio/geometry/__init__.py) 原生矢量布尔镂空 |
| **02** | 一页看懂忠利：五大核心坐标锚定全球综合领导地位 | **`L3` 高密** | `parallel_pillars` | **`P6` 麦肯锡三明治高密开篇总览**（`~240` 字 + 5 项核实 KPI 巨数柱卡 + 威尼斯旧行政官邸徽章锚点 + 底部来源条） |
| **03** | 百年演进与全球版图：从的里雅斯特起步走向 50+ 国家市场 | `L2` | `milestone_timeline` | `P2` 横幅破框矗立（1831 → 2002 入华中意人寿 → 2016+ 战略跃迁 → 2022 威尼斯旧行政官邸焕新 → 2025 终身伙伴 27） |
| **04** | 五年业绩稳健跨越：2025 营业利润首破 80 亿欧元，净利增长 14.5% | **`L3` 高密** | `causal_chain` | **`P6` 左原生产业 `.xlsx` 双柱高光趋势图（2021–2025 保费与营业利润）+ 右三明治结构盈利归因表** |
| **05** | 业务结构深度对比：寿险、产险与资管三大引擎协同贡献利润基石 | **`L3` 高密** | `side_by_side_comparison` | **`P6` 咨询级三线对比矩阵表 + 右侧原生水平条形占比对比图**（严格 `L3 ≥12pt`，拆解净流入、COR `92.6%` 与 `€9,000 亿` AUM） |
| **06** | 扎根中国二十余载：忠利在华"寿险+财险"双擎实体结构拆解 | `L2` | `layered_architecture` | **复刻 Pitch S06 `P4` 实景叠层放大浮出拆解**：米兰/北京双总部实景与架构叠层之上，**放大浮出拆解 `2002 中意人寿（合资里程碑）× 2007→控股强化 中意财险（绿色/高端制造承保）`** |
| **07** | "终身伙伴 27：追求卓越" 2025–2027 战略底座与复利飞轮 | **`L3` 高密** | `flywheel_loop` | 验证 Wave A 新补 `flywheel_loop`（`ring_layout` 动态 3 支柱 × 3 基石闭环，零空槽）+ 右侧原生资本回报目标表（`8–10% EPS`、`>€70 亿` 分红） |
| **08** | 数据、AI 与客户关系三轮驱动：从传统赔付转向全周期风险伙伴 | `L2` | `converging_forces` | 验证 Wave A 新补 `converging_forces`（`P3/P4` 多源汇流驱动卡 → 核心能力跃升中枢） |
| **09** | 治理、韧性与可持续承诺：偿付能力升至 219%，稳步迈向 2050 净零 | **`L3` 高密** | `gap_bridge` | 验证 Wave A 新补 `gap_bridge`（`P6` 原生阶梯指标对比 + 人类安全网（THSN）社会影响实证数据） |
| **10** | 长期伙伴的共同下一站：以百年稳健底座赋能中意长期价值共生 | `L1` | `single_focus` | `P1/P5` 威尼斯圣马可广场历史地标 + 克制三栏联络行动柱，干净收官 |