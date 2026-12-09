<?php
// Nik-Negar kit — self-update from the kit repo, and the panel installer shared with install.php.
// Only code is updated. site.json, config.php, secrets.auto.php, templates/, state/ and logs/ are never touched.
declare(strict_types=1);
require_once __DIR__ . '/lib.php';

const KIT_KEEP = ['config.php', 'site.json', 'secrets.auto.php'];
/** The kit's code lives in its own public repo; content repos (drafts, guides, keyword queues) can then be private.
 *  Installs whose site.json still names the old combined repo are pointed at the new one. */
const KIT_REPO_DEFAULT = 'mnazif1992/niknegar-kit';
const KIT_REPO_MOVED = ['mnazif1992/nikmind-autoblog' => KIT_REPO_DEFAULT];
function kit_repo(): string {
    $r = (string)site('kit_repo', KIT_REPO_DEFAULT);
    return KIT_REPO_MOVED[$r] ?? $r;
}

/** Exact commit of the kit branch, so every file comes from the same version (raw.githubusercontent.com caches branch URLs for minutes). */
function kit_ref(): string {
    static $ref = null;
    if ($ref !== null) return $ref;
    $r = http('https://api.github.com/repos/' . kit_repo() . '/commits/' . site('kit_branch', 'main'));
    $j = json_decode($r['body'], true);
    return $ref = ($r['code'] === 200 && preg_match('/^[a-f0-9]{40}$/', (string)($j['sha'] ?? ''))) ? $j['sha'] : (string)site('kit_branch', 'main');
}
function kit_raw(string $file): array {
    $url = 'https://raw.githubusercontent.com/' . kit_repo() . '/' . kit_ref() . '/'
         . trim((string)site('kit_path', 'kit/server'), '/') . '/' . $file . '?t=' . time();
    static $rawDead = false;                          // once raw.githubusercontent.com fails, use the API for the rest of this update
    $code = 0; $b = '';
    if (!$rawDead) {
        $c = curl_init($url);
        $h = ['User-Agent: nik-negar/' . KIT_VERSION];
        curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 40, CURLOPT_CONNECTTIMEOUT => 8, CURLOPT_HTTPHEADER => $h]);
        $b = curl_exec($c); $code = (int)curl_getinfo($c, CURLINFO_HTTP_CODE); curl_close($c);
        if ($code === 0) $rawDead = true;
    }
    if ($code !== 200) {   // raw.githubusercontent.com is unreachable from some hosts (e.g. in Iran) while api.github.com works: same file through the API
        $api = 'https://api.github.com/repos/' . kit_repo() . '/contents/'
             . trim((string)site('kit_path', 'kit/server'), '/') . '/' . $file . '?ref=' . kit_ref();
        $c = curl_init($api);
        curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 40, CURLOPT_CONNECTTIMEOUT => 10,
            CURLOPT_HTTPHEADER => ['User-Agent: nik-negar/' . KIT_VERSION, 'Accept: application/vnd.github.raw', 'X-GitHub-Api-Version: 2022-11-28']]);
        $b = curl_exec($c); $code = (int)curl_getinfo($c, CURLINFO_HTTP_CODE); curl_close($c);
    }
    return ['code' => $code, 'body' => is_string($b) ? $b : ''];
}

/** @return array{changed: string[], errors: string[]} */
function kit_update(): array {
    $out = ['changed' => [], 'errors' => []];
    $m = kit_raw('SHA256SUMS');
    if ($m['code'] !== 200) { $out['errors'][] = 'manifest ' . $m['code']; return $out; }
    $want = [];
    foreach (preg_split('/\R/', trim($m['body'])) as $line) {
        if (!preg_match('/^([a-f0-9]{64})\s+\*?(\S+)$/', trim($line), $x)) continue;
        $f = $x[2];
        if (in_array($f, KIT_KEEP, true) || str_contains($f, '..') || str_starts_with($f, '/')) continue;
        $want[$f] = $x[1];
    }
    $got = [];
    foreach ($want as $f => $sum) {
        $local = AB . '/' . $f;
        if (is_file($local) && hash_file('sha256', $local) === $sum) continue;
        $r = kit_raw($f);
        if ($r['code'] !== 200 || hash('sha256', $r['body']) !== $sum) { $out['errors'][] = "download $f"; continue; }
        $got[$f] = $r['body'];
    }
    if ($out['errors']) return $out;                // all or nothing: never leave a half-updated install
    if (!$got) return $out;
    $bk = AB . '/backups/code-' . date('Ymd-His');
    @mkdir($bk, 0700, true);
    foreach ($got as $f => $b) {
        $dst = AB . '/' . $f;
        @mkdir(dirname($dst), 0700, true);
        if (is_file($dst)) copy($dst, $bk . '/' . str_replace('/', '_', $f));
        file_put_contents("$dst.tmp", $b);
        rename("$dst.tmp", $dst);
        $out['changed'][] = $f;
    }
    if (array_filter(array_keys($got), fn($f) => str_starts_with($f, 'panel/'))) {
        $p = install_panel();
        if ($p !== true) $out['errors'][] = $p;
    }
    return $out;
}

/** Copies the webhook and the mini app panel (Telegram or Bale SDK) into public_html/<PANEL_DIR>/ with this install's path written in. */
function install_panel() {
    if (!preg_match('/^[a-z0-9-]{8,}$/', PANEL_DIR)) return 'PANEL_DIR is not set';
    $dir = PUB . '/' . PANEL_DIR;
    @mkdir("$dir/app", 0755, true);
    $map = ['panel/hook.php' => "$dir/hook.php", 'panel/api.php' => "$dir/app/api.php", 'panel/app.html' => "$dir/app/index.html", 'panel/htaccess.txt' => "$dir/.htaccess"];
    foreach ($map as $src => $dst) {
        $c = (string)@file_get_contents(AB . '/' . $src);
        if ($c === '') return "missing $src";
        $sdk = messenger() === 'bale' ? 'https://tapi.bale.ai/miniapp.js' : 'https://telegram.org/js/telegram-web-app.js';
        write_file($dst, str_replace(['__NN_AB__', '__NN_SDK__'], [AB, $sdk], $c));
    }
    copy("$dir/.htaccess", "$dir/app/.htaccess");
    return true;
}

/** Proxy copies set up by hand (public_html/<panel>/img.php with its own secret) get the new code, secret kept. Never creates one. */
function refresh_proxies(): array {
    $src = (string)@file_get_contents(AB . '/img-proxy.php');
    if ($src === '' || !preg_match("/const PROXY_KEY = 'CHANGE_ME';/", $src)) return [];
    $done = [];
    foreach (array_unique(array_filter([PUB . '/' . PANEL_DIR . '/img.php', PUB . '/' . PANEL_DIR . '/img-proxy.php', PUB . '/img-proxy.php'])) as $f) {
        $cur = (string)@file_get_contents($f);
        if (!preg_match("/const PROXY_KEY = '([A-Za-z0-9]{16,})';/", $cur, $m)) continue;
        $new = str_replace("const PROXY_KEY = 'CHANGE_ME';", "const PROXY_KEY = '{$m[1]}';", $src);
        if ($new === $cur) continue;
        write_file($f, $new);
        $done[] = str_replace(PUB, '', $f);
    }
    return $done;
}

// Run by hand: php update.php  → updates now and prints what changed (same as the nightly run).
if (PHP_SAPI === 'cli' && isset($argv[0]) && realpath($argv[0]) === __FILE__) {
    $r = kit_update();
    echo 'changed: ' . (implode(', ', $r['changed']) ?: 'nothing') . "\nerrors: " . (implode(' | ', $r['errors']) ?: 'none') . "\n";
}
