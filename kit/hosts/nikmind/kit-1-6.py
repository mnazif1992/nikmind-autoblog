#!/usr/bin/env python3
"""نیک‌نگار ۳، نصب کد تازه‌ی ربات (نسخه‌ی ۱.۶.۰) روی یکی از دو سرور نیک‌مایند.

کد دو سایت نیک‌مایند از این به بعد از شاخه‌ی «nikmind» می‌آید، نه «main»؛ پس هانیمو که از main می‌خواند دست نمی‌خورد.
این اسکریپت: از همه‌ی کد فعلی پشتیبان می‌گیرد، نام شاخه را در site.json عوض می‌کند، کد را با به‌روزرسان خود نیک‌نگار می‌گیرد،
و نتیجه را می‌آزماید. اگر چیزی درست نبود، خودش همه را به حالت قبل برمی‌گرداند. به صفحه‌های سایت دست نمی‌زند."""
import glob, io, json, os, pwd, re, shutil, subprocess, sys, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)
WANT = '1.6.0'; BRANCH = os.environ.get('NN_BRANCH', 'nikmind')
HOME = os.path.expanduser('~')

def die(m): print('✗', m); sys.exit(1)

AB = os.environ.get('NN_AB') or next((p for p in ('/home/mrnazif/autoblog', os.path.join(HOME, 'niknegar'), '/home/nikda2/niknegar') if os.path.isfile(p + '/site.json')), None)
if not AB: die('پوشه‌ی نیک‌نگار پیدا نشد؛ هیچ چیزی عوض نشد.')
raw = open(AB + '/site.json', encoding='utf-8').read(); site = json.loads(raw)
if 'nikmindclinic.com' not in site.get('url', '') and not os.environ.get('NN_AB'): die('این پوشه مال نیک‌مایند نیست (%s)؛ هیچ چیزی عوض نشد.' % site.get('url'))
st = os.stat(AB + '/core.php'); owner = pwd.getpwuid(st.st_uid).pw_name
run_as = ['sudo', '-u', owner] if os.geteuid() == 0 and st.st_uid != 0 else []

def find_php():
    for p in [shutil.which('php')] + sorted(glob.glob('/usr/local/php8*/bin/php'), reverse=True) + sorted(glob.glob('/usr/bin/php8*'), reverse=True):
        if not p: continue
        r = subprocess.run([p, '-r', 'echo PHP_VERSION_ID>=80100&&extension_loaded("gd")&&extension_loaded("curl")&&extension_loaded("dom")&&extension_loaded("mbstring")?"ok":"no";'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        if r.stdout == b'ok': return p
    die('PHP نسخه‌ی ۸.۱ یا بالاتر پیدا نشد؛ هیچ چیزی عوض نشد.')
PHP = find_php()
def php(code):
    r = subprocess.run(run_as + [PHP, '-r', code], cwd=AB, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
    return r.returncode, r.stdout.decode('utf-8', 'replace').strip()
def version():
    m = re.search(r"KIT_VERSION = '([^']+)'", open(AB + '/bootstrap.php', encoding='utf-8').read()); return m.group(1) if m else '?'

print('سایت:', site['url'], '· نسخه‌ی فعلی:', version(), '· شاخه:', site.get('kit_branch', 'main'))
bk = AB + '/backups/before-kit-1-6-' + time.strftime('%Y%m%d-%H%M%S')
files = [f for f in glob.glob(AB + '/*.php') + glob.glob(AB + '/panel/*') + glob.glob(AB + '/templates-default/*') + [AB + '/site.json', AB + '/SHA256SUMS', AB + '/state/state.json'] if os.path.isfile(f)]
for f in files:
    d = bk + f[len(AB):]; os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(f, d)
if run_as: subprocess.run(['chown', '-R', '%d:%d' % (st.st_uid, st.st_gid), bk])
os.chmod(bk, 0o700)
print('✓ پشتیبان:', bk)

def put(text):
    s0 = os.stat(AB + '/site.json')
    with open(AB + '/site.json', 'r+', encoding='utf-8') as f: f.seek(0); f.write(text); f.truncate()
    os.chmod(AB + '/site.json', s0.st_mode & 0o777)
def undo(why):
    for f in files:
        if f.endswith('/state.json'): continue              # گفت‌وگوها و صف‌ها جلو رفته‌اند؛ برگرداندنشان لازم نیست
        shutil.copy2(bk + f[len(AB):], f)
        if run_as: os.chown(f, st.st_uid, st.st_gid)
    php('require "update.php"; install_panel();')
    print('✗', why); print('↩ همه‌ی کد به حالت قبل برگشت. نسخه:', version()); sys.exit(1)

new = re.sub(r'("kit_branch"\s*:\s*")[^"]*(")', r'\g<1>%s\g<2>' % BRANCH, raw, count=1)
if '"kit_branch"' not in raw: new = re.sub(r'\{', '{\n  "kit_branch": "%s",' % BRANCH, raw, count=1)
if json.loads(new).get('kit_branch') != BRANCH: die('نام شاخه در site.json نوشته نشد؛ هیچ چیزی عوض نشد.')
put(new)
try:
    c, o = php('require "core.php"; require_once "update.php"; $r = with_state(function (array &$s) { return kit_update(); }, 90);'
               'if ($r === null) { echo "busy"; exit(3); } echo json_encode($r, JSON_UNESCAPED_UNICODE); exit($r["errors"] ? 2 : 0);')
except subprocess.TimeoutExpired: undo('گرفتن کد بیش از پنج دقیقه طول کشید.')
print('  به‌روزرسان:', o[-400:])
if c != 0: undo('کد تازه گرفته نشد.')
if version() != WANT: undo('نسخه %s شد، نه %s.' % (version(), WANT))
for f in sorted(glob.glob(AB + '/*.php')):
    r = subprocess.run([PHP, '-l', f], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode: undo('خطا در %s: %s' % (os.path.basename(f), r.stdout.decode('utf-8', 'replace')[:300]))
c, o = php('require "core.php"; $s = state_load(); echo count($s["chat_ids"]), " عضو · ", count(posts(lang1())), " مقاله در فهرست · بازبینی پیش از انتشار: ", review_first() ? "روشن" : "خاموش";')
if c != 0 or 'عضو' not in o: undo('کد تازه بالا نیامد: ' + o[-300:])
print('✓', o)
print('✓ نصب شد: نسخه‌ی', version(), 'از شاخه‌ی', BRANCH, '. صفحه‌های سایت عوض نشدند و تا روشن شدن بازبینی، ربات مثل قبل کار می‌کند.')
