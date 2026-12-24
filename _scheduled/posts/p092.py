from rel import rel
P = dict(
slug="utm-tag-basics", num="092", cat="구글", date="2027-08-20", read_min=6,
title="광고 링크에 꼬리표(UTM) 붙이는 법",
description="광고와 SNS 링크에 꼬리표(UTM 매개변수)를 붙여 구글 애널리틱스에서 어디서 온 방문인지 나눠 보는 방법을 정리했습니다. 꼭 넣을 세 가지, 이름 짓는 규칙, 예시, 주의할 점을 담았습니다.",
og_desc="꼬리표가 없으면 어디서 왔는지 섞여 보입니다.",
sub="링크에 꼬리표를 붙여 두면 분석 도구에서 어느 광고와 게시물에서 왔는지 나눠 볼 수 있습니다.",
lede="광고와 SNS 링크에 UTM 꼬리표를 붙여 방문 경로를 나눠 보는 법입니다. 꼭 넣을 세 가지, 이름 규칙, 예시, 주의할 점을 정리했습니다.",
keywords="UTM, UTM 매개변수, 캠페인 URL, 유입 경로 분석, GA4 캠페인, 광고 링크",
callout="구글 애널리틱스 도움말은 링크에 꼬리표를 붙일 때 utm_source(어디서), utm_medium(어떤 방식), utm_campaign(어떤 캠페인) 세 가지를 항상 넣으라고 안내합니다. 값은 대소문자를 구분하니 소문자로 통일하고, 규칙을 한 장에 적어 두세요. 구글이 제공하는 캠페인 URL 빌더로 쉽게 만들 수 있습니다.",
intro='''<p>인스타그램 프로필, 블로그 글, 메타 광고, 문자 메시지에 같은 홈페이지 주소를 넣으면 분석 도구에서 어디서 온 방문인지 섞여 보입니다. 주소 뒤에 꼬리표를 붙이면 경로별로 나눠 볼 수 있습니다.</p>
<p>이 글은 구글 애널리틱스 도움말의 URL 빌더 안내를 바탕으로 정리했습니다. 구글 광고는 자동 태그 기능으로 따로 붙이지 않아도 되는 경우가 있고, 네이버 검색광고는 자체 추적 기능이 있으니 각 도움말을 확인하세요. GA4 보고서 보는 법은 따로 정리했습니다.</p>''',
sections=[
("꼭 넣을 세 가지", '''<table>
<thead><tr><th>꼬리표</th><th>뜻</th><th>예</th></tr></thead>
<tbody>
<tr><td>utm_source</td><td>어디서 왔나</td><td>instagram, naver_blog, kakao</td></tr>
<tr><td>utm_medium</td><td>어떤 방식인가</td><td>paid_social, profile, message</td></tr>
<tr><td>utm_campaign</td><td>어떤 캠페인인가</td><td>summer_cleaning</td></tr>
</tbody>
</table>
<p>도움말은 이 세 가지를 항상 넣고, 빠지면 보고서에 "(not set)"으로 보인다고 안내합니다. 광고 소재를 나누고 싶다면 utm_content를 더할 수 있습니다.</p>'''),
("이름 짓는 규칙", '''<ul>
<li>모두 소문자로(도움말은 값이 대소문자를 구분한다고 안내)</li>
<li>띄어쓰기 대신 밑줄(_)</li>
<li>한 번 정한 이름은 계속 같게</li>
<li>규칙을 한 장에 적어 함께 일하는 사람과 공유</li>
</ul>'''),
("만들어 보기 (가상 예)", '''<p>홈페이지 주소 뒤에 물음표(?)를 붙이고, 꼬리표를 &amp;로 이어 붙입니다.</p>
<table>
<thead><tr><th>쓰는 곳</th><th>붙일 꼬리표</th></tr></thead>
<tbody>
<tr><td>인스타 프로필 링크</td><td>?utm_source=instagram&amp;utm_medium=profile&amp;utm_campaign=always_on</td></tr>
<tr><td>메타 여름 광고</td><td>?utm_source=meta&amp;utm_medium=paid_social&amp;utm_campaign=summer_cleaning</td></tr>
<tr><td>블로그 글 하단</td><td>?utm_source=naver_blog&amp;utm_medium=post&amp;utm_campaign=always_on</td></tr>
</tbody>
</table>
<p>직접 쓰기 어렵다면 구글의 캠페인 URL 빌더에 값을 넣으면 주소를 만들어 줍니다.</p>'''),
("주의할 점", '''<ul>
<li>꼬리표에 이름, 전화번호 같은 개인 정보를 넣지 마세요.</li>
<li>사이트 안의 링크(메뉴, 버튼)에는 붙이지 마세요. 방문 경로가 사이트 안에서 바뀌어 기록이 꼬일 수 있습니다.</li>
<li>만든 주소는 한 번 눌러 페이지가 제대로 열리는지 확인하세요.</li>
</ul>
<p>들어온 방문을 GA4에서 보는 법은 트래픽 획득 보고서에서 세션 소스/매체를 보면 됩니다. 전환 설정은 <a href="conversion-tracking-check.html">전환 추적 점검 글</a>을 참고하세요.</p>
<div class="callout"><span class="label">무료 진단</span>
<p>광고와 SNS 방문 경로를 나눠 보는 설정을 함께 정리하고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("구글 광고에도 붙여야 하나요?", "구글 광고는 자동 태그로 GA4와 연결되는 경우가 많습니다. 계정 설정과 도움말을 확인하세요."),
("꼬리표를 붙이면 주소가 길어져요.", "프로필이나 문자처럼 보이는 곳에는 주소 줄이기 기능을 쓸 수 있습니다. 줄인 주소도 열리는지 확인하세요."),
("네이버 블로그 링크에도 쓸 수 있나요?", "글 안의 링크에 붙일 수 있습니다. 블로그 자체 통계와는 별개로 우리 홈페이지 분석 도구에서 보입니다."),
("이미 섞여 있는 과거 기록은요?", "꼬리표는 붙인 뒤부터 적용됩니다. 오늘부터 붙이세요."),
],
summary='''<ul>
<li><strong>source, medium, campaign</strong> 세 가지는 항상</li>
<li>값은 <strong>소문자, 밑줄</strong>, 한 번 정하면 그대로</li>
<li>개인 정보와 <strong>사이트 안 링크</strong>에는 붙이지 않기</li>
<li>GA4 <strong>트래픽 획득</strong>에서 확인</li>
</ul>''',
foot_note="광고와 SNS 방문 경로를 나눠 보는 설정을 함께 정리해 드립니다.",
related=rel('conversion-tracking-check','low-inquiry-diagnosis'),
)
