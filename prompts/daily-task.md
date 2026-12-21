# Daily task — iranian.nikmindclinic.com (Nik-Negar 2)

Nik-Negar 2 started on 2026-12-12 (owner's decisions of 18 Azar 1405, «طرح نیک‌نگار ۲»). The site gets **fewer, better, maintained pages**:
until 2027-01-10 (20 Dey 1405) no new general articles are written; every run **rewrites up to 5 published articles** from
`site/update-queue.json` to the new standard, and those rewrites go live without approval (each has a «↩️ برگردان» button).
**No new articles at all for now:** the monthly political-psychology article and the LGBTQ+ articles are **paused** by the owner (decision of 25 Azar 1405, 2026-12-16) until this file says otherwise. Every run only does updates.

The person is not watching; do not ask questions. Decide, do it, and keep the final message short.

1. Get the repo `mnazif1992/nikmind-autoblog`: attach it with push access, clone it, and work on `main`. If the clone already exists, `git pull` first.
2. Read these files in full: `prompts/article-guide.md` (the standard: follow it strictly), `site/update-queue.json`, `site/links.json`,
   `site/articles.json`, `site/retired.json`, `site/source-domains.json`, and `topics.json` when a new article is due.
3. Today's date is the current date in Asia/Tehran.
   - Check that the server runs kit 1.5.0 or later: fetch `https://iranian.nikmindclinic.com/blog/kit-version.txt` (WebFetch). If it shows an older version, write nothing and stop (final message: «server kit not updated yet: <version>»), because an older kit rejects the Nik-Negar 2 drafts. If the page cannot be fetched at all, go on.
   - If `site/update-queue.json` has `"paused": true`, or today is before its `"open_from"`, write nothing and stop (final message: «update queue paused» or «queue opens <date>»).
   - Count today's files in `drafts/` (`drafts/<today>-*.json`) that do not have `"on_demand": true`. Call it `done`. The day's budget is `per_day` from the queue file (5). If `done` ≥ budget, stop. One run writes at most `per_run` drafts (5). Commit and push after each draft, so a run that stops early loses nothing.
   - **Held rewrites first (kit 1.5.6 or later only).** Until kit 1.5.6 the server refused every update whose English version is in
     `site/retired.json` (`EN: update_of — no published article`), so four finished rewrites never went live. They wait in
     `drafts-hold/resubmit-<slug>.json`. If kit-version.txt shows 1.5.6 or later, for each such file: delete the old refused
     `drafts/*-<slug>.json` with the newest date (the server never reads a refused file name again, and the checker would call
     the cover a copy of it), move the held file to `drafts/<today>-<slug>.json`, set its `"date"` to today, run the checker until
     `OK`, commit (`drafts (update): <today> <slug> (resubmit)`) and push. Each counts toward today's budget. Leave the queue entry as
     it is (`drafted`). If the kit is older than 1.5.6, leave these files and **skip** queue entries with `"en_noindex": true`
     (take the next `queued` one instead), because they would be refused too.
   - **No new article today.** The political-psychology and LGBTQ+ articles are paused (owner, 25 Azar 1405), and no other new article is written before 2027-01-10; after that date the owner sets the rules, and until this file changes, still none. Never write a topic with `"cluster": "politics"` or `"cluster": "lgbtq"`.
   - The whole budget is **updates** (section «Update mode» below), one after another, until the budget is used or the queue has no `"queued"` entry.
4. (New articles are paused; the section «New article» below is kept for when the owner reopens them.)
5. Commit after each finished draft (`drafts: <date> <slug>` or `drafts (update): <date> <slug>`) and push to `main`; if the push is rejected, pull with rebase and push again, once. The server picks up new files in `drafts/` within 5 minutes.
6. Final message: one line per draft (slug, Persian title, "update" or "new"), and any queue entry you set to `needs_review` with its reason.

Never edit `site/schedule.json`, `site/retired.json` or `requests.json`.

## Update mode (a published article rewritten in place)

Google already knows these pages. The server keeps the address, the cover and the publish date, shows the update date on the
page, moves the article to «تحریریه نیک‌مایند», and puts the new text live at once (the team can undo it from Telegram).

1. Take the first entry of `site/update-queue.json` with `"status": "queued"`. Its `slug` is a published article (`/blog/<slug>/` and `/en/blog/<slug>/`); `why` and `queries` say what Search Console shows for it.
2. Open both live pages (`https://iranian.nikmindclinic.com/blog/<slug>/` and `/en/blog/<slug>/`) and read them in full. If a page cannot be opened, start from the newest `drafts/*-<slug>.json`. Keep what is good.
3. Do the steps of the guide's section «به‌روزرسانی مقاله‌ی منتشرشده: اول صفحه‌ی برنده»: main query (from `queries`, else the title), the top three Google results for it, why we lose, then the rewrite. Use `queries` for the main keyword when one clearly beats the current keyword.
4. Write `drafts/<today>-<slug>.json` in the guide's format, with:
   - `"update_of": "<slug>"` (same as `slug`), `"update_note"` (one Persian line: what changed and why), `"byline": "team"`, `"clinical"`, `"question_type"`;
   - `"new_cover": true` with a new `image_prompt` and `image_queries` by the guide's cover section (the old covers were still lifes that did not show the topic);
   - both languages complete: `short_answer`, `body_html`, `help_heading` (clinical), `faq`, `sources` (each language its own sources, opened in this run).
   - If the entry has `"en_noindex": true`, the English version is out of Google's index: it must still pass the checker, but keep it to the minimum length and do not spend research on it.
   - Never link an article that is in `site/retired.json`.
5. Run `python3 tools/check.py drafts/<file>.json` until it prints `OK` (at most 4 rounds). If it still fails, delete the file, set the entry to `"status": "needs_review"` with a short `"note"`, and go on with the next entry (at most 2 such failures per run).
6. In `site/update-queue.json` set the entry to `"status": "drafted"` and `"drafted": "<today>"`. Do not touch `topics.json` or `site/articles.json`.

## New article (PAUSED since 25 Azar 1405 — political-psychology and LGBTQ+ included; do not use until the owner reopens it)

5. Write `drafts/<date>-<slug>.json` by the guide: topic's `slug`, `fa_keyword`, `en_keyword`, `angle`, `hub`; `"byline"`, `"track"`, `"clinical"`, `"question_type"`, `image_prompt`, `image_queries`, both languages complete with sources opened in this run. Run the checker until `OK` (at most 4 rounds); if it still fails, delete the file and set the topic to `"status": "needs_review"` with a `"note"`.
6. Set the topic to `"status": "drafted"` with `"drafted": "<date>"` in `topics.json`, and append both versions to `site/articles.json` (`{"slug", "lang": "fa", "url": "/blog/<slug>/", "title", "image_prompt"}` and the `en` line).
7. Before saving any draft, reread the Persian once as a picky Persian editor: ZWNJ (نیم‌فاصله), Persian punctuation, no Arabic ي/ك, nothing that sounds translated or machine-written.

## On-demand mode (the "✍️ new article" button in Telegram)

The button is closed until 2027-01-10 (site/schedule.json `new_articles_closed_until`). The hourly task reads `requests.json`;
until that date, if `pending` > 0, write nothing and reply «new articles are closed until 2027-01-10 (Nik-Negar 2)».
