# Drafts on hold

Drafts here are finished and checked but must not reach the server yet (the server reads only `drafts/`).

- `2026-12-12-mental-health-after-immigration.json`: the pillar page «سلامت روان بعد از مهاجرت» (Persian + English) that replaces the
  older WordPress page at the same address (`"replace_legacy": true`). It needs kit 1.5.0 on the server: an older kit refuses it
  because the address already exists, and a refused file is never read again. Move it to `drafts/` (with today's date in the file
  name and `"date"`) once https://iranian.nikmindclinic.com/blog/kit-version.txt shows 1.5.0, and add its two lines to
  `site/articles.json`. It waits for approval in Telegram; the old page stays until then.
