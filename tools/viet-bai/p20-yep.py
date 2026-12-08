# -*- coding: utf-8 -*-
"""Đợt 43 (8/12/2026) — viết lại sâu nail-tat-nien-cong-ty thành
"Year end party mặc gì, làm nail gì". Bài cũ 242 chữ, đang nằm trong danh sách
Google chưa lập chỉ mục. Giữ nguyên địa chỉ.

Từ khoá autocomplete 8/12: "year end party mặc gì", "year end party nên mặc gì",
"tiệc tất niên mặc gì cho đẹp", "tiệc tất niên công ty mặc gì", "nail đi tiệc".

Dữ kiện đối chiếu báo 8/12:
- Tiệc tất niên công ty thường có chủ đề (concept) hoặc màu chủ đạo (dress code)
  riêng (Báo Văn Hoá); có công ty quy định dress code khiến nhân viên phải mua
  đồ mới (Tuổi Trẻ).
- Đen là dress code phổ biến nhất của tiệc cuối năm; các kiểu hay gặp: đen,
  đen–trắng, đỏ–đen kiểu vũ hội hoàng gia, cosplay; chương trình thường có
  check-in, vinh danh, tiết mục biểu diễn (Shopee, Brands Vietnam, Jobsgo).
Giá lấy đúng từ bảng giá trên trang chủ (src/index.html) ngày 8/12."""
import json, os, re

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                 'content', 'posts', 'nail-tat-nien-cong-ty.json')
d = json.load(open(P, encoding='utf-8'))

VI = '''<p>Tiệc tất niên công ty, hay year end party, không giống một buổi tiệc bạn bè. Thường có chủ đề hoặc dress code riêng, có khu chụp ảnh check-in, có màn vinh danh lên sân khấu, có tiết mục văn nghệ — và sáng hôm sau, hoặc thứ Hai tuần sau, bạn vẫn phải đi làm với chính bộ nail đó.</p>
<p>Vì vậy câu hỏi "year end party mặc gì" nên đi kèm câu "làm nail gì". Bài này ghép hai thứ lại theo từng dress code hay gặp, rồi đi qua mấy khoảnh khắc trong buổi tiệc mà bàn tay lộ ra nhiều nhất.</p>

<h2>Ghép nail theo dress code</h2>

<h3>Dress code đen — phổ biến nhất</h3>
<p>Đen là dress code hay gặp nhất của tiệc cuối năm vì ai cũng có sẵn, và trông sang. Với váy đen, móng là điểm màu gần như duy nhất trên người, nên đây là lúc móng được nổi.</p>
<ul>
<li><b>Đỏ rượu hoặc đỏ thẫm bóng:</b> cặp kinh điển với váy đen, không bao giờ sai.</li>
<li><b>Nude bóng kèm một đường nhũ bạc mảnh:</b> cho người không muốn móng quá nổi.</li>
<li><b>Mắt mèo bạc hoặc champagne:</b> bắt ánh đèn tiệc mà không cần đính đá.</li>
</ul>

<h3>Đen – trắng</h3>
<p>Dress code này đẹp vì tiết chế. Thêm màu thứ ba lên móng là phá tinh thần đó. Giữ trong hai màu: <b>trắng sữa trơn với một móng đen bóng</b>, hoặc ngược lại. Nếu muốn có ánh, chọn <b>tráng gương bạc</b> — vẫn nằm trong nhóm trắng đen.</p>

<h3>Đỏ – đen kiểu vũ hội hoàng gia</h3>
<p>Đỏ thẫm hoặc burgundy, thêm một đường nhũ vàng ở chân móng hoặc một móng nhũ vàng. Vàng làm bộ nail ra chất "hoàng gia" hơn bạc.</p>

<h3>Kim tuyến, sequin, đầm lấp lánh</h3>
<p>Váy đã lấp lánh thì móng phải trơn: nude bóng hoặc một màu trơn cùng tông với váy. Đính đá lên nữa là tranh nhau, và trên ảnh flash thì cả người như một mảng loá.</p>

<h3>Trắng, pastel, kem</h3>
<p>Nền nhẹ cho phép móng có hiệu ứng: <b>ánh xà cừ</b>, <b>tráng gương nước gạo</b>, hoặc hồng sữa có ánh nhũ mịn.</p>

<h3>Tiệc có chủ đề: Oscar, retro, cosplay</h3>
<p>Đêm kiểu Oscar hợp <b>tráng gương vàng</b> hoặc nhũ vàng — đúng màu tượng vàng. Tiệc retro hợp đỏ cổ điển, móng oval. Tiệc cosplay thì đừng cố làm cả mười móng theo nhân vật: làm nền trơn hợp màu trang phục, thêm <b>một móng có chi tiết</b> gợi ý nhân vật là đủ, và hôm sau đi làm vẫn ổn.</p>

<h3>Không có dress code, mặc đồ công sở</h3>
<p>Chọn bộ dùng được cả tuần sau: nude bóng, burgundy, nâu tây, hoặc mắt mèo tông trầm. Tránh hoạ tiết gắn chặt với một tối.</p>

<h2>Ba khoảnh khắc bàn tay lộ nhiều nhất</h2>

<h3>Chụp ảnh check-in trước backdrop</h3>
<p>Khu check-in gần như luôn dùng đèn flash. Hai thứ dễ hỏng ảnh nhất là <b>nhũ hạt to</b> — bắt flash thành những đốm trắng — và <b>móng loang lổ, sứt đầu</b>, vì flash làm mọi khuyết điểm hiện rõ. Nhũ mịn, mắt mèo, tráng gương mịn đều lên ảnh flash tốt hơn nhũ thô.</p>

<h3>Lên sân khấu nhận giải hoặc biểu diễn</h3>
<p>Nếu bạn biết mình được vinh danh hoặc có tiết mục, nhớ rằng tay sẽ cầm micro, cầm cúp, cầm giấy khen, và được quay phim chiếu lên màn hình lớn. Hai lưu ý:</p>
<ul>
<li><b>Móng dài vừa phải</b>, form oval hoặc almond nhẹ. Móng quá dài cầm micro rất vụng, và va vào cúp kim loại dễ sứt.</li>
<li><b>Màu trầm giữ màu dưới đèn sân khấu tốt hơn pastel.</b> Đèn sân khấu thường có màu, pastel nhạt dễ bị ăn màu, lên hình trông như không sơn.</li>
</ul>

<h3>Nâng ly và cầm đồ ăn</h3>
<p>Ly vang chân cao, đũa, nĩa — tay cầm nắm suốt buổi. Đá đặt ở đầu móng dễ va vào ly và bật ra. Nếu muốn đính đá, đặt ở chân móng.</p>

<h2>Sáng hôm sau đi làm</h2>
<p>Nhiều công ty tổ chức tất niên tối thứ Sáu, nhưng không phải tất cả. Nếu tiệc giữa tuần, chọn bộ không lệch môi trường công sở. Cách gọn nhất: <b>nền trơn trầm, ánh nằm trong sơn</b> (mắt mèo, nhũ mịn) chứ không nằm ở phụ kiện. Ánh trong sơn ban ngày trông nhẹ, tối lên đèn mới hiện rõ.</p>

<h2>Đặt lịch khi nào</h2>
<p>Tháng 12 và tháng 1 là mùa tiệc dày nhất năm, và năm nay Tết đến sớm nên các tiệc dồn sát nhau hơn. Làm nail trước tiệc <b>một tới hai ngày</b>, và đặt lịch sớm vì tối thứ Năm, thứ Sáu thường kín trước. Nếu tháng này bạn có ba, bốn tiệc liên tiếp, xem bài <a href="/blog/nail-di-tiec-cuoi-nam/">nail đi tiệc cuối năm</a> để chọn một bộ dùng cho cả chuỗi tiệc.</p>
<p>Tóc cũng nên tính luôn: một buổi gội đầu dưỡng sinh chiều hôm tiệc giúp tóc sạch, phồng chân tóc và đỡ mệt sau một ngày làm việc. Khung chiều tối nào còn nhận gội ở bài <a href="/blog/tiem-goi-dau-buoi-toi-binh-thanh/">gội đầu buổi tối ở Bình Thạnh</a>.</p>

<h2>Chi phí tham khảo tại VESSCA</h2>
<ul>
<li>Sơn trơn 130.000₫, sơn thạch 150.000₫, sơn mắt mèo hoặc nhũ 170.000₫.</li>
<li>Dòng sơn Hàn cao cấp (xà cừ ánh trai, nhũ Aurora Queen, mắt mèo KISS NY): 280.000₫.</li>
<li>Tráng gương thêm từ 15.000₫. Đính đá 10.000₫/viên, đá Swarovski 20.000₫/viên.</li>
<li>Nếu đang có gel cũ, phá gel 30.000₫.</li>
</ul>
<p>Bảng giá đầy đủ ở trang <a href="/bang-gia/">Bảng giá</a>. Nếu vừa có tiệc vừa có buổi chụp áo dài trong tháng, xem bài <a href="/blog/nail-tet-chup-anh-ao-dai/">mặc áo dài làm nail gì</a> để chọn một màu dùng chung.</p>'''

d.update({
  'title': 'Year end party mặc gì, làm nail gì: ghép theo dress code',
  'excerpt': 'Tiệc tất niên công ty thường có dress code, có chụp ảnh check-in, có lên sân khấu. Bài này ghép nail theo từng dress code hay gặp và theo những khoảnh khắc bàn tay lộ ra nhiều nhất.',
  'metaTitle': 'Year end party mặc gì, làm nail gì? Theo dress code | VESSCA',
  'metaDescription': 'Tiệc tất niên mặc gì, làm nail gì: ghép theo dress code đen, đen trắng, đỏ đen, kim tuyến, tiệc chủ đề. Lưu ý chụp flash, lên sân khấu, hôm sau đi làm.',
  'keywords': ['year end party mặc gì','tiệc tất niên mặc gì','nail đi tiệc tất niên','nail year end party','nail đi tiệc','tiệc tất niên công ty mặc gì'],
  'coverAlt': 'Bộ nail đi tiệc tất niên',
  'content': VI,
  'faq': [
    {'q':'Dress code đen nên làm nail màu gì?','a':'Đỏ rượu hoặc đỏ thẫm bóng là cặp kinh điển. Nếu không muốn móng nổi, chọn nude bóng kèm một đường nhũ bạc mảnh.'},
    {'q':'Đầm kim tuyến có nên đính đá lên móng không?','a':'Không. Đầm đã lấp lánh thì móng nên trơn, nude bóng hoặc cùng tông với đầm.'},
    {'q':'Nhũ có lên ảnh check-in đẹp không?','a':'Nhũ mịn thì đẹp. Nhũ hạt to bắt đèn flash thành đốm trắng, nên tránh nếu biết sẽ chụp nhiều ở backdrop.'},
    {'q':'Làm nail trước tiệc tất niên bao lâu?','a':'Một tới hai ngày, và đặt lịch sớm vì tối thứ Năm, thứ Sáu mùa tiệc thường kín trước.'},
  ],
  'updatedAt': '2026-12-08T10:00:00+07:00',
})

d['i18n']['en'].update({
  'title': 'Year-End Party: What to Wear and Which Nails, by Dress Code',
  'excerpt': 'Company year-end parties usually have a dress code, a photo backdrop and a stage. Nail pairings for each common dress code and for the moments your hands are most on show.',
  'metaTitle': 'Year-End Party Outfit & Nails by Dress Code | VESSCA',
  'metaDescription': 'What to wear to a year-end party and which nails go with it: black, black and white, red and black, sequins, themed nights. Flash photos, stage, next workday.',
  'keywords': ['year end party nails','what to wear year end party','company party manicure','holiday party nails saigon'],
  'coverAlt': 'A manicure for a year-end party',
  'content': '''<p>A company year-end party is not a night out with friends. There is usually a theme or dress code, a photo backdrop, an awards moment on stage — and you still go to work with the same nails afterwards.</p>
<h2>By dress code</h2>
<ul>
<li><b>Black — the most common:</b> wine or deep red gloss is the classic pairing; glossy nude with a thin silver line if you want less; silver or champagne cat-eye to catch the light without stones.</li>
<li><b>Black and white:</b> stay within two colours — milky white with one glossy black nail, or silver chrome.</li>
<li><b>Red and black, royal-ball style:</b> deep red or burgundy with a fine gold line.</li>
<li><b>Sequins and glitter:</b> the dress sparkles, so nails stay plain.</li>
<li><b>White, pastel, cream:</b> room for mother-of-pearl, rice-milk chrome or shimmer pink.</li>
<li><b>Themed nights:</b> gold chrome for an Oscar night; for cosplay, a plain base in the costume colour plus one detailed nail.</li>
</ul>
<h2>Three moments your hands are on show</h2>
<p><b>The photo backdrop</b> almost always uses flash: chunky glitter turns into white spots and chips become obvious. Fine shimmer, cat-eye and smooth chrome photograph better.</p>
<p><b>On stage</b> you will hold a microphone or trophy on a big screen. Keep length moderate, and choose deeper shades — coloured stage lights wash out pale pastels.</p>
<p><b>Glasses and cutlery</b>: stones at the tip knock against glasses; place them at the cuticle.</p>
<h2>Booking</h2>
<p>One to two days before. December and January are the busiest party months, and with Tết early this year parties are closer together; Thursday and Friday evenings fill first.</p>
<p>Prices at VESSCA: plain gel 130,000₫, jelly 150,000₫, cat-eye or shimmer 170,000₫, premium Korean lines 280,000₫, chrome from +15,000₫, stones 10,000₫ each. Full <a href="/en/bang-gia/">price list</a>.</p>''',
  'faq': [
    {'q':'Which nails go with a black dress code?','a':'Wine or deep red gloss; or glossy nude with a thin silver line.'},
    {'q':'Does glitter photograph well with flash?','a':'Fine shimmer does; chunky glitter turns into white spots.'},
  ],
})

d['i18n']['ko'].update({
  'title': '연말 파티 뭐 입고 어떤 네일? 드레스 코드별 조합',
  'excerpt': '회사 연말 파티에는 보통 드레스 코드, 포토월, 무대가 있습니다. 드레스 코드별 네일 조합과 손이 가장 많이 보이는 순간.',
  'metaTitle': '연말 파티 네일 — 드레스 코드별 조합 | VESSCA',
  'metaDescription': '연말 파티 드레스 코드별 네일: 블랙, 블랙앤화이트, 레드앤블랙, 스팽글, 테마 파티. 플래시 사진, 무대, 다음 날 출근까지.',
  'keywords': ['연말 파티 네일','송년회 네일','회사 파티 네일','호치민 네일'],
  'coverAlt': '연말 파티 네일',
  'content': '''<p>회사 연말 파티에는 보통 테마나 드레스 코드, 포토월, 시상 무대가 있고, 다음 날에도 같은 네일로 출근합니다.</p>
<h2>드레스 코드별</h2>
<ul>
<li><b>블랙(가장 흔함):</b> 와인 레드나 딥 레드 광택이 정석. 덜 튀고 싶다면 광택 누드에 얇은 실버 라인.</li>
<li><b>블랙앤화이트:</b> 두 색 안에서만. 밀키 화이트에 블랙 한 손가락, 또는 실버 크롬.</li>
<li><b>레드앤블랙:</b> 딥 레드나 버건디에 얇은 골드 라인.</li>
<li><b>스팽글 드레스:</b> 옷이 반짝이므로 네일은 단색.</li>
<li><b>테마 파티:</b> 오스카 나이트에는 골드 크롬.</li>
</ul>
<h2>손이 가장 많이 보이는 순간</h2>
<p><b>포토월</b>은 대부분 플래시를 씁니다. 굵은 글리터는 하얀 점이 되니 고운 펄이나 캣아이가 낫습니다. <b>무대</b>에서는 마이크와 트로피를 드니 길이는 적당히, 색은 진한 쪽이 조명에서 색을 지킵니다.</p>
<h2>예약</h2>
<p>파티 1~2일 전. 목·금 저녁이 먼저 찹니다. 가격: 단색 젤 130,000₫, 캣아이·펄 170,000₫, 한국 프리미엄 280,000₫. <a href="/ko/bang-gia/">가격표</a>.</p>''',
  'faq': [
    {'q':'블랙 드레스 코드에는 어떤 네일이 맞나요?','a':'와인 레드나 딥 레드 광택, 또는 광택 누드에 얇은 실버 라인입니다.'},
  ],
})

d['i18n']['zh'].update({
  'title': '尾牙穿什麼、做什麼美甲？依服裝規定搭配',
  'excerpt': '公司尾牙通常有服裝規定、拍照背板與上台環節。依常見服裝規定搭配美甲，以及手最常入鏡的時刻。',
  'metaTitle': '尾牙美甲 — 依服裝規定搭配 | VESSCA',
  'metaDescription': '尾牙穿什麼、做什麼美甲：全黑、黑白、紅黑、亮片、主題派對的搭配，以及閃光燈拍照、上台與隔天上班的提醒。',
  'keywords': ['尾牙美甲','年終派對美甲','公司聚會美甲','胡志明美甲'],
  'coverAlt': '尾牙美甲',
  'content': '''<p>公司尾牙通常有主題或服裝規定、拍照背板、頒獎上台，而且隔天還要帶著同一組指甲上班。</p>
<h2>依服裝規定</h2>
<ul>
<li><b>全黑（最常見）：</b>酒紅或深紅亮面是經典；想低調就用亮面裸色加一道細銀線。</li>
<li><b>黑白：</b>只用兩色，牛奶白配一指亮黑，或銀色鏡面。</li>
<li><b>紅黑：</b>深紅或酒紅配細金線。</li>
<li><b>亮片洋裝：</b>衣服已閃亮，美甲維持素色。</li>
<li><b>主題派對：</b>奧斯卡之夜適合金色鏡面。</li>
</ul>
<h2>手最常入鏡的時刻</h2>
<p><b>拍照背板</b>幾乎都用閃光燈，大顆亮片會變成白點，細珠光或貓眼較好。<b>上台</b>時要拿麥克風或獎盃，長度適中，深色在舞台燈下較能保色。</p>
<h2>預約</h2>
<p>尾牙前一到兩天，週四週五晚上最先滿。價格：素色凝膠 130,000₫、貓眼或珠光 170,000₫、韓國高階 280,000₫。<a href="/zh/bang-gia/">價目表</a>。</p>''',
  'faq': [
    {'q':'全黑服裝規定配什麼美甲？','a':'酒紅或深紅亮面，或亮面裸色加一道細銀線。'},
  ],
})

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('ok — so chu VI:', len(re.sub('<[^>]+>', ' ', d['content']).split()))
