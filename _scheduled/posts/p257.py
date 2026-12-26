from rel import rel
P = dict(
slug="search-console-core-web-vitals", num="257", cat="측정·분석", date="2027-12-02", read_min=4,
title="실제 방문자가 느끼는 속도, 서치 콘솔 Core Web Vitals 보고서",
description="구글 서치 콘솔 Core Web Vitals 보고서를 정리했습니다. 세 지표와 기준값, URL 그룹과 상태 판정, 데이터 없음의 뜻, 수정 확인 절차와 한계를 서치 콘솔 고객센터 기준으로 담았습니다.",
og_desc="실제 방문자 데이터로 홈페이지 속도를 그룹별로 보여 줍니다. 한 지표만 나빠도 그룹 전체가 나쁨이 됩니다.",
sub="속도 측정 도구는 한 번 재 본 결과를 보여 주지만, 서치 콘솔 Core Web Vitals 보고서는 실제 방문자가 겪은 속도를 모아 보여 줍니다.",
lede="서치 콘솔 Core Web Vitals 보고서의 지표, 상태 판정, 수정 확인 절차를 정리했습니다.",
keywords="Core Web Vitals, 서치 콘솔, 홈페이지 속도, LCP INP CLS, 구글 검색 최적화, 랜딩페이지 속도",
callout="서치 콘솔 고객센터에 따르면 Core Web Vitals 보고서는 실제 사용자 데이터인 CrUX를 바탕으로 LCP·INP·CLS를 모바일과 데스크톱으로 나눠 보여 줍니다. 비슷한 페이지는 그룹으로 묶이고, 그룹 상태는 방문의 75%가 충족한 수준이며, 가장 나쁜 지표가 그룹 상태를 정합니다. 수정 후 추적을 시작하면 28일 동안 확인합니다.",
intro='''<p>광고를 눌러 들어온 손님이 페이지가 늦게 뜨면 기다리지 않고 나갑니다. 속도는 검색 노출과 광고 효율 모두에 영향을 줍니다.</p>
<p>이 글은 서치 콘솔 고객센터의 Core Web Vitals 보고서 안내를 바탕으로 정리했습니다. 문의가 적을 때 함께 볼 항목은 <a href="low-inquiry-diagnosis.html">문의 부족 진단 글</a>을 참고하세요.</p>''',
sections=[
("1. 세 지표와 기준값", '''<table>
<thead><tr><th>지표</th><th>뜻</th><th>좋음</th><th>나쁨</th></tr></thead>
<tbody>
<tr><td>LCP</td><td>가장 큰 요소가 뜨는 시간</td><td>2.5초 이하</td><td>4초 초과</td></tr>
<tr><td>INP</td><td>눌렀을 때 반응 속도</td><td>200ms 이하</td><td>500ms 초과</td></tr>
<tr><td>CLS</td><td>화면이 밀리는 정도</td><td>0.1 이하</td><td>0.25 초과</td></tr>
</tbody>
</table>
<p>그 사이는 개선 필요입니다.</p>'''),
("2. URL 그룹과 상태 판정", '''<ul>
<li>비슷한 페이지를 그룹으로 묶어 판정</li>
<li>그룹 상태 = 방문의 75%가 충족한 수준</li>
<li>세 지표 중 가장 나쁜 지표가 그룹 상태</li>
<li>모바일과 데스크톱은 따로</li>
</ul>'''),
("3. 데이터가 없다고 나오면", '''<p>새로 등록한 속성은 며칠이 걸릴 수 있고, 방문이 적으면 해당 기기의 실제 사용자 데이터가 충분하지 않아 표시되지 않습니다. 그룹 데이터가 부족하면 더 넓은 도메인 단위로 보여 주거나 목록에서 빠집니다.</p>
<p>방문이 적은 작은 홈페이지라면 이 보고서보다 PageSpeed Insights 같은 측정 도구로 직접 재 보는 편이 현실적입니다.</p>'''),
("4. 고친 뒤 확인하는 순서", '''<ol>
<li>나쁨 그룹부터 원인 파악</li>
<li>PageSpeed Insights·Lighthouse로 수정 결과 확인</li>
<li>보고서에서 추적 시작 → 28일 동안 확인</li>
<li>기간 동안 해당 문제가 어떤 URL에도 없으면 수정 완료</li>
</ol>'''),
("5. 알아 둘 한계", '''<ul>
<li>색인된 URL만, 전체가 아닌 샘플로 표시</li>
<li>모든 지역 방문자를 합쳐 계산, 느린 지역 접속이 점수를 낮출 수 있음</li>
<li>개별 URL 점검용이 아니며 측정 도구 결과와 다를 수 있음</li>
</ul>
<div class="callout"><span class="label">무료 진단</span>
<p>랜딩페이지 속도와 광고를 함께 보고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("측정 도구 점수와 왜 다르죠?", "보고서는 실제 방문자 데이터를 모은 것이고 측정 도구는 한 번의 측정이라 다를 수 있습니다."),
("한 지표만 나쁜데 전체가 나쁨이에요.", "가장 나쁜 지표가 그룹 상태를 정합니다."),
("데이터 없음은 문제인가요?", "방문이 적거나 새 속성일 때 나타나는 상태입니다."),
("수정 확인은 얼마나 걸리나요?", "추적을 시작하면 28일 동안 확인합니다."),
],
summary='''<ul>
<li><strong>LCP·INP·CLS</strong> 세 지표</li>
<li>그룹 상태는 <strong>가장 나쁜 지표</strong></li>
<li><strong>실제 방문자</strong> 데이터 기준</li>
<li>수정 확인은 <strong>28일</strong></li>
</ul>''',
foot_note="랜딩페이지 점검을 함께 해 드립니다.",
sources=[('서치 콘솔 고객센터: Core Web Vitals 보고서', 'https://support.google.com/webmasters/answer/9205520?hl=ko')],
related=rel('low-inquiry-diagnosis','conversion-tracking-check'),
)
