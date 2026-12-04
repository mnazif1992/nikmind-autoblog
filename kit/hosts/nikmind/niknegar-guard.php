<?php
/* Nik-Negar guard for iranian.nikmindclinic.com (13 Azar 1405).

   The GEO work changed published articles straight in public_html (new first paragraphs, dates,
   links). Nik-Negar keeps its own copy of every article and rebuilds pages from that copy:
     - every publish rewrites /blog/sitemap-blog.xml and /en/blog/sitemap-blog.xml from state/posts-<lang>.json;
     - editing an article, changing its cover or its author in Telegram/panel re-renders the page from drafts/<key>.json.
   So without this script, the old openings and old dates come back the next time either happens.

   What it does, in one run (no separate dry run):
     1. Reads Nik-Negar's code: does anything write llms.txt or the main /sitemap.xml?        (read only)
     2. Blog sitemaps: brings the dates in state/posts-<lang>.json up to the live pages'
        dateModified, then rebuilds sitemap-blog.xml only if no URL would be lost.
     3. Blog index: takes card picture addresses from the live index (old-site images moved to /assets/legacy/),
        then lists cards that the next publish would still change or drop.
     4. Published articles: copies the live article text (intro + sections, FAQ excluded) back into
        Nik-Negar's own copy, so an edit in the panel no longer brings the old text back.
        Each article is checked first (same sections, similar length, nothing from the page
        template); if anything does not match, that article is left alone and marked ✗.
     5. Drafts still waiting (pending / approved): lists the ones that break the new opening rules. (read only)
   Only Nik-Negar's own files change (state/, drafts/, the two blog sitemaps); every one is
   backed up first to ~/autoblog/backups/guard-<time>/. The live article pages are not touched.

   Run on the German server:  sudo -u mrnazif php niknegar-guard.php [/home/mrnazif/autoblog]
*/
declare(strict_types=1);

$AB_DIR = rtrim($argv[1] ?? '/home/mrnazif/autoblog', '/');
if (!is_file("$AB_DIR/core.php")) { echo "✗ Nik-Negar not found in $AB_DIR (give the folder as the first argument)\n"; exit(1); }
require "$AB_DIR/core.php";

$BK = AB . '/backups/guard-' . date('Ymd-His');
$ok = 0; $bad = 0;
function say(string $m): void { echo $m, "\n"; }
function good(string $m): void { global $ok; $ok++; say("  ✓ $m"); }
function fail(string $m): void { global $bad; $bad++; say("  ✗ $m"); }
function keep(string $path): void {            // backup before change, keeps the folder layout
    global $BK;
    if (!is_file($path)) return;
    $rel = str_starts_with($path, AB) ? ltrim(substr($path, strlen(AB)), '/') : 'public/' . ltrim(substr($path, strlen(PUB)), '/');
    @mkdir(dirname("$BK/$rel"), 0700, true);
    copy($path, "$BK/$rel");
}
function nrm(string $t): string { return mb_strtolower(str_replace("\u{200C}", ' ', $t)); }
function plain(string $h): string { return trim(preg_replace('/\s+/u', ' ', strip_tags(html_entity_decode($h, ENT_QUOTES | ENT_HTML5, 'UTF-8')))); }
function words(string $h): int { $t = plain($h); return $t === '' ? 0 : count(preg_split('/\s+/u', $t)); }
function short(string $t, int $n = 70): string { $t = plain($t); return mb_strlen($t) > $n ? mb_substr($t, 0, $n) . '…' : $t; }
function flat(string $h): string { return trim(preg_replace(['/>\s+</u', '/\s+/u'], ['><', ' '], $h)); }
function live_mod(string $html): string {
    return preg_match('/"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})/', $html, $m) ? $m[1] : '';
}

/** Body of a published page, in the same shape as Nik-Negar's body_clean: the intro paragraphs just before
 *  the first section heading, then everything up to the FAQ heading. null + reason if the page does not fit. */
function live_body(string $html, string $stored, ?string &$why): ?string {
    if (!preg_match('/<h2 id="([^"]+)"/', $stored, $m)) { $why = 'stored text has no section heading'; return null; }
    $tag = '<h2 id="' . $m[1] . '"';
    if (substr_count($html, $tag) !== 1) { $why = 'first section heading not found once on the page'; return null; }
    $pos = strpos($html, $tag);
    $end = strpos($html, '<h2 id="faq-section"', $pos);
    if ($end === false) { $why = 'no FAQ heading after the text'; return null; }
    $intro = ''; $pre = substr($html, 0, $pos); $n = 0;
    while ($n < 5) {
        $t = rtrim($pre);
        if (!str_ends_with($t, '</p>')) break;
        $start = strrpos($t, '<p>');
        if ($start === false) break;
        $block = substr($t, $start);
        $inner = substr($block, 3, -4);
        if (str_contains($inner, '<p>') || str_contains($inner, '<p ') || str_contains($inner, '</p>')) break;
        $intro = $block . $intro; $pre = substr($t, 0, $start); $n++;
    }
    if ($n === 0 || $n > 4) { $why = "intro paragraphs found: $n"; return null; }
    return $intro . rtrim(substr($html, $pos, $end - $pos));
}

/* Opening rules (same as tools/check.py in the content repo). */
const BANNED_OPEN = ['fa' => ['فرض کن', 'فرض کنید', 'تصور کن', 'تصور کنید'], 'en' => ['imagine', 'picture', "let's say", 'let us say', 'say you']];
const SCENE = ['fa' => '/^(ساعت|نیمه ?شب|نصف شب|صبح|ظهر|عصر|غروب|شب|آخر ماه|اول ماه|جمعه|شنبه|یکشنبه|دوشنبه|سه ?شنبه|چهارشنبه|پنج ?شنبه)[^.؟!،]{0,20} است[.،\s]/u',
               'en' => "/^(it'?s|it is)\s+(\d|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|midnight|noon|early|late|the end|the start|friday|saturday|sunday|monday|tuesday|wednesday|thursday|morning|evening|night)\b/u"];
const SIGNPOST = ['fa' => '/این نوشته(?! ?ها)|این مقاله|در این نوشته|این جا می بینیم|اینجا می بینیم|در ادامه می (خوانی|خوانید|بینیم|بینی|گوییم)/u',
                  'en' => "/\bthis (article|guide|post|piece)\b|\bin this (article|guide|post)\b|\bwe'?ll (look|explore|walk)\b|\bbelow,? we\b|\bread on\b/u"];
function opening_problems(string $lang, array $x): array {
    $body = (string)($x['body_clean'] ?? $x['body_html'] ?? '');
    if (!preg_match('#<p>(.*?)</p>#s', $body, $m)) return ['no opening paragraph'];
    $first = nrm(plain($m[1])); $p = [];
    foreach (BANNED_OPEN[$lang] ?? [] as $b) if (str_starts_with($first, $b)) { $p[] = "opens with «{$b}»"; break; }
    if (isset(SCENE[$lang]) && preg_match(SCENE[$lang], $first)) $p[] = 'opens with a clock/scene line';
    $s = preg_split('/(?<=[.!?؟])\s+/u', $first);
    $kw = nrm((string)($x['primary_keyword'] ?? ''));
    if ($kw !== '' && !str_contains(implode(' ', array_slice($s, 0, 2)), $kw)) $p[] = 'keyword not in the first two sentences';
    if (isset(SIGNPOST[$lang]) && preg_match(SIGNPOST[$lang], nrm(plain($body)), $g)) $p[] = "introduces itself («{$g[0]}»)";
    return $p;
}

$res = with_state(function (array &$s) {
    say('Nik-Negar ' . (defined('KIT_VERSION') ? KIT_VERSION : '?') . ' · ' . AB . ' · ' . SITE);

    /* 1. code */
    say("\n1) Does Nik-Negar rewrite llms.txt or the main sitemap?");
    $hits = [];
    // only Nik-Negar's own code (what cron, the webhook and the panel load), not one-off scripts kept in the same folder
    $kit = ['bootstrap', 'core', 'lib', 'images', 'ondemand', 'access', 'topics', 'reviews', 'run', 'update'];
    $files = array_filter(array_map(fn($n) => AB . "/$n.php", $kit), 'is_file');
    foreach (array_merge($files, glob(AB . '/panel/*.php') ?: []) as $f) {
        foreach (file($f) ?: [] as $i => $line) {
            if (stripos($line, 'llms') !== false) $hits[] = basename($f) . ':' . ($i + 1) . ' llms';
            if (preg_match('/(write_file|file_put_contents)\s*\(.*sitemap\.xml/i', $line) && !str_contains($line, 'sitemap-blog') && !str_contains($line, 'state/sitemap-'))
                $hits[] = basename($f) . ':' . ($i + 1) . ' writes a sitemap';
        }
    }
    if ($hits) foreach ($hits as $h) fail("found in code: $h");
    else good('no: Nik-Negar never writes /llms.txt or /sitemap.xml (only the two blog sitemaps, index, feed, home block)');

    /* 2. blog sitemaps */
    say("\n2) Blog sitemaps and the dates Nik-Negar remembers");
    foreach (langs() as $lang) {
        $Lc = L($lang); $base = SITE . $Lc['base'];
        $smf = $Lc['dir'] . '/sitemap-blog.xml';
        $cur = [];
        if (preg_match_all('#<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>#', (string)@file_get_contents($smf), $mm, PREG_SET_ORDER))
            foreach ($mm as $x) $cur[$x[1]] = substr($x[2], 0, 10);
        $posts = posts($lang); $raised = 0;
        foreach ($posts as &$p) {
            $url = post_url($lang, $p['slug']);
            $page = (string)@file_get_contents($Lc['dir'] . '/' . $p['slug'] . '/index.html');
            $truth = max((string)$p['date'], (string)($p['mod'] ?? ''), $cur[$url] ?? '', live_mod($page));
            if ($truth > max((string)$p['date'], (string)($p['mod'] ?? ''))) { $p['mod'] = $truth; $raised++; }
        }
        unset($p);
        $want = [];
        foreach ($posts as $p) $want[post_url($lang, $p['slug'])] = max((string)$p['date'], (string)($p['mod'] ?? ''));
        $lost = array_diff(array_keys($cur), array_keys($want), [$base]);
        $f = AB . "/state/posts-$lang.json";
        if ($raised) { keep($f); json_save($f, $posts); good("$lang: " . count($posts) . " articles, $raised dates brought up to the live pages"); }
        else good("$lang: " . count($posts) . ' articles, dates already match');
        if ($lost) { fail("$lang: the next publish would DROP " . count($lost) . ' URL(s) from sitemap-blog.xml — left as is:'); foreach ($lost as $u) say("      $u"); continue; }
        $curNoBase = $cur; unset($curNoBase[$base]);
        $diff = array_diff_assoc($want, $curNoBase);
        if (!$diff) { good("$lang: sitemap-blog.xml already matches"); continue; }
        keep($smf); write_sitemap($lang);
        good("$lang: sitemap-blog.xml rebuilt, " . count($diff) . ' date(s) corrected');
    }

    /* 3. blog index cards */
    say("\n3) Blog index (what the next publish rewrites)");
    foreach (langs() as $lang) {
        $Lc = L($lang);
        $html = (string)@file_get_contents($Lc['dir'] . '/index.html');
        if (!preg_match('#<!--nn:cards-->(.*?)<!--/nn:cards-->#s', $html, $m)) { good("$lang: no Nik-Negar card block, the index is not rewritten"); continue; }
        // card pictures moved by hand (e.g. old-site images now under /assets/legacy/): Nik-Negar remembers the new address
        $posts = posts($lang); $moved = 0;
        foreach ($posts as &$p) {
            $href = preg_quote($Lc['base'] . $p['slug'] . '/', '#');
            if (!preg_match('#<a\b[^>]*href="(?:https?://[^"/]+)?' . $href . '"[^>]*>.*?</a>#s', $m[1], $card)) continue;
            if (!preg_match('#<img\b[^>]*\bsrc="([^"]+)"#', $card[0], $im)) continue;
            $src = html_entity_decode($im[1], ENT_QUOTES | ENT_HTML5, 'UTF-8');
            if ($src !== '' && $src !== (string)($p['card'] ?? '')) { $p['card'] = $src; $moved++; }
        }
        unset($p);
        if ($moved) { $f = AB . "/state/posts-$lang.json"; keep($f); json_save($f, $posts); good("$lang: $moved card picture address(es) taken from the live index"); }
        $mine = [];
        foreach (posts($lang) as $p) $mine[$p['slug']] = function_exists('card_html') ? card_html($lang, $p) : '';
        preg_match_all('#<a\b[^>]*\bhref="([^"#][^"]*)"#', $m[1], $hh);   // card links only (not icon refs like href="#i-clock")
        $gone = [];
        foreach (array_unique($hh[1]) as $h) {
            $slug = basename(rtrim((string)parse_url($h, PHP_URL_PATH), '/'));
            if (!isset($mine[$slug])) $gone[] = $h;
        }
        $changed = array_filter(array_keys($mine), fn($k) => $mine[$k] !== '' && !str_contains($m[1], $mine[$k]));
        if (!$gone && !$changed) good("$lang: card block matches Nik-Negar's copy");
        if ($gone) { fail("$lang: " . count($gone) . ' card(s) in the block are not Nik-Negar articles and would disappear:'); foreach (array_slice($gone, 0, 15) as $h) say("      $h"); }
        if ($changed) { fail("$lang: " . count($changed) . ' card(s) were changed by hand and would revert:'); foreach (array_slice($changed, 0, 15) as $k) say("      $k"); }
        $legacy = substr_count($m[1], '/assets/legacy/') + substr_count($m[1], 'wp-content');
        if ($legacy) say("      (inside the block: $legacy old-site image link(s))");
    }

    /* 4. published articles: Nik-Negar's copy = live text */
    say("\n4) Published articles: Nik-Negar's own copy vs the live page");
    $same = 0; $synced = 0; $skipped = 0;
    foreach ($s['drafts'] as $key => $meta) {
        if (($meta['status'] ?? '') !== 'published') continue;
        $f = AB . "/drafts/$key.json";
        $a = json_decode((string)@file_get_contents($f), true);
        if (!is_array($a) || empty($a['slug'])) { fail("$key: Nik-Negar copy not readable"); $skipped++; continue; }
        $changed = false; $notes = [];
        foreach (langs() as $lang) {
            if (!isset($a[$lang]) || !is_array($a[$lang])) continue;
            $page = (string)@file_get_contents(L($lang)['dir'] . '/' . $a['slug'] . '/index.html');
            if ($page === '') { $notes[] = "✗ $lang: live page missing"; continue; }
            $stored = (string)($a[$lang]['body_clean'] ?? '');
            $why = '';
            $live = live_body($page, $stored, $why);
            if ($live === null) { $notes[] = "✗ $lang: $why"; continue; }
            $pin = substr_count(substr($stored, 0, (int)strpos($stored, '<h2')), '<p>'); $pout = substr_count(substr($live, 0, (int)strpos($live, '<h2')), '<p>');
            if ($pout > $pin + 1) { $notes[] = "✗ $lang: live intro has $pout paragraphs, copy has $pin"; continue; }
            if (flat($live) === flat($stored)) {
                $mod = live_mod($page);
                if ($mod !== '' && $mod > (string)($a[$lang]['modified'] ?? '') && $mod > (string)($a[$lang]['date'] ?? '')) {
                    $a[$lang]['modified'] = $mod; $changed = true; $notes[] = "✓ $lang: text already the same; date brought up to $mod";
                }
                continue;
            }
            $h2a = substr_count($live, '<h2'); $h2b = substr_count($stored, '<h2');
            $wa = words($live); $wb = max(1, words($stored)); $r = $wa / $wb;
            if ($h2a !== $h2b) { $notes[] = "✗ $lang: section count differs (live $h2a, copy $h2b)"; continue; }
            if ($r < 0.8 || $r > 1.25) { $notes[] = "✗ $lang: length differs too much (live $wa words, copy $wb)"; continue; }
            if (preg_match('#<script|<details|<!--nn:|class="nn-#i', $live)) { $notes[] = "✗ $lang: page template inside the text"; continue; }
            $a[$lang]['body_clean'] = $live;
            $a[$lang]['body_html'] = preg_replace('# id="[^"]*"#', '', $live);
            $a[$lang]['words'] = $wa;
            $mod = live_mod($page);
            if ($mod !== '' && $mod > (string)($a[$lang]['modified'] ?? '')) $a[$lang]['modified'] = $mod;
            preg_match('#<p>(.*?)</p>#s', $stored, $o); preg_match('#<p>(.*?)</p>#s', $live, $n);
            $notes[] = "✓ $lang: copied from the live page — was «" . short($o[1] ?? '') . '» now «' . short($n[1] ?? '') . '»';
            $changed = true;
        }
        $failed = array_filter($notes, fn($x) => str_starts_with($x, '✗'));
        if ($changed) { keep($f); json_save($f, $a); $synced++; }
        elseif (!$notes) { $same++; continue; }
        say(($failed ? '  ✗ ' : '  ✓ ') . $a['slug']);
        foreach ($notes as $x) say("      $x");
        if ($failed) { $GLOBALS['bad']++; $skipped++; } else $GLOBALS['ok']++;
    }
    good("$same article(s) already matched; $synced updated; $skipped need a look");

    /* 5. waiting drafts vs the new opening rules */
    say("\n5) Drafts waiting in Telegram (pending / approved) against the new opening rules");
    $wait = 0;
    foreach ($s['drafts'] as $key => $meta) {
        $st = $meta['status'] ?? '';
        if (!in_array($st, ['pending', 'queued'], true)) continue;
        $wait++;
        $a = json_decode((string)@file_get_contents(AB . "/drafts/$key.json"), true);
        if (!is_array($a)) continue;
        $p = [];
        foreach (langs() as $lang) foreach (opening_problems($lang, $a[$lang] ?? []) as $x) $p[] = "$lang: $x";
        $label = ($st === 'queued' ? 'approved' : 'waiting') . ' · ' . ($a['slug'] ?? $key);
        if ($p) { fail($label); say('      ' . implode(' · ', $p)); } else good("$label: opening is fine");
    }
    if (!$wait) good('no drafts waiting');
    say('  publishing: ' . (auto_mode($s) ? 'AUTOMATIC (no approval!)' : 'needs approval') . ' · approved queue: ' . count($s['queue'] ?? [])
        . ' · per day: ' . (int)site('posts_per_day', 2) . ' · times: ' . implode(', ', (array)site('publish_slots', [])));
    return true;
}, 60);

if ($res === null) { say('✗ Nik-Negar is busy (lock held for 60 s). Run the same command again in a minute.'); exit(1); }
say("\n" . ($bad ? "Done: $ok ✓, $bad ✗ (✗ = left alone, see above)" : "Done: $ok ✓, nothing left alone") . (is_dir($BK) ? "\nBackup: $BK" : "\nNothing was changed, so no backup was needed."));
