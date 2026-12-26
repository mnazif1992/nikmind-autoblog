<?php
// Nik-Negar kit — shared actions used by the cron runner, the Telegram webhook and the Telegram panel (Mini App).
declare(strict_types=1);
require_once __DIR__ . '/lib.php';
require_once __DIR__ . '/ondemand.php';
require_once __DIR__ . '/access.php';
require_once __DIR__ . '/topics.php';
require_once __DIR__ . '/review.php';
require_once __DIR__ . '/livecovers.php';

/* ---------------- locking ---------------- */
function with_state(callable $fn, int $waitSec = 40) {
    @mkdir(AB . '/state', 0700, true);
    $lock = fopen(AB . '/state/run.lock', 'c');
    $t = time();
    while (!flock($lock, LOCK_EX | LOCK_NB)) { if (time() - $t > $waitSec) return null; usleep(250000); }
    try { $s = state_load(); $r = $fn($s); state_save($s); return $r; }
    finally { flock($lock, LOCK_UN); fclose($lock); }
}
function auto_mode(array $s): bool { return review_first() ? false : (array_key_exists('auto_publish', $s) ? (bool)$s['auto_publish'] : !REQUIRE_APPROVAL); }
function panel_url(): string { return SITE . '/' . PANEL_DIR . '/app/'; }

/* ---------------- keyboards ---------------- */
function draft_buttons(string $key, string $status, string $byline = '', bool $review = false): array {
    $rev = $review && in_array($status, ['published', 'applied'], true) ? [[['text' => '🩺 بازبینی کردم', 'callback_data' => "y:$key"]]] : [];
    $edit = ['text' => '✏️ ویرایش متن و عکس', 'web_app' => ['url' => panel_url() . '?edit=' . $key]];   // opens the panel straight in this article's editor
    // who the article goes out under; a tap opens the list of the site's authors on this message
    $by = [['text' => '✍️ نویسنده: ' . byline_name(lang1(), $byline ?: byline_default()), 'callback_data' => "w:$key"]];
    if ($status === 'pending') return [[['text' => '🚀 انتشار همین حالا', 'callback_data' => "n:$key"], ['text' => '⏱ در نوبت بعدی', 'callback_data' => "p:$key"]],
                                       [$edit, ['text' => '❌ رد', 'callback_data' => "r:$key"]], $by];
    if ($status === 'queued') return [[['text' => '🚀 انتشار همین حالا', 'callback_data' => "n:$key"], ['text' => '❌ رد', 'callback_data' => "r:$key"]], [$edit], $by];
    if ($status === 'published') return array_merge($rev, [$by]);
    if ($status === 'applied') return array_merge([[['text' => '↩️ برگردان به نسخه‌ی قبل', 'callback_data' => "b:$key"]]], $rev);
    return [];
}
function set_buttons(array $s, string $key): void {
    $kb = draft_buttons($key, $s['drafts'][$key]['status'] ?? '', (string)($s['drafts'][$key]['byline'] ?? ''), review_wanted($s, $key));
    foreach ($s['drafts'][$key]['msgs'] ?? [] as [$c, $m]) tg('editMessageReplyMarkup', ['chat_id' => $c, 'message_id' => $m, 'reply_markup' => ['inline_keyboard' => $kb]]);
}
function settings_text(array $s): string {
    return "⚙️ <b>تنظیمات</b>\n\nحالت انتشار: " . (review_first() ? '🩺 <b>با تأیید بازبین</b> — هیچ مقاله‌ای بی‌تأیید متن و عکس منتشر نمی‌شود' : (auto_mode($s) ? '🤖 <b>خودکار</b> — پیش‌نویس‌ها بدون تأیید در نوبت منتشر می‌شوند' : '👀 <b>با بازبینی</b> — هر پیش‌نویس منتظر تأیید توست'))
        . "\nوضعیت: " . (!empty($s['paused']) ? '⏸ متوقف' : '▶️ فعال')
        . (review_first() ? "\nنوبت مقاله‌ی تازه: " . next_new_text($s) : "\nنوبت‌های امروز: " . implode(' و ', array_map(fn($t) => fa_digits(date('H:i', $t)), todays_slots($s))))
        . "\nاعضا: " . fa_digits((string)count($s['chat_ids'])) . ' نفر · /members';
}
function settings_buttons(array $s): array {
    return array_merge(review_first() ? [] : [[auto_mode($s) ? ['text' => '👀 برگرد به بازبینی دستی', 'callback_data' => 'm:manual'] : ['text' => '🤖 انتشار خودکار (بدون تأیید)', 'callback_data' => 'm:auto']]],
           [[!empty($s['paused']) ? ['text' => '▶️ ادامه', 'callback_data' => 's:resume'] : ['text' => '⏸ توقف موقت', 'callback_data' => 's:pause']],
            [['text' => '🗂 باز کردن پنل نیک‌نگار', 'web_app' => ['url' => panel_url()]]]]);
}

function draft_body(array $a): string {
    if (!empty($a['update_of'])) return update_body($a);
    $p = $a[lang1()];
    $t = '<b>' . h($p['title']) . "</b>\n" . h($p['meta_description']) . "\n";
    $legacy = !empty($a['replace_legacy']);
    foreach (langs() as $l) {
        $t .= "\n" . h(L($l)['label']) . ': ' . ($l === lang1() ? '' : h($a[$l]['title']) . ' · ') . fa_digits((string)$a[$l]['words']) . ' کلمه · '
            . h($a[$l]['primary_keyword']) . (!empty($a[$l]['sources']) ? ' · منبع ' . fa_digits((string)count($a[$l]['sources'])) : '') . "\n"
            . ($legacy ? page_url($l, $a['slug'], (string)($a['key'] ?? ''), true) : post_url($l, $a['slug'])) . "\n";
    }
    $t .= quality_line($a);
    if ($legacy) $t .= "\nصفحه‌ی قدیمی همین نشانی تا تأیید سر جایش می‌ماند؛ با انتشار، این مقاله جایش را می‌گیرد و نسخه‌ی قدیمی به پشتیبان می‌رود.";
    return $t . source_warn_text($a) . "\nپیش‌نمایش‌ها فعلاً از دید گوگل مخفی‌اند.";
}
/** Outside links in an article body (sources), counted the same way for the old and the new text. */
function source_count(string $html): int {
    $host = preg_quote((string)parse_url(SITE, PHP_URL_HOST), '#');
    preg_match_all('#href="https?://(?!(?:www\.)?' . $host . ')[^"]+"#i', $html, $m);
    return count(array_unique($m[0]));
}
/** Approval message of an update: old vs new size and sources, the live page and the hidden preview of the new text. */
/** "فارسی: ۱۲۴۹ → ۱۳۱۰ کلمه، منبع ۰ → ۲" for the message after an automatic update. */
function update_stats_line(array $d): string {
    $out = [];
    foreach ((array)($d['stats'] ?? []) as $l => $st) $out[] = h(L((string)$l)['label']) . ': ' . fa_digits((string)$st[0]) . ' ← ' . fa_digits((string)$st[1]) . ' کلمه، منبع ' . fa_digits((string)$st[2]) . ' ← ' . fa_digits((string)$st[3]);
    return implode(' · ', $out);
}
function update_body(array $a): string {
    $p = $a[lang1()];
    $t = '<b>' . h($p['title']) . "</b>\n";
    if (!empty($a['update_note'])) $t .= h($a['update_note']) . "\n";
    foreach (langs() as $l) {
        $st = $a['update_stats'][$l] ?? [];
        $t .= "\n" . h(L($l)['label']) . ': ' . fa_digits((string)($st['words'][0] ?? '?')) . ' ← ' . fa_digits((string)$a[$l]['words']) . ' کلمه · منبع بیرونی '
            . fa_digits((string)($st['src'][0] ?? '?')) . ' ← ' . fa_digits((string)source_count((string)($a[$l]['body_clean'] ?? ''))) . "\n"
            . 'صفحه‌ی فعلی: ' . post_url($l, $a['slug']) . "\n" . 'نسخه‌ی تازه: ' . page_url($l, $a['slug'], (string)($a['key'] ?? ''), true) . "\n";
    }
    return $t . quality_line($a) . source_warn_text($a) . "\nتا تأیید نشود، صفحه‌ی منتشرشده دست نمی‌خورد. نشانی صفحه عوض نمی‌شود و تاریخ «به‌روزرسانی» روی صفحه می‌آید.";
}
/** Updates of articles credited to these authors go live without approval (site.json "auto_update_bylines", default: the
 *  editorial team). Updates of articles under a person's name, e.g. the clinic's lead psychologist, still wait for approval. */
function update_auto(array $a): bool { return in_array(byline_of($a), (array)site('auto_update_bylines', ['team']), true); }
/** One line for the approval message, so the reader spends the time on the text, not on counting sources (idea 17). */
function quality_line(array $a): string {
    $p = $a[lang1()] ?? [];
    if (!isset($p['short_answer']) && empty($p['sources'])) return '';          // an older-style draft: nothing to score
    $bits = [];
    $sa = trim((string)($p['short_answer'] ?? ''));
    $bits[] = 'جواب کوتاه ' . ($sa !== '' ? '✓' : '✗');
    $src = (array)($p['sources'] ?? []);
    $top = count(array_filter($src, fn($x) => in_array($x['type'] ?? '', ['guideline', 'review'], true)));
    $bits[] = 'منبع ' . fa_digits((string)count($src)) . ($src ? '، راهنما یا مرور ' . fa_digits((string)$top) : '');
    if (!empty($a['clinical'])) $bits[] = 'بالینی، بخش کمک ' . (trim((string)($p['help_heading'] ?? '')) !== '' ? '✓' : '✗');
    $bits[] = fa_digits((string)($p['words'] ?? 0)) . ' کلمه';
    $w = count((array)($a['source_warnings'] ?? []));
    if ($w) $bits[] = 'هشدار منبع ' . fa_digits((string)$w);
    return "\n🔎 " . implode(' · ', $bits);
}

/* ---------------- scientific review («بازبینی کردم», only the registered reviewer) ---------------- */
/** The review button shows under clinical articles that are live and not yet reviewed, once a reviewer is set (/reviewer). */
function review_wanted(array $s, string $key): bool {
    if (empty($s['reviewer']['cid'])) return false;
    $d = $s['drafts'][$key] ?? [];
    return !empty($d['clinical']) && empty($d['reviewed']) && in_array($d['status'] ?? '', ['published', 'applied'], true);
}
/** The key whose stored text is the live article: the original draft for an applied update, else the key itself. */
function live_key(array $s, string $key): string {
    $d = $s['drafts'][$key] ?? [];
    if (!empty($d['update_of'])) return (string)($d['orig'] ?? '') ?: orig_key($s, (string)($d['slug'] ?? ''));
    return $key;
}
function mark_reviewed(array &$s, string $key, string $note = ''): void {
    $lk = live_key($s, $key);
    if ($lk === '') throw new RuntimeException('مقاله‌ی منتشرشده‌ی این پیام پیدا نشد');
    $a = live_dates(draft_load($lk));
    $by = (string)($s['reviewer']['author'] ?? 'main');
    $date = (string)($s['drafts'][$key]['reviewed'] ?? '') ?: date('Y-m-d');
    foreach (langs() as $l) {
        $a[$l]['reviewed'] = ['by' => $by, 'date' => $date, 'note' => mb_substr(trim(strip_tags($note)), 0, 600)];
        write_file(page_dir($l, $a['slug']) . '/index.html', render_article($l, $a[$l], true));
    }
    draft_store($lk, $a);
    $s['drafts'][$key]['reviewed'] = $date;
    $s['drafts'][$lk]['reviewed'] = $date;
    set_buttons($s, $key);
    logline("reviewed {$a['slug']} by $by" . ($note !== '' ? ' with note' : ''));
}
function set_reviewer(array &$s, string $cid): string {
    if ($cid === '0' || $cid === '') { $s['reviewer'] = null; return 'بازبین برداشته شد'; }
    if (!in_array((int)$cid, $s['chat_ids'], true)) return 'این شخص عضو ربات نیست';
    $s['reviewer'] = ['cid' => (int)$cid, 'author' => (string)site('reviewer_author', 'main')];
    tg('sendMessage', ['chat_id' => (int)$cid, 'parse_mode' => 'HTML', 'text' => '🩺 شما بازبین علمی مقاله‌های نیک‌نگار شدید.' . "\n\n"
        . 'زیر پیام مقاله‌های بالینیِ منتشرشده دکمه‌ی «🩺 بازبینی کردم» می‌آید. بعد از خواندن واقعی مقاله آن را بزنید؛ نام و تاریخ بازبینی روی صفحه می‌نشیند و می‌توانید دو سه جمله یادداشت بازبین هم بفرستید.']);
    return '✔︎ بازبین: ' . (string)($s['members'][$cid]['name'] ?? $cid);
}
function reviewer_buttons(array $s): array {
    $rows = [];
    foreach ($s['chat_ids'] as $c) $rows[] = [['text' => (($s['reviewer']['cid'] ?? 0) === $c ? '✔︎ ' : '') . (string)($s['members'][(string)$c]['name'] ?? $c), 'callback_data' => "q:$c"]];
    $rows[] = [['text' => '🚫 بدون بازبین', 'callback_data' => 'q:0']];
    return $rows;
}

/* ---------------- pruning suggestions (site/prune.json in the content repo, idea 14) ---------------- */
/** site/prune.json: {"candidates": [{"slug": "...", "reason": "۸ هفته بی‌نمایش"}]}, written by whoever reads Search Console.
 *  Each new candidate comes once to the team with two buttons: out of Google's index (added to site/retired.json) or keep. */
function prune_tick(array &$s): void {
    if (!gh_can_write() || time() - (int)($s['prune_checked'] ?? 0) < 3600) return;
    $s['prune_checked'] = time();
    $r = gh_api('GET', '/contents/site/prune.json?ref=main');
    if ($r['code'] !== 200) return;
    $j = json_decode((string)base64_decode((string)($r['json']['content'] ?? '')), true);
    foreach ((array)($j['candidates'] ?? []) as $c) {
        $slug = (string)($c['slug'] ?? '');
        if (!preg_match('/^[a-z0-9-]+$/', $slug) || isset($s['prune'][$slug])) continue;
        $p = null;
        foreach (posts(lang1()) as $x) if ($x['slug'] === $slug) $p = $x;
        if (!$p) { $s['prune'][$slug] = ['status' => 'gone', 'at' => date('c')]; continue; }
        $s['prune'][$slug] = ['status' => 'asked', 'at' => date('c')];
        tg_all($s, '✂️ <b>پیشنهاد هرس:</b> ' . h((string)$p['title']) . "\n" . post_url(lang1(), $slug) . "\n" . h((string)($c['reason'] ?? '')),
            [[['text' => '🚫 بیرون از ایندکس', 'callback_data' => "z:$slug"], ['text' => '✅ بماند', 'callback_data' => "Z:$slug"]]]);
    }
}
/** Adds a slug (all languages) to site/retired.json; the kit applies it within minutes. */
function retire_slug(array &$s, string $slug): bool {
    for ($i = 0; $i < 3; $i++) {
        $cur = gh_api('GET', '/contents/site/retired.json?ref=main');
        if ($cur['code'] !== 200) return false;
        $j = json_decode((string)base64_decode((string)$cur['json']['content']), true);
        if (!is_array($j)) return false;
        foreach (langs() as $l) { $list = (array)($j['noindex'][$l] ?? []); if (!in_array($slug, $list, true)) $list[] = $slug; $j['noindex'][$l] = $list; }
        $body = json_encode($j, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT) . "\n";
        $put = gh_api('PUT', '/contents/site/retired.json', ['message' => "retired: $slug (pruned from Telegram)", 'branch' => 'main', 'content' => base64_encode($body), 'sha' => (string)$cur['json']['sha']]);
        if (in_array($put['code'], [200, 201], true)) return true;
        if (!in_array($put['code'], [409, 422], true)) return false;
        usleep(700000);
    }
    return false;
}

/** Puts the text from before an applied update back on the live page (one tap in the messenger). */
function rollback_update(array &$s, string $key): void {
    $d = &$s['drafts'][$key];
    if (!empty($d['legacy_prev']) && ($d['status'] ?? '') === 'published') {      // a rewrite that replaced an old page of the site
        foreach ((array)$d['legacy_prev'] as $l => $f) if (is_file($f)) write_file(L($l)['dir'] . '/' . $d['slug'] . '/index.html', (string)file_get_contents($f));
        indexnow(array_map(fn($l) => post_url($l, (string)$d['slug']), array_keys((array)$d['legacy_prev'])));
        $d['status'] = 'rolled_back';
        set_buttons($s, $key);
        tg_all($s, '↩️ <b>صفحه‌ی قبلی برگشت:</b> ' . h((string)($d['title'] ?? $d['slug'])) . "\n" . post_url(lang1(), (string)$d['slug']) . actor_note($s));
        logline("rolled back legacy rewrite {$d['slug']} ($key)");
        return;
    }
    if (($d['status'] ?? '') !== 'applied') { tg_all($s, 'این به‌روزرسانی قبلاً برگردانده شده یا هنوز منتشر نشده.'); return; }
    $last = null;
    foreach ((array)($s['updated'] ?? []) as $u) if (($u['slug'] ?? '') === ($d['slug'] ?? '')) $last = $u;
    if (($last['key'] ?? '') !== $key) { tg_all($s, '↩️ برنگشت: این مقاله بعد از این، یک به‌روزرسانی تازه‌تر هم گرفته. اول آن را برگردان.'); return; }
    $prev = json_load(AB . '/backups/updates/' . (string)($d['prev'] ?? '-'), []);
    $orig = (string)($d['orig'] ?? '');
    if (!$prev || $orig === '') { tg_all($s, '↩️ برنگشت: نسخه‌ی قبلی این مقاله روی سرور پیدا نشد.'); return; }
    $prev = live_dates($prev);
    foreach (langs() as $l) {
        write_file(page_dir($l, (string)$prev['slug']) . '/index.html', render_article($l, $prev[$l], true));
        refresh_side_effects($l, $prev[$l]);
    }
    indexnow(array_map(fn($l) => post_url($l, (string)$prev['slug']), langs()));
    draft_store($orig, $prev);
    $s['drafts'][$orig]['title'] = $prev[lang1()]['title'];
    $d['status'] = 'rolled_back';
    set_buttons($s, $key);
    tg_all($s, '↩️ <b>نسخه‌ی قبل برگشت:</b> ' . h($prev[lang1()]['title']) . "\n" . post_url(lang1(), (string)$prev['slug']) . actor_note($s));
    logline("rolled back update {$prev['slug']} ($key)");
}
/** True while a draft is an update that has not gone live yet: its pages are previews under _update/. */
function update_preview(array $s, string $key): bool {
    return (!empty($s['drafts'][$key]['update_of']) || !empty($s['drafts'][$key]['legacy'])) && in_array($s['drafts'][$key]['status'] ?? '', ['pending', 'queued'], true);
}
/** Key of the draft that published an article, so an update can take over its cover, author and publish date. */
function orig_key(array $s, string $slug): string {
    foreach (array_reverse((array)($s['published'] ?? [])) as $p)
        if (($p['slug'] ?? '') === $slug && !empty($p['key']) && empty($s['drafts'][$p['key']]['update_of']) && ($s['drafts'][$p['key']]['status'] ?? '') === 'published') return (string)$p['key'];
    return '';
}
function draft_msg(array $s, array $a, bool $queued): string {
    if (!empty($a['update_of'])) return ($queued ? "⏱ <b>به‌روزرسانی در صف انتشار</b> (" . next_slot_text($s) . ")\n\n" : "♻️ <b>به‌روزرسانی منتظر تأیید</b>\n\n") . update_body($a);
    return ($queued ? "⏱ <b>پیش‌نویس در صف انتشار</b> (" . next_slot_text($s) . ")\n\n" : "📝 <b>پیش‌نویس منتظر تأیید</b>\n\n") . draft_body($a);
}

/* ---------------- publish schedule from the content repo ---------------- */
/** Checked copy of site/schedule.json, or null if it is unusable. Times "HH:MM", 1–8 of them, at least an hour apart. */
function schedule_clean($j): ?array {
    if (!is_array($j)) return null;
    $out = [];
    if (isset($j['publish_slots'])) {
        $t = array_values(array_unique(array_map('strval', (array)$j['publish_slots'])));
        sort($t);
        if (!$t || count($t) > 8) return null;
        foreach ($t as $i => $x) {
            if (!preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', $x)) return null;
            if ($i && strtotime("2000-01-01 $x") - strtotime('2000-01-01 ' . $t[$i - 1]) < 3600) return null;
        }
        $out['publish_slots'] = $t;
    }
    if (isset($j['posts_per_day'])) {
        $n = (int)$j['posts_per_day'];
        if ($n < 1 || $n > 10) return null;
        $out['posts_per_day'] = $n;
    }
    if (isset($j['daily_write_time'])) {
        if (!preg_match('/^([01]\d|2[0-3]):[0-5]\d$/', (string)$j['daily_write_time'])) return null;
        $out['daily_write_time'] = (string)$j['daily_write_time'];
    }
    if (isset($j['new_articles_closed_until'])) {          // the "✍️ new article" button is closed until this day (Y-m-d)
        if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', (string)$j['new_articles_closed_until'])) return null;
        $out['new_articles_closed_until'] = (string)$j['new_articles_closed_until'];
    }
    if (isset($j['slot_jitter_minutes'])) {                // [lo, hi] minutes each publish time moves; [0, 0] = exact times
        $v = array_map('intval', (array)$j['slot_jitter_minutes']);
        if (count($v) !== 2 || $v[0] < 0 || $v[1] < $v[0] || $v[1] > 60) return null;
        $out['slot_jitter_minutes'] = $v;
    }
    if (isset($j['weekly_report'])) $out['weekly_report'] = (bool)$j['weekly_report'];
    if (isset($j['legacy_in_lists'])) $out['legacy_in_lists'] = (bool)$j['legacy_in_lists'];
    if (isset($j['auto_legacy'])) $out['auto_legacy'] = (bool)$j['auto_legacy'];
    if (isset($j['review_first'])) $out['review_first'] = (bool)$j['review_first'];      // Nik-Negar 3 (review.php): nothing goes live without the reviewer's yes
    if (isset($j['new_per_week'])) {                       // ceiling of new articles in any 7 days; 0 = no ceiling
        $n = (int)$j['new_per_week'];
        if ($n < 0 || $n > 14) return null;
        $out['new_per_week'] = $n;
    }
    if (isset($j['min_words'])) {                          // shortest article the server accepts, instead of the number in site.json
        $n = (int)$j['min_words'];
        if ($n < 200 || $n > 2000) return null;
        $out['min_words'] = $n;
    }
    if (isset($j['auto_update_bylines'])) {               // authors whose updates go live without approval; [] = every update waits for approval
        $v = array_values(array_filter(array_map('strval', (array)$j['auto_update_bylines']), fn($x) => preg_match('/^[a-z0-9_-]{1,40}$/', $x)));
        if (count($v) > 10) return null;
        $out['auto_update_bylines'] = $v;
    }
    if (isset($j['announce'])) {                           // optional note for the team, sent once with the change message
        $a = trim((string)$j['announce']);
        if ($a !== '' && mb_strlen($a) <= 3000) $out['announce'] = $a;
    }
    return isset($out['publish_slots']) || isset($out['posts_per_day']) || isset($out['daily_write_time']) ? $out : null;
}
/** Picks up site/schedule.json from the content repo, so publish times can change without touching the host. No file = site.json values. */
function sync_schedule(array &$s): void {
    $f = AB . '/state/repo-schedule.json';
    $r = gh_api('GET', '/contents/site/schedule.json?ref=main');
    if ($r['code'] === 404) {
        if (is_file($f)) { @unlink($f); unset($s['slots']); logline('site/schedule.json removed: back to site.json times'); tg_all($s, '🕒 برنامه‌ی انتشار به حالت پیش‌فرض سایت برگشت.'); }
        return;
    }
    if ($r['code'] !== 200) return;
    $c = schedule_clean(json_decode((string)base64_decode((string)($r['json']['content'] ?? '')), true));
    if ($c === null) { if (($s['schedule_bad'] ?? '') !== date('Y-m-d')) { $s['schedule_bad'] = date('Y-m-d'); logline('site/schedule.json ignored: not valid'); } return; }
    $new = json_encode($c, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    $old = (string)@file_get_contents($f);
    if ($old === $new) return;
    $o = json_decode($old, true) ?: [];
    $same = fn(array $x) => array_intersect_key($x, ['publish_slots' => 1, 'posts_per_day' => 1, 'daily_write_time' => 1, 'slot_jitter_minutes' => 1]);
    $timesChanged = $same($o) !== $same($c);
    $note = ($c['announce'] ?? '') !== '' && ($c['announce'] ?? '') !== ($o['announce'] ?? '')
        ? "\n\n" . preg_replace('/\*([^*\n]+)\*/u', '<b>$1</b>', h($c['announce'])) : '';
    @mkdir(AB . '/state', 0700, true);
    file_put_contents($f, $new);
    foreach ($c as $k => $v) $GLOBALS['NN_SITE'][$k] = $v;
    if ($timesChanged) unset($s['slots']);                // today's times are drawn again from the new list
    logline('publish schedule from repo: ' . $new);
    if (!$timesChanged && $note === '') return;
    tg_all($s, '🕒 <b>' . ($timesChanged ? 'برنامه‌ی انتشار عوض شد' : 'برنامه‌ی انتشار') . '</b>' . (isset($c['posts_per_day']) ? "\nمقاله در روز: " . fa_digits((string)$c['posts_per_day']) : '')
        . "\nنوبت‌های امروز: " . implode('، ', array_map(fn($t) => fa_digits(date('H:i', $t)), todays_slots($s))) . $note);
}

/* ---------------- drafts from GitHub / inbox ---------------- */
/** Picks up site/retired.json from the content repo: {"noindex": {"fa": ["slug", …], "en": […]}}.
 *  A listed post leaves the blog index, the home block, the sitemap, the feed and the "more articles" blocks, and its page
 *  gets "noindex, follow". The page and its address stay as they are. A slug taken off the list comes back the same way.
 *  No file, a broken file, or a list that would leave a language with no post at all: nothing changes. */
function sync_retired(array &$s): void {
    $r = gh_api('GET', '/contents/site/retired.json?ref=main');
    if ($r['code'] !== 200) return;
    $raw = (string)base64_decode((string)($r['json']['content'] ?? ''));
    $j = json_decode($raw, true);
    // Checked on every run (cheap when nothing is due): an article on the list that is published later leaves the lists within minutes.
    if (!is_array($j) || !is_array($j['noindex'] ?? null)) {
        if (($s['retired_bad'] ?? '') !== md5($raw)) { logline('site/retired.json ignored: not valid'); $s['retired_bad'] = md5($raw); }
        return;
    }
    $report = [];
    foreach (langs() as $lang) {
        $want = array_values(array_unique(array_filter(array_map('strval', (array)($j['noindex'][$lang] ?? [])), fn($x) => (bool)preg_match('/^[a-z0-9-]{1,120}$/', $x))));
        $posts = posts($lang); $ret = retired($lang);
        $out = array_values(array_filter($posts, fn($p) => in_array($p['slug'], $want, true)));
        $back = array_diff(array_keys($ret), $want);
        if (!$out && !$back) continue;
        if ($out && count($out) >= count($posts) + count($back)) { logline("site/retired.json ignored for $lang: it would leave no post"); continue; }
        $cats = []; $gone = []; $came = [];
        foreach ($out as $p) {
            $f = L($lang)['dir'] . '/' . $p['slug'] . '/index.html';
            if (is_file($f)) {
                $new = page_robots((string)file_get_contents($f), false);
                if ($new === null) { if (empty($s['retired_noted'][$lang][$p['slug']])) { $s['retired_noted'][$lang][$p['slug']] = 1; logline("retire {$p['slug']} ($lang) skipped: robots tag not found"); } continue; }
                write_file($f, $new);
            } else logline("retire {$p['slug']} ($lang): the page is gone (moved or redirected), taken off the lists only");
            $ret[$p['slug']] = $p; $gone[] = $p['slug']; $cats[(string)($p['cat'] ?? '')] = 1;
        }
        foreach ($back as $slug) {
            $p = $ret[$slug];
            $f = L($lang)['dir'] . '/' . $slug . '/index.html';
            $new = page_robots((string)@file_get_contents($f), true);
            if ($new === null) { if (empty($s['retired_noted'][$lang]["back:$slug"])) { $s['retired_noted'][$lang]["back:$slug"] = 1; logline("restore $slug ($lang) skipped: page or robots tag not found"); } continue; }
            write_file($f, $new);
            unset($ret[$slug]); $posts[] = $p; $came[] = $slug; $cats[(string)($p['cat'] ?? '')] = 1;
        }
        if (!$gone && !$came) continue;
        $posts = array_values(array_filter($posts, fn($p) => !in_array($p['slug'], $gone, true)));
        usort($posts, fn($x, $y) => strcmp((string)$y['date'], (string)$x['date']));      // newest first, as posts_add keeps it (stable sort)
        json_save(AB . "/state/retired-$lang.json", $ret);
        json_save(AB . "/state/posts-$lang.json", $posts);
        update_index($lang);
        try { update_home($lang); } catch (Throwable $e) { logline('home update failed: ' . $e->getMessage()); }
        write_sitemap($lang);
        write_file(L($lang)['dir'] . '/feed.xml', build_feed($lang));
        foreach (array_keys($cats) as $c) if ($c !== '') update_category($lang, $c);
        $changed = array_merge($gone, $came); $n = 0;
        foreach (array_merge($posts, array_values($ret)) as $p) {       // "more articles" blocks that showed a card that just left (or may now show one that came back)
            $f = L($lang)['dir'] . '/' . $p['slug'] . '/index.html';
            $html = (string)@file_get_contents($f);
            if (!preg_match('#<!--nn:related-->(.*?)<!--/nn:related-->#s', $html, $m)) continue;
            $hit = false;
            foreach ($gone as $g) if (str_contains($m[1], "/$g/")) { $hit = true; break; }
            if (!$hit && !($came && in_array($p['slug'], array_column($posts, 'slug'), true))) continue;
            $new = replace_region($html, 'related', related_cards($lang, $p['slug'], (string)($p['cat'] ?? '')));
            if ($new !== $html) { write_file($f, $new); $n++; }
        }
        logline("retired $lang: out " . (implode(',', $gone) ?: '-') . ' | back ' . (implode(',', $came) ?: '-') . " | related blocks rebuilt: $n");
        $report[] = h(L($lang)['name'] ?? $lang) . ': ' . num('fa', count($gone)) . ' بیرون، ' . num('fa', count($came)) . ' برگشت';
    }
    if ($report) tg_all($s, "🧹 <b>فهرست مقاله‌های بیرون از ایندکس گوگل به‌روز شد</b>\n" . implode("\n", $report)
        . "\nصفحه‌ها سر جایشان باز می‌مانند؛ فقط از فهرست بلاگ، صفحه‌ی اصلی و نقشه‌ی سایت برداشته شده‌اند.");
}
/* ---------------- Nik-Negar 2: sources are opened on the server ---------------- */
/** Allowed source domains from site/source-domains.json in the content repo (the guideline, review, official and study lists); null = no list. */
function source_domains(): ?array {
    static $d = false;
    if ($d !== false) return $d;
    if (GITHUB_REPO === '') return $d = null;
    $r = gh_api('GET', '/contents/site/source-domains.json?ref=main');
    $j = $r['code'] === 200 ? json_decode((string)base64_decode((string)($r['json']['content'] ?? '')), true) : null;
    if (!is_array($j)) return $d = null;
    $all = [];
    foreach (['guideline', 'review', 'official', 'study', 'allowed'] as $k) foreach ((array)($j[$k] ?? []) as $x) $all[] = strtolower(trim((string)$x));
    $d = array_values(array_unique(array_filter($all))) ?: null;
    return $d;
}
function host_allowed(string $url, array $allowed): bool {
    $h = strtolower((string)parse_url($url, PHP_URL_HOST));
    foreach ($allowed as $a) if ($h === $a || str_ends_with($h, '.' . $a)) return true;
    return false;
}
function plain_text(string $html): string {
    $t = preg_replace('#<(script|style|noscript)\b.*?</\1>#is', ' ', $html);
    $t = html_entity_decode(strip_tags((string)$t), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    return mb_strtolower(preg_replace('/[\s\x{00A0}\x{200C}]+/u', ' ', $t));
}
/** Opens every source of the draft at once. A missing page (404/410) or a domain off the list is an error; a publisher that does not
 *  answer the server, or a "شاهد" sentence not found on the page (PDFs, scripts), is only a warning shown with the approval message. */
function verify_sources(array &$a, array &$errors): void {
    $urls = [];
    foreach (langs() as $l) foreach ((array)($a[$l]['sources'] ?? []) as $x) $urls[$x['url']] = 1;
    if (!$urls) return;
    $allowed = source_domains();
    $mh = curl_multi_init(); $hs = [];
    foreach (array_keys($urls) as $u) {
        $c = curl_init($u);
        curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 5, CURLOPT_TIMEOUT => 15, CURLOPT_CONNECTTIMEOUT => 8,
            CURLOPT_USERAGENT => 'Mozilla/5.0 (compatible; nik-negar/' . KIT_VERSION . '; source check)', CURLOPT_ENCODING => '',
            CURLOPT_HTTPHEADER => ['Accept: text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8', 'Accept-Language: en,fa;q=0.8']]);
        curl_multi_add_handle($mh, $c); $hs[$u] = $c;
    }
    do { $st = curl_multi_exec($mh, $run); if ($run) curl_multi_select($mh, 1.0); } while ($run && $st === CURLM_OK);
    $res = [];
    foreach ($hs as $u => $c) {
        $res[$u] = ['code' => (int)curl_getinfo($c, CURLINFO_HTTP_CODE), 'type' => (string)curl_getinfo($c, CURLINFO_CONTENT_TYPE), 'body' => (string)curl_multi_getcontent($c)];
        curl_multi_remove_handle($mh, $c); curl_close($c);
    }
    curl_multi_close($mh);
    $warn = [];
    foreach (langs() as $l) foreach ((array)($a[$l]['sources'] ?? []) as $x) {
        $u = $x['url']; $r = $res[$u] ?? ['code' => 0, 'type' => '', 'body' => ''];
        if ($allowed !== null && !host_allowed($u, $allowed)) { $errors[] = strtoupper($l) . ": source domain not on site/source-domains.json: $u"; continue; }
        if (in_array($r['code'], [404, 410], true)) { $errors[] = strtoupper($l) . ": source page not found ({$r['code']}): $u"; continue; }
        $host = (string)parse_url($u, PHP_URL_HOST);
        if ($r['code'] < 200 || $r['code'] >= 300) { $warn[$u] = "$host جواب سرور را نداد (" . ($r['code'] ?: 'بی‌پاسخ') . ')'; continue; }
        $ev = trim((string)($x['evidence'] ?? ''));
        if ($ev === '' || stripos($r['type'], 'pdf') !== false) continue;
        $words = array_slice(preg_split('/\s+/u', mb_strtolower(preg_replace('/[\x{200C}]+/u', ' ', $ev))), 0, 8);
        if (count($words) >= 4 && !str_contains(plain_text($r['body']), implode(' ', $words))) $warn[$u] = "جمله‌ی شاهد در صفحه‌ی $host پیدا نشد";
    }
    $a['source_warnings'] = array_values($warn);
}
function source_warn_text(array $a): string {
    $w = (array)($a['source_warnings'] ?? []);
    return $w ? "\n⚠️ منبع: " . h(implode(' · ', array_slice($w, 0, 4))) . (count($w) > 4 ? ' …' : '') . "\n" : '';
}

function check_drafts(array &$s): void {
    $files = [];
    if (GITHUB_REPO !== '') {
        sync_schedule($s);
        try { sync_retired($s); } catch (Throwable $e) { logline('retired sync failed: ' . $e->getMessage()); }
        if (review_first()) sync_reviewers($s);
        if (review_first() && !reviewers()) { logline('review mode without site/reviewers.json: no draft is read until the file is there'); return; }
        $r = gh_api('GET', '/contents/drafts?ref=main');      // uses GH_TOKEN when set, so the content repo may be private
        if ($r['code'] === 200) $files = array_values(array_filter((array)$r['json'], fn($x) => ($x['type'] ?? '') === 'file'));
        elseif ($r['code'] !== 404) logline('github list failed ' . $r['code']);
    }
    foreach (glob(AB . '/inbox/*.json') ?: [] as $p) $files[] = ['name' => basename($p), 'local' => $p];
    usort($files, fn($x, $y) => strcmp($x['name'], $y['name']));
    foreach ($files as $f) {
        if (!str_ends_with($f['name'], '.json')) continue;
        $key = substr(md5($f['name']), 0, 10);
        if (isset($s['drafts'][$key])) continue;
        if (isset($f['local'])) $raw = (string)file_get_contents($f['local']);
        else { $g = gh_api('GET', '/contents/' . rawurlencode('drafts') . '/' . rawurlencode($f['name']) . '?ref=main'); $raw = (string)base64_decode((string)($g['json']['content'] ?? '')); }
        $d = json_decode($raw, true);
        $errors = []; $warnings = [];
        if (isset($g) && !isset($f['local']) && $g['code'] !== 200) { logline("draft {$f['name']}: GitHub answered {$g['code']}, tried again later"); continue; }   // a failed download is not a broken draft
        $olds = [];
        if (is_array($d)) { unset($d['_known_article']); if (!empty($d['update_of']) && orig_key($s, (string)$d['update_of']) !== '') $d['_known_article'] = true; }   // an old page Nik-Negar rewrote is not in its lists (legacy_in_lists: false)
        if (is_array($d)) { unset($d['_next_version']); if (review_first() && ($olds = open_versions($s, (string)($d['slug'] ?? '')))) $d['_next_version'] = true; }
        $a = is_array($d) ? validate_draft($d, $errors, $warnings) : [];
        if (!is_array($d)) $errors[] = 'broken JSON';
        $n0 = count($errors);
        if (!$errors) { try { verify_sources($a, $errors); } catch (Throwable $e) { logline('source check failed: ' . $e->getMessage()); } }
        if (!$errors && !empty($a['replace_legacy']) && orig_key($s, $a['slug']) !== '') $errors[] = 'replace_legacy: /' . $a['slug'] . '/ is already a Nik-Negar article; use update_of';
        if (!$errors && review_first()) review_check($d, $a, $errors);
        if ($errors) {
            $s['drafts'][$key] = ['file' => $f['name'], 'for' => (string)($d['slug'] ?? ''), 'status' => 'invalid', 'errors' => $errors, 'at' => date('c')];
            if ($n0 > 0) $s['fails'] = (int)$s['fails'] + 1;       // a dead source link alone does not count toward the three-strikes pause
            tg_all($s, "⚠️ <b>یک پیش‌نویس رد شد و منتشر نمی‌شود</b>\n<code>" . h($f['name']) . "</code>\n\n• " . implode("\n• ", array_map('h', $errors)));
            logline("invalid {$f['name']}: " . implode(' | ', $errors));
            // with review nothing goes live by itself, so three bad drafts need no full stop (the reasons go to site/server-status.json)
            if ($s['fails'] >= 3 && !review_first()) { $s['paused'] = true; tg_all($s, '⏸ سه پیش‌نویس پشت سر هم خطا داشتند؛ سیستم متوقف شد. از ⚙️ تنظیمات ادامه بده.'); }
            continue;
        }
        $orig = '';
        if (!empty($a['update_of'])) {
            $orig = orig_key($s, $a['slug']);
            if ($orig === '') {
                $s['drafts'][$key] = ['file' => $f['name'], 'for' => (string)$a['slug'], 'status' => 'invalid', 'errors' => ['update_of: this article was not published by Nik-Negar'], 'at' => date('c')];
                tg_all($s, "⚠️ <b>به‌روزرسانی رد شد</b>\n<code>" . h($f['name']) . "</code>\nمقاله‌ی <code>" . h($a['slug']) . '</code> را نیک‌نگار منتشر نکرده و نمی‌تواند به‌روزش کند.');
                logline("invalid update {$f['name']}: no published draft for {$a['slug']}");
                continue;
            }
        }
        $s['fails'] = 0;
        if (review_first()) {
            if (!empty($d['on_demand'])) done_request($s);
            if ($warnings) logline("warnings {$a['slug']}: " . implode(' | ', $warnings));
            try { review_take($s, $key, $f['name'], $d, $a, $orig, $olds); }
            catch (Throwable $e) {
                $s['drafts'][$key] = ['file' => $f['name'], 'for' => (string)$a['slug'], 'status' => 'invalid', 'errors' => ['server: ' . $e->getMessage()], 'at' => date('c')];
                logline("review_take {$f['name']}: " . $e->getMessage());
                tg_all($s, '⚠️ یک پیش‌نویس روی سرور آماده نشد: <code>' . h($f['name']) . '</code>' . "\n" . h($e->getMessage()));
            }
            continue;
        }
        if ($orig !== '') {
            $o = draft_load($orig);
            $a['key'] = $key;
            if (!empty($o['cover'])) { $a['cover'] = $o['cover']; foreach (langs() as $l) $a[$l]['cover'] = $o['cover']; }
            // "new_cover": true with an image_prompt: the rewrite gets a new AI cover, saved under its own file name so the
            // live cover (and «↩️ برگردان») keep the old file; a stock photo is never swapped in for an existing cover
            if (!empty($d['new_cover']) && trim((string)($a['image_prompt'] ?? '')) !== '' && ai_enabled()) {
                try {
                    $n = ai_cover(array_merge($a, ['slug' => $a['slug'] . '-' . substr(md5($key), 0, 6)]), $s);
                    if (($n['cover']['source'] ?? '') === 'ai') { $a['cover'] = $n['cover']; $a['new_cover'] = true; foreach (langs() as $l) $a[$l]['cover'] = $n['cover']; }
                } catch (Throwable $e) { logline("cover {$a['slug']}: new cover failed, old one kept (" . $e->getMessage() . ')'); }
            }
            if (empty($d['byline'])) $a = with_byline($a, byline_of($o));
            foreach (langs() as $l) {
                $a[$l]['cluster'] = $o[$l]['cluster'] ?? $a[$l]['cluster'] ?? '';
                $a['update_stats'][$l] = ['words' => [(int)($o[$l]['words'] ?? 0)], 'src' => [source_count((string)($o[$l]['body_clean'] ?? ''))]];
            }
            $a = live_dates($a);
        } else {
            if (!empty($a['replace_legacy'])) $a['key'] = $key;
            $a = attach_cover($a, $s);
        }
        if (!empty($d['on_demand'])) done_request($s);
        @mkdir(AB . '/drafts', 0700, true);
        file_put_contents(AB . "/drafts/$key.json", json_encode($a, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
        if ($warnings) logline("warnings {$a['slug']}: " . implode(' | ', $warnings));
        $hidden = $orig !== '' || !empty($a['replace_legacy']);     // the live page stays as it is until approval
        foreach (langs() as $lang) write_file(page_dir($lang, $a['slug'], $key, $hidden) . '/index.html', render_article($lang, $a[$lang], false));

        $auto = auto_mode($s);
        $status = $auto ? 'queued' : 'pending';
        $s['drafts'][$key] = ['file' => $f['name'], 'slug' => $a['slug'], 'title' => $a[lang1()]['title'], 'status' => $status, 'msgs' => [], 'at' => date('c'),
                              'words' => $a[lang1()]['words'], 'kw' => $a[lang1()]['primary_keyword'], 'byline' => byline_of($a)];
        if (!empty($a['replace_legacy'])) $s['drafts'][$key]['legacy'] = true;
        if (!empty($a['clinical'])) $s['drafts'][$key]['clinical'] = true;
        if (!empty($a['source_warnings'])) logline("source warnings {$a['slug']}: " . implode(' | ', $a['source_warnings']));
        if ($orig !== '') {
            $s['drafts'][$key]['update_of'] = $a['slug']; $s['drafts'][$key]['orig'] = $orig;
            $s['drafts'][$key]['note'] = (string)($a['update_note'] ?? '');
            if (!empty($a['source_warnings'])) $s['drafts'][$key]['src_warn'] = $a['source_warnings'];
            $s['drafts'][$key]['quality'] = quality_line($a);
            foreach (langs() as $l) $s['drafts'][$key]['stats'][$l] = [(int)($a['update_stats'][$l]['words'][0] ?? 0), (int)$a[$l]['words'],
                (int)($a['update_stats'][$l]['src'][0] ?? 0), source_count((string)($a[$l]['body_clean'] ?? ''))];
            if (update_auto($a) && empty($s['paused']) && empty($d['needs_approval'])) {
                $s['drafts'][$key]['auto'] = true;
                logline("update {$a['slug']} goes live without approval (byline " . byline_of($a) . ')');
                publish_key($s, $key);
                continue;
            }
        }
        // a rewrite of an old page of the site (site/schedule.json "auto_legacy": true) goes live at once like an update,
        // with «↩️ برگردان» that puts the old page back; "needs_approval" in the draft keeps it waiting
        if (!empty($a['replace_legacy']) && site('auto_legacy', false) && !site('legacy_in_lists', true) && update_auto($a)
            && empty($s['paused']) && empty($d['needs_approval'])) {
            $s['drafts'][$key]['auto'] = true;
            logline("legacy rewrite {$a['slug']} goes live without approval");
            publish_key($s, $key);
            continue;
        }
        if ($auto) $s['queue'][] = $key;
        $msg = $orig !== ''
            ? ($auto ? "🤖 <b>به‌روزرسانی — در صف انتشار خودکار</b> (" . next_slot_text($s) . ")\n\n" : "♻️ <b>به‌روزرسانی مقاله‌ی منتشرشده</b>\n\n") . update_body($a)
            : ($auto ? "🤖 <b>پیش‌نویس تازه — در صف انتشار خودکار</b> (" . next_slot_text($s) . ")\n\n" : "📝 <b>پیش‌نویس تازه</b>\n\n") . draft_body($a);
        $s['drafts'][$key]['msgs'] = tg_all($s, $msg, draft_buttons($key, $status, byline_of($a)));
        if ($orig === '') send_cover_preview($s, $key, $a);
        logline("draft ready {$a['slug']} ($status)");
    }
    try { live_covers_tick($s); } catch (Throwable $e) { logline('live covers: ' . $e->getMessage()); }
    if (review_first()) review_tick($s);
}

/* ---------------- schedule & publishing ---------------- */
function run_schedule(array &$s): void {
    if (!$s['queue'] || !empty($s['paused'])) return;
    if (review_first()) { run_new_articles($s); return; }                          // rewrites go live with the reviewer's yes; the queue only holds new articles
    foreach (todays_slots($s) as $t) {
        if ($t <= time() && time() < $t + 2400 && (int)$s['last_pub'] < $t) { publish_next($s); return; }
    }
}
function publish_next(array &$s): void {
    $key = $s['queue'][0] ?? null;
    if ($key) publish_key($s, $key);
}
function publish_key(array &$s, string $key): bool {
    $st = $s['drafts'][$key]['status'] ?? '';
    if (!in_array($st, ['pending', 'queued'], true)) return false;
    if (($why = review_blocks($s, $key)) !== '') { tg_all($s, '⏳ «' . h((string)($s['drafts'][$key]['title'] ?? '')) . '» منتشر نشد. ' . h($why)); return false; }
    $s['queue'] = array_values(array_diff($s['queue'], [$key]));
    try { do_publish($s, $key); return true; }
    catch (Throwable $e) {
        logline('publish failed: ' . $e->getMessage());
        tg_all($s, '⚠️ انتشار با خطا روبه‌رو شد: ' . h($e->getMessage()));
        $s['drafts'][$key]['status'] = 'failed';
        return false;
    }
}
/** Approved update: the new text replaces the live article at the same address; publish date stays, "modified" is today. */
function do_publish_update(array &$s, string $key, array $a): void {
    $d = &$s['drafts'][$key];
    $orig = (string)($d['orig'] ?? '') ?: orig_key($s, $a['slug']);
    if ($orig === '') throw new RuntimeException('مقاله‌ی اصلی این به‌روزرسانی پیدا نشد');
    $o = draft_load($orig);
    foreach (langs() as $lang) if (!in_array($a['slug'], published_slugs($lang), true) && !empty($o[$lang]['date'])) $a[$lang]['date'] = $o[$lang]['date'];
    $a = live_dates($a);
    $today = date('Y-m-d');
    $done = []; $urls = []; $ok = true;
    foreach (langs() as $lang) {
        $a[$lang]['modified'] = $today;
        if (!empty($o['cover']) && empty($a['new_cover'])) $a[$lang]['cover'] = $o['cover'];
        write_file(page_dir($lang, $a['slug']) . '/index.html', render_article($lang, $a[$lang], true));
        $done = array_merge($done, array_map(fn($x) => "$lang $x", refresh_side_effects($lang, $a[$lang])));
        $prev = page_dir($lang, $a['slug'], $key, true);              // the preview is kept, moved out of the public folder
        if (is_dir($prev)) { @mkdir(AB . '/backups/updates', 0700, true); @rename($prev, AB . "/backups/updates/{$a['slug']}-$lang-" . date('Ymd-His')); }
        $url = post_url($lang, $a['slug']);
        $urls[] = $url;
        $r = http($url . '?v=' . time());
        if ($r['code'] === 0) $r = ['code' => 200, 'body' => (string)@file_get_contents(page_dir($lang, $a['slug']) . '/index.html')];
        $ok = $ok && $r['code'] === 200 && str_contains($r['body'], '<link rel="canonical" href="' . $url . '">') && str_contains($r['body'], 'index, follow');
    }
    $done[] = 'IndexNow ' . indexnow($urls);
    if (!empty($o['cover']) && empty($a['new_cover'])) $a['cover'] = $o['cover'];
    unset($a['key'], $a['update_of'], $a['update_note'], $a['update_stats'], $a['source_warnings'], $a['new_cover'], $a['cover_file'], $a['reviewer']);
    @mkdir(AB . '/backups/updates', 0700, true);
    json_save(AB . "/backups/updates/$key-prev.json", $o);       // the text before this update, for "↩️ برگردان"
    $d['prev'] = "$key-prev.json";
    draft_store($orig, $a);                        // later edits, byline changes and the next update start from this text
    $s['drafts'][$orig]['title'] = $a[lang1()]['title'];
    $s['drafts'][$orig]['words'] = $a[lang1()]['words'] ?? 0;
    $d['status'] = 'applied';
    $d['published_at'] = date('c');
    $s['updated'][] = ['slug' => $a['slug'], 'day' => $today, 'at' => date('c'), 'key' => $key];
    $s['last_pub'] = time();
    set_buttons($s, $key);
    $auto = !empty($d['auto']);
    $msgs = tg_all($s, ($ok ? '♻️' : '⚠️') . ' <b>' . ($auto ? 'به‌روز شد (خودکار، مقاله‌ی تحریریه):' : 'به‌روز شد:') . '</b> ' . h($a[lang1()]['title'])
        . ($auto && !empty($d['note']) ? "\n" . h((string)$d['note']) : '') . "\n" . implode("\n", $urls)
        . ($auto ? "\n" . update_stats_line($d) . (string)($d['quality'] ?? '') : '') . ($auto && !empty($d['src_warn']) ? "\n⚠️ منبع: " . h(implode(' · ', array_slice((array)$d['src_warn'], 0, 4))) : '')
        . published_reviewer($d) . "\n\n" . ($ok ? 'صفحه‌ی زنده با متن تازه چک شد؛ تاریخ به‌روزرسانی امروز است.' : 'به‌روز شد ولی چک نهایی کامل رد نشد؛ لاگ را ببین.')
        . ($auto ? "\nاگر نسخه‌ی تازه را نمی‌پسندی، «↩️ برگردان» متن قبلی را همان لحظه برمی‌گرداند." : '')
        . actor_note($s), draft_buttons($key, 'applied', '', review_wanted($s, $key)));
    $d['msgs'] = array_merge((array)($d['msgs'] ?? []), $msgs);
    logline("updated {$a['slug']} verify=" . ($ok ? 'ok' : 'fail') . ' ' . implode(',', $done));
}
function do_publish(array &$s, string $key): void {
    $d = &$s['drafts'][$key];
    $a = json_decode((string)file_get_contents(AB . "/drafts/$key.json"), true);
    if (!empty($a['update_of'])) { do_publish_update($s, $key, $a); return; }
    $today = date('Y-m-d');
    $done = []; $urls = []; $ok = true;
    foreach (langs() as $lang) {
        $a[$lang]['date'] = $today;
        // a site whose old articles have hand-made cards (site/schedule.json "legacy_in_lists": false) keeps the old card, which already
        // points at this address; adding the article to the kit's lists would show it twice
        if (empty($a['replace_legacy']) || site('legacy_in_lists', true)) $done = array_merge($done, array_map(fn($x) => "$lang $x", publish_side_effects($lang, $a[$lang])));
        else $done[] = "$lang lists kept (old card)";
        $live = L($lang)['dir'] . '/' . $a['slug'] . '/index.html';
        if (!empty($a['replace_legacy']) && is_file($live)) {
            @mkdir(AB . '/backups/updates', 0700, true);
            $keep = AB . "/backups/updates/$key-legacy-$lang.html";
            if (@copy($live, $keep)) $d['legacy_prev'][$lang] = $keep;
        }
        write_file($live, render_article($lang, $a[$lang], true));   // an old page's index.html is backed up first
        if (!empty($a['replace_legacy'])) {
            $prev = page_dir($lang, $a['slug'], $key, true);
            if (is_dir($prev)) { @mkdir(AB . '/backups/updates', 0700, true); @rename($prev, AB . "/backups/updates/{$a['slug']}-$lang-legacy-" . date('Ymd-His')); }
        }
        $url = post_url($lang, $a['slug']);
        $urls[] = $url;
        $r = http($url . '?v=' . time());
        if ($r['code'] === 0) $r = ['code' => 200, 'body' => (string)@file_get_contents(L($lang)['dir'] . '/' . $a['slug'] . '/index.html')];   // host cannot open its own domain: check the file
        $ok = $ok && $r['code'] === 200 && str_contains($r['body'], '<link rel="canonical" href="' . $url . '">') && str_contains($r['body'], 'index, follow');
    }
    $done[] = 'IndexNow ' . indexnow(array_merge($urls, array_map(fn($l) => SITE . L($l)['base'], langs())));
    unset($a['key'], $a['replace_legacy'], $a['source_warnings'], $a['cover_file'], $a['reviewer']);
    draft_store($key, $a);                         // with the publish date, so later edits and byline changes keep it
    $d['status'] = 'published';
    unset($d['legacy']);
    $d['published_at'] = date('c');
    $s['published'][] = ['slug' => $a['slug'], 'title' => $a[lang1()]['title'], 'pub_day' => $today, 'at' => date('c'), 'key' => $key];
    $s['last_pub'] = time();
    set_buttons($s, $key);
    $undo = !empty($d['legacy_prev']) && !site('legacy_in_lists', true);
    tg_all($s, ($ok ? '✅' : '⚠️') . ' <b>' . ($undo ? 'بازنویسی منتشر شد' . (!empty($d['auto']) ? ' (خودکار)' : '') : 'منتشر شد') . ':</b> ' . h($a[lang1()]['title']) . "\n" . implode("\n", $urls)
        . published_reviewer($d) . "\n\n" . ($ok ? (count($urls) > 1 ? 'هر دو صفحه زنده‌اند و چک شدند.' : 'صفحه زنده است و چک شد.') : 'منتشر شد ولی چک نهایی کامل رد نشد؛ لاگ را ببین.')
        . ($undo ? "\nصفحه‌ی قدیمی نگه داشته شده؛ اگر نسخه‌ی تازه را نپسندیدید، «↩️ برگردان» آن را برمی‌گرداند." : '')
        . "\nدر صف انتشار: " . fa_digits((string)count($s['queue'])) . actor_note($s), $undo ? [[['text' => '↩️ برگردان به صفحه‌ی قبلی', 'callback_data' => "b:$key"]]] : null);
    logline("published {$a['slug']} verify=" . ($ok ? 'ok' : 'fail') . ' ' . implode(',', $done));
}
function published_reviewer(array $d): string { return !empty($d['reviewer']) && !empty($d['reviewed']) ? "\n🩺 با تأیید " . h(reviewer_name((string)$d['reviewer'])) : ''; }
function approve_key(array &$s, string $key): bool {
    if (($s['drafts'][$key]['status'] ?? '') !== 'pending') return false;
    if (($why = review_blocks($s, $key)) !== '') { tg_all($s, '⏳ ' . h($why)); return false; }
    $s['drafts'][$key]['status'] = 'queued';
    $s['queue'][] = $key;
    set_buttons($s, $key);
    tg_all($s, '⏱ در صف رفت. زمان انتشار: ' . next_slot_text($s) . "\n(" . h($s['drafts'][$key]['title']) . ')' . actor_note($s));
    return true;
}
function reject_key(array &$s, string $key): bool {
    $d = &$s['drafts'][$key];
    if (!in_array($d['status'] ?? '', ['pending', 'queued'], true)) return false;
    $upd = update_preview($s, $key);
    foreach (langs() as $lang) {
        $dir = page_dir($lang, (string)$d['slug'], $key, $upd);
        if (is_dir($dir)) { @mkdir(AB . '/rejected', 0700, true); rename($dir, AB . "/rejected/{$d['slug']}-$lang-" . ($upd ? 'update-' : '') . date('Ymd-His')); }
    }
    // only this article's own photos: «grief» must not take «grief-and-loss.webp» with it
    if (!$upd) foreach (glob(COVER_DIR . '/' . $d['slug'] . '*.webp') ?: [] as $f) if (preg_match('#/' . preg_quote((string)$d['slug'], '#') . '(-[0-9a-f]{6})?(-card)?(-in-[0-9a-f]{8})?\.webp$#', $f)) { @mkdir(AB . '/rejected', 0700, true); rename($f, AB . '/rejected/' . basename($f)); }
    $d['status'] = 'rejected';
    $d['rejected_at'] = date('c');
    $s['queue'] = array_values(array_diff($s['queue'], [$key]));
    set_buttons($s, $key);
    tg_all($s, ($upd ? '🗑 به‌روزرسانی رد شد؛ صفحه‌ی منتشرشده همان قبلی ماند: ' : '🗑 رد شد و پیش‌نمایش‌ها از سایت برداشته شدند: ') . h($d['title']) . actor_note($s));
    logline("rejected {$d['slug']}");
    review_refresh($s, $key);
    push_status($s, true);
    return true;
}
function set_mode(array &$s, bool $auto): void {
    if (review_first()) return;                           // automatic publishing does not exist while articles go through a reviewer
    $s['auto_publish'] = $auto;
    if ($auto) {   // everything waiting for review joins the queue
        foreach ($s['drafts'] as $k => $d) if (($d['status'] ?? '') === 'pending') { $s['drafts'][$k]['status'] = 'queued'; $s['queue'][] = $k; set_buttons($s, $k); }
    }
    logline('mode ' . ($auto ? 'auto' : 'manual'));
}

/* ---------------- telegram updates ---------------- */
function main_kb2(): array {
    $last = messenger() === 'bale' ? [['text' => '🗂 پنل', 'web_app' => ['url' => panel_url()]], ['text' => '/status']] : [['text' => '/status']];
    $until = (string)site('new_articles_closed_until', '');
    $row = review_first() || ($until !== '' && date('Y-m-d') < $until) ? [['text' => '⚙️ تنظیمات']] : [['text' => '✍️ مقاله‌ی جدید'], ['text' => '⚙️ تنظیمات']];
    return ['keyboard' => array_merge(review_first() ? [array_merge([['text' => '📋 منتظر بازبینی']], $row)] : [$row], [$last]), 'resize_keyboard' => true, 'is_persistent' => true];
}

/* ---------------- weekly report (site/schedule.json "weekly_report": true) ---------------- */
/** Saturday morning: what Nik-Negar did this week and how many therapy-matching requests started on the blog
 *  (public_html/_data/submissions.jsonl, written by the site's own form and WhatsApp tracking; only counted, never sent on). */
function weekly_report(array &$s): void {
    if (!site('weekly_report', false) || (int)date('w') !== 6 || (int)date('G') < 10) return;
    if (($s['weekly_sent'] ?? '') === date('Y-m-d')) return;
    $s['weekly_sent'] = date('Y-m-d');
    $since = time() - 7 * 86400;
    $in = fn($x) => strtotime((string)($x['at'] ?? '')) >= $since;
    $upd = array_values(array_filter((array)($s['updated'] ?? []), $in));
    $pub = array_values(array_filter((array)($s['published'] ?? []), $in));
    $t = "📊 <b>گزارش هفتگی نیک‌نگار</b> (۷ روز گذشته)\n\n"
       . '• مقاله‌ی به‌روزشده: ' . fa_digits((string)count($upd)) . ' · مقاله‌ی تازه: ' . fa_digits((string)count($pub)) . "\n";
    if (review_first()) {
        $open = array_filter($s['drafts'], fn($d) => ($d['status'] ?? '') === 'pending' && !empty($d['reviewer']));
        $by = [];
        foreach ($open as $d) if (empty($d['ok']) && empty($d['fix'])) $by[$d['reviewer']] = ($by[$d['reviewer']] ?? 0) + 1;
        $t .= '• منتظر جواب بازبین: ' . ($by ? implode('، ', array_map(fn($id, $n) => h(reviewer_name((string)$id)) . ' (' . fa_digits((string)$n) . ')', array_keys($by), $by)) : 'هیچ') . "\n";
    }
    $f = PUB . '/_data/submissions.jsonl';
    if (is_file($f)) {
        $forms = 0; $wa = 0; $blogForms = 0; $blogWa = 0; $arts = [];
        foreach (file($f, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $line) {
            $j = json_decode($line, true);
            $when = 0;
            if (is_array($j)) foreach (['time', 'ts', 'at', 'date', 'created', 'created_at', 'submitted_at'] as $k) {
                if (!isset($j[$k])) continue;
                $when = is_numeric($j[$k]) ? (int)$j[$k] : (int)strtotime((string)$j[$k]);
                if ($when > 0) break;
            }
            if (!$when && preg_match('/20\d\d-\d\d-\d\d[T ]\d\d:\d\d(:\d\d)?/', $line, $m)) $when = (int)strtotime($m[0]);
            if ($when < $since) continue;
            $raw = str_replace('\\/', '/', $line);
            $plain = json_encode($j, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) ?: $raw;
            if (str_contains($plain, 'آزمون Claude') || preg_match('/"(?:ref|code|tracking)"\s*:\s*"test"/i', $plain)) continue;
            $isWa = str_contains($plain, 'wa_click');
            $isWa ? $wa++ : $forms++;
            if (preg_match_all('#/(?:en/)?blog/([a-z0-9-]+)/#', $plain, $bm)) {
                $isWa ? $blogWa++ : $blogForms++;
                foreach (array_unique($bm[1]) as $sl) $arts[$sl] = ($arts[$sl] ?? 0) + 1;
            }
        }
        arsort($arts);
        $t .= '• درخواست مسیریابی درمان: ' . fa_digits((string)$forms) . ' فرم و ' . fa_digits((string)$wa) . " کلیک واتس‌اپ\n"
            . '• از این‌ها از بلاگ شروع شده: ' . fa_digits((string)$blogForms) . ' فرم و ' . fa_digits((string)$blogWa) . " کلیک واتس‌اپ\n";
        if ($arts) {
            $top = [];
            foreach (array_slice($arts, 0, 5, true) as $sl => $n) $top[] = h($sl) . ' (' . fa_digits((string)$n) . ')';
            $t .= '• مقاله‌هایی که مراجع از آن‌ها آمد: ' . implode('، ', $top) . "\n";
        }
    }
    tg_all($s, $t);
    logline('weekly report sent');
}
function send_panel_link($cid): void {
    $rows = [[['text' => '🗂 باز کردن پنل نیک‌نگار', 'web_app' => ['url' => panel_url()]]]];
    if (messenger() === 'bale') $rows[] = [['text' => '🌐 باز کردن در مرورگر (لینک شخصی، ۱۴ روز)', 'url' => panel_link($cid)]];
    tg('sendMessage', ['chat_id' => $cid, 'text' => 'پنل نیک‌نگار 👇', 'reply_markup' => ['inline_keyboard' => $rows]]);
}
function handle_update(array &$s, array $u): void {
    $s['tg_offset'] = max((int)$s['tg_offset'], (int)($u['update_id'] ?? 0));
    if (isset($u['message'])) {
        $cid = $u['message']['chat']['id'];
        $text = trim($u['message']['text'] ?? '');
        if (!$s['chat_ids']) {   // first owner: only whoever opens the claim link printed by install.php
            if (!defined('OWNER_CLAIM') || OWNER_CLAIM === '' || $text !== '/start ' . OWNER_CLAIM) return;
            $s['chat_ids'][] = $cid;
            remember_member($s, $u['message']['from'] ?? []);
            send_welcome($s, (int)$cid);
            logline("owner registered: chat $cid");
            return;
        }
        if (!in_array($cid, $s['chat_ids'], true)) { handle_stranger($s, $u['message']); return; }
        remember_member($s, $u['message']['from'] ?? []);
        set_actor($u['message']['from'] ?? []);
        if (review_first() && collect_message($s, (int)$cid, $u['message'])) return;
        if ($text === '📋 منتظر بازبینی' || $text === '/waiting') { review_list($s, (int)$cid); return; }
        $wait = $s['await_note'][(string)$cid] ?? null;
        if ($wait && (int)($u['message']['reply_to_message']['message_id'] ?? 0) === (int)$wait['mid'] && $text !== '' && $text[0] !== '/') {
            unset($s['await_note'][(string)$cid]);
            try { mark_reviewed($s, (string)$wait['key'], $text); tg('sendMessage', ['chat_id' => $cid, 'text' => '✔︎ یادداشت بازبین زیر مقاله نشست.']); }
            catch (Throwable $e) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'یادداشت ثبت نشد: ' . $e->getMessage()]); }
            return;
        }
        if ($text === '/reviewer') {
            $who = !empty($s['reviewer']['cid']) ? (string)($s['members'][(string)$s['reviewer']['cid']]['name'] ?? $s['reviewer']['cid']) : 'تعیین نشده';
            tg('sendMessage', ['chat_id' => $cid, 'text' => '🩺 بازبین علمی: ' . $who . (is_owner($s, $cid) ? "\n\nبرای تعیین یا عوض کردن، روی نام بزن:" : '')]
                + (is_owner($s, $cid) ? ['reply_markup' => ['inline_keyboard' => reviewer_buttons($s)]] : []));
            return;
        }
        if ($text === '/members' || $text === '👥 اعضا') {
            if (!is_owner($s, $cid)) { tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => members_text($s)]); return; }
            $kb = members_buttons($s);
            tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => members_text($s)] + ($kb ? ['reply_markup' => ['inline_keyboard' => $kb]] : []));
            return;
        }
        if ($text === '✍️ مقاله‌ی جدید' || $text === '/write') { request_write($s, $cid); return; }
        if ($text === '🗂 پنل' || $text === '/panel') { send_panel_link($cid); return; }
        if ($text === '⚙️ تنظیمات' || $text === '/settings') {
            tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => settings_text($s), 'reply_markup' => ['inline_keyboard' => settings_buttons($s)]]);
            return;
        }
        if ($text === '/start' || str_starts_with($text, '/start ')) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'نیک‌نگار آماده است. دکمه‌ها پایین صفحه‌اند؛ پنل کامل هم از دکمه‌ی «نیک‌نگار» کنار کادر پیام باز می‌شود.', 'reply_markup' => main_kb2()]); return; }
        if ($text === '/status') {
            $pend = count(array_filter($s['drafts'], fn($d) => ($d['status'] ?? '') === 'pending'));
            $last = end($s['published']) ?: null;
            tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'reply_markup' => main_kb2(), 'text' =>
                'وضعیت: ' . (!empty($s['paused']) ? '⏸ متوقف' : '▶️ فعال') . ' · حالت: ' . (review_first() ? '🩺 با تأیید بازبین' : (auto_mode($s) ? '🤖 خودکار' : '👀 بازبینی'))
                . "\nمنتظر تأیید: " . fa_digits((string)$pend) . ' · در صف انتشار: ' . fa_digits((string)count($s['queue'])) . ' · نوبت بعدی: ' . (review_first() ? next_new_text($s) : next_slot_text($s))
                . "\nدر صف نوشتن: " . fa_digits((string)(int)($s['write_pending'] ?? 0)) . ' · منتشرشده‌ها: ' . fa_digits((string)count($s['published']))
                . ($last ? "\nآخرین: " . h($last['title']) : '')]);
            return;
        }
        if ($text === '/pause') { $s['paused'] = true; tg('sendMessage', ['chat_id' => $cid, 'text' => '⏸ متوقف شد.']); notify_others($s, $cid, '⏸ نیک‌نگار متوقف شد.' . actor_note($s)); return; }
        if ($text === '/resume') { $s['paused'] = false; $s['fails'] = 0; tg('sendMessage', ['chat_id' => $cid, 'text' => '▶️ دوباره فعال شد.']); notify_others($s, $cid, '▶️ نیک‌نگار دوباره فعال شد.' . actor_note($s)); return; }
        if ($text === '/photokey' || str_starts_with($text, '/photokey ')) {   // owner sets the free Pixabay API key for cover photos
            if (!is_owner($s, $cid)) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'فقط مالک ربات می‌تواند کلید عکس را تنظیم کند.']); return; }
            $k = trim(substr($text, 9));
            if ($k !== '' && isset($u['message']['message_id'])) tg('deleteMessage', ['chat_id' => $cid, 'message_id' => $u['message']['message_id']]);
            if ($k === '') { tg('sendMessage', ['chat_id' => $cid, 'text' => photo_key('pixabay') !== '' ? "🖼 کلید Pixabay تنظیم شده و کاورها از Pixabay می‌آیند.\nعوض کردن: /photokey کلید-جدید · حذف: /photokey off" : "🖼 کلید Pixabay تنظیم نشده؛ کاورها از Openverse می‌آیند که عکس کم دارد.\nتنظیم: /photokey کلید"]); return; }
            if ($k === 'off') { save_photo_key('pixabay', ''); tg('sendMessage', ['chat_id' => $cid, 'text' => '🖼 کلید Pixabay حذف شد.']); return; }
            if (!preg_match('/^[0-9]+-[a-f0-9]{16,48}$/i', $k)) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'این شبیه کلید Pixabay نیست (شکلش این است: عدد-حروف، مثل 12345678-0a1b2c…).']); return; }
            [$code, $j] = photo_api('https://pixabay.com/api/?' . http_build_query(['key' => $k, 'q' => 'window', 'per_page' => 3]));
            if ($code !== 200 || $j === null) { tg('sendMessage', ['chat_id' => $cid, 'text' => "Pixabay این کلید را قبول نکرد (کد $code). ذخیره نشد."]); return; }
            save_photo_key('pixabay', $k);
            tg('sendMessage', ['chat_id' => $cid, 'text' => '✅ کلید Pixabay ذخیره و تست شد (پیامت هم پاک شد). از این به بعد کاورها از Pixabay می‌آیند.']);
            logline('pixabay key set');
            return;
        }
        if ($text === '/authors' || $text === '/team') { authors_message($cid); return; }
        if ($text === '/reviews') {   // Google reviews: check now and say how it went (reviews.php)
            require_once __DIR__ . '/reviews.php';
            tg('sendMessage', ['chat_id' => $cid, 'text' => '⏳ دارم نظرهای گوگل را چک می‌کنم…']);
            try { $t = reviews_command($s); } catch (Throwable $e) { $t = '⚠️ ' . h($e->getMessage()); }
            tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => $t]);
            return;
        }
        if (str_starts_with($text, '/team ')) { team_command($s, $cid, trim(substr($text, 6))); return; }
        if ($text === '/aikey' || str_starts_with($text, '/aikey ')) {   // owner sets the Cloudflare Workers AI key for AI cover photos
            if (!is_owner($s, $cid)) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'فقط مالک ربات می‌تواند کلید هوش مصنوعی را تنظیم کند.']); return; }
            $k = trim(substr($text, 6));
            if ($k !== '' && isset($u['message']['message_id'])) tg('deleteMessage', ['chat_id' => $cid, 'message_id' => $u['message']['message_id']]);
            if ($k === '') { tg('sendMessage', ['chat_id' => $cid, 'text' => ai_enabled()
                ? "✨ عکس کاورها با هوش مصنوعی ساخته می‌شوند (FLUX.2 روی Cloudflare).\nعوض کردن کلید: /aikey شناسه‌ی‌حساب توکن · خاموش کردن: /aikey off"
                : "✨ ساخت عکس با هوش مصنوعی خاموش است؛ کاورها از عکس‌های آماده پیدا می‌شوند.\nروشن کردن: /aikey شناسه‌ی‌حساب توکن"]); return; }
            if ($k === 'off') { save_photo_key('cloudflare', ''); tg('sendMessage', ['chat_id' => $cid, 'text' => '✨ ساخت عکس با هوش مصنوعی خاموش شد؛ از این به بعد عکس‌های آماده.']); return; }
            $p = preg_split('/[\s:]+/', $k);
            if (count($p) !== 2 || !preg_match('/^[a-f0-9]{32}$/i', $p[0]) || !preg_match('/^[A-Za-z0-9_\-]{30,}$/', $p[1])) {
                tg('sendMessage', ['chat_id' => $cid, 'text' => "شکلش درست نیست. این‌طوری بفرست:\n/aikey شناسه‌ی‌حساب توکن\n(شناسه‌ی حساب ۳۲ نویسه است؛ با یک فاصله بعدش توکن)"]); return;
            }
            tg('sendMessage', ['chat_id' => $cid, 'text' => '⏳ دارم با این کلید یک عکس آزمایشی می‌سازم…']);
            try { [$bin] = ai_generate('A cup of tea on a wooden table by a window, morning light. ' . AI_STYLE, 512, 512, [strtolower($p[0]), $p[1]]); }
            catch (Throwable $e) { tg('sendMessage', ['chat_id' => $cid, 'text' => "Cloudflare جواب درست نداد؛ ذخیره نشد.\n" . $e->getMessage()]); return; }
            save_photo_key('cloudflare', strtolower($p[0]) . ':' . $p[1]);
            $f = AB . '/state/ai-test.jpg';
            if (($im = @imagecreatefromstring($bin))) { imagejpeg($im, $f, 88); imagedestroy($im); }
            tg('sendMessage', ['chat_id' => $cid, 'text' => '✅ کلید کار کرد و ذخیره شد (پیامت هم پاک شد). از این به بعد کاور هر مقاله را هوش مصنوعی برای همان مقاله می‌سازد؛ اگر نشد، عکس آماده می‌آید.']);
            logline('cloudflare AI key set');
            return;
        }
        if ($text === '/publishnow') { if ($s['queue']) publish_next($s); else tg('sendMessage', ['chat_id' => $cid, 'text' => 'صف انتشار خالی است.']); return; }
        return;
    }
    if (isset($u['callback_query'])) {
        $cq = $u['callback_query'];
        $cid = $cq['message']['chat']['id'] ?? 0;
        if (!in_array($cid, $s['chat_ids'], true)) return;
        remember_member($s, $cq['from'] ?? []);
        set_actor($cq['from'] ?? []);
        [$act, $arg] = array_pad(explode(':', $cq['data'] ?? '', 2), 2, '');
        $ack = fn($t) => tg('answerCallbackQuery', ['callback_query_id' => $cq['id'], 'text' => $t]);
        if ($act === 'q') {                                         // choose the scientific reviewer: owner only
            if (!is_owner($s, $cid)) { $ack('فقط مدیر می‌تواند بازبین را تعیین کند'); return; }
            $ack(set_reviewer($s, preg_replace('/[^0-9\-]/', '', $arg)));
            tg('editMessageReplyMarkup', ['chat_id' => $cid, 'message_id' => $cq['message']['message_id'], 'reply_markup' => ['inline_keyboard' => reviewer_buttons($s)]]);
            return;
        }
        if ($act === 'y') {                                         // «بازبینی کردم»: only the reviewer
            if ((int)($s['reviewer']['cid'] ?? 0) !== (int)($cq['from']['id'] ?? -1)) { $ack('فقط بازبین علمی می‌تواند این را بزند'); return; }
            if (!empty($s['drafts'][$arg]['reviewed'])) { $ack('قبلاً بازبینی شده'); return; }
            try { mark_reviewed($s, $arg); } catch (Throwable $e) { $ack('نشد: ' . $e->getMessage()); return; }
            $ack('✔︎ ثبت شد');
            $m = tg('sendMessage', ['chat_id' => $cid, 'text' => 'نام و تاریخ بازبینی روی صفحه نشست. اگر یادداشت بازبین دارید (دو سه جمله)، در جواب همین پیام بنویسید؛ وگرنه کاری لازم نیست.',
                'reply_markup' => ['force_reply' => true, 'selective' => true]]);
            $s['await_note'][(string)$cid] = ['key' => $arg, 'mid' => (int)($m['result']['message_id'] ?? 0), 'at' => time()];
            notify_others($s, $cid, '🩺 «' . h((string)($s['drafts'][$arg]['title'] ?? $s['drafts'][$arg]['slug'] ?? '')) . '» بازبینی علمی شد.' . actor_note($s));
            return;
        }
        if ($act === 'lc') {                                        // a new photo on a live article is not liked (livecovers.php)
            $slug = preg_replace('/[^a-z0-9-]/', '', $arg);
            $full = array_values(array_filter(array_keys((array)($s['live_covers'] ?? [])), fn($x) => str_starts_with((string)$x, $slug)));
            if ($full && !in_array($slug, $full, true)) $slug = (string)$full[0];
            $r = $full ? live_cover_undo($s, $slug) : 'پیدا نشد';
            $ack($r);
            if (str_starts_with($r, 'عکس قبلی برگشت')) tg_all($s, '↩️ عکس قبلی «' . h((string)($s['live_covers'][$slug]['title'] ?? $slug)) . '» برگشت و عکس دیگری ساخته می‌شود.' . actor_note($s));
            return;
        }
        if ($act === 'z' || $act === 'Z') {                         // pruning suggestion
            $slug = preg_replace('/[^a-z0-9-]/', '', $arg);
            if (($s['prune'][$slug]['status'] ?? '') !== 'asked') { $ack('قبلاً تصمیم گرفته شده'); return; }
            if ($act === 'Z') { $s['prune'][$slug] = ['status' => 'kept', 'at' => date('c')]; $ack('می‌ماند'); }
            elseif (retire_slug($s, $slug)) { $s['prune'][$slug] = ['status' => 'retired', 'at' => date('c')]; $ack('تا چند دقیقه‌ی دیگر از ایندکس بیرون می‌رود'); }
            else { $ack('نوشتن در گیت‌هاب نشد؛ دوباره امتحان کن'); return; }
            tg('editMessageReplyMarkup', ['chat_id' => $cid, 'message_id' => $cq['message']['message_id'], 'reply_markup' => ['inline_keyboard' => []]]);
            notify_others($s, $cid, '✂️ ' . h($slug) . ': ' . ($act === 'Z' ? 'می‌ماند' : 'بیرون از ایندکس') . actor_note($s));
            return;
        }
        if (in_array($act, ['g', 'x', 'k'], true)) {               // access management: owner only
            $arg = preg_replace('/[^0-9\-]/', '', $arg);
            if (!is_owner($s, $cid)) { $ack('فقط مدیر می‌تواند اعضا را تغییر دهد'); return; }
            if ($act === 'g') $ack(grant_access($s, $cid, $arg));
            elseif ($act === 'x') $ack(deny_access($s, $cid, $arg));
            else {
                $ack(revoke_access($s, $arg));
                $kb = members_buttons($s);
                tg('editMessageText', ['chat_id' => $cid, 'message_id' => $cq['message']['message_id'], 'parse_mode' => 'HTML', 'text' => members_text($s),
                    'reply_markup' => ['inline_keyboard' => $kb]]);
            }
            return;
        }
        if ($act === 'm' || $act === 's') {
            $before = [auto_mode($s), !empty($s['paused'])];
            if ($act === 'm') set_mode($s, $arg === 'auto'); else { $s['paused'] = $arg === 'pause'; if (!$s['paused']) $s['fails'] = 0; }
            if ($before !== [auto_mode($s), !empty($s['paused'])]) notify_others($s, $cid, settings_change_text($s, $act));
            $ack('ذخیره شد');
            tg('editMessageText', ['chat_id' => $cid, 'message_id' => $cq['message']['message_id'], 'parse_mode' => 'HTML', 'text' => settings_text($s), 'reply_markup' => ['inline_keyboard' => settings_buttons($s)]]);
            return;
        }
        $st = $s['drafts'][$arg]['status'] ?? '';
        try {
            if (in_array($act, ['ok', 'pok', 'back', 'fix', 'pno', 'note', 'done', 'show'], true)) {      // review.php
                if ($act === 'done') { $ack(collect_finish($s, (int)$cid, $arg === '1')); return; }
                if ($act === 'show') { $ack('پایین صفحه آمد'); if (review_open($s, $arg)) review_send($s, $arg, draft_load($arg), [$cid]); return; }
                if ($act === 'back') { $ack(review_back($s, $arg)); return; }
                if ($act === 'ok' || $act === 'pok') { $ack('در حال ثبت…'); $act === 'ok' ? review_ok($s, $arg) : review_photo_ok($s, $arg); return; }
                $ack(collect_start($s, (int)$cid, $arg, ['fix' => 'fix', 'pno' => 'photo', 'note' => 'note'][$act]));
                return;
            }
            if ($act === 'w' || $act === 'v' || $act === 'u') {        // author: open the list / pick one / close the list
                [$k, $id] = array_pad(explode(':', $arg, 2), 2, '');
                if (!editable($s, $k)) { $ack('این مقاله دیگر قابل تغییر نیست'); return; }
                $mid = ['chat_id' => $cid, 'message_id' => $cq['message']['message_id']];
                if ($act === 'w') { $ack('به نام چه کسی منتشر شود؟'); tg('editMessageReplyMarkup', $mid + ['reply_markup' => ['inline_keyboard' => author_buttons($k, byline_of(draft_load($k)))]]); return; }
                if ($act === 'u') { $ack('بدون تغییر'); tg('editMessageReplyMarkup', $mid + ['reply_markup' => ['inline_keyboard' => draft_buttons($k, $s['drafts'][$k]['status'] ?? '', byline_of(draft_load($k)))]]); return; }
                if (!in_array($id, author_ids(), true)) { $ack('این نویسنده دیگر در فهرست نیست'); return; }
                $ack('✔︎ از حالا به نام ' . byline_name(lang1(), $id));
                set_byline($s, $k, $id, (int)$cid);
                return;
            }
            if ($act === 'i') { $ack('دنبال عکس دیگر…'); if (in_array($st, ['pending', 'queued'], true)) swap_cover($s, $arg); return; }
            if ($act === 'n') { $ack(in_array($st, ['pending', 'queued'], true) ? 'در حال انتشار…' : 'قبلاً تصمیم گرفته شده'); publish_key($s, $arg); return; }
            if ($act === 'p') { $ack($st === 'pending' ? 'رفت در صف' : 'قبلاً تصمیم گرفته شده'); approve_key($s, $arg); return; }
            if ($act === 'r') { $ack(in_array($st, ['pending', 'queued'], true) ? 'رد شد' : 'قبلاً تصمیم گرفته شده'); reject_key($s, $arg); return; }
            if ($act === 'b') { $ack($st === 'applied' || ($st === 'published' && !empty($s['drafts'][$arg]['legacy_prev'])) ? 'در حال برگرداندن…' : 'قبلاً برگردانده شده'); rollback_update($s, $arg); return; }
        } catch (Throwable $e) {
            logline('action failed: ' . $e->getMessage());
            tg_all($s, '⚠️ خطا: ' . h($e->getMessage()));
        }
    }
}
function poll_telegram(array &$s): void {
    if (!empty($s['webhook'])) return;            // updates arrive through the webhook instead
    $r = tg('getUpdates', ['offset' => (int)$s['tg_offset'] + 1, 'timeout' => 0, 'allowed_updates' => ['message', 'callback_query']]);
    if (!$r) return;
    foreach ($r['result'] as $u) handle_update($s, $u);
}

/* ---------------- panel (Mini App) data ---------------- */
function panel_state(array $s): array {
    $items = [];
    foreach (array_reverse($s['drafts'], true) as $k => $d) {
        if (!in_array($d['status'] ?? '', ['pending', 'queued', 'published'], true)) continue;
        $a = json_decode((string)@file_get_contents(AB . "/drafts/$k.json"), true) ?: [];
        $items[] = ['key' => $k, 'status' => $d['status'], 'title' => $d['title'] ?? '', 'slug' => $d['slug'] ?? '',
            'title2' => count(langs()) > 1 ? ($a[langs()[1]]['title'] ?? '') : '', 'words' => (int)($a[lang1()]['words'] ?? 0), 'kw' => $a[lang1()]['primary_keyword'] ?? '',
            'cover' => $a['cover']['card'] ?? '', 'at' => $d['published_at'] ?? $d['at'] ?? '', 'byline' => byline_of($a),
            'links' => array_map(fn($l) => ['label' => L($l)['label'], 'url' => page_url($l, (string)($d['slug'] ?? ''), (string)$k, update_preview($s, (string)$k))], langs()),
            'update' => !empty($d['update_of']),
            'reviewer' => !empty($d['reviewer']) ? reviewer_name((string)$d['reviewer']) : '', 'review_state' => !empty($d['reviewer']) ? review_state($d) : '',
            'need_ok' => $d['status'] === 'pending' && !empty($d['reviewer']) && empty($d['ok']), 'need_photo_ok' => $d['status'] === 'pending' && !empty($d['reviewer']) && ($d['photo'] ?? '') === 'wait',
            'queue_pos' => ($i = array_search($k, $s['queue'], true)) === false ? null : $i + 1];
        if (count($items) >= 40) break;
    }
    return ['review' => review_first(), 'auto' => auto_mode($s), 'paused' => !empty($s['paused']), 'write_pending' => (int)($s['write_pending'] ?? 0),
            'slots' => array_map(fn($t) => date('H:i', $t), todays_slots($s)), 'next' => review_first() ? next_new_text($s) : next_slot_text($s), 'items' => $items,
            'published_total' => count($s['published']),
            'published_week' => count(array_filter($s['published'], fn($p) => strtotime($p['at'] ?? '') > time() - 7 * 86400)),
            'site' => site('site_name', ''), 'langs' => array_map(fn($l) => ['code' => $l, 'label' => L($l)['label'], 'dir' => L($l)['dir_attr']], langs()),
            'write_time' => (string)site('daily_write_time', '06:47'), 'per_day' => (int)site('posts_per_day', 2), 'version' => KIT_VERSION,
            'authors' => authors_view($s), 'default_author' => byline_default()];
}

/* ---------------- editing from the panel: text and photos ---------------- */
const EDIT_FIELDS = ['title', 'seo_title', 'meta_description', 'excerpt'];
function editable(array $s, string $key): bool { return in_array($s['drafts'][$key]['status'] ?? '', ['pending', 'queued', 'published'], true); }
function draft_load(string $key): array {
    $a = json_decode((string)@file_get_contents(AB . "/drafts/$key.json"), true);
    if (!is_array($a)) throw new RuntimeException('فایل این مقاله روی سرور پیدا نشد');
    return $a;
}
function draft_store(string $key, array $a): void { json_save(AB . "/drafts/$key.json", $a); }
/** Fingerprint of the text only (a new cover photo does not count), so two people editing at once do not overwrite each other. */
function draft_rev(array $a): string {
    $t = [];
    foreach (langs() as $l) { foreach (EDIT_FIELDS as $f) $t[] = $a[$l][$f] ?? ''; $t[] = $a[$l]['body_clean'] ?? ''; $t[] = json_encode($a[$l]['faq'] ?? []); }
    return substr(md5(implode("\x1f", $t)), 0, 12);
}
/** What the panel editor shows. */
function draft_edit_view(array $s, string $key): array {
    $a = draft_load($key);
    $v = ['key' => $key, 'status' => $s['drafts'][$key]['status'], 'slug' => $a['slug'], 'rev' => draft_rev($a), 'cover' => $a['cover']['card'] ?? '',
          'cover_own' => !empty($a['cover']['own']), 'langs' => []];
    foreach (langs() as $l) {
        $x = ['code' => $l, 'label' => L($l)['label'], 'dir' => L($l)['dir_attr'], 'kw' => $a[$l]['primary_keyword'] ?? '', 'words' => (int)($a[$l]['words'] ?? 0),
              'body' => preg_replace('# (id|target|rel)="[^"]*"#', '', (string)($a[$l]['body_clean'] ?? '')), 'faq' => $a[$l]['faq'] ?? [],
              'url' => page_url($l, $a['slug'], $key, update_preview($s, $key))];
        foreach (EDIT_FIELDS as $f) $x[$f] = $a[$l][$f] ?? '';
        $v['langs'][] = $x;
    }
    return $v;
}
/** Re-renders the article pages after a change; a published article also refreshes its card, sitemap, feed and IndexNow. */
function rerender_draft(array &$s, string $key, array $a): array {
    $live = ($s['drafts'][$key]['status'] ?? '') === 'published';
    if ($live) $a = live_dates($a);
    if ($live) foreach (langs() as $l) $a[$l]['modified'] = date('Y-m-d');
    draft_store($key, $a);
    $done = [];
    foreach (langs() as $l) {
        write_file(page_dir($l, $a['slug'], $key, update_preview($s, $key)) . '/index.html', render_article($l, $a[$l], $live));
        if ($live) $done = array_merge($done, array_map(fn($x) => "$l $x", refresh_side_effects($l, $a[$l])));
    }
    if ($live) {
        $done[] = 'IndexNow ' . indexnow(array_map(fn($l) => post_url($l, $a['slug']), langs()));
        foreach ($s['published'] as &$p) if (($p['key'] ?? '') === $key) $p['title'] = $a[lang1()]['title'];
        unset($p);
    }
    $s['drafts'][$key]['title'] = $a[lang1()]['title'];
    $s['drafts'][$key]['words'] = $a[lang1()]['words'] ?? 0;
    return $done;
}
/** Problems found by the article checks, in plain Persian for the panel. */
function fa_issue(string $e): string {
    $lang = '';
    if (preg_match('/^([A-Z]{2}): (.*)$/s', $e, $m)) { $lang = count(langs()) > 1 ? L(strtolower($m[1]))['label'] . ': ' : ''; $e = $m[2]; }
    $names = ['title' => 'عنوان', 'seo_title' => 'عنوان سئو', 'meta_description' => 'توضیح متا', 'excerpt' => 'خلاصه', 'body_html' => 'متن مقاله', 'primary_keyword' => 'کلمه‌ی کلیدی'];
    $map = [
        '/^missing (\w+)$/' => fn($m) => '«' . ($names[$m[1]] ?? $m[1]) . '» خالی است',
        '/^seo_title length (\d+)/' => fn($m) => 'عنوان سئو ' . fa_digits($m[1]) . ' نویسه است؛ برای گوگل بهتر است بین ۲۰ و ۶۵ باشد',
        '/^meta_description length (\d+)/' => fn($m) => 'توضیح متا ' . fa_digits($m[1]) . ' نویسه است؛ برای گوگل بهتر است بین ۱۱۰ و ۱۷۰ باشد',
        '/^primary keyword not in title$/' => fn($m) => 'کلمه‌ی کلیدی اصلی در عنوان نیست',
        '/^word count (\d+) \((\d+)/' => fn($m) => 'متن ' . fa_digits($m[1]) . ' کلمه است؛ حداقل پیشنهادی ' . fa_digits($m[2]) . ' کلمه',
        '/^primary keyword not in the opening paragraphs$/' => fn($m) => 'کلمه‌ی کلیدی اصلی در پاراگراف‌های اول نیامده',
        '/^needs at least 3 H2$/' => fn($m) => 'کمتر از ۳ تیتر اصلی (H2) دارد',
        '/^only (\d+) valid internal links \(min (\d+)\)$/' => fn($m) => fa_digits($m[1]) . ' لینک داخلی دارد؛ دست‌کم ' . fa_digits($m[2]) . ' تا پیشنهاد می‌شود',
        '/^call-to-action link (.+) missing$/' => fn($m) => 'لینک دعوت به اقدام (' . $m[1] . ') در متن نیست',
        '/^FAQ must have 3–6 items$/' => fn($m) => 'سؤال‌های متداول باید بین ۳ تا ۶ تا باشند',
        '/^H1 inside body$/' => fn($m) => 'تیتر H1 در متن بود و برداشته شد (عنوان مقاله خودش H1 است)',
        '/^unlinked: (.+)$/' => fn($m) => 'لینک ' . $m[1] . ' به صفحه‌ی شناخته‌شده‌ای نمی‌رسید و به متن ساده تبدیل شد',
    ];
    foreach ($map as $re => $fn) if (preg_match($re, $e, $m)) return $lang . $fn($m);
    return $lang . $e;
}
/** Saves edited text. Only an empty required field blocks the save; the SEO checks come back as notes. */
function save_draft_edit(array &$s, string $key, array $req, int $uid): array {
    if (!editable($s, $key)) throw new RuntimeException('این مقاله دیگر قابل ویرایش نیست');
    $a = draft_load($key);
    if ((string)($req['rev'] ?? '') !== draft_rev($a)) throw new RuntimeException('کس دیگری همین حالا این مقاله را تغییر داده؛ ویرایشگر را ببند و دوباره باز کن تا نسخه‌ی تازه را ببینی');
    $before = draft_rev($a);
    $block = []; $notes = [];
    foreach (langs() as $l) {
        $in = $req['langs'][$l] ?? null;
        if (!is_array($in)) throw new RuntimeException('متن ' . L($l)['label'] . ' نرسید');
        $x = $a[$l];
        foreach (EDIT_FIELDS as $f) $x[$f] = mb_substr(trim(str_replace(["\r", "\n"], ' ', (string)($in[$f] ?? ''))), 0, 300);
        $x['body_html'] = mb_substr((string)($in['body'] ?? ''), 0, 200000);
        $x['faq'] = array_slice(array_values(array_filter(array_map(fn($q) => ['q' => mb_substr(trim((string)($q['q'] ?? '')), 0, 300), 'a' => mb_substr(trim((string)($q['a'] ?? '')), 0, 2000)],
            (array)($in['faq'] ?? [])), fn($q) => $q['q'] !== '' && $q['a'] !== '')), 0, 10);
        $err = []; $warn = [];
        $p = prepare_lang($l, $x, $a['slug'], (string)$a[$l]['date'], $err, $warn);
        foreach ($err as $e) { if (preg_match('/^[A-Z]{2}: missing /', $e)) $block[] = fa_issue($e); else $notes[] = fa_issue($e); }
        foreach ($warn as $w) $notes[] = fa_issue($w);
        if (!array_filter($err, fn($e) => preg_match('/^[A-Z]{2}: missing /', $e))) $a[$l] = $p;
    }
    if ($block) throw new RuntimeException(implode(' · ', $block));
    if (draft_rev($a) === $before) return ['changed' => false, 'notes' => [], 'rev' => $before];
    $done = rerender_draft($s, $key, $a);
    $live = $s['drafts'][$key]['status'] === 'published';
    notify_others($s, $uid, '✏️ متن <b>' . h($a[lang1()]['title']) . '</b> در پنل ویرایش شد'
        . ($live ? '؛ صفحه‌ی منتشرشده هم به‌روز شد.' : '؛ پیش‌نمایش به‌روز شد.') . "\n" . post_url(lang1(), $a['slug']) . actor_note($s));
    logline("edited {$a['slug']} by uid $uid" . ($done ? ' (' . implode(', ', $done) . ')' : ''));
    return ['changed' => true, 'notes' => array_values(array_unique($notes)), 'rev' => draft_rev($a)];
}
/** Cover photo uploaded from the panel. */
function upload_cover(array &$s, string $key, string $data, array $user, int $uid): array {
    if (!editable($s, $key)) throw new RuntimeException('این مقاله دیگر قابل ویرایش نیست');
    $a = set_uploaded_cover($s, draft_load($key), $data, trim(($user['first_name'] ?? '') . ' ' . ($user['last_name'] ?? '')));
    rerender_draft($s, $key, $a);
    photo_chosen($s, $key);
    notify_others($s, $uid, '🖼 عکس کاور <b>' . h($a[lang1()]['title']) . '</b> با عکسی که از پنل آپلود شد عوض شد.'
        . ($s['drafts'][$key]['status'] === 'published' ? ' صفحه‌ی منتشرشده هم به‌روز شد.' : '') . actor_note($s));
    return ['cover' => $a['cover']['card']];
}

/* ---------------- byline: main author or editorial team ---------------- */
/** A published article keeps the date it went live (drafts saved before v1.3 only had the writing date). */
function live_dates(array $a): array {
    // a language that is out of Google's index keeps its row (and its date) in the retired list
    foreach (langs() as $l) foreach (array_merge(array_values(retired($l)), posts($l)) as $p) if (($p['slug'] ?? '') === ($a['slug'] ?? '') && !empty($p['date'])) $a[$l]['date'] = $p['date'];
    return $a;
}
/** Credits an article to one of the site's authors and re-renders its pages (preview or live). */
function set_byline(array &$s, string $key, string $to, int $uid, bool $quiet = false): string {
    if (!in_array($to, author_ids(), true)) throw new RuntimeException('این نویسنده در فهرست نیست');
    if (!editable($s, $key)) throw new RuntimeException('این مقاله دیگر قابل تغییر نیست');
    $a = draft_load($key);
    $name = byline_name(lang1(), $to);
    if (byline_of($a) === $to && ($s['drafts'][$key]['byline'] ?? '') === $to) { set_buttons($s, $key); return $name; }
    $a = with_byline($a, $to);
    $live = ($s['drafts'][$key]['status'] ?? '') === 'published';
    if ($live) $a = live_dates($a);
    draft_store($key, $a);
    foreach (langs() as $l) write_file(page_dir($l, $a['slug'], $key, update_preview($s, $key)) . '/index.html', render_article($l, $a[$l], $live));
    $s['drafts'][$key]['byline'] = $to;
    set_buttons($s, $key);
    if (!$quiet) notify_others($s, $uid, '✍️ «' . h($a[lang1()]['title']) . '» از حالا به نام <b>' . h($name) . '</b> است'
        . ($live ? '؛ صفحه‌اش روی سایت هم عوض شد.' : '.') . actor_note($s));
    logline("byline {$a['slug']} -> $to by uid $uid");
    return $name;
}
/** Inline keyboard that replaces a draft's buttons while its author is being picked. */
function author_buttons(string $key, string $cur): array {
    $rows = [];
    foreach (author_ids() as $id) $rows[] = [['text' => ($id === $cur ? '✔︎ ' : '') . byline_name(lang1(), $id), 'callback_data' => "v:$key:$id"]];
    $rows[] = [['text' => '➕ نویسنده‌ی تازه', 'web_app' => ['url' => panel_url() . '?authors=1']], ['text' => '↩︎ بی‌خیال', 'callback_data' => "u:$key"]];
    return $rows;
}
/** Re-renders the open and published articles credited to one author (after their name, bio or link changed). */
function rerender_author_articles(array &$s, string $id): int {
    $n = 0;
    foreach ($s['drafts'] as $k => $d) {
        if (!in_array($d['status'] ?? '', ['pending', 'queued', 'published'], true)) continue;
        $a = json_decode((string)@file_get_contents(AB . "/drafts/$k.json"), true);
        if (!is_array($a) || byline_of($a) !== $id) continue;
        $live = $d['status'] === 'published';
        if ($live) $a = live_dates($a);
        foreach (langs() as $l) write_file(page_dir($l, $a['slug'], (string)$k, update_preview($s, (string)$k)) . '/index.html', render_article($l, $a[$l], $live));
        $s['drafts'][$k]['byline'] = $id;
        set_buttons($s, (string)$k);
        $n++;
    }
    return $n;
}
/** How many open or published articles each author has. */
function author_counts(array $s): array {
    $c = [];
    foreach ($s['drafts'] as $k => $d) {
        if (!in_array($d['status'] ?? '', ['pending', 'queued', 'published'], true)) continue;
        $id = (string)($d['byline'] ?? '');
        if ($id === '') { $a = json_decode((string)@file_get_contents(AB . "/drafts/$k.json"), true); $id = is_array($a) ? byline_of($a) : ''; }
        if ($id !== '') $c[$id] = ($c[$id] ?? 0) + 1;
    }
    return $c;
}
/** The author list as the panel shows it. */
function authors_view(array $s): array {
    $b = bylines(); $cnt = author_counts($s); $out = [];
    foreach (author_ids() as $id) {
        $x = ['id' => $id, 'kind' => $id === 'main' || $id === 'team' ? $id : 'added', 'count' => $cnt[$id] ?? 0, 'langs' => []];
        foreach (langs() as $l) {
            $i = author_info($l, $id);
            $x['langs'][$l] = ['name' => $i['name'], 'title' => $i['title'], 'url' => (string)(((array)(($b['authors'][$id] ?? [])['url'] ?? []))[$l] ?? '')];
        }
        $x['name'] = $x['langs'][lang1()]['name'];
        $out[] = $x;
    }
    return $out;
}
/** Adds a writer, or changes the team's or an added writer's name, bio and page. The main author comes from site.json. */
function author_save(array &$s, array $req, int $uid): array {
    $id = preg_replace('/[^a-z0-9]/', '', (string)($req['id'] ?? ''));
    if ($id === 'main') throw new RuntimeException('نویسنده‌ی اصلی از تنظیمات سایت می‌آید و از این‌جا عوض نمی‌شود');
    $b = bylines();
    if ($id !== '' && $id !== 'team' && !isset($b['authors'][$id])) throw new RuntimeException('این نویسنده دیگر در فهرست نیست');
    $x = ['name' => [], 'title' => [], 'url' => []];
    foreach (langs() as $l) {
        $in = (array)($req['langs'][$l] ?? []);
        $clean = fn($v, $n) => mb_substr(trim(preg_replace('/\s+/u', ' ', strip_tags((string)$v))), 0, $n);
        $name = $clean($in['name'] ?? '', 60); $title = $clean($in['title'] ?? '', 120); $url = trim((string)($in['url'] ?? ''));
        if ($l === 'fa') { $name = normalize_fa($name); $title = normalize_fa($title); }
        if ($url !== '' && !preg_match('#^(/[^\s<>"]*|https://[^\s<>"]+)$#', $url)) throw new RuntimeException('لینک صفحه‌ی نویسنده باید با / (صفحه‌ای از همین سایت) یا https:// شروع شود');
        if ($url !== '' && str_starts_with($url, 'https://') && !str_starts_with($url, SITE . '/')) throw new RuntimeException('لینک صفحه‌ی نویسنده باید صفحه‌ای از همین سایت باشد');
        if ($name !== '') $x['name'][$l] = $name;
        if ($title !== '') $x['title'][$l] = $title;
        if ($url !== '') $x['url'][$l] = mb_substr($url, 0, 200);
    }
    if (empty($x['name'][lang1()]) && $id !== 'team') throw new RuntimeException('اسم نویسنده را بنویس');
    $new = $x['name'][lang1()] ?? '';
    foreach (author_ids() as $o) if ($o !== $id && $new !== '' && mb_strtolower(byline_name(lang1(), $o)) === mb_strtolower($new))
        throw new RuntimeException('«' . $new . '» همین الان در فهرست نویسنده‌ها هست');
    if ($id === '') { $b['seq'] = (int)($b['seq'] ?? 0) + 1; $id = 'a' . $b['seq']; }
    $b['authors'][$id] = array_filter($x);
    bylines_save($b);
    $n = rerender_author_articles($s, $id);
    notify_others($s, $uid, isset($req['id']) && $req['id'] !== ''
        ? '✍️ مشخصات نویسنده‌ی <b>' . h(byline_name(lang1(), $id)) . '</b> به‌روز شد' . ($n ? ' و ' . fa_digits((string)$n) . ' مقاله‌اش هم.' : '.') . actor_note($s)
        : '✍️ <b>' . h(byline_name(lang1(), $id)) . '</b> به فهرست نویسنده‌ها اضافه شد. از این به بعد زیر هر مقاله می‌شود او را انتخاب کرد.' . actor_note($s));
    logline("author saved $id: " . byline_name(lang1(), $id) . " by uid $uid");
    return ['id' => $id, 'updated' => $n];
}
/** Removes an added writer; their articles go to the editorial team (pages re-rendered). */
function author_delete(array &$s, string $id, int $uid): int {
    $b = bylines();
    if (in_array($id, ['main', 'team'], true) || !isset($b['authors'][$id])) throw new RuntimeException('این نویسنده را نمی‌شود حذف کرد');
    $name = byline_name(lang1(), $id);
    $moved = 0;
    foreach ($s['drafts'] as $k => $d) {
        if (!in_array($d['status'] ?? '', ['pending', 'queued', 'published'], true)) continue;
        $a = json_decode((string)@file_get_contents(AB . "/drafts/$k.json"), true);
        if (is_array($a) && ($a['byline'] ?? '') === $id) { set_byline($s, (string)$k, 'team', $uid, true); $moved++; }
    }
    unset($b['authors'][$id]);
    if (($b['default'] ?? '') === $id) unset($b['default']);
    bylines_save($b);
    notify_others($s, $uid, '✍️ <b>' . h($name) . '</b> از فهرست نویسنده‌ها برداشته شد' . ($moved ? '؛ ' . fa_digits((string)$moved) . ' مقاله‌اش به نام ' . h(team_name(lang1())) . ' رفت.' : '.') . actor_note($s));
    logline("author removed $id ($name), moved $moved by uid $uid");
    return $moved;
}
/** The author new articles go out under. Articles already written keep theirs. */
function author_set_default(array &$s, string $id, int $uid): void {
    if (!in_array($id, author_ids(), true)) throw new RuntimeException('این نویسنده در فهرست نیست');
    $b = bylines(); $b['default'] = $id; bylines_save($b);
    notify_others($s, $uid, '✍️ مقاله‌های تازه از این به بعد به نام <b>' . h(byline_name(lang1(), $id)) . '</b> می‌آیند.' . actor_note($s));
    logline("default author $id by uid $uid");
}
/** /authors: the list, and a button that opens it in the panel. */
function authors_message($cid): void {
    $t = "✍️ <b>نویسنده‌های سایت</b>\n\n";
    foreach (author_ids() as $id) $t .= ($id === byline_default() ? '★ ' : '• ') . h(byline_name(lang1(), $id)) . ($id === byline_default() ? ' — <i>پیش‌فرض مقاله‌های تازه</i>' : '') . "\n";
    $t .= "\nزیر هر مقاله دکمه‌ی «✍️ نویسنده» هست؛ با آن می‌شود مقاله را به نام هر کدام کرد، حتی بعد از انتشار."
        . "\nبرای افزودن نویسنده‌ی تازه یا عوض کردن اسم و معرفی‌ها، پنل را باز کن 👇";
    tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => $t,
        'reply_markup' => ['inline_keyboard' => [[['text' => '✍️ مدیریت نویسنده‌ها', 'web_app' => ['url' => panel_url() . '?authors=1']]]]]]);
}
/** "/team NAME" renames the editorial team (first language), "/team en NAME" another language, "/team off" resets it. */
function team_command(array &$s, $cid, string $arg): void {
    $lang = lang1();
    if (preg_match('/^([a-z]{2})\s+(.+)$/su', $arg, $m) && in_array($m[1], langs(), true)) { $lang = $m[1]; $arg = trim($m[2]); }
    $b = bylines();
    $t = (array)($b['authors']['team'] ?? []);
    if ($arg === 'off') unset($t['name'][$lang]); else $t['name'][$lang] = mb_substr(preg_replace('/\s+/u', ' ', strip_tags($arg)), 0, 60);
    $b['authors']['team'] = array_filter($t);
    bylines_save($b);
    $n = rerender_author_articles($s, 'team');
    tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => '✅ اسم تحریریه' . (count(langs()) > 1 ? ' (' . h(L($lang)['label']) . ')' : '')
        . ' شد <b>' . h(team_name($lang)) . '</b>' . ($n ? "\n" . fa_digits((string)$n) . ' مقاله‌ای که به نام تحریریه بود با اسم تازه به‌روز شد.' : '')]);
    notify_others($s, $cid, '✍️ اسم تحریریه شد <b>' . h(team_name($lang)) . '</b>.' . actor_note($s));
    logline("team name $lang: " . team_name($lang));
}
