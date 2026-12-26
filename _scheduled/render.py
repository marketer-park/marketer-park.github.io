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


CAT_CTA = {
    '대행사': ('지금 맡긴 계정, 무료로 점검받기', '../diagnosis.html'),
    '광고비': ('광고비 새는 곳 무료 진단', '../diagnosis.html'),
    '네이버': ('네이버 광고 계정 무료 진단', '../diagnosis.html'),
}
INDUSTRY_CTA = [
    (('동물병원',), ('동네 매장·생활서비스 광고 무료 진단', '../diagnosis-local.html')),
    (('병원', '의원', '피부과', '성형', '치과', '한의원'), ('병원·의원 광고 무료 진단', '../diagnosis-clinic.html')),
    (('학원', '교육', '강의', '공부방', '교습'), ('학원·교육 광고 무료 진단', '../diagnosis-academy.html')),
    (('세무', '회계', '노무', '법무', '변호사', '공인중개', '보험'), ('법률·세무·전문직 광고 무료 진단', '../diagnosis-professional.html')),
    (('쇼핑몰', '이커머스', '스토어', '온라인 판매', '온라인으로 팔', '판매자', '화장품', '건강기능식품', '의료기기', '구매대행', '어린이제품', '1+1', '할인', '친환경', '결제'), ('쇼핑몰·이커머스 광고 무료 진단', '../diagnosis-shop.html')),
]

def cta_for(p):
    if p['cat'] == '업종별':
        for words, cta in INDUSTRY_CTA:
            if any(w in p['title'] for w in words):
                return cta
        return ('동네 매장·생활서비스 광고 무료 진단', '../diagnosis-local.html')
    return CAT_CTA.get(p['cat'], ('무료 광고 진단 신청', '../diagnosis.html'))

def render(p, template=None):
    url = f"https://marketer-park.github.io/posts/{p['slug']}.html"
    d = date.fromisoformat(p['date'])
    sections = list(p['sections']) + [("자주 묻는 질문", None), ("정리", None)]
    if p.get('sources'):
        sections.append(("참고한 공식 자료", None))
    toc = ''.join(f'<li><a href="#sec-{i+1}">{esc(t)}</a></li>' for i, (t, _) in enumerate(sections))
    body = []
    k = len(p['sections'])
    for i, (t, h) in enumerate(p['sections']):
        body.append(f'<h2 id="sec-{i+1}">{esc(t)}</h2>\n{h.strip()}')
    faq_html = '\n'.join(FAQ_ITEM.format(q=esc(q), a=esc(a)) for q, a in p['faq'])
    body.append(f'<h2 id="sec-{k+1}">자주 묻는 질문</h2>\n<div style="margin-top:12px;border-top:1px solid var(--rule);">\n{faq_html}\n</div>')
    body.append(f'<h2 id="sec-{k+2}">정리</h2>\n{p["summary"].strip()}')
    if p.get('sources'):
        items = ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in p['sources'])
        body.append(f'<h2 id="sec-{k+3}">참고한 공식 자료</h2>\n<ul>{items}</ul>\n<p style="font-size:13px;color:var(--muted);">정책과 법령은 바뀔 수 있으니 적용 전에 원문을 다시 확인하세요.</p>')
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
        '%%CTA_LABEL%%': esc(cta_for(p)[0]), '%%CTA_HREF%%': cta_for(p)[1],
    }
    for k, v in rep.items():
        out = out.replace(k, v)
    assert '%%' not in out
    return out
