P=~/domains/nikmindclinic.com/public_html
for u in depression shy-teenager life-skills; do curl -s -o /dev/null -w "$u → %{http_code} %{redirect_url}\n" https://nikmindclinic.com/blog/$u/; done
curl -s -o /dev/null -w "صفحه‌ی بلاگ: %{http_code}\n" https://nikmindclinic.com/blog/
python3 - <<'PY'
import re,os
P=os.path.expanduser('~/domains/nikmindclinic.com/public_html')
h=open(P+'/blog/index.html',encoding='utf-8').read()
i=h.find('href="/blog/hidden-depression-signs/"')
print('--- نمونه‌ی کارت ---'); print(h[max(0,i-700):i+500] if i>=0 else 'پیدا نشد')
for d in ('blog','blog/category','category'):
    if os.path.isdir(os.path.join(P,d)): print('پوشه:', d, sorted(os.listdir(os.path.join(P,d)))[:15])
PY
