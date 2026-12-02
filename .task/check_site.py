# Site checks for the Valerie website (Dec 1 2026). Written by Claude Pro; the worker must not edit this file.
import os, re, sys
ok = True
def check(cond, msg):
    global ok
    print(("  ok   " if cond else "  FAIL ") + msg); ok = ok and cond
def read(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""
idx, priv, rd = read("index.html"), read("privacy.html"), read("README.md")
check(bool(idx), "site: index.html exists")
check(bool(priv), "site: privacy.html exists")
check(bool(rd), "site: README.md exists")
check("<title>" in idx and "Valerie" in idx, "site: index has a title with Valerie")
check('name="viewport"' in idx, "site: mobile viewport tag")
check("A private AI assistant that runs on your own computer" in idx, "site: tagline")
check(idx.count("https://htmlgifted-cyber.itch.io/valerie-assistant") >= 2, "site: download buttons go to itch.io")
check("https://github.com/valerie-assistant/valerie-assistant" in idx, "site: GitHub source link")
check("valerie-assistant_3.0.0_all.deb" in idx and "ollama pull qwen2.5:3b" in idx, "site: Linux install steps")
check("valerie.apk" in idx or "Android" in idx, "site: Android companion app listed")
win = re.search(r"Windows[^<]{0,80}", idx)
check(bool(win) and "oming soon" in idx.lower() and not re.search(r'<a[^>]*>[^<]*Windows', idx), "site: Windows shown as coming soon, not a link")
check("img/valerie.svg" in idx, "site: uses the Valerie icon")
check("privacy.html" in idx, "site: links the privacy page")
check(not re.search(r"<script[^>]+src=", idx + priv), "site: no external scripts")
check(not re.search(r"(?i)testimonial|\b\d[\d,]*\+? (users|downloads)\b|★★★", idx), "site: no invented reviews or user counts")
check(len(idx) > 3000, "site: index has real content")
print("ALL SITE CHECKS PASSED" if ok else "SITE CHECKS FAILED"); sys.exit(0 if ok else 1)
