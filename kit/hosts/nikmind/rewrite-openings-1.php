<?php
/* New openings for the drafts still waiting in Telegram (13 Azar 1405), written to the new rules:
   answer in the first two sentences, scene in paragraph 2, no «این نوشته…» / "This article…".
   The texts are in openings-1.json next to this file (shown in chat and approved first).

   For each draft that is still pending or approved, in Persian and English:
   the first two paragraphs are replaced by the three new ones, but only if they are still exactly
   the text the texts were written against; otherwise that draft is left alone (✗).
   Then Nik-Negar rebuilds the hidden preview. Backup of every changed draft first.

   Run on the German server:  sudo -u mrnazif php rewrite-openings-1.php [/home/mrnazif/autoblog]
*/
declare(strict_types=1);

$AB_DIR = rtrim($argv[1] ?? '/home/mrnazif/autoblog', '/');
if (!is_file("$AB_DIR/core.php")) { echo "✗ Nik-Negar not found in $AB_DIR\n"; exit(1); }
$JSON = $argv[2] ?? __DIR__ . '/openings-1.json';   // optional second argument: another texts file (e.g. openings-domestic-1.json)
$NEW = json_decode((string)@file_get_contents($JSON), true);
if (!is_array($NEW)) { echo "✗ $JSON missing or not valid\n"; exit(1); }
require "$AB_DIR/core.php";

$BK = AB . '/backups/openings-1-' . date('Ymd-His');
function plain1(string $h): string { return trim(preg_replace('/\s+/u', ' ', strip_tags(html_entity_decode($h, ENT_QUOTES | ENT_HTML5, 'UTF-8')))); }

/** Replaces the first two <p> of $body if they read exactly $old; null if they do not. */
function swap_opening(string $body, array $old, array $new): ?string {
    if (!preg_match_all('#<p>(.*?)</p>#s', $body, $m, PREG_OFFSET_CAPTURE) || count($m[0]) < 2) return null;
    if (plain1($m[1][0][0]) !== plain1($old[0]) || plain1($m[1][1][0]) !== plain1($old[1])) return null;
    $start = $m[0][0][1];
    $end = $m[0][1][1] + strlen($m[0][1][0]);
    $html = '';
    foreach ($new as $p) $html .= '<p>' . htmlspecialchars($p, ENT_NOQUOTES, 'UTF-8') . '</p>';
    return substr($body, 0, $start) . $html . substr($body, $end);
}

$res = with_state(function (array &$s) use ($NEW, $BK) {
    $ok = 0; $bad = 0; $seen = [];
    foreach ($s['drafts'] as $key => $meta) {
        $key = (string)$key;   // numeric keys come back from PHP arrays as int
        $slug = (string)($meta['slug'] ?? '');
        if (!isset($NEW[$slug])) continue;
        $seen[$slug] = true;
        $st = $meta['status'] ?? '';
        if (!in_array($st, ['pending', 'queued'], true)) { echo "  ✗ $slug: status is $st, not waiting — left alone\n"; $bad++; continue; }
        $f = AB . "/drafts/$key.json";
        $a = json_decode((string)@file_get_contents($f), true);
        if (!is_array($a)) { echo "  ✗ $slug: draft not readable\n"; $bad++; continue; }
        $already = true;
        foreach ($NEW[$slug]['langs'] as $lang => $x)
            if (!preg_match('#<p>(.*?)</p>#s', (string)($a[$lang]['body_clean'] ?? ''), $fp) || plain1($fp[1]) !== plain1($x['new'][0])) $already = false;
        if ($already) { echo "  ✓ $slug: new opening already in place\n"; $ok++; continue; }
        $fail = [];
        foreach ($NEW[$slug]['langs'] as $lang => $x) {
            $clean = swap_opening((string)($a[$lang]['body_clean'] ?? ''), $x['old'], $x['new']);
            if ($clean === null) { $fail[] = "$lang: opening was changed since it was written (edited in the panel?)"; continue; }
            $a[$lang]['body_clean'] = $clean;
            $raw = swap_opening((string)($a[$lang]['body_html'] ?? ''), $x['old'], $x['new']);
            $a[$lang]['body_html'] = $raw ?? preg_replace('# id="[^"]*"#', '', $clean);
            $a[$lang]['words'] = count(preg_split('/\s+/u', plain1($clean)));
        }
        if ($fail) { echo "  ✗ $slug: " . implode(' · ', $fail) . " — left alone\n"; $bad++; continue; }
        @mkdir("$BK/drafts", 0700, true);
        copy($f, "$BK/drafts/$key.json");
        $done = rerender_draft($s, $key, $a);
        $w = [];
        foreach ($NEW[$slug]['langs'] as $lang => $x) $w[] = "$lang " . ($a[$lang]['words'] ?? '?') . ' words';
        echo "  ✓ $slug ($st): new opening, preview rebuilt (" . implode(', ', $w) . ")\n";
        $ok++;
    }
    foreach (array_keys($NEW) as $slug) if (!isset($seen[$slug])) { echo "  ✗ $slug: not found in Nik-Negar\n"; $bad++; }
    return [$ok, $bad];
}, 60);

if ($res === null) { echo "✗ Nik-Negar is busy. Run the same command again in a minute.\n"; exit(1); }
echo "\nDone: {$res[0]} ✓, {$res[1]} ✗" . (is_dir($BK) ? "\nBackup: $BK\n" : "\nNothing changed.\n");
