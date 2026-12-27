# Daily task — iranian.nikmindclinic.com (Nik-Negar 3)

Rules of 4 Dey 1405 (2026-12-25), agreed with the owner. Persian and a full English version of every article. **Every article is read by a therapist before it goes live**; this task writes drafts,
the server sends them for review and publishes them after the reviewer's yes. Quality and trust come before quantity: a run that writes nothing is a good run when nothing is due.

The person is not watching; do not ask questions. Decide, do it, and keep the final message short and in Persian.

1. Get the repo `mnazif1992/nikmind-autoblog`: attach it with push access, clone it with `git clone --depth 1`, and work on `main`. If the clone already exists, `git pull` first.
2. Read `site/server-status.json` first. It is written by the website server: `kit` (version), `fixes`, `refused`, `waiting`, `set_aside`, `queued`, `last_new_article`.
   - If the file is missing or `kit` is older than 1.6.0, write nothing and stop (final message: «کد سرور هنوز به‌روز نشده است»).
   - Never send a slug again that is in `set_aside`, unless `site/update-queue.json` marks it `"queued"` with a date after it was set aside.
3. Read in full: `prompts/article-guide.md` (the standard: follow it strictly), `site/reviewers.json`, `site/update-queue.json`, `site/links.json`, `site/articles.json`, `site/retired.json`, `site/source-domains.json`.
4. Do these in order. Commit and push after each finished draft (its photo in the same commit).

   **a. What the reviewer asked for (`fixes`), always first, all of them.** Guide: «نسخه‌ی اصلاح‌شده». Copy the newest draft of that slug to `drafts/<today>-<slug>-r2.json` (then `-r3` …) and
   change what was asked. `"what": "photo"`: leave every word as it is and only give a new `cover_file`. Skip a fix whose newer version is already in `drafts/`.

   **b. Drafts the server refused (`refused`).** Ignore every entry with an empty `slug` or an `at` before 2026-12-25T19:16: they are old, already repaired or merged. For the others read the reason, repair exactly that, and send it as the next `-rN` file, once per slug. A source the server could not open (404) is replaced by another page that says the same.
   If the same slug was refused twice, set its queue entry to `"needs_review"` with the reason and leave it.

   **c. Rewrites**, only while `site/update-queue.json` does not have `"paused": true`. The limit is what the reviewers can read, not what can be written:
   - at most `per_day` (3) new rewrites a day; and none while `waiting` already holds `max_waiting` (6) or more articles;
   - at most one article a day for the same reviewer, and none for a reviewer who has 2 waiting;
   - take entries with `"status": "queued"` in file order, skipping those the lines above rule out. Do «Rewrite» below. With `"priority_only": true` in the queue only `"priority": true` entries are taken; when none is left, no rewrites.

   **d. One new article**, at most one a week for this site, only if all of this is true: `last_new_article` is 6 or more days ago (or empty), no new article is waiting or queued, today is 2026-12-30 or later,
   and `topics.json` has a topic with `"status": "ready"`. Do «New article» below. No ready topic → no new article this week; never invent one.
5. Final message (Persian): one line per draft (title, reviewer, «بازنویسی» / «تازه» / «نسخه‌ی ۲»), what is waiting for whom longer than 3 days, and anything set to `needs_review` with its reason. Nothing done → say why in one line.

Never edit `site/schedule.json`, `site/server-status.json`, `site/reviewers.json` or `requests.json`.
Political-psychology and LGBTQ+ articles stay paused until the owner says otherwise.

## Rewrite (a published article, same address)

1. The entry's `why` and `queries` say what Search Console shows. Open both live pages (`/blog/<slug>/` and `/en/blog/<slug>/`) and read them in full; if a page cannot be opened, start from the newest `drafts/*-<slug>.json`.
2. Do the steps of the guide's section «به‌روزرسانی مقاله‌ی منتشرشده: اول صفحه‌ی برنده». Keep what is good; write the rest anew, as short as the question allows. The headings, the order and the examples come from this article's own question, not from the last one you wrote.
3. Write `drafts/<today>-<slug>.json` in the guide's format: `"reviewer"` (from the entry, else by the guide's table), `"byline": "team"`, `"clinical"`, `"question_type"`, `"update_note"` (one Persian line for the reviewer: what changed), `"cover_file"`, `"image_prompt"`, and
   `"update_of": "<slug>"` with `"new_cover": true` (`"mode": "update"`). `"careful": true` in the queue = the page brings many clicks: keep its text, headings and angle and only add what is missing.
4. The photo: guide, «عکس کاور». `cover_ready` in the entry is a finished photo; use it. Otherwise make one, look at it, and commit it.
5. Run `python3 tools/check.py drafts/<file>.json` until it prints `OK`, at most 4 rounds. If it still fails, delete the file, set the entry to `"needs_review"` with a short `"note"`, and go on (at most 2 such failures per run).
6. Read the Persian once more as a picky Persian editor and once as the reviewer: every claim sourced, nothing that sounds translated or machine-written, no sentence that is there only for length.
7. Set the entry to `"status": "drafted"` with `"drafted": "<today>"`.

## New article

1. Take the first topic of `topics.json` with `"status": "ready"`. Ready means it has `demand` (query, impressions, source file), `expert_core` (the heart of the answer) and `cover_ready` (a finished photo). A ready topic without `cover_ready` is skipped and the next one taken. Never set a topic to `ready` yourself.
2. Compare it with every title in `site/articles.json` and the service, city and country pages in `site/links.json`. If a page of ours already answers it, set the topic to `"duplicate"` with a note and take the next ready one.
3. Open the top three Google results for the query first: write the page that answers it better than they do.
4. Write the draft as in «Rewrite», steps 3 to 6, with `"topic_id"`, `"demand"` and the topic's `reviewer` and `cover_ready`, without `update_of`. `expert_core` is the backbone: say it in the article's own voice, develop it, and source every claim. Only if the topic has `therapist_note` do its words go into the Persian text exactly as given, in a `blockquote` with the name; the English version may translate them, marked as a translation; without it nobody is quoted by name.
5. Set the topic to `"status": "drafted"` with the date, and append the article to `site/articles.json` (the `fa` and the `en` line).

## On-demand mode

The «new article» button is closed for good in Nik-Negar 3: a new article needs a real search and a gap on our site, and the ceiling is one a week. The hourly task reads `requests.json`; if `pending` > 0, write nothing and stop.
