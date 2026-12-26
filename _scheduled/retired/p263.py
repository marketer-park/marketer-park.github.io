from rel import rel
P = dict(
slug="search-console-robots-txt-report", num="263", cat="측정·분석", date="2027-12-10", read_min=4,
title="검색 수집을 막는 파일 점검, 서치 콘솔 robots.txt 보고서",
description="구글 서치 콘솔 robots.txt 보고서를 정리했습니다. 보고서에 나오는 정보, 가져오기 상태의 뜻, 다시 크롤링 요청, 볼 수 있는 속성과 한계를 서치 콘솔 고객센터 기준으로 담았습니다.",
og_desc="robots.txt는 크롤링을 막는 파일입니다. 검색 결과에서 빼려면 noindex를 써야 합니다. 보고서로 구글이 파일을 어떻게 읽었는지 확인합니다.",
sub="홈페이지 개편 뒤 검색 노출이 갑자기 줄었다면 robots.txt가 중요한 페이지를 막고 있는지 확인할 차례입니다. 서치 콘솔이 구글이 읽은 파일을 보여 줍니다.",
lede="서치 콘솔 robots.txt 보고서에서 볼 것과 상태별 뜻을 정리했습니다.",
keywords="robots.txt 보고서, 서치 콘솔, 크롤링 차단, noindex, 홈페이지 검색 노출, 구글 검색 최적화",
callout="서치 콘솔 고객센터에 따르면 robots.txt 보고서는 사이트 상위 호스트에서 구글이 찾은 robots.txt 파일, 마지막 크롤링 시점, 경고와 오류를 보여 줍니다. robots.txt는 크롤링을 막는 용도이고, 검색 결과에 나오지 않게 하려면 noindex를 쓰라고 안내합니다. 파일이 없어 404가 나면 구글은 모든 URL을 크롤링할 수 있다고 봅니다. 도메인 단위 속성에서만 볼 수 있습니다.",
intro='''<p>robots.txt는 검색엔진에게 어느 경로를 수집하지 말라고 알려 주는 파일입니다. 한 줄만 잘못 써도 홈페이지 전체가 수집되지 않을 수 있습니다.</p>
<p>이 글은 서치 콘솔 고객센터의 robots.txt 보고서 안내를 바탕으로 정리했습니다. 문의가 줄었을 때 함께 볼 항목은 <a href="low-inquiry-diagnosis.html">문의 부족 진단 글</a>을 참고하세요.</p>''',
sections=[
("1. 보고서에 나오는 정보", '''<table>
<thead><tr><th>항목</th><th>내용</th></tr></thead>
<tbody>
<tr><td>파일 경로</td><td>확인한 robots.txt 주소(최근 30일 기록이 있는 것)</td></tr>
<tr><td>가져오기 상태</td><td>마지막 시도 결과</td></tr>
<tr><td>확인 시점</td><td>구글이 마지막으로 가져오려 한 시간</td></tr>
<tr><td>크기</td><td>파일 크기(실패하면 비어 있음)</td></tr>
<tr><td>문제</td><td>해석 오류·경고(오류가 난 규칙은 적용 안 됨)</td></tr>
</tbody>
</table>'''),
("2. 가져오기 상태의 뜻", '''<ul>
<li><strong>가져옴</strong>: 성공. 해석할 수 없는 줄은 무시하고 나머지를 사용</li>
<li><strong>가져오지 않음, 찾을 수 없음(404)</strong>: 파일이 없음. 모든 URL 크롤링 가능으로 봄</li>
<li><strong>가져오지 않음, 기타 이유</strong>: 다른 문제가 생김</li>
</ul>
<p>파일을 누르면 마지막으로 가져온 내용을 오류·경고 표시와 함께 볼 수 있고, 최근 30일 동안 바뀐 버전 기록도 볼 수 있습니다.</p>'''),
("3. 다시 크롤링 요청", '''<p>중요한 페이지의 차단을 풀었거나 오류를 고쳤을 때 파일 옆 설정에서 다시 크롤링을 요청할 수 있습니다. 구글이 robots.txt를 자주 다시 가져오기 때문에 보통은 필요 없고, 차단을 푼 URL이 바로 크롤링된다는 보장도 없다고 안내합니다.</p>'''),
("4. 볼 수 있는 속성과 한계", '''<ul>
<li>도메인 속성, 또는 경로 없는 URL 접두어 속성에서만</li>
<li>크롤링이 많은 상위 20개 호스트까지만 표시</li>
<li>robots.txt는 하위 도메인과 상위 도메인에 상속되지 않음</li>
<li>호스팅 서비스에 따라 파일 수정이 제한될 수 있음</li>
</ul>'''),
("5. 이렇게 점검하세요", '''<table>
<thead><tr><th>상황</th><th>확인할 것</th></tr></thead>
<tbody>
<tr><td>개편 뒤 노출 급감</td><td>Disallow에 전체 경로가 들어가 있지 않은지</td></tr>
<tr><td>검색에서 빼고 싶은 페이지</td><td>robots.txt가 아니라 noindex로</td></tr>
<tr><td>광고 랜딩 페이지</td><td>광고 검토 크롤러가 막히지 않았는지 화면 확인</td></tr>
</tbody>
</table>
<div class="callout"><span class="label">무료 진단</span>
<p>홈페이지 검색 노출을 함께 점검하고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("robots.txt가 없으면 문제인가요?", "404면 구글은 모든 URL을 크롤링할 수 있다고 봅니다."),
("robots.txt로 검색 결과에서 뺄 수 있나요?", "검색 결과에서 빼려면 noindex를 쓰라고 안내합니다."),
("수정하면 바로 반영되나요?", "구글이 자주 다시 가져오며, 필요하면 다시 크롤링을 요청할 수 있습니다."),
("하위 도메인도 같이 적용되나요?", "robots.txt는 하위·상위 도메인에 상속되지 않습니다."),
],
summary='''<ul>
<li>robots.txt는 <strong>크롤링 차단</strong>용</li>
<li>검색 제외는 <strong>noindex</strong></li>
<li>404면 <strong>전체 크롤링 가능</strong></li>
<li><strong>도메인 단위 속성</strong>에서만 보고서 제공</li>
</ul>''',
foot_note="홈페이지 검색 노출 점검을 함께 해 드립니다.",
related=rel('low-inquiry-diagnosis','conversion-tracking-check'),
)
