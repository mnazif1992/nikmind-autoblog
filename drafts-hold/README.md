# Drafts on hold

Drafts here are finished and checked but must not reach the server yet (the server reads only `drafts/`).

- `2026-12-12-mental-health-after-immigration.json`: the pillar page «سلامت روان بعد از مهاجرت» (Persian + English) that replaces the
  older WordPress page at the same address (`"replace_legacy": true`). It needs kit 1.5.0 on the server: an older kit refuses it
  because the address already exists, and a refused file is never read again. Move it to `drafts/` (with today's date in the file
  name and `"date"`) once https://iranian.nikmindclinic.com/blog/kit-version.txt shows 1.5.0, and add its two lines to
  `site/articles.json`. It waits for approval in Telegram; the old page stays until then.

- Five rewrites of 2026-12-23 and 2026-12-24 (`international-student-stress-melbourne`, `phd-student-mental-health-usa`,
  `raising-iranian-kids-in-texas`, `iranian-american-parents-and-kids`, `iranian-students-in-italy-stress`): the kit was paused
  when they were pushed and never read them, and on 2026-12-25 their articles were merged into other pages (site/retired.json,
  kit/hosts/nikmind/merge-59.py). They stay here for the record and must not go back to `drafts/`: the kit would reject each one
  ("no published article") and three such rejections in a row pause it again.
