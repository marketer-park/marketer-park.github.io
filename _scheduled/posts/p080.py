from rel import rel
P = dict(
slug="pagespeed-landing-check", num="080", cat="구글", date="2027-07-09", read_min=7,
title="광고 페이지 속도, PageSpeed Insights로 직접 재 보기",
description="광고가 연결되는 페이지의 속도를 구글의 무료 도구 PageSpeed Insights로 재 보는 방법을 정리했습니다. 실제 사용자 데이터와 실험실 데이터의 차이, 핵심 지표 세 가지와 기준, 결과를 보고 먼저 고칠 것을 담았습니다.",
og_desc="광고비를 쓰기 전에 페이지가 빨리 뜨는지부터 재 봅니다.",
sub="광고비를 쓰기 전에, 광고가 연결되는 페이지가 휴대폰에서 빨리 뜨는지 무료 도구로 재 볼 수 있습니다.",
lede="광고가 연결되는 페이지 속도를 PageSpeed Insights로 재 보는 방법입니다. 데이터 종류, 핵심 지표 세 가지와 기준, 먼저 고칠 것을 정리했습니다.",
keywords="PageSpeed Insights, 페이지 속도, 랜딩페이지 속도, 코어 웹 바이탈, 모바일 속도, 홈페이지 속도",
callout="PageSpeed Insights에 페이지 주소를 넣으면 실제 크롬 사용자 데이터와 실험실 측정 결과를 보여 줍니다. 핵심 지표는 LCP(2.5초 이하 좋음), INP(200ms 이하 좋음), CLS(0.1 이하 좋음)입니다. 휴대폰 결과를 먼저 보고, 큰 이미지 줄이기부터 시작하세요.",
intro='''<p>광고를 눌렀는데 페이지가 늦게 뜨면 손님은 기다리지 않고 돌아갑니다. 광고비는 나갔는데 문의는 없는 셈입니다. 페이지가 빠른지 느린지는 느낌이 아니라 무료 도구로 직접 재 볼 수 있습니다.</p>
<p>이 글은 구글의 PageSpeed Insights 안내를 바탕으로 정리했습니다. 기준값은 구글 개발자 문서 기준이며 바뀔 수 있습니다. 페이지 속도 외에 문의가 적은 원인은 <a href="low-inquiry-diagnosis.html">문의 저조 진단 글</a>에 정리했습니다.</p>''',
sections=[
("두 가지 데이터", '''<table>
<thead><tr><th>구분</th><th>무엇인가(안내 기준)</th><th>쓰임</th></tr></thead>
<tbody>
<tr><td>실제 사용자 데이터</td><td>실제 크롬 사용자의 지난 28일 기록</td><td>손님이 실제로 겪는 속도</td></tr>
<tr><td>실험실 데이터</td><td>정해진 기기와 통신 환경에서 한 번 측정</td><td>원인 찾기</td></tr>
</tbody>
</table>
<p>방문자가 적은 페이지는 실제 사용자 데이터가 나오지 않을 수 있습니다. 그때는 실험실 데이터로 봅니다. 두 결과가 다를 수 있다는 것도 안내되어 있습니다.</p>'''),
("핵심 지표 세 가지", '''<table>
<thead><tr><th>지표</th><th>쉽게 말하면</th><th>좋음 기준</th></tr></thead>
<tbody>
<tr><td>LCP</td><td>가장 큰 내용이 화면에 뜨는 시간</td><td>2.5초 이하</td></tr>
<tr><td>INP</td><td>누르거나 입력했을 때 반응하는 시간</td><td>200ms 이하</td></tr>
<tr><td>CLS</td><td>보는 중에 화면이 밀리는 정도</td><td>0.1 이하</td></tr>
</tbody>
</table>
<p>세 가지가 모두 "좋음"이면 핵심 웹 지표를 통과한 것으로 봅니다. 실험실 성능 점수는 90~100점이 좋음, 50~89점이 개선 필요, 0~49점이 나쁨입니다.</p>'''),
("재는 순서", '''<ol>
<li>PageSpeed Insights에 광고가 연결되는 페이지 주소를 넣는다(홈 화면이 아니라 광고 페이지)</li>
<li>모바일 결과를 먼저 본다</li>
<li>실제 사용자 데이터가 있으면 세 지표의 상태를 본다</li>
<li>아래쪽 진단 항목에서 개선 제안을 본다</li>
<li>고친 뒤 같은 주소로 다시 잰다</li>
</ol>'''),
("먼저 고칠 것", '''<ul>
<li><strong>큰 이미지:</strong> 휴대폰 화면에 맞게 크기와 용량을 줄이기</li>
<li><strong>첫 화면의 움직이는 요소:</strong> 자동 슬라이드, 큰 영상이 꼭 필요한지 보기</li>
<li><strong>밀리는 화면:</strong> 늦게 뜨는 배너나 이미지 자리를 미리 잡아 두기</li>
<li><strong>쓰지 않는 기능:</strong> 오래전 넣고 안 쓰는 채팅·추적 도구 정리</li>
</ul>
<p>홈페이지 제작 업체나 플랫폼을 쓴다면 진단 결과를 보여 주고 고칠 수 있는 범위를 물어보세요.</p>
<div class="callout"><span class="label">무료 진단</span>
<p>광고 페이지 속도와 문의 흐름을 함께 보고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("PageSpeed Insights는 무료인가요?", "구글이 무료로 제공하는 도구입니다."),
("점수가 낮으면 광고를 멈춰야 하나요?", "먼저 고칠 수 있는 것부터 고치세요. 점수보다 문의가 실제로 줄었는지 함께 보세요."),
("잴 때마다 점수가 달라요.", "실험실 측정은 매번 조금씩 다를 수 있습니다. 여러 번 재서 흐름을 보세요."),
("네이버 블로그나 스마트스토어도 잴 수 있나요?", "주소를 넣으면 잴 수는 있지만, 플랫폼 페이지는 직접 고칠 수 있는 범위가 적습니다."),
],
summary='''<ul>
<li><strong>광고 페이지 주소</strong>로, <strong>모바일</strong> 먼저</li>
<li>LCP <strong>2.5초</strong>, INP <strong>200ms</strong>, CLS <strong>0.1</strong> 이하가 좋음</li>
<li>큰 이미지 줄이기부터</li>
<li>고친 뒤 <strong>같은 주소로 다시</strong> 재기</li>
</ul>''',
foot_note="광고 페이지 속도와 문의 흐름을 함께 봐 드립니다.",
sources=[('PageSpeed Insights 정보', 'https://developers.google.com/speed/docs/insights/v5/about?hl=ko')],
related=rel('low-inquiry-diagnosis','conversion-tracking-check'),
)
