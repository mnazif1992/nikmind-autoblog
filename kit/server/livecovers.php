<?php
// New photos for articles that are already live. The writer puts a finished photo in the content repo (covers/<slug>.jpg) and names it
// in site/live-covers.json:
//   {"covers": {"<slug>": {"id": "<10 hex, changes with the photo>", "file": "covers/<slug>.jpg", "alt": "…", "alt_en": "…"}}, "drops": {…}}
// The server puts it on the page (Nik-Negar articles and pages from before it), on the cards of that article and in og:image.
// Only pictures change: the text, the title, the dates and the reviewer line stay as they are. "drops" (its own list) takes named
// decorative pictures out of the text of old articles. The team gets the new photos in one message, up to six at a time, and one tap on
// a photo's number brings the old one back and asks for another (site/server-status.json, "photo_again").
declare(strict_types=1);

const LIVE_COVERS_PER_RUN = 4;
function live_covers_store(string $slug): string { return AB . "/state/live-covers/$slug.json"; }

/** Pages of the site that may show the article's card: public_html, up to three folders deep, WordPress folders and previews left out. */
function live_card_pages(): array {
    $out = [];
    foreach (['', '/*', '/*/*', '/*/*/*'] as $p) foreach (glob(PUB . $p . '/index.html') ?: [] as $f)
        if (!preg_match('#/(?:wp-[a-z]+|_[a-z]+|tg-[a-z0-9]+|assets)/#', substr($f, strlen(PUB)))) $out[] = $f;
    return $out;
}
/** Swaps the first picture inside every card that links to one of $hrefs. */
function live_swap_cards(string $html, array $hrefs, string $src): string {
    return (string)preg_replace_callback('#<a\b[^>]*\bhref="([^"]+)"[^>]*>(?:(?!</a>).)*</a>#s', function ($m) use ($hrefs, $src) {
        if (!in_array($m[1], $hrefs, true) || !str_contains($m[0], '<img')) return $m[0];
        return preg_replace_callback('#<img\b[^>]*>#', function ($i) use ($src) {
            $t = preg_replace('#\s(?:srcset|sizes)="[^"]*"#', '', $i[0]);
            $t = preg_replace('#\bsrc="[^"]*"#', 'src="' . h($src) . '"', $t);
            return preg_replace(['#\bwidth="\d+"#', '#\bheight="\d+"#'], ['width="768"', 'height="480"'], $t);
        }, $m[0], 1);
    }, $html);
}
/** Takes one decorative picture (by file name) out of the article text, with the empty wrapper it sat in (and an empty heading's line in the table of contents). */
function live_drop_picture(string $html, string $name, string &$toc = ''): string {
    $img = '<img\b[^>]*\bsrc="[^"]*/' . preg_quote($name, '#') . '"[^>]*>';
    $ids = [];
    $html = (string)preg_replace('#<figure[^>]*>\s*' . $img . '\s*(?:<figcaption[^>]*>(?:(?!</figcaption>).)*</figcaption>\s*)?</figure>\s*#s', '', $html);
    $html = (string)preg_replace_callback('#<(h[2-6]|p)\b([^>]*)>\s*(?:<strong>)?\s*' . $img . '\s*(?:</strong>)?\s*</\1>\s*#s', function ($m) use (&$ids) {
        if ($m[1] !== 'p' && preg_match('#\bid="([^"]+)"#', $m[2], $x)) $ids[] = $x[1];
        return '';
    }, $html);
    $html = (string)preg_replace(['#<strong>\s*' . $img . '\s*</strong>\s*#s', '#' . $img . '\s*#s'], '', $html);
    foreach ($ids as $id) $toc = (string)preg_replace('#<li>\s*<a href="\#' . preg_quote($id, '#') . '">\s*</a>\s*</li>#', '', $toc);
    return $html;
}
/** Only the pictures named for an old article leave its text; not a word may change, or the page stays as it is. */
function live_drop_apply(string $slug, array $files): int {
    $n = 0; $plain = fn(string $h) => preg_replace('/\s+/u', '', strip_tags((string)preg_replace('#<(script|style|figcaption)\b.*?</\1>#s', '', $h)));
    foreach (langs() as $l) {
        $f = L($l)['dir'] . "/$slug/index.html";
        if (!is_file($f)) continue;
        $old = (string)file_get_contents($f);
        $a = strpos($old, '<div class="prose');                   // only the article text: not its cover, the author's photo or the cards below
        if ($a === false) continue;
        $b = strpos($old, '<div class="byline"', $a) ?: strlen($old);
        $toc = substr($old, 0, $a); $mid = substr($old, $a, $b - $a);
        foreach ($files as $x) if (preg_match('/^[^\/"<>]{3,200}\.(?:webp|jpe?g|png|gif)$/i', (string)$x)) $mid = live_drop_picture($mid, (string)$x, $toc);
        $new = $toc . $mid . substr($old, $b);
        if ($new === $old) continue;
        if ($plain($new) !== $plain($old) || substr_count($new, '<h1') !== 1 || !str_contains($new, '</html>')) throw new RuntimeException('the text would have changed');
        $keep = AB . "/state/live-drops/$slug-$l.html";
        if (!is_file($keep)) { @mkdir(dirname($keep), 0700, true); file_put_contents($keep, $old); }
        write_file($f, $new);
        $n += substr_count($old, '<img') - substr_count($new, '<img');
    }
    return $n;
}
/** site/live-covers.json "drops": {"<slug>": {"id": "…", "files": ["old-stock.webp", …]}}: eight articles a run, one message when the list is done. */
function live_drops_tick(array &$s, array $drops): void {
    $done = 0; $left = false;
    foreach ($drops as $slug => $d) {
        $slug = (string)$slug; $id = (string)($d['id'] ?? '');
        if (!preg_match('/^[a-z0-9-]{1,120}$/', $slug) || $id === '' || ($s['live_drops'][$slug] ?? '') === $id) continue;
        if ($done >= 8) { $left = true; break; }
        $done++;
        $s['live_drops'][$slug] = $id;                        // tried once per list: a page that cannot be changed stays as it is and is named in the log
        try {
            $n = live_drop_apply($slug, (array)($d['files'] ?? []));
            if ($n) { $s['live_drops_sum'][0] = ($s['live_drops_sum'][0] ?? 0) + 1; $s['live_drops_sum'][1] = ($s['live_drops_sum'][1] ?? 0) + $n; }
            logline("old pictures $slug: $n taken out");
        } catch (Throwable $e) { logline("old pictures $slug: left alone, " . $e->getMessage()); }
    }
    $hour = (int)date('G');
    if (!$done && !$left && !empty($s['live_drops_sum']) && $hour >= 9 && $hour < 22) {
        tg_all($s, '🧹 از داخل متن ' . fa_digits((string)$s['live_drops_sum'][0]) . ' مقاله‌ی قدیمی، ' . fa_digits((string)$s['live_drops_sum'][1]) . ' عکس تزئینی و بی‌ربط برداشته شد. متن‌ها عوض نشده‌اند و نسخه‌ی قبلی هر صفحه روی سرور هست.');
        unset($s['live_drops_sum']);
    }
}
/** The article's own page with the new photo: cover figure, og:image, preload and the BlogPosting image. */
function live_patch_page(string $html, string $url, int $w, int $h, string $alt): string {
    $path = str_starts_with($url, SITE . '/') ? substr($url, strlen(SITE)) : $url;
    $old = preg_match('#<meta property="og:image" content="([^"]*)"#', $html, $m) ? html_entity_decode($m[1]) : '';
    $fig = '<figure class="article-cover nn-cover"><img src="' . h($path) . '" alt="' . h($alt) . '" width="' . $w . '" height="' . $h . '" fetchpriority="high"></figure>';
    $n = 0;
    $html = (string)preg_replace_callback('#<figure class="article-cover[^"]*"[^>]*>.*?</figure>#s', fn() => $fig, $html, 1, $n);
    if (!$n) {                                             // a page without a cover gets one between its header and the table of contents
        $at = strpos($html, '<h1');
        $end = $at === false ? false : strpos($html, '</header>', $at);
        if ($end === false) throw new RuntimeException('no place for a cover on this page');
        $html = substr($html, 0, $end + 9) . "\n" . $fig . substr($html, $end + 9);
    }
    $abs = strtok($url, '?');
    foreach (['property="og:image"', 'name="twitter:image"', 'property="twitter:image"'] as $k)
        $html = (string)preg_replace_callback('#(<meta ' . $k . ' content=")[^"]*#', fn($m) => $m[1] . h($abs), $html);
    $html = (string)preg_replace(['#(<meta property="og:image:width" content=")[^"]*#', '#(<meta property="og:image:height" content=")[^"]*#'], ['${1}' . $w, '${1}' . $h], $html);
    $html = (string)preg_replace_callback('#<link\b[^>]*\brel="preload"[^>]*>#', function ($m) use ($path) {
        if (!str_contains($m[0], 'as="image"')) return $m[0];
        return preg_replace_callback('#\bhref="[^"]*"#', fn() => 'href="' . h($path) . '"', (string)preg_replace('#\simage(?:srcset|sizes)="[^"]*"#', '', $m[0]));
    }, $html);
    $html = (string)preg_replace_callback('#(<script type="application/ld\+json">)(.*?)(</script>)#s', function ($m) use ($old, $abs) {
        if (!preg_match('/"@type"\s*:\s*"(?:BlogPosting|Article|MedicalWebPage)"/', $m[2])) return $m[0];
        $j = $m[2]; $c = 0;
        if ($old !== '') foreach ([$old, str_replace('/', '\/', $old)] as $o) { $j = str_replace('"image":"' . $o . '"', '"image":"' . $abs . '"', $j, $k); $c += $k; }
        if (!$c) { $j = (string)preg_replace('/"@type"\s*:\s*"(?:BlogPosting|Article)"\s*,/', '${0}"image":"' . $abs . '",', $j, 1); }
        return $m[1] . (json_decode($j) === null ? $m[2] : $j) . $m[3];
    }, $html);
    if (substr_count($html, '<h1') !== 1 || !str_contains($html, '</html>')) throw new RuntimeException('the changed page does not look right');
    return $html;
}

/** Puts the photo of $old back into $now (cover, og:image, preload, BlogPosting image). Null when the page no longer shows our photo. */
function live_unpatch_page(string $now, string $old, string $url): ?string {
    $re = '#<figure class="article-cover[^"]*"[^>]*>.*?</figure>\n?#s';
    $path = str_starts_with($url, SITE . '/') ? substr($url, strlen(SITE)) : $url;
    if ($url === '' || !preg_match($re, $now, $m) || !str_contains($m[0], $path)) return null;
    $fig = preg_match($re, $old, $m) ? $m[0] : '';
    $og = preg_match('#<meta property="og:image" content="([^"]*)"#', $old, $m) ? $m[1] : '';
    $pre = preg_match('#<link\b[^>]*\bas="image"[^>]*>#', $old, $m) ? $m[0] : '';
    $now = (string)preg_replace_callback($re, fn() => $fig, $now, 1);
    $now = (string)preg_replace_callback('#<link\b[^>]*\bas="image"[^>]*>#', fn($m) => $pre !== '' && str_contains($m[0], $path) ? $pre : $m[0], $now);
    $had = $og !== '' && str_contains($old, '"image":"' . html_entity_decode($og) . '"');
    $now = str_replace($had ? '"image":"' . $url . '"' : '"image":"' . $url . '",', $had ? '"image":"' . html_entity_decode($og) . '"' : '', $now);
    return str_replace('content="' . $url . '"', 'content="' . $og . '"', $now);
}

/** Puts one new photo on the site. Keeps what is needed to take it back. */
function live_cover_apply(array &$s, string $slug, array $c): void {
    @ini_set('memory_limit', '512M');
    $files = [];
    foreach (langs() as $l) { $f = L($l)['dir'] . "/$slug/index.html"; if (is_file($f)) $files[$l] = $f; }
    if (!$files) throw new RuntimeException('no live page');
    $bin = gh_file((string)$c['file']);
    $sz = @getimagesizefromstring($bin);
    if (!$sz || $sz[0] < 1000 || $sz[1] < 600 || $sz[0] < $sz[1] * 1.2) throw new RuntimeException('not a landscape photo of at least 1000×600');
    $im = @imagecreatefromstring($bin);
    if (!$im) throw new RuntimeException('photo unreadable');
    $id = (string)$c['id'];
    $name = $slug . '-' . substr(md5($id), 0, 6);
    $saved = save_cover_files($im, $name, 88);
    imagedestroy($im);
    if (!$saved) throw new RuntimeException('could not save the photo');
    $url = COVER_URL . "/$name.webp"; $card = COVER_URL . "/$name-card.webp"; $cardPath = substr($card, strlen(SITE));
    $new = []; $title = $slug; $alts = [];
    foreach ($files as $l => $f) {                          // everything is prepared first; nothing is written if one page fails
        $html = (string)file_get_contents($f);
        if (preg_match('#<h1[^>]*>(.*?)</h1>#s', $html, $m)) { $t = trim(html_entity_decode(strip_tags($m[1]))); if ($l === lang1()) $title = $t; $alts[$l] = $t; }
        $alt = trim((string)($c[$l === lang1() ? 'alt' : "alt_$l"] ?? '')) ?: ($alts[$l] ?? $slug);
        $new[$l] = live_patch_page($html, $url, $saved[0], $saved[1], $alt);
    }
    $keep = ['slug' => $slug, 'id' => $id, 'at' => date('c'), 'title' => $title, 'url' => $url, 'pages' => [], 'cards' => [], 'cover' => null, 'key' => ''];
    foreach ($files as $l => $f) { $keep['pages'][] = [$f, (string)file_get_contents($f), md5($new[$l])]; write_file($f, $new[$l]); }

    $key = orig_key($s, $slug);
    if ($key !== '') {                                      // Nik-Negar's own copy, so the next rewrite, the panel and the lists keep the new photo
        $a = draft_load($key);
        $keep['key'] = $key; $keep['cover'] = $a['cover'] ?? null;
        $cov = ['id' => 'made-' . $id, 'w' => $saved[0], 'h' => $saved[1], 'creator' => '', 'source' => 'ai', 'page' => '', 'license' => '', 'query' => '', 'url' => $url, 'card' => $card];
        live_cover_store_meta($key, $a, $cov);
    }
    $hrefs = [];
    foreach (langs() as $l) { $hrefs[] = L($l)['base'] . "$slug/"; $hrefs[] = SITE . L($l)['base'] . "$slug/"; }
    foreach (live_card_pages() as $f) {
        if (in_array($f, $files, true)) continue;
        $h = (string)file_get_contents($f);
        if (!str_contains($h, "/$slug/")) continue;
        $n = live_swap_cards($h, $hrefs, $cardPath);
        if ($n === $h || $n === '') continue;
        $keep['cards'][] = $f;
        if (!isset($keep['card_img']) && preg_match('#<a\b[^>]*\bhref="(?:' . implode('|', array_map(fn($x) => preg_quote($x, '#'), $hrefs)) . ')"[^>]*>(?:(?!</a>).)*?<img\b[^>]*\bsrc="([^"]+)"#s', $h, $m)) $keep['card_img'] = html_entity_decode($m[1]);
        write_file($f, $n);
    }
    json_save(live_covers_store($slug), $keep);
    logline("live cover $slug: $id, " . count($files) . ' page(s), ' . count($keep['cards']) . ' list page(s)');
    $s['live_covers'][$slug] = ['id' => $id, 'at' => date('c'), 'title' => $title, 'card' => $card];
    $s['live_covers_news'][] = $slug;
}
function live_cover_store_meta(string $key, array $a, ?array $cov): void {
    if ($cov) $a['cover'] = $cov; else unset($a['cover']);
    foreach (langs() as $l) if (isset($a[$l])) { if ($cov) $a[$l]['cover'] = $cov; else unset($a[$l]['cover']); }
    draft_store($key, $a);
    foreach (langs() as $l) {
        $ps = posts($l); $hit = false;
        foreach ($ps as &$p) if (($p['slug'] ?? '') === $a['slug']) { $p['card'] = $cov['card'] ?? ''; $hit = true; }
        unset($p);
        if ($hit) json_save(AB . "/state/posts-$l.json", $ps);
    }
}
/** «این عکس خوب نیست»: the photo (or none) from before comes back everywhere and the writer is asked for another one. */
function live_cover_undo(array &$s, string $slug): string {
    $k = json_load(live_covers_store($slug), []);
    $cur = $s['live_covers'][$slug] ?? [];
    if (!$k || !$cur || !empty($cur['undone'])) return 'قبلاً برگردانده شده';
    $back = [];
    foreach ($k['pages'] as [$f, $old, $md5]) {
        $now = (string)@file_get_contents($f);
        $back[$f] = md5($now) === $md5 ? $old : live_unpatch_page($now, $old, (string)($k['url'] ?? ''));     // something else on the page changed since: only the photo goes back
        if ($back[$f] === null) return 'این مقاله بعد از عوض شدن عکس بازنویسی شده؛ عکسش را از پنل عوض کنید';
    }
    foreach ($back as $f => $h) write_file($f, $h);
    if ($k['key'] !== '') try { live_cover_store_meta($k['key'], draft_load($k['key']), $k['cover']); } catch (Throwable $e) { logline("live cover undo $slug: " . $e->getMessage()); }
    if (!empty($k['card_img'])) {
        $hrefs = [];
        foreach (langs() as $l) { $hrefs[] = L($l)['base'] . "$slug/"; $hrefs[] = SITE . L($l)['base'] . "$slug/"; }
        foreach ($k['cards'] as $f) { $h = (string)@file_get_contents($f); if ($h !== '') { $n = live_swap_cards($h, $hrefs, $k['card_img']); if ($n !== '' && $n !== $h) write_file($f, $n); } }
    }
    $s['live_covers'][$slug] = ['undone' => date('c')] + $cur;
    logline("live cover $slug: taken back");
    push_status($s, true);
    return 'عکس قبلی برگشت؛ عکس دیگری ساخته می‌شود';
}

/** One message with up to six new photos in a grid; the numbers under it are the buttons. */
function live_covers_news(array &$s): void {
    $q = array_values(array_unique((array)($s['live_covers_news'] ?? [])));
    if (!$q) { unset($s['live_covers_news']); return; }
    $hour = (int)date('G');
    $first = strtotime((string)($s['live_covers'][$q[0]]['at'] ?? '')) ?: 0;
    if ($hour < 9 || $hour >= 22 || (count($q) < 6 && time() - $first < 3 * 3600)) return;
    $now = array_slice($q, 0, 6);
    $cols = count($now) > 1 ? 2 : 1; $rows = (int)ceil(count($now) / $cols); $cw = 560; $ch = 350;
    $sheet = imagecreatetruecolor($cols * $cw, $rows * $ch);
    imagefill($sheet, 0, 0, imagecolorallocate($sheet, 255, 255, 255));
    $lines = []; $btn = [];
    foreach ($now as $i => $slug) {
        $c = $s['live_covers'][$slug] ?? []; $x = ($i % $cols) * $cw; $y = intdiv($i, $cols) * $ch;
        $f = PUB . (string)parse_url((string)($c['card'] ?? ''), PHP_URL_PATH);
        $im = is_file($f) ? @imagecreatefromwebp($f) : false;
        if ($im) { imagecopyresampled($sheet, $im, $x + 4, $y + 4, 0, 0, $cw - 8, $ch - 8, imagesx($im), imagesy($im)); imagedestroy($im); }
        $tag = imagecreatetruecolor(12, 16); imagefill($tag, 0, 0, imagecolorallocate($tag, 255, 255, 255));
        imagestring($tag, 5, 2, 0, (string)($i + 1), imagecolorallocate($tag, 20, 60, 55));
        imagecopyresized($sheet, $tag, $x + 12, $y + 12, 0, 0, 48, 64, 12, 16); imagedestroy($tag);
        $lines[] = fa_digits((string)($i + 1)) . '. <a href="' . h(post_url(lang1(), $slug)) . '">' . h((string)($c['title'] ?? $slug)) . '</a>';
        $btn[] = ['text' => fa_digits((string)($i + 1)) . ' خوب نیست', 'callback_data' => 'lc:' . substr($slug, 0, 58)];
    }
    @mkdir(options_dir(), 0755, true);
    $name = 'live-' . date('YmdHis') . '.webp';
    imagewebp($sheet, options_dir() . "/$name", 82); imagedestroy($sheet);
    $text = '🖼 <b>عکس تازه‌ی ' . fa_digits((string)count($now)) . " مقاله روی سایت نشست</b>\n\n" . implode("\n", $lines)
        . "\n\nفقط عکس عوض شده و متن‌ها همان‌اند. اگر عکسی را نپسندیدید، شماره‌اش را بزنید: عکس قبلی برمی‌گردد و یکی دیگر ساخته می‌شود.";
    foreach ($s['chat_ids'] as $cid) tg('sendPhoto', ['chat_id' => $cid, 'photo' => COVER_URL . "/_opt/$name", 'parse_mode' => 'HTML', 'caption' => $text, 'reply_markup' => ['inline_keyboard' => array_chunk($btn, 3)]]);
    $s['live_covers_news'] = array_slice($q, 6);
}
/** Every check of the content repo: photos that are new in site/live-covers.json, a few at a time. */
function live_covers_tick(array &$s): void {
    if (GITHUB_REPO === '') return;
    live_covers_news($s);
    $r = gh_api('GET', '/contents/site/live-covers.json?ref=main');
    if ($r['code'] !== 200) return;
    $j = json_decode((string)base64_decode((string)($r['json']['content'] ?? '')), true);
    if (!is_array($j) || !is_array($j['covers'] ?? null)) { if (($s['live_covers_bad'] ?? '') !== date('Y-m-d')) { $s['live_covers_bad'] = date('Y-m-d'); logline('site/live-covers.json ignored: not valid'); } return; }
    if (is_array($j['drops'] ?? null)) live_drops_tick($s, $j['drops']);
    $n = 0; $start = time();
    foreach ($j['covers'] as $slug => $c) {
        $slug = (string)$slug; $id = (string)($c['id'] ?? '');
        if (!preg_match('/^[a-z0-9-]{1,120}$/', $slug) || !preg_match('/^[a-f0-9]{10}$/', $id) || !preg_match('#^covers/[a-z0-9-]+\.(?:jpg|jpeg|png|webp)$#', (string)($c['file'] ?? ''))) continue;
        if (($s['live_covers'][$slug]['id'] ?? '') === $id) continue;
        $t = $s['live_covers_fail'][$slug] ?? [];
        if (($t['id'] ?? '') === $id && (($t['n'] ?? 0) >= 5 || time() - (int)$t['at'] < 1800)) continue;
        if ($n >= LIVE_COVERS_PER_RUN || time() - $start > 100) break;
        $n++;
        try { live_cover_apply($s, $slug, $c); unset($s['live_covers_fail'][$slug]); }
        catch (Throwable $e) {
            $s['live_covers_fail'][$slug] = ['id' => $id, 'n' => (($t['id'] ?? '') === $id ? (int)$t['n'] : 0) + 1, 'at' => time(), 'why' => $e->getMessage()];
            logline("live cover $slug: " . $e->getMessage());
        }
    }
    if ($n) push_status($s, true);
}
/** For site/server-status.json: which photo is on which article, which ones a person took back, which ones the server could not use. */
function live_covers_status(array $s): array {
    $on = []; $again = []; $bad = [];
    foreach ((array)($s['live_covers'] ?? []) as $slug => $c) { if (empty($c['undone'])) $on[$slug] = $c['id']; else $again[] = ['slug' => $slug, 'id' => $c['id'], 'at' => $c['undone']]; }
    foreach ((array)($s['live_covers_fail'] ?? []) as $slug => $c) $bad[] = ['slug' => $slug, 'id' => $c['id'], 'why' => $c['why'], 'tries' => $c['n']];
    return $on || $again || $bad ? ['photos_on_site' => $on, 'photo_again' => $again, 'photo_refused' => $bad] : [];
}
