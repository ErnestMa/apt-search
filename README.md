# apt-search
Rental-only apartment search skill with affordability analysis, commute costs, and ranked HTML reports.


## English

`apt-search` helps you find residential rentals. It compares rent, recurring fees, and commuting costs such as tolls and parking across target areas. It verifies listings and produces a ranked regional HTML report with a companion interactive map.

### Modes

| Mode | What it does |
| --- | --- |
| `current` | Estimate an affordable rent range using current rent, income, spending, commute costs, and your estimated move-in date. |
| `requirement` | Confirm target areas, budget, and timing. Identify must-haves, dealbreakers, and preferences that can be relaxed. |
| `research` | Verify rents and availability, review resident feedback, and generate the ranked HTML report and interactive map. |
| `search` | Run `current` → `requirement` → `research`. This is the default when you omit the mode. |

Try “Use `apt-search` to help me find a rental” for the full workflow, or “Use `apt-search current`” for affordability only. See the [skill instructions](SKILL.md) and [setup guide](apt-search-setup.md).


## 中文简介

`apt-search` 是一个专门用于住宅租赁的找房技能。它可以评估租房预算，比较不同地区的租金、通勤、过路费和停车费，核实房源，并生成按地区排序的 HTML 报告和交互式地图。

### 使用模式

| 模式 | 用途 |
| --- | --- |
| `current` | 根据现有租金、收入、支出、通勤和预计入住日期，评估租房预算。 |
| `requirement` | 确认目标区域、预算和入住时间，区分硬性要求、不可接受项和可放宽的偏好。 |
| `research` | 核实房源、价格和可入住日期，参考住户评价，生成排名报告和交互式地图。 |
| `search` | 依次执行 `current` → `requirement` → `research`。未指定模式时默认使用。 |

输入「使用 `apt-search` 帮我找房」开始完整流程，或输入「运行 `apt-search current`」单独评估租房预算。用中文发起请求时，问答和报告使用简体中文。

详见 [技能说明](SKILL.md)和[安装指南](apt-search-setup.md)。
