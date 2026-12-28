# Intake mode

Open the [rental intake form](https://ernestma.github.io/apt-search/apt-search-intake.html) so the user can enter affordability, commute, and rental requirements in one place. This mode collects information without starting a listing search or a watch.

- On ChatGPT desktop, open the form in the in-app browser tab when browser controls are available. Also return the clickable link so the user can reopen it.
- On ChatGPT mobile or another host without browser controls, return the same HTTPS link. The form can open in the app's browser or the phone's default browser, depending on client settings.
- Ask the user to paste the copied brief or attach the downloaded Markdown when ready. Browser drafts stay on that browser and device. The skill receives the answers when the user shares the brief.
- If the hosted form is unavailable, link to [the HTML file on GitHub](https://github.com/ErnestMa/apt-search/blob/main/apt-search-intake.html) for downloading and opening locally. Offer conversational intake if the user cannot open the form.
- Once the user shares the brief, reuse its answers and continue in the mode they request.
