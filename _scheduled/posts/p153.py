from rel import rel
P = dict(
slug="local-business-structured-data", num="153", cat="측정·분석", date="2027-06-25", read_min=5,
title="동네 가게 홈페이지, 구조화 데이터로 영업 정보를 알려 주세요",
description="동네 가게 홈페이지에 LocalBusiness 구조화 데이터를 넣는 방법을 정리했습니다. 무엇이 좋아지는지, 필수·권장 속성, 넣는 위치, 테스트 방법, 기대치를 구글 검색 센터 기준으로 담았습니다.",
og_desc="가게 이름·주소·영업시간을 검색엔진이 읽기 쉽게 알려 주세요.",
sub="홈페이지에 영업시간과 주소가 적혀 있어도, 검색엔진이 정확히 읽게 하려면 구조화 데이터로 한 번 더 알려 주는 것이 좋습니다.",
lede="동네 가게 홈페이지에 LocalBusiness 구조화 데이터를 넣는 방법을 정리했습니다.",
keywords="구조화 데이터, LocalBusiness, 스키마 마크업, 로컬 SEO, 리치 결과 테스트, 홈페이지 검색 노출",
callout="구글 검색 센터에 따르면 LocalBusiness 구조화 데이터는 검색 시 지식 패널이나 관련 업체 목록에 영업시간 등의 정보가 나오도록 도울 수 있습니다. 필수 속성은 name(이름)과 address(주소)이고, telephone, openingHoursSpecification, geo, url 등이 권장됩니다. 구조화 데이터가 올바르더라도 리치 결과 표시는 보장되지 않습니다.",
intro='''<p>가게 홈페이지는 광고를 클릭한 손님만 보는 곳이 아닙니다. 검색엔진도 홈페이지를 읽어 가게 정보를 정리합니다. 구조화 데이터는 이 정보를 검색엔진이 정확하게 읽을 수 있는 형식으로 적어 두는 방법입니다.</p>
<p>이 글은 구글 검색 센터의 LocalBusiness 구조화 데이터 문서를 바탕으로 정리했습니다. 홈페이지 빌더마다 넣는 방법이 다르니 빌더 안내를 함께 확인하세요. 페이지 제목과 설명은 따로 정리했습니다.</p>''',
sections=[
("1. 무엇이 좋아지나요", '''<p>검색 결과의 지식 패널이나 관련 업체 목록에 영업시간 같은 정보가 정확하게 나오도록 돕습니다. 다만 표시 여부는 구글이 정하며 보장되지 않습니다.</p>'''),
("2. 필수·권장 속성", '''<table>
<thead><tr><th>구분</th><th>속성</th></tr></thead>
<tbody>
<tr><td>필수</td><td>name(가게 이름), address(주소)</td></tr>
<tr><td>권장</td><td>telephone(전화), openingHoursSpecification(영업시간), geo(위도·경도), url(페이지 주소)</td></tr>
<tr><td>업종에 따라</td><td>menu(음식점), priceRange(가격대)</td></tr>
</tbody>
</table>
<p>구글 문서는 위도·경도를 소수점 다섯 자리 이상으로 적으라고 안내합니다.</p>'''),
("3. 넣는 위치", '''<p>보통 가게 정보가 있는 페이지(홈 또는 오시는 길)에 JSON-LD 형식으로 넣습니다. 페이지에 보이는 정보와 구조화 데이터의 내용이 같아야 합니다.</p>'''),
("4. 테스트", '''<ul>
<li>리치 결과 테스트로 오류 확인</li>
<li>서치 콘솔 URL 검사로 구글이 페이지를 읽을 수 있는지 확인</li>
<li>사이트맵 제출</li>
</ul>'''),
("5. 기대치", '''<p>구조화 데이터는 검색엔진에 정보를 정확히 알려 주는 일입니다. 순위를 바로 올려 주는 장치로 기대하지 말고, 구글 비즈니스 프로필과 홈페이지의 정보를 같게 맞추는 것과 함께 하세요.</p>
<div class="callout"><span class="label">무료 진단</span>
<p>홈페이지와 광고를 함께 점검하고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("리뷰 별점도 넣을 수 있나요?", "구글 문서는 리뷰 속성을 다른 업체 리뷰를 모으는 사이트에 한정해 안내합니다."),
("네이버에도 효과가 있나요?", "검색엔진마다 활용 방식이 다르니 각 검색엔진 안내를 확인하세요."),
("영업시간이 바뀌면요?", "홈페이지, 구조화 데이터, 지도 정보를 함께 고치세요."),
("빌더가 지원하지 않으면요?", "빌더 안내를 확인하고, 안 되면 페이지 정보부터 정확히 적으세요."),
],
summary='''<ul>
<li>필수는 <strong>이름과 주소</strong></li>
<li>전화·<strong>영업시간</strong>·위치 권장</li>
<li><strong>리치 결과 테스트</strong>로 확인</li>
<li>표시는 <strong>보장되지 않음</strong></li>
</ul>''',
foot_note="홈페이지와 광고 점검을 함께 해 드립니다.",
sources=[('구글 검색 센터: LocalBusiness 구조화 데이터', 'https://developers.google.com/search/docs/appearance/structured-data/local-business?hl=ko')],
related=rel('hospital-place-search','daangn-local-ads'),
)
