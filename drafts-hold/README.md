# Drafts on hold

Drafts here are finished and checked but must not reach the server yet (the server reads only `drafts/`).

- `2026-12-12-mental-health-after-immigration.json`: the pillar page «سلامت روان بعد از مهاجرت» (Persian + English) that replaces the
  older WordPress page at the same address (`"replace_legacy": true`). It needs kit 1.5.0 on the server: an older kit refuses it
  because the address already exists, and a refused file is never read again. Move it to `drafts/` (with today's date in the file
  name and `"date"`) once https://iranian.nikmindclinic.com/blog/kit-version.txt shows 1.5.0, and add its two lines to
  `site/articles.json`. It waits for approval in Telegram; the old page stays until then.

- `resubmit-culture-shock-usa.json`, `resubmit-persian-psychologist-australia.json`, `resubmit-winter-blues-melbourne.json`,
  `resubmit-turkey-residence-permit-stress.json` (2026-12-20/21): finished rewrites the server refused because their English version is in `site/retired.json` (kit 1.5.5 looked
  only at the post list, which leaves retired posts out). Kit 1.5.6 accepts them. The daily task resubmits them once
  kit-version.txt shows 1.5.6 (prompts/daily-task.md, step 3, «Held rewrites first»).
