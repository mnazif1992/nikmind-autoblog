<?php
// Nik-Negar 3 — every article is read by a therapist BEFORE it goes live (site/schedule.json "review_first": true).
//
//   draft arrives -> hidden preview -> three messages: the cover photo, one to forward to the reviewer, and the decision buttons
//   «بازبین تأیید کرد» + «عکس خوب است» -> a rewrite goes live at once, a new article at its next publish time (weekly ceiling)
//   «اصلاح می‌خواهد» / «عکس دیگر»      -> what the reviewer wrote goes to site/server-status.json in the content repo; the writer
//                                          reads it there and sends the next version of the draft, which starts from the top again
//
// Reviewers live in site/reviewers.json (content repo). Nothing here runs while "review_first" is off.
declare(strict_types=1);

function review_first(): bool { return (bool)site('review_first', false); }

/* ---------------- reviewers ---------------- */
/** id => ['name' => {fa,en}, 'title' => {fa,en}, 'department' => {fa,en}, 'url' => {fa,en}, 'call' => how to address them, 'author' => author id] */
function reviewers(): array { return json_load(AB . '/state/repo-reviewers.json', []); }
function reviewers_clean($j): ?array {
    if (!is_array($j) || !is_array($j['reviewers'] ?? null)) return null;
    $out = [];
    foreach ($j['reviewers'] as $id => $x) {
        if (!preg_match('/^[a-z0-9-]{2,60}$/', (string)$id) || !is_array($x)) return null;
        $r = ['call' => mb_substr(trim(strip_tags((string)($x['call'] ?? ''))), 0, 80), 'author' => preg_replace('/[^a-z0-9]/', '', (string)($x['author'] ?? ''))];
        foreach (['name', 'title', 'department', 'url'] as $f) foreach (langs() as $l) $r[$f][$l] = mb_substr(trim(strip_tags((string)($x[$f][$l] ?? ''))), 0, 200);
        foreach (langs() as $l) if ($r['name'][$l] === '') return null;            // a label without a name is never shown
        $out[(string)$id] = $r;
    }
    return $out ?: null;
}
function sync_reviewers(array &$s): void {
    $r = gh_api('GET', '/contents/site/reviewers.json?ref=main');
    if ($r['code'] !== 200) return;
    $raw = (string)base64_decode((string)($r['json']['content'] ?? ''));
    $c = reviewers_clean(json_decode($raw, true));
    if ($c === null) { if (($s['reviewers_bad'] ?? '') !== md5($raw)) { $s['reviewers_bad'] = md5($raw); logline('site/reviewers.json ignored: not valid'); } return; }
    if ($c !== reviewers()) { json_save(AB . '/state/repo-reviewers.json', $c); logline('reviewers from repo: ' . implode(', ', array_keys($c))); }
}
function reviewer_name(string $id): string { return (string)(reviewers()[$id]['name'][lang1()] ?? $id); }
function reviewer_call(string $id): string { return (string)(reviewers()[$id]['call'] ?? '') ?: reviewer_name($id); }
/** «دکتر زهرا رضازاده (دپارتمان کودک و نوجوان)»; the title when the clinic has not named a department. */
function reviewer_full(string $id): string {
    $x = reviewers()[$id] ?? [];
    $d = (string)($x['department'][lang1()] ?? '') ?: (string)($x['title'][lang1()] ?? '');
    return reviewer_name($id) . ($d !== '' ? " ($d)" : '');
}
/** The label as it is stored with the article, so a published page never depends on the reviewers file. */
function review_record(string $id, string $lang, string $date, string $note = ''): array {
    $x = reviewers()[$id] ?? [];
    return array_filter(['by' => $id, 'date' => $date, 'note' => $note, 'name' => (string)($x['name'][$lang] ?? ''), 'title' => (string)($x['title'][$lang] ?? ''),
        'department' => (string)($x['department'][$lang] ?? ''), 'url' => abs_url((string)($x['url'][$lang] ?? ''))], fn($v) => $v !== '');
}

/* ---------------- a file of the content repo, as it is (cover photos) ---------------- */
function gh_file(string $path): string {
    $c = curl_init(gh_base() . '/repos/' . GITHUB_REPO . '/contents/' . implode('/', array_map('rawurlencode', explode('/', $path))) . '?ref=main');
    $h = ['Accept: application/vnd.github.raw', 'X-GitHub-Api-Version: 2022-11-28', 'User-Agent: nik-negar/' . KIT_VERSION];
    if (gh_can_write()) $h[] = 'Authorization: Bearer ' . GH_TOKEN;
    curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 90, CURLOPT_FOLLOWLOCATION => true, CURLOPT_HTTPHEADER => $h]);
    $b = curl_exec($c); $code = (int)curl_getinfo($c, CURLINFO_HTTP_CODE); curl_close($c);
    if ($code !== 200 || !is_string($b) || $b === '') throw new RuntimeException("$path: GitHub answered $code");
    return $b;
}

/* ---------------- a draft arrives ---------------- */
/** Keys of the versions of this article that are still open (waiting or queued). */
function open_versions(array $s, string $slug): array {
    $out = [];
    foreach ($s['drafts'] as $k => $d) if ($slug !== '' && ($d['slug'] ?? '') === $slug && in_array($d['status'] ?? '', ['pending', 'queued'], true)) $out[] = (string)$k;
    return $out;
}
/** Extra checks of a draft in review mode. */
function review_check(array $d, array &$a, array &$errors): void {
    $id = (string)($d['reviewer'] ?? '');
    if (!reviewers()) $errors[] = 'site/reviewers.json is missing or not valid';
    elseif (!isset(reviewers()[$id])) $errors[] = 'reviewer: "' . $id . '" is not in site/reviewers.json';
    $a['reviewer'] = $id;
    $f = (string)($d['cover_file'] ?? '');
    if ($f !== '' && !preg_match('#^covers/[a-z0-9-]+\.(jpg|jpeg|png|webp)$#', $f)) $errors[] = "cover_file: must be covers/<name>.jpg in the content repo, not $f";
    $a['cover_file'] = $f;
}
/** The draft's photo: the file the writer chose, else an AI photo (sites with a key), else the live photo if it is really ours.
 *  A free stock photo is never taken on its own; without a photo the article waits. */
function review_cover(array $a, array $old, array &$s, array &$notes): array {
    $as = array_merge($a, ['slug' => cover_name($a)]);           // its own file name: the live page keeps its photo until this version goes live
    $take = function (array $n) use (&$a) {
        $a['cover'] = $n['cover'];
        if (!empty($a['update_of'])) $a['new_cover'] = true;
        foreach (langs() as $l) if (isset($a[$l])) $a[$l]['cover'] = $n['cover'];
        return $a;
    };
    unset($a['cover']);
    foreach (langs() as $l) unset($a[$l]['cover']);
    if (($a['cover_file'] ?? '') !== '') {
        try {
            @ini_set('memory_limit', '512M');
            $bin = gh_file((string)$a['cover_file']);
            $sz = @getimagesizefromstring($bin);
            if (!$sz || $sz[0] < 1000 || $sz[1] < 600 || $sz[0] < $sz[1] * 1.2) throw new RuntimeException('not a landscape photo of at least 1000×600');
            $im = @imagecreatefromstring($bin);
            if (!$im) throw new RuntimeException('photo unreadable');
            $saved = save_cover_files($im, $as['slug'], 90);
            imagedestroy($im);
            if (!$saved) throw new RuntimeException('could not save the photo');
            return $take(set_cover_meta($as, ['id' => 'made-' . substr(md5($bin), 0, 10), 'w' => $saved[0], 'h' => $saved[1], 'creator' => '', 'source' => 'ai',
                'page' => '', 'license' => '', 'query' => (string)($a['image_prompt'] ?? '')]));
        } catch (Throwable $e) { $notes[] = 'cover_file: ' . $e->getMessage(); logline("cover {$a['slug']}: " . $e->getMessage()); }
    }
    $o = (array)($old['cover'] ?? []);
    $ours = $o && (!empty($o['own']) || in_array($o['source'] ?? '', ['ai', 'upload'], true));
    if ($ours && empty($a['wants_new_cover'])) { $a['cover'] = $o; foreach (langs() as $l) $a[$l]['cover'] = $o; return $a; }
    if (trim((string)($a['image_prompt'] ?? '')) !== '' && ai_enabled() && site('ai_covers', true) !== false) {
        try { return $take(ai_cover($as, $s)); }
        catch (Throwable $e) { $notes[] = 'AI photo: ' . $e->getMessage(); logline("cover {$a['slug']}: AI failed (" . $e->getMessage() . ')'); }
    }
    return $a;
}
/** Takes a checked draft into review: preview pages, then the messages. $olds = open versions of the same article it replaces. */
function review_take(array &$s, string $key, string $file, array $d, array $a, string $orig, array $olds): void {
    $o = $orig !== '' ? draft_load($orig) : [];
    $a['key'] = $key;
    $a['wants_new_cover'] = !empty($d['new_cover']);
    $was = $olds ? end($olds) : '';
    $prev = [];
    if ($was !== '') { try { $prev = draft_load($was); } catch (Throwable $e) { $prev = []; } }
    if ($orig !== '') {
        if (empty($d['byline'])) $a = with_byline($a, byline_of($o));
        foreach (langs() as $l) {
            $a[$l]['cluster'] = $o[$l]['cluster'] ?? $a[$l]['cluster'] ?? '';
            $a['update_stats'][$l] = ['words' => [(int)($o[$l]['words'] ?? 0)], 'src' => [source_count((string)($o[$l]['body_clean'] ?? ''))]];
        }
        $a = live_dates($a);
    }
    $notes = [];
    // a next version without a photo of its own keeps the photo of the version before it, with that photo's approval
    $pd = $was !== '' ? $s['drafts'][$was] : [];
    $keep = ($a['cover_file'] ?? '') === '' && empty($a['wants_new_cover']) && !empty($prev['cover']) && empty($pd['fix']['photo']);
    if ($keep) {
        $a['cover'] = $prev['cover'];
        if (!empty($prev['new_cover'])) $a['new_cover'] = true;
        foreach (langs() as $l) $a[$l]['cover'] = $prev['cover'];
    } else $a = review_cover($a, $o, $s, $notes);
    unset($a['wants_new_cover']);
    foreach (langs() as $l) $a[$l]['preview_for'] = reviewer_name((string)$a['reviewer']);

    $photo = empty($a['cover']) ? 'missing' : ($keep && ($pd['photo'] ?? '') === 'ok' ? 'ok' : 'wait');
    // only the photo changed: the reviewer's yes to this very text stays
    $ok = $prev && !empty($pd['ok']) && review_rev($prev) === review_rev($a) && ($pd['reviewer'] ?? '') === $a['reviewer'] ? $pd['ok'] : null;
    foreach ($olds as $k) review_replace($s, $k);

    draft_store($key, $a);
    $hidden = $orig !== '' || !empty($a['replace_legacy']);
    foreach (langs() as $l) write_file(page_dir($l, $a['slug'], $key, $hidden) . '/index.html', render_article($l, $a[$l], false));
    $r = ['file' => $file, 'slug' => $a['slug'], 'title' => $a[lang1()]['title'], 'status' => 'pending', 'msgs' => [], 'at' => date('c'), 'words' => $a[lang1()]['words'],
          'kw' => $a[lang1()]['primary_keyword'], 'byline' => byline_of($a), 'reviewer' => $a['reviewer'], 'photo' => $photo, 'round' => (int)($pd['round'] ?? 0) + 1];
    if ($ok) $r['ok'] = $ok;
    if (!empty($pd['rnote'])) $r['rnote'] = $pd['rnote'];               // the reviewer's own words belong to the article, not to one version of it
    if ($notes) $r['photo_notes'] = $notes;
    if (!empty($a['source_warnings'])) $r['src_warn'] = array_values($a['source_warnings']);
    if (!empty($a['clinical'])) $r['clinical'] = true;
    if (!empty($a['replace_legacy'])) $r['legacy'] = true;
    if ($orig !== '') { $r['update_of'] = $a['slug']; $r['orig'] = $orig; $r['note'] = (string)($a['update_note'] ?? ''); }
    $s['drafts'][$key] = $r;
    if (!empty($a['source_warnings'])) logline("source warnings {$a['slug']}: " . implode(' | ', $a['source_warnings']));
    logline("in review {$a['slug']} round {$r['round']} reviewer {$a['reviewer']} photo $photo");
    review_send($s, $key, $a);
}
/** Fingerprint of everything the reviewer read: the text, the short answer and the sources (a new photo does not count). */
function review_rev(array $a): string {
    return draft_rev($a) . md5(json_encode(array_map(fn($l) => [$a[$l]['short_answer'] ?? '', array_column((array)($a[$l]['sources'] ?? []), 'url')], langs())));
}
/** An older version leaves the site and its buttons stop working; nothing is deleted. */
function review_replace(array &$s, string $key): void {
    $d = &$s['drafts'][$key];
    $upd = update_preview($s, $key);
    if ($upd) foreach (langs() as $l) {
        $dir = page_dir($l, (string)$d['slug'], $key, true);
        if (is_dir($dir)) { @mkdir(AB . '/rejected', 0700, true); @rename($dir, AB . "/rejected/{$d['slug']}-$l-old-" . date('Ymd-His')); }
    }
    $d['status'] = 'replaced';
    $s['queue'] = array_values(array_diff($s['queue'], [$key]));
    review_refresh($s, $key);
}

/* ---------------- messages ---------------- */
function review_kind(array $d): string { return !empty($d['update_of']) || !empty($d['legacy']) || !empty($d['legacy_prev']) ? 'بازنویسی' : 'مقاله‌ی تازه'; }
function review_links(array $s, string $key, array $a): string {
    $t = [];
    foreach (langs() as $l) $t[] = (count(langs()) > 1 ? L($l)['label'] . ': ' : '') . page_url($l, (string)$a['slug'], $key, update_preview($s, $key));
    return implode("\n", $t);
}
/** What is still missing before this article can go live. */
function review_state(array $d): string {
    $by = reviewer_name((string)($d['reviewer'] ?? ''));
    switch ($d['status'] ?? '') {
        case 'applied': case 'published': return '✅ با تأیید ' . $by . ' منتشر شد';
        case 'queued': return '✅ ' . $by . ' تأیید کرد؛ در نوبت انتشار';
        case 'replaced': return '↪️ نسخه‌ی تازه‌تری آمده؛ این یکی کنار رفت';
        case 'rejected': return '🗑 کنار گذاشته شد';
        case 'failed': return '⚠️ انتشار خطا داد';
    }
    if (!empty($d['fix'])) return !empty($d['fix']['text']) ? '✏️ اصلاح‌ها فرستاده شد؛ منتظر نسخه‌ی تازه' : '🖼 منتظر عکس تازه';
    if (empty($d['ok'])) return '⏳ منتظر جواب بازبین' . (($d['photo'] ?? '') === 'missing' ? ' · هنوز عکس ندارد' : (($d['photo'] ?? '') === 'wait' ? ' و تأیید عکس' : ''));
    return ($d['photo'] ?? '') === 'missing' ? '🖼 متن تأیید شد؛ عکس ندارد' : '🖼 متن تأیید شد؛ منتظر تأیید عکس';
}
function review_text(array $s, string $key, array $a): string {
    $d = $s['drafts'][$key];
    $p = $a[lang1()];
    $n = count((array)($p['sources'] ?? []));
    $t = '🩺 <b>برای بازبینی ' . h(reviewer_full((string)$d['reviewer'])) . "</b>\n\n<b>" . h($p['title']) . "</b>\n"
        . review_kind($d) . ' · ' . fa_digits((string)$p['words']) . ' کلمه' . ($n ? ' · ' . fa_digits((string)$n) . ' منبع' : '') . ((int)$d['round'] > 1 ? ' · نسخه‌ی ' . fa_digits((string)$d['round']) : '') . "\n";
    if (!empty($d['note'])) $t .= h((string)$d['note']) . "\n";
    if (in_array($d['status'] ?? '', ['replaced', 'rejected'], true)) return $t . "\n<b>" . h(review_state($d)) . '</b>';
    $t .= "\n" . review_links($s, $key, $a) . "\n" . (($d['status'] ?? '') === 'pending' ? review_source_note($a) : '') . "\n<b>" . h(review_state($d)) . '</b>';
    if (($d['status'] ?? '') !== 'pending') return $t;
    if (empty($d['ok']) && empty($d['fix'])) $t .= "\nپیام بالا را برای " . h(reviewer_call((string)$d['reviewer'])) . ' بفرستید و جوابش را این‌جا ثبت کنید.';
    return $t . (!empty($d['update_of']) || !empty($d['legacy']) ? "\nتا آن وقت همان صفحه‌ی قبلی روی سایت می‌ماند." : "\nتا آن وقت مقاله روی سایت دیده نمی‌شود.");
}
/** Sources in one line: what the server could not open (common from Iran) is counted, a sentence it did not find is named. */
function review_source_note(array $a): string {
    $w = (array)($a['source_warnings'] ?? []);
    $miss = array_values(array_filter($w, fn($x) => str_contains((string)$x, 'پیدا نشد')));
    $shut = count($w) - count($miss);
    return ($miss ? '⚠️ ' . h(implode(' · ', $miss)) . "\n" : '') . ($shut ? 'ℹ️ سرور ' . fa_digits((string)$shut) . " منبع را نتوانست باز کند؛ نویسنده بازشان کرده است.\n" : '');
}
function review_buttons(array $s, string $key): array {
    $d = $s['drafts'][$key] ?? [];
    if (($d['status'] ?? '') === 'queued') return [[['text' => '↩️ از نوبت بیرون بیاید', 'callback_data' => "back:$key"]]];
    if (($d['status'] ?? '') !== 'pending') return [];
    $edit = ['text' => '📝 ویرایش در پنل', 'web_app' => ['url' => panel_url() . '?edit=' . $key]];
    $rows = [];
    if (empty($d['ok'])) $rows[] = [['text' => '✅ بازبین تأیید کرد', 'callback_data' => "ok:$key"]];
    $rows[] = [['text' => '✏️ اصلاح می‌خواهد', 'callback_data' => "fix:$key"], ['text' => '💬 جمله‌ای از بازبین', 'callback_data' => "note:$key"]];
    $rows[] = [$edit, ['text' => '🗑 کنار بگذار', 'callback_data' => "r:$key"]];
    return $rows;
}
function review_photo_kb(array $s, string $key): array {
    $d = $s['drafts'][$key] ?? [];
    if (($d['status'] ?? '') !== 'pending') return [];
    $own = ['text' => '📤 عکس خودمان', 'web_app' => ['url' => panel_url() . '?photos=' . $key]];
    if (($d['photo'] ?? '') === 'missing') return [[['text' => '🔄 عکس بساز', 'callback_data' => "pno:$key"], $own]];
    if (($d['photo'] ?? '') === 'ok') return [[['text' => '✔︎ عکس تأیید شد · عوضش کن', 'callback_data' => "pno:$key"]]];
    return [[['text' => '✅ عکس خوب است', 'callback_data' => "pok:$key"]], [['text' => '🔄 عکس دیگر', 'callback_data' => "pno:$key"], $own]];
}
function review_photo_buttons(array $s, string $key): void {
    foreach ($s['drafts'][$key]['pmsgs'] ?? [] as [$c, $m]) tg('editMessageReplyMarkup', ['chat_id' => $c, 'message_id' => $m, 'reply_markup' => ['inline_keyboard' => review_photo_kb($s, $key)]]);
}
/** The text the reviewer receives. No buttons and nothing internal, so it can be forwarded as it is. */
function review_forward_text(array $s, string $key, array $a): string {
    $d = $s['drafts'][$key];
    return 'سلام ' . reviewer_call((string)$d['reviewer']) . "، وقت بخیر.\n"
        . ((int)$d['round'] > 1 ? 'نسخه‌ی اصلاح‌شده‌ی مقاله‌ی «' : 'مقاله‌ی «') . $a[lang1()]['title'] . '» آماده است و پیش از انتشار منتظر نظر شماست:' . "\n\n"
        . review_links($s, $key, $a) . "\n\n"
        . 'اگر متن از نظر علمی درست است، بنویسید «تأیید». اگر جایی باید عوض شود، بنویسید کدام بخش و چطور. با انتشار مقاله، نام شما به‌عنوان بازبین علمی بالای آن می‌آید.';
}
function review_send(array &$s, string $key, array $a, ?array $to = null): void {
    $d = &$s['drafts'][$key];
    $to = $to ?? $s['chat_ids'];
    foreach ($to as $cid) {
        $r = review_send_photo($s, $key, $a, (int)$cid);
        if ($r) $d['pmsgs'][] = [$cid, $r];
        if (empty($d['ok']) && empty($d['fix'])) tg('sendMessage', ['chat_id' => $cid, 'text' => review_forward_text($s, $key, $a), 'disable_web_page_preview' => true]);
        $r = tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'disable_web_page_preview' => true, 'text' => review_text($s, $key, $a),
            'reply_markup' => ['inline_keyboard' => review_buttons($s, $key)]]);
        if ($r) $d['rmsgs'][] = [$cid, $r['result']['message_id']];
    }
    $d['rmsgs'] = array_slice((array)($d['rmsgs'] ?? []), -24);
    $d['pmsgs'] = array_slice((array)($d['pmsgs'] ?? []), -24);
}
function review_send_photo(array $s, string $key, array $a, int $cid): int {
    $kb = ['inline_keyboard' => review_photo_kb($s, $key)];
    $title = (string)$a[lang1()]['title'];
    if (!empty($a['cover'])) {
        $r = tg('sendPhoto', ['chat_id' => $cid, 'photo' => strtok((string)$a['cover']['url'], '?') . '?t=' . time(), 'caption' => "🖼 عکس «{$title}»\nبه موضوع می‌خورد و باکیفیت است؟", 'reply_markup' => $kb]);
        if ($r) return (int)$r['result']['message_id'];
    }
    $r = tg('sendMessage', ['chat_id' => $cid, 'reply_markup' => $kb, 'text' => empty($a['cover']) ? "🖼 «{$title}» هنوز عکس ندارد و بدون عکس منتشر نمی‌شود." : "🖼 عکس «{$title}» این‌جا باز نشد؛ در پیش‌نمایش ببینید."]);
    return $r ? (int)$r['result']['message_id'] : 0;
}
/** «📋 منتظر بازبینی»: the open articles once more at the bottom of the chat, so nobody has to scroll up for them. */
function review_list(array &$s, int $cid): void {
    $open = array_keys(array_filter($s['drafts'], fn($d) => ($d['status'] ?? '') === 'pending' && !empty($d['reviewer'])));
    $q = array_filter($s['drafts'], fn($d) => ($d['status'] ?? '') === 'queued');
    if (!$open) {
        tg('sendMessage', ['chat_id' => $cid, 'reply_markup' => main_kb2(), 'text' => '👌 هیچ مقاله‌ای منتظر بازبینی نیست.' . ($q ? ' ' . fa_digits((string)count($q)) . ' مقاله‌ی تأییدشده در نوبت انتشار است: ' . next_new_text($s) : '')]);
        return;
    }
    $lines = [];
    foreach ($open as $i => $k) $lines[] = fa_digits((string)($i + 1)) . '. ' . h((string)$s['drafts'][$k]['title']) . "\n   " . h(reviewer_name((string)$s['drafts'][$k]['reviewer'])) . ' · ' . review_state($s['drafts'][$k]);
    tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => '📋 <b>' . fa_digits((string)count($open)) . " مقاله باز است</b>\n\n" . implode("\n", $lines) . "\n\nبرای هر کدام دکمه‌ی زیر را بزنید تا پیام‌هایش دوباره بیاید.",
        'reply_markup' => ['inline_keyboard' => array_map(fn($k) => [['text' => mb_substr((string)$s['drafts'][$k]['title'], 0, 40), 'callback_data' => "show:$k"]], $open)]]);
}

/** An article that is already approved and queued, for someone who just joined. */
function review_send_queued(array &$s, string $key, array $a, int $cid): void {
    $r = tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'disable_web_page_preview' => true, 'text' => review_text($s, $key, $a), 'reply_markup' => ['inline_keyboard' => review_buttons($s, $key)]]);
    if ($r) $s['drafts'][$key]['rmsgs'][] = [$cid, $r['result']['message_id']];
}
/** The welcome text of a new member while every article goes through a reviewer. */
function review_welcome(array $s): string {
    return "👋 <b>به نیک‌نگار خوش آمدید</b>\nمیز تحریریه‌ی بلاگ <b>" . h((string)parse_url(SITE, PHP_URL_HOST)) . "</b>\n\n"
        . "هر مقاله، تازه یا بازنویسی، پیش از انتشار یک بازبین دارد. برای هر کدام سه پیام می‌آید:\n"
        . "۱. عکس مقاله: «عکس خوب است» یا «عکس دیگر».\n"
        . "۲. پیامی که همان‌طور که هست برای بازبین می‌فرستید.\n"
        . "۳. نتیجه: «بازبین تأیید کرد» یا «اصلاح می‌خواهد». اصلاح‌ها را همان‌جا بنویسید یا فوروارد کنید؛ نسخه‌ی تازه دوباره می‌آید.\n\n"
        . "بازنویسی با تأیید متن و عکس همان لحظه منتشر می‌شود و زیر پیامش «برگردان» هست. مقاله‌ی تازه در نوبت خودش می‌رود"
        . ((int)site('new_per_week', 0) ? '، هفته‌ای حداکثر ' . fa_digits((string)(int)site('new_per_week', 0)) . ' تا' : '') . ".\n\n"
        . "📋 <b>منتظر بازبینی</b>: فهرست مقاله‌های باز، تا لازم نباشد در گفت‌وگو بالا بروید.\n"
        . "🗂 <b>پنل</b>: ویرایش متن، گذاشتن عکس خودتان و فهرست مقاله‌ها.\n/status: خلاصه‌ی وضعیت · /members: اعضا\n\n"
        . '<i>نیک‌نگار — طراحی و ساخت: دکتر محمدرضا نظیف</i>';
}

/* ---------------- decisions ---------------- */
function review_open(array $s, string $key): bool { return review_first() && ($s['drafts'][$key]['status'] ?? '') === 'pending' && !empty($s['drafts'][$key]['reviewer']); }
/** In review mode nothing goes live without the reviewer's yes and an approved photo, whichever button or panel asked for it. */
function review_blocks(array $s, string $key): string {
    if (!review_first()) return '';
    $d = $s['drafts'][$key] ?? [];
    if (empty($d['reviewer'])) return 'این پیش‌نویس پیش از قاعده‌ی بازبینی آمده و بازبین ندارد؛ کنارش بگذارید تا با قاعده‌ی تازه نوشته شود.';
    if (empty($d['ok'])) return 'اول باید ' . reviewer_name((string)$d['reviewer']) . ' متن را تأیید کند.';
    if (($d['photo'] ?? '') !== 'ok') return 'عکس کاور هنوز تأیید نشده است.';
    return '';
}
/** The reviewer said yes (tapped by whoever forwarded the link). Returns the short answer for the button. */
function review_ok(array &$s, string $key): string {
    if (!review_open($s, $key)) return 'این مقاله دیگر منتظر بازبینی نیست';
    $d = &$s['drafts'][$key];
    $d['ok'] = ['at' => date('c'), 'by' => (string)($GLOBALS['ab_actor'] ?? '')];
    unset($d['fix']['text']);
    if (empty($d['fix']['photo'])) unset($d['fix']);
    logline("reviewer yes {$d['slug']} {$d['reviewer']}");
    return review_go($s, $key);
}
function review_photo_ok(array &$s, string $key): string {
    if (!review_open($s, $key)) return 'این مقاله دیگر باز نیست';
    $d = &$s['drafts'][$key];
    if (($d['photo'] ?? '') === 'missing') return 'این مقاله هنوز عکس ندارد';
    $d['photo'] = 'ok';
    unset($d['fix']['photo']);
    if (empty($d['fix']['text'])) unset($d['fix']);
    return review_go($s, $key);
}
/** Publishes when both the text and the photo are approved; otherwise says what is missing. */
function review_go(array &$s, string $key): string {
    $d = &$s['drafts'][$key];
    $a = draft_load($key);
    if (review_blocks($s, $key) !== '' || !empty($d['fix'])) {
        review_refresh($s, $key);
        if (empty($d['ok'])) return '✔︎ عکس تأیید شد؛ منتظر جواب بازبین';
        if (!empty($d['fix'])) return 'ثبت شد؛ منتظر نسخه‌ی تازه';
        $miss = ($d['photo'] ?? '') === 'missing';
        tg_all($s, '✔︎ تأیید ' . h(reviewer_name((string)$d['reviewer'])) . ' برای «' . h((string)$d['title']) . '» ثبت شد. ' . ($miss ? 'فقط عکس مانده؛ عکس که آماده شد همین‌جا می‌آید.' : 'فقط عکس مانده: زیر عکسش «عکس خوب است» را بزنید تا منتشر شود.') . actor_note($s));
        return 'ثبت شد؛ عکس مانده';
    }
    $today = date('Y-m-d');
    // «مقالات دکتر»: when the reviewer is also the author, there is no «بازبینی علمی» line next to the author's own name
    $self = (string)(reviewers()[$d['reviewer']]['author'] ?? '');
    foreach (langs() as $l) {
        unset($a[$l]['preview_for'], $a[$l]['reviewed']);
        if ($self === '' || byline_of($a) !== $self) $a[$l]['reviewed'] = review_record((string)$d['reviewer'], $l, $today, $l === lang1() ? (string)($d['rnote'] ?? '') : '');
    }
    draft_store($key, $a);
    $d['reviewed'] = $today;
    if (!empty($d['update_of']) || !empty($d['legacy'])) {
        $done = publish_key($s, $key);
        review_refresh($s, $key);
        return $done ? 'منتشر شد' : 'منتشر نشد؛ پیام خطا را ببینید';
    }
    $d['status'] = 'queued';
    $d['queued_at'] = time();
    $s['queue'][] = $key;
    review_refresh($s, $key);
    tg_all($s, '✅ «' . h((string)$d['title']) . '» با تأیید ' . h(reviewer_name((string)$d['reviewer'])) . ' در نوبت انتشار رفت: ' . next_new_text($s, count($s['queue']) - 1) . '.' . actor_note($s));
    logline("queued {$d['slug']} after review");
    return 'در نوبت انتشار رفت';
}
/** Back from the publish queue to review. */
function review_back(array &$s, string $key): string {
    $d = &$s['drafts'][$key];
    if (($d['status'] ?? '') !== 'queued') return 'این مقاله در نوبت نیست';
    $d['status'] = 'pending';
    unset($d['ok'], $d['reviewed']);
    $s['queue'] = array_values(array_diff($s['queue'], [$key]));
    review_refresh($s, $key);
    return 'از نوبت بیرون آمد';
}
/** Brings the decision message and the photo buttons of an article in line with its state, in every chat. */
function review_refresh(array $s, string $key): void {
    if (empty($s['drafts'][$key]['reviewer'])) return;
    try { $a = draft_load($key); } catch (Throwable $e) { return; }
    foreach ($s['drafts'][$key]['rmsgs'] ?? [] as [$c, $m]) tg('editMessageText', ['chat_id' => $c, 'message_id' => $m, 'parse_mode' => 'HTML', 'disable_web_page_preview' => true,
        'text' => review_text($s, $key, $a), 'reply_markup' => ['inline_keyboard' => review_buttons($s, $key)]]);
    review_photo_buttons($s, $key);
}
/** A person chose or uploaded a photo in the panel: that is the approval of the photo. */
function photo_chosen(array &$s, string $key): void {
    if (!review_open($s, $key)) return;
    $s['drafts'][$key]['photo'] = 'ok';
    unset($s['drafts'][$key]['fix']['photo']);
    if (empty($s['drafts'][$key]['fix']['text'])) unset($s['drafts'][$key]['fix']);
    review_go($s, $key);
}

/* ---------------- writing down what the reviewer said ---------------- */
// After «اصلاح می‌خواهد» (or «عکس دیگر» / «جمله‌ای از بازبین») every text sent in that chat is collected until «تمام شد»,
// because reviewers often answer in several messages that are forwarded one by one.
function collect_start(array &$s, int $cid, string $key, string $kind): string {
    if (!review_open($s, $key)) return 'این مقاله دیگر باز نیست';
    $d = $s['drafts'][$key];
    $s['collect'][(string)$cid] = ['key' => $key, 'kind' => $kind, 'parts' => [], 'at' => time(), 'who' => (string)($GLOBALS['ab_actor'] ?? '')];
    $t = '«' . h((string)$d['title']) . '»';
    $who = h(reviewer_call((string)$d['reviewer']));
    $msg = ['fix' => "✏️ <b>اصلاح $t</b>\nهر چه $who نوشته همین‌جا بفرستید یا فوروارد کنید؛ چند پیام هم می‌شود. آخرش «تمام شد» را بزنید.\n(نام و مشخصات مراجع ننویسید.)",
            'photo' => "🔄 <b>عکس $t</b>\nدر یک جمله بنویسید چه عکسی می‌خواهید یا ایراد این یکی چیست، بعد «تمام شد» را بزنید. اگر نظری ندارید، همین حالا «تمام شد» را بزنید تا عکس دیگری ساخته شود.",
            'note' => "💬 <b>جمله‌ی بازبین برای $t</b>\nدو سه جمله از خود $who را بفرستید و «تمام شد» را بزنید. با نام خودش پایین مقاله می‌آید؛ چیزی به آن اضافه یا کم نمی‌شود."][$kind];
    tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => $msg, 'reply_markup' => ['inline_keyboard' => collect_kb()]]);
    return 'بنویسید یا فوروارد کنید';
}
function collect_kb(): array { return [[['text' => '✔︎ تمام شد', 'callback_data' => 'done:1'], ['text' => 'انصراف', 'callback_data' => 'done:0']]]; }
/** True when the message belonged to an open collection. */
function collect_message(array &$s, int $cid, array $m): bool {
    $c = $s['collect'][(string)$cid] ?? null;
    if (!$c) return false;
    $text = trim((string)($m['text'] ?? ($m['caption'] ?? '')));
    if ($text !== '' && ($text[0] === '/' || in_array($text, ['📋 منتظر بازبینی', '⚙️ تنظیمات', '✍️ مقاله‌ی جدید', '🗂 پنل'], true))) return false;   // buttons keep working meanwhile
    if ($text === '') {
        if (isset($m['voice']) || isset($m['audio']) || isset($m['photo']) || isset($m['document']) || isset($m['video']))
            tg('sendMessage', ['chat_id' => $cid, 'text' => 'این‌جا فقط متن ثبت می‌شود. اگر صداست، حرفش را خلاصه بنویسید و بفرستید.', 'reply_markup' => ['inline_keyboard' => collect_kb()]]);
        return true;
    }
    $c['parts'][] = mb_substr($text, 0, 3000);
    $c['parts'] = array_slice($c['parts'], -20);
    $c['at'] = time();
    $s['collect'][(string)$cid] = $c;
    tg('sendMessage', ['chat_id' => $cid, 'text' => '✔︎ گرفتم (' . fa_digits((string)count($c['parts'])) . '). اگر باز هم هست بفرستید؛ وگرنه «تمام شد».', 'reply_markup' => ['inline_keyboard' => collect_kb()]]);
    return true;
}
function collect_finish(array &$s, int $cid, bool $save): string {
    $c = $s['collect'][(string)$cid] ?? null;
    if (!$c) return 'چیزی در حال نوشتن نیست';
    $key = (string)$c['key'];
    if ($save && !$c['parts'] && $c['kind'] !== 'photo') return 'هنوز متنی نرسیده؛ اول آن را بفرستید';
    unset($s['collect'][(string)$cid]);
    if (!$save) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'باشد؛ چیزی ثبت نشد.']); return 'لغو شد'; }
    if (!review_open($s, $key)) { tg('sendMessage', ['chat_id' => $cid, 'text' => 'این مقاله دیگر باز نیست؛ چیزی ثبت نشد.']); return 'ثبت نشد'; }
    $d = &$s['drafts'][$key];
    $text = implode("\n\n", $c['parts']);
    $t = '«' . h((string)$d['title']) . '»';
    if ($c['kind'] === 'note') {
        $d['rnote'] = mb_substr(normalize_fa(trim(strip_tags($text))), 0, 600);
        tg_all($s, "💬 جمله‌ی " . h(reviewer_name((string)$d['reviewer'])) . " برای $t ثبت شد و با انتشار مقاله پایین آن می‌آید:\n" . h($d['rnote']) . actor_note($s));
        return 'ثبت شد';
    }
    $f = $c['kind'] === 'photo' ? 'photo' : 'text';
    if ($f === 'text') unset($d['ok']);                              // a text that will change needs the reviewer's yes again
    $d['fix'][$f] = $text !== '' ? $text : 'عکس دیگری با همین موضوع';
    $d['fix']['at'] = date('c');
    if ($f === 'photo') $d['photo'] = $d['photo'] === 'missing' ? 'missing' : 'wait';
    logline("fix asked ($f) {$d['slug']}");
    review_refresh($s, $key);
    push_status($s, true);
    tg_all($s, ($f === 'text' ? "✏️ اصلاح‌های $t ثبت شد. نسخه‌ی تازه که آماده شد همین‌جا می‌آید تا دوباره برای " . h(reviewer_call((string)$d['reviewer'])) . ' بفرستید.'
        : "🔄 عکس تازه برای $t سفارش داده شد و همین‌جا می‌آید.") . actor_note($s));
    return 'ثبت شد';
}

/* ---------------- what the writer needs to know (site/server-status.json in the content repo) ---------------- */
/** One file, written only by the server: open fixes, drafts the server refused and why, what waits for whom. No reviewer answers beyond
 *  the asked changes, and nothing about members. The scheduled writer reads it first, so a refusal is never silent again. */
function server_status(array $s): array {
    $fix = []; $wait = []; $bad = []; $gone = [];
    $since = time() - 21 * 86400;
    $later = [];                                                    // slugs that got a good draft after a refused one
    foreach ($s['drafts'] as $d) if (($d['status'] ?? '') !== 'invalid' && !empty($d['slug'])) $later[$d['slug']] = max($later[$d['slug']] ?? '', (string)($d['at'] ?? ''));
    foreach ($s['drafts'] as $d) {
        $st = $d['status'] ?? '';
        if ($st === 'pending' && !empty($d['reviewer'])) {
            foreach (['text', 'photo'] as $f) if (!empty($d['fix'][$f])) $fix[] = ['slug' => $d['slug'], 'file' => $d['file'], 'reviewer' => $d['reviewer'], 'what' => $f, 'note' => $d['fix'][$f], 'at' => (string)($d['fix']['at'] ?? '')];
            if (empty($d['fix']['photo']) && ($d['photo'] ?? '') === 'missing')
                $fix[] = ['slug' => $d['slug'], 'file' => $d['file'], 'reviewer' => $d['reviewer'], 'what' => 'photo', 'note' => 'no cover photo' . (!empty($d['photo_notes']) ? ': ' . implode('; ', $d['photo_notes']) : ''), 'at' => (string)$d['at']];
            $wait[] = ['slug' => $d['slug'], 'file' => $d['file'], 'reviewer' => $d['reviewer'], 'since' => (string)$d['at'], 'text' => empty($d['ok']) ? 'waiting' : 'approved', 'photo' => (string)($d['photo'] ?? ''), 'source_warnings' => (array)($d['src_warn'] ?? [])];
        } elseif ($st === 'invalid' && strtotime((string)($d['at'] ?? '')) > $since) {
            if (($d['for'] ?? '') !== '' && ($later[$d['for']] ?? '') > (string)$d['at']) continue;
            $bad[] = ['file' => $d['file'], 'slug' => (string)($d['for'] ?? ''), 'errors' => array_values((array)$d['errors']), 'at' => (string)$d['at']];
        } elseif ($st === 'rejected' && strtotime((string)($d['rejected_at'] ?? '')) > $since) $gone[] = ['slug' => $d['slug'], 'file' => $d['file'], 'at' => (string)$d['rejected_at']];
    }
    $new = array_values(array_filter((array)$s['published'], fn($p) => is_new_article($s, $p)));
    $last = end($new) ?: null;
    return ['note' => 'Written by the website server; do not edit. fixes = write the next version (or make the photo); refused = drafts the server did not accept, with the reason; set_aside = a person dropped it, do not send it again.',
        'kit' => KIT_VERSION, 'paused' => !empty($s['paused']), 'fixes' => $fix, 'refused' => array_slice($bad, -15), 'waiting' => $wait, 'set_aside' => array_slice($gone, -20),
        'queued' => array_values(array_map(fn($k) => (string)($s['drafts'][$k]['slug'] ?? ''), $s['queue'])), 'last_new_article' => (string)($last['pub_day'] ?? '')] + live_covers_status($s);
}
function push_status(array &$s, bool $now = false): void {
    if (!review_first() || !gh_can_write()) return;
    $j = server_status($s);
    $h = md5(json_encode($j));
    if (($s['status_sent'] ?? '') === $h) return;
    if (!$now && time() - (int)($s['status_try'] ?? 0) < 240) return;
    $s['status_try'] = time();
    $body = json_encode($j + ['updated' => date('c')], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) . "\n";
    for ($i = 0; $i < 3; $i++) {
        $cur = gh_api('GET', '/contents/site/server-status.json?ref=main');
        if (!in_array($cur['code'], [200, 404], true)) break;
        $put = ['message' => 'server status', 'branch' => 'main', 'content' => base64_encode($body)];
        if ($cur['code'] === 200) $put['sha'] = (string)$cur['json']['sha'];
        $r = gh_api('PUT', '/contents/site/server-status.json', $put);
        if (in_array($r['code'], [200, 201], true)) { $s['status_sent'] = $h; return; }
        if (!in_array($r['code'], [409, 422], true)) break;
        usleep(700000);
    }
    logline('server status not written to the repo; it is tried again');
}

/* ---------------- new articles: a weekly ceiling ---------------- */
function is_new_article(array $s, array $p): bool { return empty($s['drafts'][$p['key'] ?? '']['legacy_prev']); }
/** From when the next new article is allowed: the weekly ceiling (site/schedule.json "new_per_week") and "new_articles_closed_until".
 *  $extra = publish times of articles that are ahead in the queue. */
function new_open_from(array $s, array $extra = []): int {
    $from = 0;
    $cap = (int)site('new_per_week', 0);
    if ($cap > 0) {
        $t = array_values(array_map(fn($p) => (int)strtotime((string)($p['at'] ?? '')), array_filter((array)$s['published'], fn($p) => is_new_article($s, $p))));
        $t = array_merge($t, $extra);
        sort($t);
        if (count($t) >= $cap) $from = $t[count($t) - $cap] + (int)(6.5 * 86400);
    }
    $open = (string)site('new_articles_closed_until', '');
    return $open !== '' ? max($from, (int)strtotime("$open 00:00")) : $from;
}
/** Publish time of a new article that has $ahead approved articles before it in the queue. */
function next_new_time(array $s, int $ahead = 0): int {
    $extra = []; $x = time();
    for ($n = 0; $n <= $ahead; $n++) {
        $from = max($extra ? end($extra) + 60 : time(), new_open_from($s, $extra));
        $x = 0;
        for ($i = 0; $i < 60 && !$x; $i++) {
            $day = date('Y-m-d', (int)strtotime(date('Y-m-d', $from) . " +$i day"));
            foreach ((array)site('publish_slots', ['11:00', '20:00']) as $b) { $t = (int)strtotime("$day $b"); if ($t >= $from) { $x = $t; break; } }
        }
        $extra[] = $x ?: $from;
    }
    return (int)end($extra);
}
function next_new_text(array $s, int $ahead = 0): string {
    $t = next_new_time($s, $ahead);
    $days = ['یکشنبه', 'دوشنبه', 'سه‌شنبه', 'چهارشنبه', 'پنجشنبه', 'جمعه', 'شنبه'];
    return $days[(int)date('w', $t)] . ' ' . preg_replace('/ [۰-۹]+$/u', '', show_date('fa', date('Y-m-d', $t))) . '، حدود ساعت ' . fa_digits(date('H:i', $t));
}
/** At a publish time: the first approved article that was already in the queue then. */
function run_new_articles(array &$s): void {
    if (new_open_from($s) > time()) return;
    foreach (todays_slots($s) as $t) {
        if ($t > time() || time() >= $t + 2400 || (int)($s['last_new'] ?? 0) >= $t) continue;
        foreach ($s['queue'] as $key) {
            if ((int)($s['drafts'][$key]['queued_at'] ?? 0) > $t) continue;
            $s['last_new'] = time();
            publish_key($s, $key);
            review_refresh($s, $key);
            return;
        }
    }
}

/* ---------------- every run ---------------- */
function review_tick(array &$s): void {
    foreach ((array)($s['collect'] ?? []) as $cid => $c) {          // «تمام شد» was forgotten: what was sent is saved, nothing is lost
        $age = time() - (int)$c['at'];
        if ($c['parts'] && $age > 1800) { set_actor(['first_name' => (string)($c['who'] ?? '')]); collect_finish($s, (int)$cid, true); }
        elseif (!$c['parts'] && $age > 7200) unset($s['collect'][$cid]);
    }
    if (empty($s['review_hello'])) {
        $s['review_hello'] = date('Y-m-d');
        $t = "🩺 <b>از این به بعد هر مقاله اول به بازبین می‌رود</b>\n\n"
            . "برای هر مقاله سه پیام می‌آید:\n۱. عکس مقاله، با «عکس خوب است» و «عکس دیگر».\n۲. پیامی که همان‌طور که هست برای بازبین می‌فرستید.\n۳. دکمه‌های نتیجه: «بازبین تأیید کرد» یا «اصلاح می‌خواهد».\n\n"
            . "با تأیید متن و عکس، بازنویسی همان لحظه و مقاله‌ی تازه در نوبت خودش منتشر می‌شود و نام بازبین بالای مقاله می‌آید. تا تأیید نیاید چیزی روی سایت عوض نمی‌شود.\n\n"
            . 'اگر پیام مقاله‌ای بالا رفت و پیدایش نکردید، دکمه‌ی «📋 منتظر بازبینی» پایین صفحه را بزنید.';
        foreach ($s['chat_ids'] as $cid) tg('sendMessage', ['chat_id' => $cid, 'parse_mode' => 'HTML', 'text' => $t, 'reply_markup' => main_kb2()]);
    }
    push_status($s);
}
