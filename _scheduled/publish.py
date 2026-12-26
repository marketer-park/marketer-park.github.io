"""예약 발행 스크립트. GitHub Actions가 매일 실행한다.
schedule.json에서 발행일(한국 시간)이 오늘이거나 지난 글 가운데 아직 posts/에 없는 글을 오늘 날짜로 올린다.
글을 올리면 insights.html, index.html, sitemap.xml, rss.xml, llms.txt를 함께 고친다.
사용: python3 _scheduled/publish.py            (예약대로)
      python3 _scheduled/publish.py --dry-run  (무엇을 올릴지 보기만)"""
import sys, os, re, json, importlib
from datetime import datetime, timedelta, timezone, date

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'posts'))
from render import render

def today_kst():
    return (datetime.now(timezone.utc) + timedelta(hours=9)).date()

def publish(P, day):
    url = f"https://marketer-park.github.io/posts/{P['slug']}.html"
    open(os.path.join(REPO, 'posts', P['slug'] + '.html'), 'w', encoding='utf-8').write(
        render(P, os.path.join(HERE, 'template.html')))
    d = date.fromisoformat(day); dot = d.strftime('%Y.%m.%d')
    lede = P.get('lede', P['sub'])
    entry = (f'        <li class="entry reveal">\n          <a href="posts/{P["slug"]}.html">\n'
             f'            <span class="num">{P["num"]}</span>\n            <span class="body">\n'
             f'              <h3>{P["title"]}</h3>\n              <p>{lede}</p>\n            </span>\n'
             f'            <span class="meta"><span class="cat">{P["cat"]}</span>{dot}</span>\n          </a>\n        </li>\n')
    f = os.path.join(REPO, 'insights.html'); t = open(f, encoding='utf-8').read()
    t = t.replace('<ul class="entries" id="entriesList">\n', '<ul class="entries" id="entriesList">\n' + entry, 1)
    bump = lambda m: m.group(1) + str(int(m.group(2)) + 1) + m.group(3)
    t = re.sub(r'(data-filter="all" class="active">전체 <span class="n">)(\d+)(</span>)', bump, t)
    t = re.sub(r'(data-filter="' + re.escape(P['cat']) + r'">' + re.escape(P['cat']) + r' <span class="n">)(\d+)(</span>)', bump, t)
    t = re.sub(r'(id="listCount">)(\d+)(편)', bump, t)
    open(f, 'w', encoding='utf-8').write(t)
    f = os.path.join(REPO, 'index.html'); t = open(f, encoding='utf-8').read()
    i = t.index('<h2>최근 기록</h2>'); a = t.index('<ul class="entries">\n', i) + len('<ul class="entries">\n'); b = t.index('      </ul>', a)
    items = re.findall(r'        <li class="entry reveal">.*?</li>\n', t[a:b], re.S)
    t = t[:a] + entry + ''.join(items[:2]) + t[b:]
    open(f, 'w', encoding='utf-8').write(t)
    f = os.path.join(REPO, 'sitemap.xml'); t = open(f, encoding='utf-8').read()
    blk = f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{day}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n"
    m = re.search(r'  <url>\n    <loc>https://marketer-park.github.io/posts/', t)
    t = t[:m.start()] + blk + t[m.start():]
    t = re.sub(r'(<loc>https://marketer-park.github.io/(insights.html)?</loc>\n    <lastmod>)[^<]*', r'\g<1>' + day, t)
    open(f, 'w', encoding='utf-8').write(t)
    wd = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'][d.weekday()]
    mon = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][d.month - 1]
    f = os.path.join(REPO, 'rss.xml'); t = open(f, encoding='utf-8').read()
    item = (f"  <item>\n    <title>{P['title']}</title>\n    <link>{url}</link>\n    <guid>{url}</guid>\n"
            f"    <pubDate>{wd}, {d.day:02d} {mon} {d.year} 09:00:00 +0900</pubDate>\n    <description>{P['description']}</description>\n  </item>\n")
    t = t.replace('  <item>\n', item + '  <item>\n', 1)
    open(f, 'w', encoding='utf-8').write(t)
    f = os.path.join(REPO, 'llms.txt'); t = open(f, encoding='utf-8').read()
    t = t.replace('## 글\n\n', f"## 글\n\n- [{P['title']}]({url}): {P['description']}\n", 1)
    open(f, 'w', encoding='utf-8').write(t)

def main():
    dry = '--dry-run' in sys.argv
    today = today_kst()
    sched = json.load(open(os.path.join(HERE, 'schedule.json'), encoding='utf-8'))
    done = []
    for e in sorted(sched, key=lambda e: (e['date'], e['num'])):
        if date.fromisoformat(e['date']) > today:
            continue
        P = dict(importlib.import_module(e['module']).P)
        if os.path.exists(os.path.join(REPO, 'posts', P['slug'] + '.html')):
            continue
        P['date'] = today.isoformat()
        # 화면에 보이는 번호는 발행 순서대로 매긴다(모듈 번호는 작업용).
        P['num'] = f"{len([f for f in os.listdir(os.path.join(REPO, 'posts')) if f.endswith('.html')]) + 1:03d}"
        print(('would publish' if dry else 'publish'), P['num'], P['slug'], P['date'])
        if not dry:
            publish(P, P['date'])
        done.append(P['num'])
    if not done:
        print('nothing to publish', today.isoformat())
    out = os.environ.get('GITHUB_OUTPUT')
    if out and done:
        open(out, 'a').write('published=' + ' '.join(done) + '\n')

if __name__ == '__main__':
    main()
