# apt-search

[Start here](START-HERE.md) · [Simplified Chinese](#简体中文)

To start from this repository link, ask your agent to open the start guide. It offers chat or browser-form intake in your language.


Rental-only apartment search skill with affordability analysis, commute costs, and ranked HTML reports.

## Overview

`apt-search` helps you find residential rentals. It compares rent, recurring fees, and commuting costs such as tolls and parking across target areas. It verifies listings and produces a ranked regional HTML report with a companion interactive map.

### Modes

| Mode | What it does |
| --- | --- |
| [`current`](modes/mode-current.md) | Estimate an affordable rent range using current rent, income, spending, commute costs, and your estimated move-in date. |
| [`requirement`](modes/mode-requirement.md) | Confirm target areas, budget, and timing. Identify must-haves, dealbreakers, and preferences that can be relaxed. |
| [`research`](modes/mode-research.md) | Verify rents and availability, review resident feedback, and generate the ranked HTML report and interactive map. |
| [`search`](modes/mode-search.md) | Run `current` → `requirement` → `research`. This is the default when you omit the mode. |
| [`watch`](modes/mode-watch.md) | Check selected buildings on a schedule and alert you to new units or changes in rent, concessions, or availability. Requires a scheduler with web access and persistent state. |
| [`intake`](modes/mode-intake.md) | Open the browser form and share the completed intake brief. |
| [`map`](modes/mode-map.md) | Plan a route from your starting point around the selected apartments and their tour times. |
| [`test`](modes/mode-test.md) | Exercise all workflows with fictional NJ and NYC data, without real watches or bookings. |
| [`compare`](modes/mode-compare.md) | Compare only the rental units or buildings you provide. |

Try “Use `apt-search` to help me find a rental” for the full workflow, or “Use `apt-search current`” for affordability only. To monitor a shortlist, try “Use `apt-search watch` to check these buildings every weekday at 9 a.m. Eastern.”

See the [skill instructions](SKILL.md) and [setup guide](apt-search-setup.md).

### Compare specific rentals

Say “Use `apt-search compare` on these three listings” and paste their links, addresses, or unit numbers. You can also select units from an earlier report. The comparison covers all-in rent, move-in costs, availability, lease terms, amenities, commute, and tours. It stays within the options you provide. The default output is a chat table. Ask for HTML if you want a file.

### Intake form

Use [`apt-search intake`](modes/mode-intake.md) to open the [intake form](https://ernestma.github.io/apt-search/apt-search-intake.html) on desktop or mobile. Fill it in, then copy or download the brief and share it with the skill.

## 简体中文

[启动指南](START-HERE.md)

把仓库链接发给助手时，可以请它打开启动指南，用你的语言选择聊天问答或网页表单。

`apt-search` 是一个专门用于住宅租赁的找房技能。它可以评估租房预算，比较不同地区的租金、通勤、过路费和停车费，核实房源，并生成按地区排序的 HTML 报告和交互式地图。

### 使用模式

| 模式 | 用途 |
| --- | --- |
| [`current`](modes/mode-current.md) | 根据现有租金、收入、支出、通勤和预计入住日期，评估租房预算。 |
| [`requirement`](modes/mode-requirement.md) | 确认目标区域、预算和入住时间，区分硬性要求、不可接受项和可放宽的偏好。 |
| [`research`](modes/mode-research.md) | 核实房源、价格和可入住日期，参考住户评价，生成排名报告和交互式地图。 |
| [`search`](modes/mode-search.md) | 依次执行 `current` → `requirement` → `research`。未指定模式时默认使用。 |
| [`watch`](modes/mode-watch.md) | 定期检查指定楼盘，有新房源或租金、优惠、可入住时间发生变化时发出提醒。需要支持联网和保存历史结果的定时任务功能。 |
| [`intake`](modes/mode-intake.md) | 打开网页表单，填写并分享租房需求摘要。 |
| [`map`](modes/mode-map.md) | 从指定起点出发，结合所选房源的看房时间规划路线。 |
| [`test`](modes/mode-test.md) | 用虚构的新泽西和纽约市租房场景检验各模式，不创建真实提醒或预约。 |
| [`compare`](modes/mode-compare.md) | 只比较你提供的出租单元或公寓楼。 |

输入「使用 `apt-search` 帮我找房」开始完整流程，或输入「运行 `apt-search current`」单独评估租房预算。想跟踪指定楼盘，可以输入「使用 `apt-search watch`，每个工作日上午 9 点（美东时间）检查这些楼盘」。用中文发起请求时，问答和报告使用简体中文。

详见[技能说明](SKILL.md)和[安装指南](apt-search-setup.md)。


### 对比指定房源

输入「用 `apt-search compare` 对比这三个房源」，附上链接、地址或房号，也可以从之前的报告中选出房源。它只比较你指定的选项，涵盖每月总租金、入住费用、可入住时间、租期、设施、通勤和看房安排。默认在聊天中显示对比表，也可以要求生成 HTML 文件。

### 租房表单

使用 [`apt-search intake`](modes/mode-intake.md) 在电脑或手机上打开[租房表单](https://ernestma.github.io/apt-search/apt-search-intake.html)。填完后，复制或下载摘要，再将其发送给租房助手。
