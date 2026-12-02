# Valerie AI website (Dec 1 2026)
Build a static one-page site (plus privacy.html) for Valerie Assistant, to be published at https://valerie-assistant.github.io/
(GitHub org valerie-assistant, repo valerie-assistant.github.io; the name valerie-ai is taken). Plain HTML + CSS, no build step, no trackers, no external JS.

Model it on ../lab-tanks-site (read its index.html, privacy.html, README.md and folder layout first): same structure
(hero, features, download, how to install, links, footer), mobile-friendly, its own look for Valerie:
calm, private, trustworthy. Use the icon ../valerie-assistant/packaging/valerie-assistant.svg (copy it into img/).

Content — take facts ONLY from ../valerie-assistant/README.md and the itch.io page text below; invent nothing
(no fake reviews, user counts or features):
- Tagline: "A private AI assistant that runs on your own computer."
- Features: pick the 8 strongest from the README "What she does" list (local AI chat, works offline with fallback,
  ask your documents, offline library, voice + hands-free talk, email drafts with your approval, workspaces kept
  separate, phone/browser chat on your home network, home network guardian, Roku TV control, Chrome extension).
- DOWNLOAD section (main buttons all go to itch.io): https://htmlgifted-cyber.itch.io/valerie-assistant
    - Linux (Ubuntu/Debian): valerie-assistant_3.0.0_all.deb  -> itch.io
    - Android companion app: valerie.apk (connects to Valerie running on your computer, home network) -> itch.io
    - Windows: "Coming soon" (greyed, not a link)
    - Source code: https://github.com/valerie-assistant/valerie-assistant
- How to install (Linux), from the itch page: install Ollama (ollama.com), `ollama pull qwen2.5:3b`, download the .deb,
  `sudo apt install ./valerie-assistant_3.0.0_all.deb`, open Valerie Assistant from the menu; the first launch runs a setup wizard.
- Privacy section: chats stay on your machine; cloud AIs only if you add your own key; emails never sent without approval.
- Help: open an issue on the GitHub repo.
- Footer: "Made by Jeremy A. Henry (HtmlGifted-cyber)" + links (GitHub, itch.io) + privacy.html. MIT? only if the repo
  has a LICENSE file saying so — check, otherwise leave license out.
- README.md for this site repo (what it is, how to publish via GitHub Pages).
Do NOT run git, do NOT push. When done list every file you created.
