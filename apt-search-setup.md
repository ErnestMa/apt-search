# Set up apt-search

Use the same SKILL.md on each platform. Keep core-rules.md, modes/mode-current.md, modes/mode-requirement.md, modes/mode-research.md, modes/mode-search.md, modes/mode-watch.md, modes/mode-intake.md, and modes/mode-map.md next to it. Keep the optional HTML template in templates/ap-search-results-template.html alongside it when the platform supports companion files.

| Platform | Setup |
| --- | --- |
| Claude Code | Copy the apt-search folder into .claude/skills/ in your project or ~/.claude/skills/ for personal use. Invoke /apt-search in Claude Code. |
| Cursor | Copy the apt-search folder into .cursor/skills/ in your project. Select the skill from the Agent slash menu or ask Agent to use apt-search. |
| ChatGPT | Where Skills is available, open Skills → Add → Upload from your computer, or use the Skills editor to add the instructions. If the workspace lacks Skills, attach SKILL.md, core-rules.md, and the mode files in a chat and ask it to use apt-search. |
| Grok | In Grok's consumer app, use its Skills customization or ask its Skill Creator to use the supplied SKILL.md, core-rules.md, and all nine mode files. In the Grok Build Agents window, place the apt-search folder under .cursor/skills/ as documented by Grok. |

Try “Use apt-search” to start the full workflow or “Use apt-search current” for affordability only. For live listings, enable web access in the host. Use `apt-search watch` to monitor selected buildings. Recurring checks require a scheduler with web access and persistent state. The skill can generate the report from its written instructions if the HTML asset is unavailable.

## Browser intake

Use `apt-search intake` or open the [rental intake form](https://ernestma.github.io/apt-search/apt-search-intake.html) on desktop or mobile. Copy or download the completed brief and share it with the skill. Browser drafts stay on the device where they were entered.

Use `apt-search test` to run the NJ and NYC smoke checks. Keep `modes/mode-test.md` alongside the other mode files.

Keep `modes/mode-compare.md` with the other mode files. Run `apt-search compare` with the listings or buildings you want to evaluate.

## Platform documentation

- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Cursor Agent Skills](https://cursor.com/changelog/2-4)
- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Grok Skills](https://grok.com/news/grok-skills)
- [Grok Build Skills](https://docs.grok.com/build/agents-window/help/customization/skills)
