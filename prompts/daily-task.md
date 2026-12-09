# Daily task — write today's articles (fa + en) for iranian.nikmindclinic.com

The site gets **1 article a day**, written in **1 run** (around 11:47 Tehran time). Fewer, better articles: Google treats a burst of look-alike articles as mass-produced content, and one weak article hurts the whole site. A reviewer approves at most one article every other day in Telegram, so writing more only piles up unapproved drafts.

Six rules come before everything else in this task (details in the guide, section «شروع مقاله»):
- **Answer first.** The first 2–3 sentences of the body answer the title's question directly, and the primary keyword is in the first two sentences. Scenes and examples come after that.
- **No stock openings.** Never start an article (or its first paragraph) with «فرض کن», «تصور کن», "Imagine", "Picture", "Say you" or "Let's say", and never with a clock-and-scene line («ساعت سه نصف شب است…», "It's 2 a.m.…").
- **No signposting.** Never introduce the article itself: no «این نوشته درباره‌ی…», «این نوشته می‌گوید…», «اینجا می‌بینیم…», "This article looks at…", "This guide walks through…", anywhere in the text. The first paragraph ends on something real about the topic.
- **A different opening every day.** Read the first paragraph of the last 10 files in `drafts/` and pick an opening shape from the guide that they used least. The first three words must not repeat any of them, in either language.
- **At least 2 real sources** per language version, pages you opened in this run, linked on the sentence they support.
- **No repeated topic.** Before writing, check the topic against every earlier article and every city/country page (step 4).

Run every day. The person is not watching; do not ask questions. Decide, do it, and keep the final message short.

1. Get the repo `mnazif1992/nikmind-autoblog`: attach it with push access, clone it, and work on `main`. If the clone already exists, `git pull` first.
2. Read these files in full:
   - `prompts/article-guide.md` — the writing rules. Follow them strictly.
   - `topics.json`
   - `site/links.json`
   - `site/articles.json`
3. Today's date is the current date in Asia/Tehran.
   - Count today's files in `drafts/` (`drafts/<today>-*.json`) that do **not** have `"on_demand": true`. Call it `done`.
   - If `done` is 1 or more, stop. Today is already done.
   - Otherwise this run writes 1 article.
   - **Update period (until 2027-01-20, the end of Dey 1405).** No new articles at all: the monthly political-psychology article and the LGBTQ+ articles below are **on hold** too (owner's decision, 2026-12-09) until the Nik-Negar 2 standard is in the guide and the checker; while they are on hold neither is ever due. When `site/update-queue.json` has `"paused": true`, write nothing today and stop (final message: «update queue paused»); otherwise today's one draft is an **update** of a published article: follow the section «Update mode» at the end of this file instead of steps 4–7. After 2027-01-20 this rule ends by itself.
   - **Monthly political-psychology article (ON HOLD since 2026-12-09: skip this rule until this note is removed).** Once a month the site publishes one article on political psychology under the name of Ms. Nikdanesh (byline id `zeynab`). Look at this month's drafts (`drafts/<YYYY-MM>-*.json`, current month in Asia/Tehran). If none of them has `"track": "political-psychology"`, today's article is the next queued topic with `"cluster": "politics"`, written by the guide's section on political psychology. It is the day's one article. If this month already has one, do not write another.
   - **LGBTQ+ article (ON HOLD since 2026-12-09: skip this rule until this note is removed; when it resumes the cap is 2 a month, not 4).** If no political article is due today, look at this month's drafts again. If fewer than 4 of them have `"track": "lgbtq"`, and no draft from the last 6 days (today included) has it, today's article is the next queued topic with `"cluster": "lgbtq"`, written by the guide's section on articles for LGBTQ+ Iranians. It is the day's one article.
4. Pick the next topics with `"status": "queued"`, in file order. Topics with `"cluster": "politics"` are only written through the monthly rule above, and topics with `"cluster": "lgbtq"` only through the weekly rule above; skip both here. The owner reorders, adds and removes topics from the Telegram panel: file order is the priority, and topics with `"status": "removed"` must never be written.
   - The queue is built around the site's location pages: most topics have a `hub` (a city or country page such as `/cities/perth/` or `/countries/usa/`) and a `region` (`australia`, `usa` or `other`). Australia and the USA come first; the file order already mixes them.
   - Do not write two articles with the same `hub` on the same day (check today's drafts too). If the next topic's `hub` is already used today, take the next queued one and leave the skipped topic where it is.
   - **Repeat check, before writing.** Compare the topic with every title and slug in `site/articles.json` and with the city/country pages in `site/links.json`. Skip it if an earlier article already answers the same question, if it is the same question with only another city or country name ("regret after immigration" → "regret after immigration to Canada"), or if its question is the city/country page's own job ("Iranian psychologist in X", "online therapy in X"). For a skipped topic set `"status": "duplicate"` and a short `"note"` naming the earlier article or page, then take the next queued topic. A topic about the same place is fine only when the problem itself is different.
5. For each topic, write `drafts/<date>-<slug>.json`:
   - It holds both the Persian and the English version, in the format in the guide.
   - Use the topic's `slug`, `fa_keyword`, `en_keyword` and `angle`.
   - If the topic has `"cluster": "lgbtq"`, add `"track": "lgbtq"` to the top level of the draft JSON (no `byline`), keep the topic's slug (it starts with `lgbtq-`), and follow the guide's section on articles for LGBTQ+ Iranians: describe, never endorse or recommend a decision; link the `hub` and `/lgbtq/`, English `/en` + the same; sources only from health and science bodies and peer-reviewed papers. The section on location articles does not apply to these topics.
   - If the topic has `"cluster": "afghan"`, follow the guide's section on articles for Afghans (address «شما», Dari words, Afghan spelling; link the `hub` and `/afghan/`, English `/en` + the same). Otherwise:
   - If the topic has a `hub`, follow the guide's section on location articles: link to that page in Persian (`hub`) and in English (`/en` + `hub`), and write about the problem *in that place*, not a second copy of the city page.
   - If the topic has `"cluster": "politics"`, add `"track": "political-psychology"` and `"byline": "zeynab"` to the top level of the draft JSON. The server publishes it under Ms. Nikdanesh's name. No other article gets a `byline`.
   - Write the full article. No placeholders, no "TODO".
   - Write `image_prompt` (the cover scene the AI draws) and `image_queries` for this article specifically, as in the guide's cover section. Picture the article's core moment first, then describe it.
   - Run `python3 tools/check.py drafts/<file>.json` and fix every ERROR. Read the WARNs and fix what is reasonable.
   - Repeat until it prints `OK`, at most 4 rounds. If it still fails, delete that draft file, set the topic `status` to `"needs_review"` with a short `"note"`, and move on to the next queued topic.
   - Before saving, reread the Persian text once as a picky Persian editor. Check ZWNJ (نیم‌فاصله), Persian punctuation, and no Arabic ي/ك. Cut sentences that sound translated or machine-written.
6. Update the bookkeeping:
   - In `topics.json`, set each drafted topic to `"status": "drafted"` and add `"drafted": "<date>"`.
   - Append both language versions to `site/articles.json`:
     `{"slug": ..., "lang": "fa", "url": "/blog/<slug>/", "title": ..., "image_prompt": "..."}` and
     `{"slug": ..., "lang": "en", "url": "/en/blog/<slug>/", "title": ...}`.
7. If fewer than 3 topics with `"cluster": "politics"` are still queued, add 6 new ones at the end of the file, with `"cluster": "politics"`, `"track": "political-psychology"`, `"byline": "zeynab"` and no `hub`. Each is a real psychological experience of Iranians abroad that comes from politics or political news (news stress, family or friendship conflicts over politics, guilt, collective grief, burnout, hope and helplessness, elections in the country they live in), never a political question itself. No names of politicians, parties or groups in the slug, keywords or angle.
   Then: if fewer than 4 topics with `"cluster": "lgbtq"` are still queued, add 8 new ones at the end of the file, with `"cluster": "lgbtq"`, `"track": "lgbtq"`, `"region": "other"`, a slug that starts with `lgbtq-`, and a `hub` that is `/lgbtq/` or one of its seven topic pages (spread them across the pages). Each is a real question LGBTQ+ Iranians abroad, or their parents and spouses, ask about family, shame, loneliness, gender identity, relationships or marriage. The angle describes the experience and what therapy helps with; it never endorses an orientation, relationship or decision, and never mentions marriage equality, having children, Iran's laws or politics. Do not repeat an existing topic.
   Then: if fewer than 24 queued topics have a `hub`, add 30 new ones. Put them **right after the last queued topic that has a `hub`** (before the general topics without one), in the order Australia, USA, other, Australia, USA, other… Each new topic:
   - continues the ID numbering;
   - has a unique English slug;
   - has `hub`: a page that exists in `site/links.json` (`/cities/...` or `/countries/...`), and `region`: `australia` (Australia; Perth comes up most — give it more than its share), `usa`, or `other` (Canada, UK, Germany, Netherlands, Sweden, Turkey, UAE, Armenia, New Zealand and the rest of the location pages);
   - is a real problem in a real place (work, study, housing, couple, family, weather, visa wait, loneliness…), never "Iranian psychologist in <city>" — that is the city page's own keyword;
   - stays in the same four clusters (country / migration / online / family);
   - follows the keyword rules in the guide: real search phrases Iranians abroad use, not "free/chat" phrases, not cities inside Iran;
   - does not duplicate an existing topic or article, and does not repeat an angle another city already has (no "loneliness in X" for every city);
   - has `"status": "queued"`.
8. Commit with the message `drafts: <date> <slug>` and push to `main`.
   - If the push is rejected, pull with rebase and push again, once.
9. The website server picks up new files in `drafts/` within 15 minutes and sends them to Telegram for approval. Do not touch anything else.

Final message: one line per article (slug and Persian title), or the reason nothing was written.

The website publishes approved articles at the times in `site/schedule.json`. Do not edit that file.

## On-demand mode (the "✍️ new article" button in Telegram)

A second scheduled task runs every hour.

1. Attach and clone the repo as in step 1 (`git clone --depth 1`), then read `requests.json` at the repo root. It looks like `{"pending": 1, "updated": "..."}`.
   - If the file is missing, or `pending` is 0 or missing, stop immediately and write nothing.
2. If `pending` is greater than 0, write `min(pending, 2)` articles following steps 1–9 above, with these differences:
   - Ignore the daily count in step 3 (on-demand drafts do not count toward the daily article).
   - Take the next queued topics, skipping any that already have a draft file, any with `"cluster": "politics"` (those come only from the monthly rule) and any with `"cluster": "lgbtq"` (those come only from the weekly rule). The repeat check in step 4 applies here too.
   - Add `"on_demand": true` to the top level of each draft JSON.
   - Commit message: `drafts (on demand): <date> <slugs>`.
3. Never edit `requests.json`. The website server lowers `pending` by itself when it receives a draft marked `on_demand`. If your push is rejected because the server changed `requests.json` meanwhile, pull with rebase and push again.

## Update mode (one published article rewritten in place)

Google already knows these pages. A better version of a page that gets impressions is worth more than a new page that waits weeks to be crawled. The server keeps the address, the cover, the author and the publish date, and shows the update date on the page.

1. Read `site/update-queue.json`. Take the first entry with `"status": "queued"`. Its `slug` is a published article (Persian `/blog/<slug>/`, English `/en/blog/<slug>/`); its `why` says what Search Console shows for it.
2. Open both live pages (`https://iranian.nikmindclinic.com/blog/<slug>/` and `/en/blog/<slug>/`) and read them in full. If a page cannot be opened, start from `drafts/*-<slug>.json` (older text; the live page may have newer edits). Keep everything that is good: the article is being improved, not replaced.
3. Write `drafts/<today>-<slug>.json` in the usual format with these differences:
   - top level: `"update_of": "<slug>"` (same as `slug`) and `"update_note"`: one Persian line for the approver saying what changed (e.g. «جواب در شروع، دو منبع WHO و NHS، تیترهای قالبی عوض شد، لینک صفحه‌ی پرت استرالیا»);
   - no `image_prompt` and no `image_queries` are needed (the cover stays); no `byline` unless the article is political;
   - same `slug`; keep the primary keyword; the title may be sharpened but must keep the keyword.
4. Every update must fix all of these, in both languages:
   - **Answer first:** the first 2–3 sentences answer the title's question directly (guide, «شروع مقاله»). Scene openings («نیمه‌شب است…», "It's 9 p.m.…", «… را تصور کن») move to paragraph 2 or go.
   - **Sources:** at least 2 real outside sources per language that you opened in this run and that say what the sentence says, linked on that sentence (guide, «منبع بیرونی»). Clinical claims (what a condition is, what helps, when to get help) get the source first.
   - **Headings:** replace stock headings («از کجا شروع کنی»، «کی وقت کمک گرفتن است»، «حرف آخر»، "Where to start", "When to get support", "A last word") with headings that say something specific about this topic.
   - **Links:** the article links to its own city or country page (Persian and `/en` English) when it is about a place; English links go to English pages. Add the pillar page `/blog/mental-health-after-immigration/` only if it is listed in `site/links.json`.
   - Everything else in the guide still applies (banned phrases, no client stories, no prices, emergency paragraph on high-risk topics).
5. Run `python3 tools/check.py drafts/<file>.json` until it prints `OK` (at most 4 rounds). If it still fails, delete the file, set the queue entry to `"status": "needs_review"` with a short `"note"`, and stop.
6. In `site/update-queue.json` set the entry to `"status": "drafted"` and `"drafted": "<today>"`. Do not touch `topics.json` or `site/articles.json` (the article is already listed).
7. Commit `drafts (update): <date> <slug>` and push to `main`, as in step 8.
