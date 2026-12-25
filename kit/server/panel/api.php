<?php
// Panel backend. Every request is checked: Telegram mini app initData, or a signed panel link sent by the bot.
declare(strict_types=1);
require '__NN_AB__/core.php';   // install.php writes the real path here
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function out(array $x, int $code = 200): void { http_response_code($code); echo json_encode($x, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }

if (isset($_GET['log'])) {                            // error/boot report from the mini app page (no secrets in it)
    $m = substr(preg_replace('/\s+/', ' ', (string)file_get_contents('php://input')), 0, 400);
    if ($m !== '') logline('panel client: ' . $m);
    out(['ok' => true]);
}
$uid = 0; $user = [];
$req = json_decode((string)file_get_contents('php://input'), true) ?: [];
$init = (string)($req['_init'] ?? ($_SERVER['HTTP_X_INIT_DATA'] ?? ''));
if ($init !== '') {                                   // opened as a Telegram / Bale mini app: verify the signed initData
    $hash = ''; $ok = false;
    // Telegram and Bale sign the same way; clients differ in how spaces are encoded, so try both decodings
    foreach (['rawurldecode', 'urldecode'] as $dec) {
        $pairs = [];
        foreach (explode('&', $init) as $kv) { if ($kv === '') continue; [$k, $v] = array_pad(explode('=', $kv, 2), 2, ''); $pairs[$dec($k)] = $dec($v); }
        $hash = strtolower((string)($pairs['hash'] ?? ''));
        unset($pairs['hash']);
        ksort($pairs);
        $check = implode("\n", array_map(fn($k, $v) => "$k=$v", array_keys($pairs), $pairs));
        foreach ([hash_hmac('sha256', TG_BOT_TOKEN, 'WebAppData', true), hash_hmac('sha256', 'WebAppData', TG_BOT_TOKEN, true)] as $secret)
            if ($hash !== '' && hash_equals(hash_hmac('sha256', $check, $secret), $hash)) { $ok = true; break 2; }
    }
    if (!$ok) {
        logline('panel: init data rejected (' . ($req['_client'] ?? '?') . '; fields: ' . implode(',', array_keys($pairs)) . '; hash ' . ($hash === '' ? 'missing' : strlen($hash) . ' chars') . ')');
        out(['ok' => false, 'error' => 'دسترسی نداری (امضای بله/تلگرام تأیید نشد)'], 401);
    }
    if (time() - (int)($pairs['auth_date'] ?? 0) > 86400) out(['ok' => false, 'error' => 'نشست منقضی شده؛ پنل را دوباره باز کن'], 401);
    $user = json_decode($pairs['user'] ?? '{}', true) ?: [];
    $uid = (int)($user['id'] ?? 0);
} else {                                              // opened from a signed link the bot sent (Bale, or any browser)
    $uid = panel_token_uid((string)($_SERVER['HTTP_X_PANEL_TOKEN'] ?? ''));
    if (!$uid) { logline('panel: opened without init data or link (' . ($req['_client'] ?? '?') . ')'); out(['ok' => false, 'error' => 'پنل را از دکمه‌ی «🗂 پنل» داخل ربات باز کن (یا از /panel لینک تازه بگیر)'], 401); }
    $user = ['id' => $uid, 'first_name' => member_name(state_load(), $uid)];
}
if (!in_array($uid, state_load()['chat_ids'], true)) { logline("panel: user $uid is not a member"); out(['ok' => false, 'error' => 'دسترسی نداری'], 403); }

$action = (string)($req['action'] ?? 'state');
$key = preg_replace('/[^a-f0-9]/', '', (string)($req['key'] ?? ''));
@set_time_limit(120);
ignore_user_abort(true);
set_actor($user);

if (str_starts_with($action, 'topic')) {                       // keyword queue (topics.json in the GitHub repo)
    require_once '__NN_AB__/topics.php';
    try {
        $t = null;
        if ($action === 'topic_add') $t = topic_add($req);
        elseif ($action === 'topic_del') $t = topic_remove((string)($req['id'] ?? ''));
        elseif ($action === 'topic_top') $t = topic_top((string)($req['id'] ?? ''));
        out(['ok' => true, 'topics' => topics_view($t)]);
    } catch (Throwable $e) { out(['ok' => false, 'error' => $e->getMessage()], 400); }
}

if (in_array($action, ['cover_options', 'cover_ai', 'cover_pick'], true)) {   // choosing the cover among several photos
    @set_time_limit(180);
    $run = function (array &$s) use ($action, $key, $req, $uid) {
        try {
            if (!editable($s, $key)) throw new RuntimeException('این مقاله پیدا نشد یا دیگر قابل ویرایش نیست');
            if ($action === 'cover_options') return ['ok' => true, 'options' => cover_options($s, $key, mb_substr(trim((string)($req['q'] ?? '')), 0, 80))];
            if ($action === 'cover_ai') return ['ok' => true, 'options' => cover_option_ai($key, mb_substr(trim((string)($req['prompt'] ?? '')), 0, 1200))];
            return ['ok' => true, 'saved' => cover_pick($s, $key, preg_replace('/[^a-z0-9]/', '', (string)($req['n'] ?? '')), $uid), 'state' => panel_state($s)];
        } catch (Throwable $e) {
            logline("panel $action failed: " . $e->getMessage());
            return ['ok' => false, 'error' => $e->getMessage()];
        }
    };
    // searching and generating take a while and only read the state, so they run without holding the lock
    if ($action === 'cover_pick') $res = with_state($run, 120); else { $s = state_load(); $res = $run($s); }
    out($res ?? ['ok' => false, 'error' => 'سرور مشغول است؛ چند ثانیه بعد دوباره امتحان کن'], $res ? ($res['ok'] ? 200 : 400) : 503);
}

if (in_array($action, ['draft_get', 'draft_save', 'upload_cover', 'upload_image'], true)) {   // editing text and photos
    $res = with_state(function (array &$s) use ($action, $key, $req, $uid, $user) {
        try {
            if (!editable($s, $key)) throw new RuntimeException('این مقاله پیدا نشد یا دیگر قابل ویرایش نیست');
            if ($action === 'draft_get') return ['ok' => true, 'draft' => draft_edit_view($s, $key)];
            if ($action === 'draft_save') return ['ok' => true, 'saved' => save_draft_edit($s, $key, $req, $uid), 'state' => panel_state($s)];
            if ($action === 'upload_cover') return ['ok' => true, 'saved' => upload_cover($s, $key, (string)($req['data'] ?? ''), $user, $uid), 'state' => panel_state($s)];
            [$src, $w, $h] = save_inline_image((string)($s['drafts'][$key]['slug'] ?? 'post'), (string)($req['data'] ?? ''));
            return ['ok' => true, 'image' => ['src' => $src, 'w' => $w, 'h' => $h]];
        } catch (Throwable $e) {
            logline("panel $action failed: " . $e->getMessage());
            return ['ok' => false, 'error' => $e->getMessage()];
        }
    }, 60);
    out($res ?? ['ok' => false, 'error' => 'سرور مشغول است؛ چند ثانیه بعد دوباره امتحان کن'], $res ? ($res['ok'] ? 200 : 400) : 503);
}

$res = with_state(function (array &$s) use ($action, $key, $req, $uid) {
    switch ($action) {
        case 'state': break;
        case 'approve': case 'publish':
            if (($why = review_blocks($s, $key)) !== '') return ['ok' => false, 'error' => $why];
            if (review_first() && ($s['drafts'][$key]['status'] ?? '') === 'queued') return ['ok' => false, 'error' => 'نوبت این مقاله ' . next_new_text($s) . ' است'];
            $action === 'approve' ? approve_key($s, $key) : publish_key($s, $key);
            break;
        case 'review_back': review_back($s, $key); break;
        case 'review_ok': case 'photo_ok':                                        // the same two answers as the buttons in the messenger
            if (!review_open($s, $key)) return ['ok' => false, 'error' => 'این مقاله دیگر منتظر بازبینی نیست'];
            $action === 'review_ok' ? review_ok($s, $key) : review_photo_ok($s, $key);
            break;
        case 'reject': reject_key($s, $key); break;
        case 'cover': if (in_array($s['drafts'][$key]['status'] ?? '', ['pending', 'queued'], true)) swap_cover($s, $key); break;
        case 'mode':
            $was = auto_mode($s); set_mode($s, !empty($req['auto']));
            if ($was !== auto_mode($s)) notify_others($s, $uid, settings_change_text($s, 'm'));
            break;
        case 'pause':
            $was = !empty($s['paused']); $s['paused'] = !empty($req['paused']); if (!$s['paused']) $s['fails'] = 0;
            if ($was !== $s['paused']) notify_others($s, $uid, settings_change_text($s, 's'));
            break;
        case 'write': request_write($s, $uid); break;
        case 'byline': case 'author_save': case 'author_delete': case 'author_default':   // authors: any member
            try {
                $id = preg_replace('/[^a-z0-9]/', '', (string)($req['id'] ?? ''));
                if ($action === 'byline') set_byline($s, $key, (string)($req['byline'] ?? ''), $uid);
                elseif ($action === 'author_save') { $r = author_save($s, $req, $uid); return ['ok' => true, 'saved' => $r, 'state' => panel_state($s)]; }
                elseif ($action === 'author_delete') { $n = author_delete($s, $id, $uid); return ['ok' => true, 'moved' => $n, 'state' => panel_state($s)]; }
                else author_set_default($s, $id, $uid);
            } catch (Throwable $e) { return ['ok' => false, 'error' => $e->getMessage()]; }
            break;
        default: return ['ok' => false, 'error' => 'unknown action'];
    }
    return ['ok' => true, 'state' => panel_state($s)];
}, 60);
out($res ?? ['ok' => false, 'error' => 'سرور مشغول است؛ چند ثانیه بعد دوباره امتحان کن'], $res ? 200 : 503);
