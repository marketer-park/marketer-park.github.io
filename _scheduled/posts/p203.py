from rel import rel
P = dict(
slug="meta-pixel-standard-events", num="203", cat="메타", date="2027-09-09", read_min=5,
title="메타 픽셀 이벤트, 문의 업종은 무엇을 쓸까",
description="메타 픽셀 표준 이벤트 중 문의·예약 업종이 쓸 만한 이벤트를 정리했습니다. 표준 이벤트란, 업종별로 맞는 이벤트, Lead와 Contact의 차이, 맞춤 이벤트, 점검 방법을 메타 개발자 문서 기준으로 담았습니다.",
og_desc="문의는 Lead, 전화·채팅은 Contact, 예약은 Schedule처럼 맞춰 쓰세요.",
sub="메타 광고의 최적화는 픽셀 이벤트에 달려 있습니다. 문의 업종이 쇼핑몰용 이벤트만 쓰거나 모든 행동을 같은 이벤트로 보내면 광고가 엉뚱하게 배웁니다.",
lede="메타 픽셀 표준 이벤트 중 문의·예약 업종이 쓸 이벤트를 정리했습니다.",
keywords="메타 픽셀 이벤트, Lead 이벤트, Contact 이벤트, Schedule 이벤트, 메타 전환 설정, 페이스북 픽셀",
callout="메타 개발자 문서에 따르면 표준 이벤트는 의미가 정해진 이벤트 이름으로, Lead는 가격을 보고 신청하는 것 같은 가입·신청 완료, Contact는 전화·문자·이메일·채팅 등으로 연락하는 행동, Schedule은 방문 예약, SubmitApplication은 상품·서비스·프로그램 신청을 뜻합니다. Purchase는 통화(currency)와 금액(value)이 필요합니다.",
intro='''<p>메타 광고에서 “잠재 고객” 목표를 골랐는데 성과가 이상하다면, 픽셀이 보내는 이벤트부터 확인해 보세요. 문의 완료가 아니라 페이지 방문을 전환으로 보내고 있을 수 있습니다.</p>
<p>이 글은 메타 개발자 문서의 픽셀 표준 이벤트 목록을 바탕으로 정리했습니다. 전환 API와의 중복 제거는 따로 정리했습니다. 전환 설정 점검은 <a href="conversion-tracking-check.html">전환 추적 점검 글</a>을 참고하세요.</p>''',
sections=[
("1. 표준 이벤트란", '''<p>메타가 미리 정해 둔 이벤트 이름입니다. 광고 캠페인의 최적화 대상과 연결되기 때문에, 행동에 맞는 이름을 고르는 것이 중요합니다.</p>'''),
("2. 업종별로 맞는 이벤트", '''<table>
<thead><tr><th>행동</th><th>이벤트</th></tr></thead>
<tbody>
<tr><td>상담·견적 신청 완료</td><td>Lead</td></tr>
<tr><td>전화·채팅·문자 연락</td><td>Contact</td></tr>
<tr><td>방문 예약</td><td>Schedule</td></tr>
<tr><td>서비스·프로그램 신청서 제출</td><td>SubmitApplication</td></tr>
<tr><td>매장 찾기</td><td>FindLocation</td></tr>
</tbody>
</table>'''),
("3. Lead와 Contact의 차이", '''<p>Lead는 신청이 완료된 것, Contact는 연락을 시도한 것입니다. 전화 버튼 클릭은 Contact로, 문의 양식 제출 완료는 Lead로 나눠 보내면 광고 최적화에 더 정확한 신호가 됩니다.</p>'''),
("4. 맞춤 이벤트", '''<p>표준 이벤트에 맞는 이름이 없으면 맞춤 이벤트를 쓸 수 있습니다. 다만 광고 최적화에 쓰려면 설정이 더 필요하니, 가능하면 표준 이벤트를 먼저 쓰세요.</p>'''),
("5. 점검 방법", '''<ul>
<li>이벤트 관리자에서 어떤 이벤트가 들어오는지 확인</li>
<li>테스트로 문의를 넣어 Lead가 한 번만 잡히는지 확인</li>
<li>ViewContent(페이지 방문)를 전환처럼 쓰지 않기</li>
</ul>
<div class="callout"><span class="label">무료 진단</span>
<p>메타 전환 설정을 함께 점검하고 싶다면 <a href="../diagnosis.html">무료 광고 진단</a>을 신청해 주세요.</p></div>'''),
],
faq=[
("즉석 양식 광고도 픽셀이 필요하나요?", "즉석 양식은 메타 안에서 신청이 끝나 방식이 다르니 따로 확인하세요."),
("쇼핑몰은요?", "AddToCart, InitiateCheckout, Purchase 등 구매 흐름 이벤트를 씁니다."),
("이벤트를 바꾸면 광고가 다시 배우나요?", "최적화 대상이 바뀌면 학습이 다시 필요할 수 있습니다."),
("구글 전환과 맞춰야 하나요?", "같은 행동을 기준으로 정의하면 비교가 쉬워집니다."),
],
summary='''<ul>
<li>신청 완료는 <strong>Lead</strong></li>
<li>전화·채팅은 <strong>Contact</strong></li>
<li>예약은 <strong>Schedule</strong></li>
<li>페이지 방문을 <strong>전환으로 쓰지 않기</strong></li>
</ul>''',
foot_note="메타 전환 설정 점검을 함께 해 드립니다.",
related=rel('conversion-tracking-check','meta-cbo-abo'),
)
