import json, html, sys, re, os
from datetime import date

WD = "월화수목금토일"

def esc(s):
    return html.escape(s, quote=True)

def strip_tags(s):
    return re.sub(r'<[^>]+>', '', s)

FAQ_ITEM = '''<div style="border-bottom:1px solid var(--rule-soft);padding:22px 0;">
<h3 style="font-size:16px;font-weight:600;margin:0 0 10px;color:var(--ink);">{q}</h3>
<p style="margin:0;font-size:14.5px;color:var(--ink-soft);line-height:1.75;">{a}</p>
</div>'''

def render(p, template=None):
    url = f"https://marketer-park.github.io/posts/{p['slug']}.html"
    d = date.fromisoformat(p['date'])
    sections = list(p['sections']) + [("자주 묻는 질문", None), ("정리", None)]
    toc = ''.join(f'<li><a href="#sec-{i+1}">{esc(t)}</a></li>' for i, (t, _) in enumerate(sections))
    body = []
    n = len(sections)
    for i, (t, h) in enumerate(p['sections']):
        body.append(f'<h2 id="sec-{i+1}">{esc(t)}</h2>\n{h.strip()}')
    faq_html = '\n'.join(FAQ_ITEM.format(q=esc(q), a=esc(a)) for q, a in p['faq'])
    body.append(f'<h2 id="sec-{n-1}">자주 묻는 질문</h2>\n<div style="margin-top:12px;border-top:1px solid var(--rule);">\n{faq_html}\n</div>')
    body.append(f'<h2 id="sec-{n}">정리</h2>\n{p["summary"].strip()}')
    faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]
    blog_ld = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p['title'], "description": p['description'],
        "image": "https://marketer-park.github.io/assets/og-image.png",
        "datePublished": p['date'], "dateModified": p['date'],
        "author": {"@type": "Person", "name": "마케터박프로", "jobTitle": "퍼포먼스 마케터", "url": "https://marketer-park.github.io/about.html"},
        "publisher": {"@type": "Person", "name": "마케터박프로", "url": "https://marketer-park.github.io/about.html"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "url": url, "articleSection": p['cat'], "keywords": p['keywords'],
        "inLanguage": "ko-KR", "isAccessibleForFree": True,
    }
    faq_page = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "ko-KR", "mainEntity": faq_ld}
    related = '\n'.join(
        f'<li class="entry"><a href="{s}.html"><span class="num">{num}</span><span class="body"><h3>{esc(t)}</h3></span><span class="meta"><span class="cat">{c}</span>{dt}</span></a></li>'
        for s, num, t, c, dt in p['related'])
    byline = f"{d.year}년 {d.month}월 {d.day}일 · 읽는 데 {p['read_min']}분"
    tpl = open(template or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html'), encoding='utf-8').read()
    out = tpl
    rep = {
        '%%TITLE%%': esc(p['title']), '%%DESC%%': esc(p['description']), '%%URL%%': url,
        '%%OGDESC%%': esc(p['og_desc']),
        '%%BLOGLD%%': json.dumps(blog_ld, ensure_ascii=False, indent=2),
        '%%FAQLD%%': json.dumps(faq_page, ensure_ascii=False, indent=2),
        '%%KICKER%%': f"{p['num']} · {p['cat']}", '%%SUB%%': esc(p['sub']), '%%BYLINE%%': byline,
        '%%CALLOUT%%': esc(p['callout']), '%%INTRO%%': p['intro'].strip(), '%%TOC%%': toc,
        '%%BODY%%': '\n'.join(body), '%%FOOTNOTE%%': esc(p['foot_note']), '%%RELATED%%': related,
    }
    for k, v in rep.items():
        out = out.replace(k, v)
    assert '%%' not in out
    return out
