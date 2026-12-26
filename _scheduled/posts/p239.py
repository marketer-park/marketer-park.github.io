from rel import rel
P = dict(
slug="ga4-not-set", num="239", cat="측정·분석", date="2027-11-08", read_min=4,
title="GA4 보고서에 ‘(not set)’이 많다면, 원인부터 확인",
description="GA4 보고서의 (not set) 값을 정리했습니다. 무슨 뜻인지, 측정기준별 원인, 구글 광고 관련 원인, 동의 배너 관련 원인, 줄이는 순서를 구글 애널리틱스 고객센터 기준으로 담았습니다.",
og_desc="(not set)은 GA4가 그 값을 받지 못했다는 표시입니다. 광고 연결이나 태그 설정으로 줄일 수 있는 경우가 많습니다.",
sub="유입 보고서에 (not set)이나 ‘할당되지 않음’이 크게 잡히면, 광고 성과가 그만큼 빠져 보입니다.",
lede="GA4 (not set)의 원인과 줄이는 법을 정리했습니다.",
keywords="GA4 not set, 할당되지 않음, Unassigned, GA4 유입 오류, 자동 태그, GA4 설정",
callout="구글 애널리틱스 고객센터에 따르면 (not set)은 GA4가 그 측정기준의 정보를 받지 못했을 때 쓰는 값입니다. 구글 광고 측정기준은 계정 미연결, 자동 태그 꺼짐, UTM 누락·오류가, 세션 소스/매체는 session_start 이벤트 누락(구글 태그 트리거가 초기화로 설정되지 않음)이, 방문 페이지는 page_view 누락이 흔한 원인이며, 세션 소스가 없으면 기본 채널 그룹에서 ‘할당되지 않음’으로 잡힌다고 안내합니다.",
intro='''<p>GA4 트래픽 획득 보고서에서 (not set)이나 ‘할당되지 않음’ 줄이 크면, 광고에서 온 방문이 제대로 잡히지 않고 있을 수 있습니다.</p>
<p>이 글은 구글 애널리틱스 고객센터의 (not set) 안내를 바탕으로 정리했습니다. 자동 태그와 UTM은 따로 정리했습니다. 전환 설정은 <a href="conversion-tracking-check.html">전환 추적 점검 글</a>을 참고하세요.</p>''',
sections=[
("1. 무슨 뜻인가요", '''<p>GA4가 그 값을 받지 못했다는 뜻입니다. 고칠 수 없는 경우가 많은 ‘(데이터를 사용할 수 없음)’과 달리, (not set)은 설정으로 줄일 수 있는 경우가 많습니다.</p>'''),
("2. 측정기준별 원인", '''<table>
<thead><tr><th>측정기준</th><th>흔한 원인</th></tr></thead>
<tbody>
<tr><td>구글 광고 관련</td><td>계정 미연결, 자동 태그 꺼짐, UTM 오류</td></tr>
<tr><td>세션 소스/매체</td><td>session_start 누락(태그 트리거 설정)</td></tr>
<tr><td>방문 페이지</td><td>page_view 없는 세션</td></tr>
<tr><td>새 맞춤 매개변수</td><td>처음 24시간</td></tr>
</tbody>
</table>'''),
("3. 구글 광고 쪽 확인", '''<ul>
<li>구글 광고 계정과 GA4 속성이 연결됐는지</li>
<li>자동 태그가 켜져 있는지</li>
<li>연결 안 된 다른 광고 계정에서 들어오는지</li>
<li>직접 붙인 UTM 값이 빠지거나 틀리지 않았는지</li>
</ul>'''),
("4. 동의 배너 관련 원인", '''<p>동의 모드를 쓸 때, 사용자가 배너를 누른 뒤에도 default 명령으로 값을 보내면 첫 session_start가 빠질 수 있어 update 명령을 쓰라고 안내합니다. 동의 배너를 단 뒤 (not set)이 늘었다면 이 부분을 확인하세요.</p>'''),
("5. 줄이는 순서", '''<ul>
<li>트래픽 획득 보고서에서 (not set)·할당되지 않음 비중 확인</li>
<li>광고 계정 연결·자동 태그 점검</li>
<li>태그 관리자에서 구글 태그 트리거 확인</li>
<li>고친 날을 주석으로 남기고 비중 변화 비교</li>
</ul>
<div class="callout"><span class="label">무료 진단</span>
<p>GA4 설정을 함께 점검하고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("0으로 만들 수 있나요?", "완전히 없애기는 어렵고, 비중을 줄이는 것을 목표로 하세요."),
("사용자 ID를 맞춤 측정기준으로 등록했어요.", "(not set)이 생길 수 있어 권하지 않는다고 안내합니다."),
("공유된 주소에서 (not set)이 생겨요.", "주소가 바뀌어 공유되면 그럴 수 있다고 안내합니다."),
("광고 매체 숫자와 달라도 되나요?", "측정 방식이 달라 차이는 생기지만, 큰 차이는 점검하세요."),
],
summary='''<ul>
<li>(not set) = <strong>값을 못 받음</strong></li>
<li>광고는 <strong>연결·자동 태그</strong> 확인</li>
<li>세션 소스는 <strong>태그 트리거</strong> 확인</li>
<li>동의 배너는 <strong>update 명령</strong></li>
</ul>''',
foot_note="GA4 설정 점검을 함께 해 드립니다.",
sources=[('구글 애널리틱스 고객센터: (not set)', 'https://support.google.com/analytics/answer/13504892?hl=ko')],
related=rel('conversion-tracking-check','low-inquiry-diagnosis'),
)
