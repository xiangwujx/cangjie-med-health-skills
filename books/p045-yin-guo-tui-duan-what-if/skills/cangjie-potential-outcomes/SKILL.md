---
name: cangjie-potential-outcomes
description: |
  当定义因果效应时使用：三步——把个体因果效应定义为同一单位在不同处理下的结果之差、指出每个人只能观察到一种因而个体效应不可直接观测、再看据此为何只能在群体层面估计平均效应；判据是「差值定义一句＋不可观测一句＋群体估计一句」。不适用于具体研究的效应量计算。英文触发：potential outcomes.
source_book: 埃尔南、罗宾斯《因果推断：What If》
source_chapter: 潜在结果
tags: [hernan, counterfactual, concept, cangjie]
related_skills: [cangjie-identify-conditions, cangjie-randomization]
---

# 潜在结果：因果是比出来的

## R — 原著锚点 / 转述

解析稿据正文指出：解析对象为英文原著 Causal Inference: What If，2020 年由 Chapman & Hall/CRC 出版，后续在作者官网持续修订（2023、2024、2025 年版本），并配套数据集与 R、Stata、SAS、Python、Julia 代码；书名后标 FY，属方法原典：系统讲授从潜在结果、识别条件到观察性研究估计、时变处理与机器学习的因果推断方法体系（正文导语〔锚点〕〔模型〕）。

— 以上为解析稿对应章节的中文转述或转述·推断，不是逐字引文；不得将当代操作步骤反向归为原著原文。

## I — 方法论骨架

因果不是看见的，是比较出来的。

## A1 — 原著中的应用

解析稿明列版本、持续修订与代码配套（正文导语）。

## A2 — 触发场景

做因果推断；做流行病学教学；做课程讲义；做读书笔记。

## E — 可执行步骤

1. 下定义
2. 说不可观测
3. 说群体估计
4. 判一句：这是个体效应还是平均效应

**预期产出**：定义＋限制＋层级。

**判停条件**：当任务为具体研究效应量计算，停止概念讨论，改做估计与代码实现。

## B — 边界

★Causal Inference: What If（Chapman & Hall/CRC，2020），2023/2024/2025 持续修订；配套 R/Stata/SAS/Python/Julia 代码★。

### 使用纪律

- R 段已标锚点。
- 须说群体估计。
- 须留计算例外。

## 相关 Skills

- `cangjie-identify-conditions`
- `cangjie-randomization`

## 审计信息

- **V1 来源定位**：解析稿 潜在结果；R 段为中文转述或转述·推断。
- **V2 可执行性**：含触发条件、编号步骤、预期产出与判停条件。
- **V3 边界审查**：区分原著论证、解析稿评价与当代迁移应用。
- **底本**：埃尔南、罗宾斯《因果推断：What If》（解析稿：米格尔·埃尔南、詹姆斯·罗宾斯《因果推断：What If》FY.md）
- **蒸馏日期**：2026-12-24
