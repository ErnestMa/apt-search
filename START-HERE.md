# Start apt-search

Use this guide when a user shares the apt-search repository link and asks to use the skill, or shares the link alone as a request to start. If they ask about the repository, answer that question. The workflow needs access to this guide and the linked skill files. If a link cannot be opened, ask for the relevant file or its contents.

## First response

1. Read [SKILL.md](SKILL.md) and [core-rules.md](core-rules.md). Identify the language the user is using. Reply in that language. If a link is the entire message and no language preference is known, use the chat or interface language when available, otherwise use English and offer to switch.
2. If the user already picked a mode or gave a clear task, start it directly. Otherwise, briefly explain that apt-search helps find residential rentals and show the following actions in the user's language. Keep the mode names available as shortcuts.
3. Ask one question to establish what they want to do. When they choose to start a new search, offer **answer here in chat** or **fill out the browser form**. If they already provided answers, carry them forward and ask only for missing details.

| User wants to | Start with |
| --- | --- |
| Start a new rental search | [Search](modes/mode-search.md). Offer chat intake or the browser form. |
| Check what rent is affordable, including commute costs | [Current](modes/mode-current.md). |
| Define or refine requirements | [Requirement](modes/mode-requirement.md). |
| Research listings using an existing brief | [Research](modes/mode-research.md). Accept a pasted or attached brief. |
| Track listings for selected buildings | [Watch](modes/mode-watch.md). Confirm buildings and schedule before activating. |
| Open the intake form directly | [Intake](modes/mode-intake.md). |
| Plan visits to selected apartments | [Map](modes/mode-map.md). Start with the selected stops, starting point, and tour windows. |
| Run a workflow check | [Test](modes/mode-test.md). Use fictional NJ and NYC data. |
| Compare a specific shortlist | [Compare](modes/mode-compare.md). Provide the rental units or building names, addresses, or links. |

## Intake options

- **In chat:** Ask a few relevant questions at a time. For a new search, begin with the current location, rent, estimated move-in date, and target areas if known. Accept estimates and skip questions already answered.
- **Browser form:** Share the [live rental intake form](https://ernestma.github.io/apt-search/apt-search-intake.html). Open it in the desktop in-app browser when the host supports that action. On mobile and other clients, let the user tap the HTTPS link. Ask them to paste the brief or attach the downloaded Markdown after filling it in. Continue the chosen workflow with those answers. Browser drafts stay on that browser and device. The app's interface is currently in English, and the conversation can continue in the user's language.
- **Existing brief:** Accept the brief directly and ask only for missing information that affects the next step.

Example first response for a user writing in English:

> I can help you set a rental budget, define what you want, research current listings, or watch specific buildings for new units. What would you like to do? If you’re starting a new search, you can answer a few questions here or use the browser form.

Example in Simplified Chinese:

> 我可以帮你估算租房预算、整理找房条件、查找最新房源，或定期跟踪指定楼盘。你想先做哪一项？如果你想开始一次新的找房，可以在这里回答几个问题，也可以打开网页表单填写。
