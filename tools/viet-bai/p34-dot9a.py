# -*- coding: utf-8 -*-
"""Đợt 9a (16/12/2026) — 14 bài hẹn 15/02 → 21/02/2027. Giá: src/index.html (16/12)."""
from lib import bai, A
H = 'Hỏi & Đáp'; KT = 'Kiến thức nghề nail'; CS = 'Chăm sóc móng'; GD = 'Gội đầu & Thư giãn'; XH = 'Xu hướng & Cảm hứng'
def AL(tim, vi, en, ko, zh): return A((tim, vi, en, ko, zh), [])
BK = '<p>Đặt lịch qua <a href="/#booking">form</a> hoặc gọi 0933.528.501.</p>'
def T(en_t, en_e, en_m, en_d, en_k, en_h, en_f, ko_t, ko_e, ko_m, ko_d, ko_k, ko_h, ko_f, zh_t, zh_e, zh_m, zh_d, zh_k, zh_h, zh_f):
    return [(en_t, en_e, en_m, en_d, en_k, '<p>'+en_h+'</p>', en_f), (ko_t, ko_e, ko_m, ko_d, ko_k, '<p>'+ko_h+'</p>', ko_f), (zh_t, zh_e, zh_m, zh_d, zh_k, '<p>'+zh_h+'</p>', zh_f)]
PR = '''<table>
<thead><tr><th>Kiểu sơn</th><th>Giá phần sơn</th></tr></thead>
<tbody>
<tr><td>Sơn trơn</td><td>130.000₫</td></tr>
<tr><td>Sơn thạch</td><td>150.000₫</td></tr>
<tr><td>Mắt mèo, nhũ</td><td>170.000₫</td></tr>
</tbody>
</table>'''
def color(slug, at, cat_cover, title, excerpt, mt, md, kw, intro, skin, finish, pairs, tips, faq, tr):
    """Bài màu: dựng khung chung nhưng nội dung từng phần do bài tự cung cấp."""
    html = f'''<p>{intro}</p>

<h2>Chọn sắc theo tông da</h2>
<ul>
{skin}
</ul>
<p>Xem thêm <a href="/blog/nail-mau-gi-hop-tong-da/">nail màu gì hợp tông da</a> và <a href="/blog/chon-mau-nail-theo-gu-6-phong-cach/">chọn màu nail theo phong cách</a>.</p>

<h2>Kiểu sơn gợi ý</h2>
{PR}
<p>{finish}</p>

<h2>Màu phối đi cùng</h2>
<ul>
{pairs}
</ul>
<p>Phối thêm màu cộng 10.000₫. Xem <a href="/blog/phoi-hai-mau-gel-gia-phoi-them-bao-nhieu/">phối hai màu gel</a>.</p>

<h2>Lưu ý khi chọn và giữ màu</h2>
<ul>
{tips}
</ul>
<p>Màu thật trên bảng màu và dưới ánh sáng trắng có thể khác ảnh trên mạng, nên hãy xem màu thật trước khi chốt. Xem <a href="/blog/gel-tron-gel-thach-mat-meo-khac-nhau-the-nao/">gel trơn, thạch, mắt mèo khác nhau thế nào</a>.</p>'''+BK
    return (cat_cover, title, excerpt, mt, md, kw, html, faq, tr)

# ---- Bài 1
bai('mong-vuong-tron-squoval-la-gi-co-hop-voi-ban-khong', '2027-02-15T08:30:00+07:00', KT,
AL('rounded square nails manicure natural', 'Form móng vuông tròn gọn gàng', 'Rounded square nail shape', '라운드 스퀘어 네일 모양', '圆方形指甲'),
('Form móng vuông tròn (squoval) là gì: ưu điểm, ai hợp và cách giữ form',
 'Vuông tròn là form được nhiều người chọn vì bền và dễ dùng. Bài này giải thích form vuông tròn là gì, hợp với ai và cách giữ cho đẹp.',
 'Form móng vuông tròn squoval là gì | VESSCA',
 'Form vuông tròn (squoval): bền, dễ dùng, hợp bàn tay nhiều dáng. So với vuông, oval, almond; cách giữ form. VESSCA nail lounge Bình Thạnh.',
 ['form móng vuông tròn', 'squoval', 'móng vuông tròn là gì', 'form móng bền', 'chọn form móng'],
'''<p>Form vuông tròn, tiếng Anh thường gọi là squoval (square cộng oval), có đầu móng gần phẳng như form vuông nhưng bốn góc được bo tròn nhẹ. Đây là form được nhiều người chọn vì cân bằng giữa vẻ gọn gàng của form vuông và độ mềm của form oval.</p>

<h2>Ưu điểm của form vuông tròn</h2>
<ul>
<li><b>Bền:</b> góc bo tròn nên ít vướng vải, tóc, ít bị gãy ở góc.</li>
<li><b>Dễ dùng:</b> gõ phím, cầm đồ thoải mái.</li>
<li><b>Hợp nhiều dáng tay:</b> từ ngón ngắn đến ngón dài.</li>
<li><b>Dễ giữ form khi mọc:</b> phần móng mọc ra vẫn gọn.</li>
</ul>

<h2>So sánh nhanh với các form khác</h2>
<table>
<thead><tr><th>Form</th><th>Cảm giác</th><th>Độ bền</th></tr></thead>
<tbody>
<tr><td>Vuông</td><td>Gọn, mạnh, hiện đại</td><td>Góc dễ vướng</td></tr>
<tr><td>Vuông tròn</td><td>Cân bằng, dễ chịu</td><td>Bền, dễ dùng</td></tr>
<tr><td>Oval</td><td>Mềm, kéo dài ngón</td><td>Bền</td></tr>
<tr><td>Almond</td><td>Thanh, nhẹ nhàng</td><td>Cần độ dài vừa</td></tr>
</tbody>
</table>
<p>Xem <a href="/blog/form-mong-oval-vuong-almond/">form móng oval, vuông, almond</a> và <a href="/blog/nail-mong-ngan-tron-hay-vuong/">móng ngắn tròn hay vuông</a>.</p>

<h2>Ai hợp với form vuông tròn</h2>
<ul>
<li>Người làm văn phòng, gõ phím nhiều.</li>
<li>Người muốn nail gọn nhưng không quá nhọn.</li>
<li>Người có móng ngắn muốn trông dài hơn nhẹ nhàng.</li>
<li>Người lần đầu làm nail và chưa biết chọn form nào.</li>
</ul>

<h2>Cách giữ form đẹp</h2>
<ol>
<li>Đến fill đúng hạn để phần móng mọc ra không làm lệch form.</li>
<li>Không dũa mạnh các cạnh tại nhà.</li>
<li>Tránh dùng móng cạy đồ vì làm mẻ góc.</li>
<li>Báo kỹ thuật viên nếu bạn muốn góc tròn hơn hoặc vuông hơn.</li>
</ol>

<h2>Đổi form dần dần</h2>
<p>Nếu bạn đang dùng form vuông góc nhọn và muốn đổi, hãy làm dần qua một đến hai lần. Xem <a href="/blog/khi-nao-nen-doi-form-mong-moi/">khi nào nên đổi form móng</a> và <a href="/blog/form-mong-cho-ngon-tay-to-ban-tay-nho-hay-lon/">form móng cho ngón tay to, bàn tay nhỏ hay lớn</a>.</p>'''+BK,
[('Form vuông tròn là gì?', 'Đầu móng gần phẳng như form vuông nhưng bốn góc được bo tròn nhẹ.'), ('Form vuông tròn có bền không?', 'Có, vì góc bo tròn nên ít vướng và ít gãy.'), ('Hợp với ai?', 'Người văn phòng, người lần đầu làm nail, người muốn nail gọn.'), ('Có đổi từ vuông sang vuông tròn được không?', 'Được, nên làm dần qua một đến hai lần.')]),
*T('Rounded Square (Squoval) Nails: Pros and Who They Suit', 'Durable, easy and balanced.', 'Squoval Nail Shape | VESSCA',
   'Squoval nails are flat at the tip with softly rounded corners: durable, practical, flattering on many hands. VESSCA, Binh Thanh.',
   ['squoval nails', 'rounded square nails', 'nail salon Binh Thanh'],
   'Squoval is a square tip with rounded corners. It is sturdy and easy for typing and daily tasks. Change gradually over one or two visits if you are switching from sharp square.',
   [('What?', 'Square with round corners.'), ('Durable?', 'Yes.'), ('Switch?', 'Gradually.')],
   '라운드 스퀘어(스쿼벌) 네일 모양', '튼튼하고 균형 잡힌 모양.', '스쿼벌 네일 | VESSCA',
   '스쿼벌은 끝이 평평하고 모서리가 둥글어 튼튼하고 실용적입니다. 빈탄 VESSCA.',
   ['스쿼벌', '라운드 스퀘어', '빈탄 네일샵'],
   '스쿼벌은 스퀘어 끝에 둥근 모서리를 가진 모양으로 튼튼하고 타이핑에도 편합니다. 각진 스퀘어에서 바꾼다면 1~2회에 걸쳐 천천히 바꾸세요.',
   [('무엇?', '둥근 모서리의 스퀘어.'), ('튼튼?', '예.'), ('변경?', '천천히.')],
   '圆方形(squoval)指甲', '耐用、实用又平衡。', '圆方形指甲 | VESSCA',
   '圆方形甲尖平整、四角圆润,耐用又实用。平盛郡 VESSCA。',
   ['圆方形指甲', 'squoval', '平盛郡美甲'],
   '圆方形是方形甲尖加圆润的四角,结实且便于打字和日常活动。从尖方形转换时请分一到两次逐步调整。',
   [('是什么?', '圆角方形。'), ('耐用?', '是。'), ('转换?', '逐步。')]))

bai('rua-tay-nhieu-lam-gel-co-sao-khong', '2027-02-15T17:30:00+07:00', H,
AL('washing hands frequently soap water', 'Rửa tay nhiều trong ngày', 'Frequent hand washing', '자주 손 씻기', '频繁洗手'),
('Rửa tay nhiều trong ngày có làm gel nhanh hỏng không: cách giữ nail bền',
 'Người làm y tế, giáo dục, ẩm thực thường phải rửa tay nhiều lần. Bài này giải thích ảnh hưởng của việc rửa tay lên gel và cách giữ nail bền.',
 'Rửa tay nhiều có làm gel hỏng không | VESSCA',
 'Rửa tay nhiều làm khô da và có thể làm gel xuống cấp sớm. Cách dưỡng ẩm, lau khô, chọn form ngắn, sơn cứng móng 40.000₫. VESSCA Bình Thạnh.',
 ['rửa tay nhiều gel', 'nail cho người rửa tay nhiều', 'gel bong do nước', 'da tay khô rửa tay', 'giữ nail bền'],
'''<p>Một số công việc đòi hỏi bạn rửa tay nhiều lần trong ngày: y tế, giáo dục mầm non, nhà hàng, làm bếp, thợ làm đẹp. Câu hỏi quen thuộc là liệu gel có chịu được tần suất này. Câu trả lời thực tế: gel vẫn dùng được, nhưng bạn cần chăm sóc kỹ hơn để giữ bền.</p>

<h2>Vì sao rửa tay nhiều ảnh hưởng nail</h2>
<ul>
<li><b>Nước nóng và xà phòng:</b> làm da khô, viền móng nứt.</li>
<li><b>Cồn sát khuẩn:</b> làm khô da quanh móng.</li>
<li><b>Ẩm ướt liên tục:</b> làm móng thật mềm, gel dễ nhấc ở viền.</li>
<li><b>Chà tay mạnh:</b> gây xước, mẻ.</li>
</ul>

<h2>Cách giữ nail bền khi rửa tay nhiều</h2>
<ol>
<li><b>Lau khô kỹ sau mỗi lần rửa,</b> đặc biệt vùng viền móng.</li>
<li><b>Thoa kem tay nhanh sau khi rửa.</b> Giữ lọ nhỏ ở bàn làm việc.</li>
<li><b>Dầu dưỡng viền móng mỗi tối.</b> Xem <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li><b>Chọn form ngắn, gọn,</b> như vuông tròn hoặc oval ngắn. Xem <a href="/blog/mong-vuong-tron-squoval-la-gi-co-hop-voi-ban-khong/">form vuông tròn là gì</a>.</li>
<li><b>Dùng nước ấm thay vì nước quá nóng.</b></li>
<li><b>Đến fill đúng hạn,</b> không để gel nhấc lâu.</li>
</ol>

<h2>Lớp nền chắc cho móng thật dễ mềm</h2>
<p>Nếu móng bạn mềm khi gặp nước, hãy hỏi kỹ thuật viên về lớp gel dày vừa vặn, sơn cứng móng (40.000₫) hoặc tạo cầu móng (60.000₫ đến 80.000₫). Xem <a href="/blog/mong-tay-mem-de-uon-nguyen-nhan-cach-cham-soc/">móng tay mềm, dễ uốn cong</a> và <a href="/blog/nail-cho-nguoi-hay-tiep-xuc-nuoc/">nail cho người hay tiếp xúc nước</a>.</p>

<h2>Bảng chọn nhanh theo nghề</h2>
<table>
<thead><tr><th>Công việc</th><th>Gợi ý</th></tr></thead>
<tbody>
<tr><td>Y tế, điều dưỡng</td><td>Form ngắn, màu nhạt, bề mặt gọn; theo quy định nơi làm</td></tr>
<tr><td>Giáo viên mầm non</td><td>Form ngắn, tránh đá và charm</td></tr>
<tr><td>Nhà hàng, bếp</td><td>Màu đậm vừa, đeo găng khi cần, lưu ý quy định vệ sinh</td></tr>
<tr><td>Thợ làm đẹp</td><td>Gel gọn, tránh chi tiết nhọn</td></tr>
</tbody>
</table>
<p>Một số nơi làm việc có quy định riêng về móng; hãy kiểm tra trước khi chọn.</p>

<h2>Khi da nứt hoặc đau</h2>
<p>Nếu da nứt sâu, đỏ, đau hoặc có dấu hiệu nhiễm trùng, hãy đi khám. Xem thêm <a href="/blog/da-tay-kho-nut-ne/">da tay khô, nứt nẻ</a>.</p>'''+BK,
[('Rửa tay nhiều có làm gel hỏng không?', 'Có thể làm gel xuống cấp sớm hơn, nhưng chăm sóc đúng cách vẫn giữ bền.'), ('Nên làm gì sau khi rửa tay?', 'Lau khô kỹ và thoa kem tay.'), ('Sơn cứng móng giá bao nhiêu?', '40.000₫.'), ('Form nào tốt cho người rửa tay nhiều?', 'Form ngắn, vuông tròn hoặc oval ngắn.')]),
*T('Frequent Hand Washing and Gel Nails', 'How to keep nails durable.', 'Hand Washing and Gel | VESSCA',
   'Frequent washing dries skin and can wear gel faster. Dry well, moisturize, keep nails short; hardener is 40,000₫. VESSCA, Binh Thanh.',
   ['hand washing gel nails', 'durable nails', 'nail salon Binh Thanh'],
   'Dry your hands well, moisturize after washing, oil cuticles nightly, keep a short shape and refill on time. Nail hardener at VESSCA is 40,000₫.',
   [('Dry?', 'Well.'), ('Shape?', 'Short.'), ('Hardener?', '40,000₫.')],
   '자주 손을 씻으면 젤네일이 상할까요', '튼튼하게 유지하는 방법.', '손 씻기와 젤 | VESSCA',
   '자주 씻으면 피부가 건조해지고 젤이 빨리 닳을 수 있습니다. 잘 말리고 보습하세요. 강화 40,000₫.',
   ['손 씻기 젤', '튼튼한 네일', '빈탄 네일샵'],
   '손을 잘 말리고 씻은 뒤 보습하며 밤마다 큐티클 오일을 바르고 짧은 모양을 유지하세요. VESSCA 손톱 강화는 40,000₫.',
   [('말리기?', '꼼꼼히.'), ('모양?', '짧게.'), ('강화?', '40,000₫.')],
   '频繁洗手会让凝胶更容易坏吗', '如何保持持久。', '洗手与凝胶 | VESSCA',
   '频繁洗手使皮肤干燥,凝胶可能更快磨损。擦干、保湿、短形;加固 40,000₫。平盛郡 VESSCA。',
   ['洗手凝胶', '耐用美甲', '平盛郡美甲'],
   '洗手后擦干并保湿,每晚涂甲沟油,保持短形并按时补做。VESSCA 加固甲面 40,000₫。',
   [('擦干?', '要。'), ('形状?', '短。'), ('加固?', '40,000₫。')]))

# ---- Bài màu: dùng khung
def add_color(slug, at, cover, kw_en, t, ex, mt, md, kw, intro, skin, finish, pairs, tips, faq, tr):
    c = color(slug, at, cover, t, ex, mt, md, kw, intro, skin, finish, pairs, tips, faq, tr)
    cov, title, excerpt, mt, md, kw, html, faq, tr = c
    bai(slug, at, XH, cov, (title, excerpt, mt, md, kw, html, faq), *tr)

add_color('nail-mau-xanh-pastel-baby-blue-nhe-nhang', '2027-02-16T08:30:00+07:00',
 AL('baby blue pastel nails soft sky', 'Bộ nail xanh pastel baby blue', 'Soft baby blue nails', '부드러운 베이비 블루 네일', '柔和天蓝色美甲'), '',
 'Nail xanh pastel baby blue: mát, nhẹ và dễ mặc quanh năm',
 'Xanh baby blue là sắc xanh dương nhạt, mát và trong trẻo. Bài này gợi ý cách chọn sắc hợp da, kiểu sơn và màu phối.',
 'Nail xanh pastel baby blue: mát, nhẹ | VESSCA',
 'Nail baby blue hợp da sáng và trung bình, sơn thạch hoặc trơn, phối trắng sữa, bạc, hồng nhạt. Giá từ 130.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['nail xanh pastel', 'nail baby blue', 'nail xanh dương nhạt', 'nail màu mát', 'nail xanh thạch'],
 'Baby blue là sắc xanh dương nhạt, gần màu trời sau mưa: mát, sạch và dịu mắt. Trong khí hậu nóng của Sài Gòn, một bộ nail màu này giúp đôi tay trông nhẹ nhàng, đồng thời dễ phối với hầu hết trang phục từ trắng, denim đến be.',
 '<li><b>Da sáng:</b> baby blue hơi ngả tím hoặc lạnh, trông sạch và trong.</li>\n<li><b>Da trung bình:</b> baby blue ngả xanh ngọc nhẹ, giúp da trông tươi hơn.</li>\n<li><b>Da ngăm:</b> chọn xanh đậm hơn một nấc hoặc sơn thạch xanh để màu lên rõ.</li>',
 'Sơn thạch rất hợp với baby blue vì độ trong làm màu nhìn như nước. Sơn trơn cho màu đặc, sạch và rõ hơn. Xem <a href="/blog/nail-thach-han-quoc/">nail thạch Hàn Quốc</a>.',
 '<li>Trắng sữa: sạch, mát.</li>\n<li>Bạc, xà cừ: ánh lạnh hiện đại.</li>\n<li>Hồng nhạt: ngọt, đối lập nhẹ.</li>\n<li>Xem thêm <a href="/blog/nail-mau-xanh-bien/">nail màu xanh biển</a> và <a href="/blog/nail-mau-xanh-mint-bac-ha-mat-lanh/">nail xanh mint</a>.</li>',
 '<li>Màu nhạt cần nền móng đều và thường hai đến ba lớp.</li>\n<li>Xanh nhạt dễ lộ vết ố nếu tiếp xúc nghệ, nước màu; hãy giữ móng sạch.</li>\n<li>Dưỡng viền móng để viền da sạch.</li>\n<li>Hợp đi biển, du lịch. Xem <a href="/blog/nail-di-bien-du-lich/">nail đi biển du lịch</a>.</li>',
 [('Baby blue hợp da nào?', 'Hợp da sáng và trung bình; da ngăm nên chọn sắc đậm hơn hoặc sơn thạch.'), ('Nên chọn sơn thạch hay trơn?', 'Thạch trong như nước, trơn đặc và sạch.'), ('Phối với màu nào?', 'Trắng sữa, bạc hoặc hồng nhạt.'), ('Giá bao nhiêu?', 'Từ 130.000₫ cho phần sơn trơn.')],
 T('Baby Blue Pastel Nails', 'Cool, light and easy to wear.', 'Baby Blue Nails | VESSCA',
   'Baby blue suits fair to medium skin. Solid 130,000₫, jelly 150,000₫. Pair with milky white or silver. VESSCA, Binh Thanh.',
   ['baby blue nails', 'pastel blue nails', 'nail salon Binh Thanh'],
   'Baby blue looks cool and clean. Jelly (150,000₫) looks like water; solid (130,000₫) is opaque. Pair with milky white, silver or pale pink.',
   [('Skin?', 'Fair to medium.'), ('Price?', 'From 130,000₫.'), ('Pair?', 'White, silver.')],
   '베이비 블루 파스텔 네일', '시원하고 가볍게.', '베이비 블루 네일 | VESSCA',
   '베이비 블루는 밝은~보통 피부에 어울립니다. 솔리드 130,000₫, 젤리 150,000₫. 빈탄 VESSCA.',
   ['베이비 블루', '파스텔 블루', '빈탄 네일샵'],
   '시원하고 깨끗한 컬러입니다. 젤리(150,000₫)는 물처럼 보이고 솔리드(130,000₫)는 불투명합니다. 밀키 화이트, 실버, 연핑크와 조합하세요.',
   [('피부?', '밝음~보통.'), ('가격?', '130,000₫~.'), ('조합?', '화이트·실버.')],
   '天蓝色粉彩美甲', '清凉轻盈易搭配。', '天蓝色美甲 | VESSCA',
   '天蓝色适合肤白到中等。纯色 130,000₫,果冻 150,000₫。平盛郡 VESSCA。',
   ['天蓝色美甲', '粉蓝美甲', '平盛郡美甲'],
   '天蓝色清凉干净。果冻(150,000₫)像水,纯色(130,000₫)不透明。可搭奶白、银色或浅粉。',
   [('肤色?', '白到中等。'), ('价格?', '130,000₫ 起。'), ('搭配?', '奶白、银。')]))

bai('mong-bi-ngam-mau-sau-khi-lam-nail-do-xu-ly', '2027-02-16T17:30:00+07:00', CS,
AL('nails stained red yellow after polish', 'Móng ngả màu sau khi tháo gel màu đậm', 'Nails stained after removing dark gel', '진한 젤 제거 후 손톱 착색', '卸除深色凝胶后的指甲染色'),
('Móng ngả vàng, ngả đỏ sau khi tháo gel màu đậm: nguyên nhân và cách xử lý',
 'Sau khi tháo bộ nail đỏ hoặc màu đậm, nhiều người thấy móng thật hơi ngả màu. Bài này giải thích nguyên nhân thường gặp và cách xử lý nhẹ nhàng.',
 'Móng ngả màu sau khi tháo gel màu đậm: xử lý | VESSCA',
 'Móng ngả vàng, đỏ sau gel màu đậm: do sắc tố, tháo gel, ố thực phẩm. Cách xử lý nhẹ, dưỡng móng, dùng lớp nền trong. VESSCA nail lounge Bình Thạnh.',
 ['móng bị ngả màu', 'móng ngả vàng sau tháo gel', 'móng bị ố đỏ', 'móng ố vàng', 'lớp nền gel trong'],
'''<p>Sau khi tháo một bộ gel màu đậm, nhất là đỏ, nâu hoặc xanh đậm, nhiều người nhận thấy móng thật hơi ngả vàng hoặc ngả đỏ. Điều này thường làm họ lo, nhưng đa số trường hợp là hiện tượng nhẹ và có thể cải thiện.</p>

<h2>Nguyên nhân thường gặp</h2>
<ul>
<li><b>Sắc tố bám lên bề mặt móng:</b> màu đậm có thể để lại sắc nhẹ, nhất là khi lớp nền mỏng.</li>
<li><b>Lớp keratin bề mặt bị ngả:</b> do tiếp xúc ánh sáng và thực phẩm màu.</li>
<li><b>Tháo gel mạnh tay:</b> làm bề mặt móng thô và dễ bám màu.</li>
<li><b>Ố từ thực phẩm:</b> nghệ, nước màu, thuốc nhuộm.</li>
</ul>
<p>Xem thêm <a href="/blog/mong-tay-bi-o-vang/">móng tay bị ố vàng</a> và <a href="/blog/giu-nail-sach-khi-an-uong-ngay-tet/">giữ nail sạch khi nấu nướng</a>.</p>

<h2>Cách xử lý nhẹ nhàng</h2>
<ol>
<li><b>Cho móng nghỉ vài ngày</b> và để móng thở.</li>
<li><b>Dưỡng ẩm và dầu viền móng</b> mỗi tối. Xem <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li><b>Tránh chà mạnh</b> hoặc dùng chất tẩy gắt.</li>
<li><b>Sắc nhẹ sẽ phai dần</b> khi móng mọc ra.</li>
<li>Nếu cần trình bày gọn, có thể dùng sơn nền trong hoặc màu nude nhẹ che.</li>
</ol>

<h2>Phòng ngừa cho lần sau</h2>
<ul>
<li>Dùng lớp nền (base coat) chất lượng, đủ dày. Xem <a href="/blog/base-coat-top-coat-la-gi/">base coat, top coat là gì</a>.</li>
<li>Chọn lớp gel dày vừa vặn. Xem <a href="/blog/lop-gel-day-vua-form-om-sat-la-gi/">lớp gel dày vừa, form ôm sát</a>.</li>
<li>Tháo gel đúng cách tại tiệm; phá gel từ 30.000₫ đến 60.000₫. Xem <a href="/blog/pha-gel-thao-gel-gia-bao-nhieu-tai-tiem/">phá gel giá bao nhiêu</a>.</li>
<li>Xen kẽ màu đậm với màu nhạt hoặc cho móng nghỉ.</li>
</ul>

<h2>Khi nào cần đi khám</h2>
<p>Nếu móng đổi màu đột ngột, có đốm đen, sọc nâu, dày lên bất thường, đau hoặc chảy dịch, hãy đi khám bác sĩ thay vì tự xử lý. Xem <a href="/blog/nam-mong-dau-hieu/">nấm móng, dấu hiệu</a> để biết thêm các dấu hiệu bất thường.</p>

<h2>Làm tiếp bộ mới</h2>
<p>Khi móng ngả nhẹ, bạn vẫn làm gel mới bình thường, chỉ cần báo kỹ thuật viên. Màu đậm, nhũ hoặc mắt mèo sẽ che sắc nền.</p>'''+BK,
[('Vì sao móng ngả vàng sau khi tháo gel đậm?', 'Do sắc tố bám bề mặt, tháo gel mạnh tay hoặc ố từ thực phẩm.'), ('Có tự hết không?', 'Sắc nhẹ thường phai dần khi móng mọc ra.'), ('Khi nào cần đi khám?', 'Khi móng đổi màu đột ngột, có đốm đen, sọc nâu hoặc đau.'), ('Làm sao phòng ngừa?', 'Dùng base coat chất lượng, lớp gel đủ dày và tháo gel đúng cách.')]),
*T('Nails Stained After Removing Dark Gel', 'Causes and gentle fixes.', 'Stained Nails After Gel | VESSCA',
   'Slight yellow or red tint after dark gel is often surface pigment. Rest, moisturize and use a good base coat. VESSCA, Binh Thanh.',
   ['stained nails', 'nail discoloration', 'nail salon Binh Thanh'],
   'Dark gel can leave a slight tint on the nail surface. Let nails rest, moisturize, avoid harsh scrubbing and use a good base coat next time. See a doctor for sudden dark spots or pain.',
   [('Cause?', 'Surface pigment.'), ('Fix?', 'Rest, oil.'), ('Doctor?', 'Sudden changes.')],
   '진한 젤 제거 후 손톱 착색', '원인과 순한 해결법.', '젤 제거 후 착색 | VESSCA',
   '진한 젤 후 약한 착색은 표면 색소일 수 있습니다. 쉬게 하고 보습하세요. 빈탄 VESSCA.',
   ['손톱 착색', '손톱 변색', '빈탄 네일샵'],
   '진한 젤은 손톱 표면에 약한 색을 남길 수 있습니다. 손톱을 쉬게 하고 보습하며 강하게 문지르지 마세요. 갑작스러운 검은 점이나 통증은 진료받으세요.',
   [('원인?', '표면 색소.'), ('해결?', '휴식·오일.'), ('병원?', '급변 시.')],
   '卸除深色凝胶后指甲染色', '原因与温和处理。', '卸甲后染色 | VESSCA',
   '深色凝胶后轻微黄红多为表面色素。让甲休息并保湿。平盛郡 VESSCA。',
   ['指甲染色', '指甲变色', '平盛郡美甲'],
   '深色凝胶可能在甲面留下轻微色素。让指甲休息、保湿,避免用力搓洗,下次使用优质底胶。突然出现黑点或疼痛请就医。',
   [('原因?', '表面色素。'), ('处理?', '休息、涂油。'), ('就医?', '突然变化。')]))

add_color('nail-mau-trang-ngoc-trai-pearl-thanh-lich', '2027-02-17T08:30:00+07:00',
 AL('pearl white shimmer nails elegant', 'Bộ nail trắng ngọc trai ánh nhẹ', 'Pearl white shimmer nails', '진주 화이트 네일', '珍珠白微光美甲'), '',
 'Nail trắng ngọc trai (pearl): ánh nhẹ, thanh lịch và hợp dịp trang trọng',
 'Trắng ngọc trai là sắc trắng sữa có ánh xà cừ nhẹ. Bài này gợi ý cách chọn, kiểu sơn và những dịp hợp.',
 'Nail trắng ngọc trai pearl: ánh nhẹ, thanh lịch | VESSCA',
 'Nail trắng ngọc trai ánh xà cừ hợp mọi tông da, mắt mèo hoặc nhũ nhẹ 170.000₫, phối nude, hồng sữa. Hợp cưới, tiệc, công sở. VESSCA Bình Thạnh.',
 ['nail trắng ngọc trai', 'nail pearl', 'nail xà cừ', 'nail trắng ánh', 'nail cô dâu'],
 'Trắng ngọc trai là sắc trắng sữa pha ánh xà cừ, nhìn như bề mặt viên ngọc: sáng, mềm và thanh lịch. Màu này không lòe loẹt nhưng luôn có chút ánh khi bạn cử động tay, rất hợp những dịp cần vẻ trang nhã.',
 '<li><b>Da sáng:</b> ngọc trai hơi hồng, mềm và dịu.</li>\n<li><b>Da trung bình:</b> ngọc trai ngả kem, ấm và tự nhiên.</li>\n<li><b>Da ngăm:</b> ngọc trai ánh bạc hoặc champagne để màu không bị lạt.</li>',
 'Kiểu mắt mèo hoặc nhũ ánh nhẹ (170.000₫) cho hiệu ứng ngọc trai rõ nhất. Sơn trơn trắng sữa (130.000₫) kèm lớp nhũ mỏng cũng cho cảm giác tương tự. Xem <a href="/blog/nail-mau-trang-sua-dinh-da/">nail màu trắng sữa đính đá</a> và <a href="/blog/nail-trang-guong/">nail tráng gương</a>.',
 '<li>Nude, be kem: nhẹ và sạch.</li>\n<li>Hồng sữa: ngọt, dịu.</li>\n<li>Champagne: ấm, sang.</li>\n<li>Một viên đá nhỏ ở chân móng. Xem <a href="/blog/nail-dinh-da-kieu-han/">nail đính đá kiểu Hàn</a>.</li>',
 '<li>Hợp đám cưới, tiệc, công sở trang trọng. Xem <a href="/blog/nail-co-dau-kieu-han/">nail cô dâu kiểu Hàn</a>.</li>\n<li>Màu sáng dễ lộ vết ố; giữ móng sạch.</li>\n<li>Cần bề mặt móng đều để ánh lên đẹp.</li>\n<li>Dưỡng viền móng mỗi tối để viền da sạch.</li>',
 [('Trắng ngọc trai là màu gì?', 'Trắng sữa có ánh xà cừ nhẹ như viên ngọc.'), ('Sơn kiểu nào lên đẹp nhất?', 'Mắt mèo hoặc nhũ ánh nhẹ 170.000₫.'), ('Hợp dịp nào?', 'Đám cưới, tiệc, công sở trang trọng.'), ('Phối với màu nào?', 'Nude, hồng sữa hoặc champagne.')],
 T('Pearl White Nails', 'Soft shimmer and quiet elegance.', 'Pearl White Nails | VESSCA',
   'Pearl white nails suit every skin tone. Shimmer or cat-eye from 170,000₫; pair with nude or pink. VESSCA, Binh Thanh.',
   ['pearl nails', 'white shimmer nails', 'nail salon Binh Thanh'],
   'Pearl white is milky white with a soft pearlescent shine. Cat-eye or shimmer gel (170,000₫) gives the strongest effect. Suitable for weddings, parties and formal offices.',
   [('Finish?', 'Shimmer or cat-eye.'), ('Price?', '170,000₫.'), ('Occasion?', 'Formal.')],
   '펄 화이트(진주) 네일', '은은한 광택과 우아함.', '진주 화이트 네일 | VESSCA',
   '진주 화이트는 모든 피부에 어울립니다. 글리터·캣아이 170,000₫. 빈탄 VESSCA.',
   ['진주 네일', '화이트 펄', '빈탄 네일샵'],
   '펄 화이트는 은은한 진주빛이 도는 밀키 화이트입니다. 캣아이나 글리터 젤(170,000₫)이 가장 효과적이며 결혼식, 파티, 격식 있는 사무실에 어울립니다.',
   [('마감?', '글리터·캣아이.'), ('가격?', '170,000₫.'), ('자리?', '격식.')],
   '珍珠白美甲', '微光与优雅。', '珍珠白美甲 | VESSCA',
   '珍珠白适合各种肤色。微光或猫眼 170,000₫,搭裸色或粉色。平盛郡 VESSCA。',
   ['珍珠美甲', '白色微光美甲', '平盛郡美甲'],
   '珍珠白是带柔和珠光的奶白色。猫眼或闪光凝胶(170,000₫)效果最明显,适合婚礼、派对和正式办公室。',
   [('质感?', '微光或猫眼。'), ('价格?', '170,000₫。'), ('场合?', '正式。')]))

bai('goi-dau-buoi-toi-thu-gian-truoc-khi-ngu', '2027-02-17T17:30:00+07:00', GD,
AL('evening relax candle towel bedtime', 'Buổi tối thư giãn trước khi nghỉ ngơi', 'An evening to unwind before rest', '잠들기 전 저녁 휴식', '睡前傍晚放松'),
('Gội đầu thư giãn buổi tối: lợi ích, chọn giờ và gói phù hợp',
 'Nhiều người chọn buổi tối để gội đầu thư giãn sau ngày làm việc. Bài này gợi ý cách chọn gói, giờ phù hợp và những điều cần lưu ý.',
 'Gội đầu thư giãn buổi tối: chọn gói, giờ | VESSCA',
 'Gội đầu thư giãn buổi tối sau giờ làm: gói 50 phút từ 229.000₫, gói 75 phút từ 419.000₫, massage cổ vai gáy 89.000₫. VESSCA mở đến 20:30.',
 ['gội đầu buổi tối', 'gội đầu sau giờ làm', 'gội đầu thư giãn tối', 'massage đầu buổi tối', 'gội đầu Bình Thạnh'],
'''<p>Với nhiều người, buổi tối là lúc duy nhất họ có thời gian cho mình sau ngày làm việc. Một buổi gội đầu thư giãn lúc này không chỉ làm sạch mà còn là cách để cơ thể chuyển từ nhịp công việc sang nhịp nghỉ ngơi.</p>

<h2>Vì sao nhiều người chọn buổi tối</h2>
<ul>
<li>Xong việc, đầu óc không còn phải chạy deadline.</li>
<li>Có thời gian ngồi lâu mà không phải vội.</li>
<li>Về nhà có thể nghỉ ngay.</li>
</ul>

<h2>Chọn gói và giờ</h2>
<p>VESSCA mở cửa từ 9:00 đến 20:30 mỗi ngày. Nếu bạn muốn gói dài, hãy đến sớm hơn để buổi gội kết thúc trước giờ đóng cửa.</p>
<table>
<thead><tr><th>Gói</th><th>Thời gian</th><th>Giá (theo dầu gội)</th></tr></thead>
<tbody>
<tr><td>Gói 1 Gội sạch thơm</td><td>30 phút</td><td>99.000₫ / 129.000₫ / 149.000₫</td></tr>
<tr><td>Gói 2 Massage chăm da đầu</td><td>50 phút</td><td>229.000₫ / 259.000₫ / 279.000₫</td></tr>
<tr><td>Gói 3 Chăm da mặt</td><td>50 phút</td><td>269.000₫ / 299.000₫ / 319.000₫</td></tr>
<tr><td>Gói 4 Thiên đường</td><td>75 phút</td><td>419.000₫ / 449.000₫ / 469.000₫</td></tr>
</tbody>
</table>
<p>Ba mức giá ứng với ba loại dầu gội: Nguyên Xuân, gừng sả, Unove. Xem <a href="/blog/chon-dau-goi-nguyen-xuan-gung-sa-unove/">chọn dầu gội</a> và <a href="/blog/goi-thien-duong-75-phut/">gói Thiên đường 75 phút</a>.</p>

<h2>Lưu ý về tóc ướt buổi tối</h2>
<ul>
<li>Sấy tóc khô vừa phải trước khi ra ngoài, nhất là khi đi xe máy buổi tối.</li>
<li>Mang theo khăn nhỏ hoặc mũ.</li>
<li>Không nên đi ngay vào máy lạnh lạnh khi tóc còn ướt.</li>
</ul>

<h2>Kết hợp với làm nail</h2>
<p>Nếu bạn làm nail trước, hãy tính thời gian để cả hai xong trước giờ đóng cửa. Xem <a href="/blog/nail-va-goi-dau-cung-mot-buoi/">nail và gội đầu cùng một buổi</a> và <a href="/blog/chon-gio-lam-nail-sang-hay-chieu/">nên làm nail buổi sáng hay chiều</a>.</p>

<h2>Đây là chăm sóc thư giãn</h2>
<p>Gội đầu thư giãn không phải là điều trị. Nếu bạn gặp vấn đề về giấc ngủ hoặc sức khỏe kéo dài, hãy hỏi bác sĩ. Xem thêm <a href="/blog/goi-dau-cho-nguoi-ngoi-may-lanh-nhieu/">gội đầu cho người ngồi máy lạnh nhiều</a>.</p>'''+BK,
[('Gội đầu buổi tối được không?', 'Được, tiệm mở đến 20:30 mỗi ngày; nên đặt giờ để kịp kết thúc.'), ('Gói nào hợp buổi tối?', 'Gói 2 (50 phút) hoặc Gói 4 (75 phút) nếu muốn nghỉ trọn vẹn.'), ('Massage cổ vai gáy lẻ giá bao nhiêu?', '89.000₫ trong 15 phút.'), ('Cần lưu ý gì với tóc ướt?', 'Sấy vừa khô trước khi ra ngoài và tránh gió lạnh.')]),
*T('Relaxing Evening Head Wash', 'Packages, timing and tips.', 'Evening Head Wash | VESSCA',
   'Unwind after work: 50-minute package from 229,000₫, 75-minute package from 419,000₫. Open until 20:30. VESSCA, Binh Thanh.',
   ['evening head wash', 'after work relax', 'Binh Thanh'],
   'Evenings are popular for unwinding. Book a time that finishes before 20:30 and dry your hair well before going out. A 15-minute neck and shoulder massage is 89,000₫.',
   [('Hours?', 'Until 20:30.'), ('75 min?', 'From 419,000₫.'), ('Dry hair?', 'Yes.')],
   '저녁 헤드 워시', '패키지, 시간, 팁.', '저녁 헤드 워시 | VESSCA',
   '퇴근 후 휴식: 50분 229,000₫~, 75분 419,000₫~. 20:30까지. 빈탄 VESSCA.',
   ['저녁 헤드 워시', '퇴근 후 휴식', '빈탄'],
   '저녁은 휴식하기 좋은 시간입니다. 20:30 전에 끝나도록 예약하고 외출 전 머리를 잘 말리세요. 15분 목·어깨 마사지는 89,000₫.',
   [('영업?', '20:30까지.'), ('75분?', '419,000₫~.'), ('말리기?', '예.')],
   '晚间放松洗头', '套餐、时间与提示。', '晚间洗头 | VESSCA',
   '下班后放松:50 分钟 229,000₫ 起,75 分钟 419,000₫ 起。营业至 20:30。平盛郡 VESSCA。',
   ['晚间洗头', '下班放松', '平盛郡'],
   '晚上适合放松。请预约能在 20:30 前结束的时段,外出前吹干头发。15 分钟颈肩按摩 89,000₫。',
   [('营业?', '至 20:30。'), ('75 分钟?', '419,000₫ 起。'), ('吹干?', '要。')]))

add_color('nail-mau-hong-dat-dusty-rose-tram-diu', '2027-02-18T08:30:00+07:00',
 AL('dusty rose muted pink nails', 'Bộ nail hồng đất dusty rose', 'Dusty rose muted pink nails', '더스티 로즈 네일', '灰粉玫瑰色美甲'), '',
 'Nail hồng đất (dusty rose): trầm, dịu và sang hơn hồng thường',
 'Hồng đất là sắc hồng pha nâu và xám, trầm và dịu. Bài này gợi ý cách chọn sắc, kiểu sơn và màu phối.',
 'Nail hồng đất dusty rose: trầm, dịu, sang | VESSCA',
 'Nail hồng đất hợp da trung bình và ngăm, thạch hoặc trơn, phối be, nâu, trắng ngà. Giá từ 130.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['nail hồng đất', 'nail dusty rose', 'nail hồng trầm', 'nail hồng nâu', 'nail hồng khói'],
 'Hồng đất, hay dusty rose, là sắc hồng pha nâu và chút xám, nhìn như cánh hoa hồng đã phai nhẹ. Màu này trầm, dịu và trưởng thành hơn hồng sữa hay hồng pastel, nên rất hợp những ai thích sự nhẹ nhàng nhưng không quá ngọt.',
 '<li><b>Da sáng:</b> hồng đất hơi lạnh, mềm và sang.</li>\n<li><b>Da trung bình:</b> hồng đất ấm, hơi nâu, rất tôn da.</li>\n<li><b>Da ngăm:</b> hồng đất đậm hoặc hồng nâu, nhìn rất quý.</li>',
 'Sơn trơn cho màu trầm và đều; sơn thạch cho cảm giác mềm, ánh nhẹ. Xem <a href="/blog/nail-mau-hong-sua-kieu-han/">nail hồng sữa kiểu Hàn</a> để so sánh.',
 '<li>Be kem, trắng ngà: nhẹ và sạch.</li>\n<li>Nâu trà: đồng tông ấm. Xem <a href="/blog/nail-mau-nau-tra/">nail màu nâu trà</a>.</li>\n<li>Champagne: thêm chút ánh.</li>',
 '<li>Hợp công sở, tiệc nhẹ, chụp ảnh. Xem <a href="/blog/nail-van-phong-kieu-han/">nail văn phòng kiểu Hàn</a>.</li>\n<li>Màu trầm ít lộ xước hơn màu sáng.</li>\n<li>Dưỡng viền móng để viền da sạch.</li>\n<li>Đừng chọn quá nhạt nếu da bạn ngăm; hãy thử trên tay.</li>',
 [('Hồng đất là màu gì?', 'Hồng pha nâu và xám, trầm và dịu.'), ('Hợp da nào?', 'Hợp nhiều tông, nhất là da trung bình và ngăm.'), ('Phối với màu nào?', 'Be kem, trắng ngà, nâu trà hoặc champagne.'), ('Giá bao nhiêu?', 'Từ 130.000₫ cho phần sơn trơn.')],
 T('Dusty Rose Nails', 'Muted, soft and more grown-up than pastel pink.', 'Dusty Rose Nails | VESSCA',
   'Dusty rose suits medium and deeper skin. Solid 130,000₫, jelly 150,000₫. Pair with beige or tea brown. VESSCA, Binh Thanh.',
   ['dusty rose nails', 'muted pink nails', 'nail salon Binh Thanh'],
   'Dusty rose is a pink with brown and gray notes: muted and soft. Solid is 130,000₫, jelly 150,000₫. Pair with beige, ivory or tea brown.',
   [('Skin?', 'Medium to deep.'), ('Price?', 'From 130,000₫.'), ('Pair?', 'Beige, brown.')],
   '더스티 로즈 네일', '차분하고 부드럽게.', '더스티 로즈 네일 | VESSCA',
   '더스티 로즈는 보통~어두운 피부에 어울립니다. 솔리드 130,000₫, 젤리 150,000₫. 빈탄 VESSCA.',
   ['더스티 로즈', '뮤트 핑크', '빈탄 네일샵'],
   '브라운과 그레이 느낌이 섞인 차분한 핑크입니다. 솔리드 130,000₫, 젤리 150,000₫. 베이지, 아이보리, 티 브라운과 조합하세요.',
   [('피부?', '보통~어두움.'), ('가격?', '130,000₫~.'), ('조합?', '베이지·브라운.')],
   '灰粉玫瑰色美甲', '低调柔和,比粉彩粉更成熟。', '灰玫瑰美甲 | VESSCA',
   '灰玫瑰适合中等和偏深肤色。纯色 130,000₫,果冻 150,000₫。平盛郡 VESSCA。',
   ['灰玫瑰美甲', '低饱和粉色', '平盛郡美甲'],
   '灰玫瑰是带棕与灰调的粉色,低调柔和。纯色 130,000₫,果冻 150,000₫。可搭米色、象牙白或茶棕。',
   [('肤色?', '中等到深。'), ('价格?', '130,000₫ 起。'), ('搭配?', '米、棕。')]))

bai('nail-mua-nong-ra-mo-hoi-gel-co-bong-khong', '2027-02-18T17:30:00+07:00', H,
AL('hot sunny weather summer sweat hands', 'Trời nóng, tay ra mồ hôi', 'Hot weather and sweaty hands', '더운 날 땀 나는 손', '炎热天气手出汗'),
('Trời nóng tay ra mồ hôi nhiều, gel có bong nhanh hơn không và cách giữ nail',
 'Thời tiết nóng ẩm của Sài Gòn khiến nhiều người lo gel dễ bong. Bài này giải thích tác động của mồ hôi và nóng, kèm mẹo giữ nail bền.',
 'Tay ra mồ hôi, gel có bong nhanh hơn không | VESSCA',
 'Nóng ẩm Sài Gòn, tay ra mồ hôi: gel có thể bám kém hơn nếu da tay ẩm. Cách giữ nail bền, chọn form gọn, lau khô tay. VESSCA Bình Thạnh.',
 ['tay ra mồ hôi làm nail', 'gel bong do nóng', 'làm nail mùa nóng', 'nail Sài Gòn nóng', 'giữ nail mùa hè'],
'''<p>Sài Gòn nóng ẩm quanh năm, và nhiều người ra mồ hôi tay khi trời oi. Câu hỏi thường gặp là liệu gel có dễ bong hơn trong thời tiết này. Câu trả lời: nóng và ẩm có thể ảnh hưởng, nhưng chăm sóc đúng cách giúp bạn giữ nail bền.</p>

<h2>Mồ hôi ảnh hưởng gel thế nào</h2>
<ul>
<li>Da quanh móng ẩm liên tục làm gel dễ nhấc ở viền.</li>
<li>Mồ hôi có muối, có thể làm da khô và viền móng nứt.</li>
<li>Nóng làm da tay mềm, dễ trượt và mòn.</li>
</ul>
<p>Đây là yếu tố có thể ảnh hưởng, nhưng không phải ai cũng gặp vấn đề như nhau. Phụ thuộc cơ địa, nghề nghiệp và cách chăm sóc.</p>

<h2>Cách giữ nail bền khi trời nóng</h2>
<ol>
<li><b>Lau khô tay thường xuyên</b> bằng khăn giấy mềm, nhất là viền móng.</li>
<li><b>Dùng kem tay mỏng nhẹ</b> thay vì kem quá béo.</li>
<li><b>Dưỡng viền móng buổi tối</b> để da không khô nứt. Xem <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li><b>Chọn form ngắn, gọn</b> để ít bị va chạm. Xem <a href="/blog/nail-mong-ngan-kieu-han/">nail móng ngắn kiểu Hàn</a>.</li>
<li><b>Tránh ngâm nước lâu</b> khi đi biển, hồ bơi.</li>
<li><b>Kiểm tra gel mỗi tuần,</b> sửa sớm nếu nhấc.</li>
</ol>

<h2>Nếu bạn ra mồ hôi tay nhiều</h2>
<ul>
<li>Hãy nói với kỹ thuật viên để làm sạch kỹ da và móng trước khi sơn.</li>
<li>Lớp nền chắc và bề mặt sạch giúp gel bám tốt hơn.</li>
<li>Nếu mồ hôi tay quá nhiều gây khó chịu, bạn có thể hỏi bác sĩ.</li>
</ul>

<h2>Màu nào tiện cho trời nóng</h2>
<p>Các màu nhạt, thạch trong, pastel và nude thường được chọn vì nhìn mát và ít lộ mồ hôi, vết ố. Xem <a href="/blog/nail-mau-xanh-mint-bac-ha-mat-lanh/">nail xanh mint</a>, <a href="/blog/nail-mau-xanh-pastel-baby-blue-nhe-nhang/">nail xanh pastel baby blue</a> và <a href="/blog/nail-mua-mua-sai-gon/">nail mùa mưa Sài Gòn</a>.</p>

<h2>Chống nắng cho tay</h2>
<p>Trời nóng cũng nghĩa là nắng mạnh. Hãy chống nắng cho mu bàn tay. Xem <a href="/blog/chong-nang-cho-tay-sau-khi-lam-nail/">chống nắng cho tay sau khi làm nail</a>.</p>'''+BK,
[('Tay ra mồ hôi có làm gel bong không?', 'Có thể ảnh hưởng nếu da quanh móng luôn ẩm, nhưng chăm sóc đúng cách vẫn giữ bền.'), ('Làm gì khi trời nóng?', 'Lau khô tay, dưỡng viền móng, chọn form ngắn và kiểm tra gel mỗi tuần.'), ('Màu nào hợp trời nóng?', 'Pastel, thạch trong và nude.'), ('Có cần báo kỹ thuật viên không?', 'Có, để làm sạch kỹ da và móng trước khi sơn.')]),
*T('Hot Weather and Sweaty Hands: Will Gel Lift Faster', 'Tips for humid Saigon.', 'Sweaty Hands and Gel | VESSCA',
   'Heat and sweat can affect gel if skin stays damp. Dry hands, oil cuticles, keep a short shape. VESSCA nail lounge, Binh Thanh.',
   ['sweaty hands gel', 'humid weather nails', 'nail salon Binh Thanh'],
   'Constant dampness around the nail can lift gel at the edges. Blot hands dry, use light lotion, oil cuticles at night and keep a short shape. Tell your technician if your hands sweat a lot.',
   [('Dry?', 'Often.'), ('Shape?', 'Short.'), ('Tell?', 'Yes.')],
   '더운 날 땀 때문에 젤이 빨리 들뜰까요', '습한 사이공을 위한 팁.', '땀과 젤 | VESSCA',
   '더위와 땀은 피부가 계속 젖어 있으면 젤에 영향을 줄 수 있습니다. 손을 자주 말리세요. 빈탄 VESSCA.',
   ['땀 젤', '습한 날씨 네일', '빈탄 네일샵'],
   '손톱 주변이 계속 젖어 있으면 젤 가장자리가 들뜰 수 있습니다. 손을 자주 닦아 말리고 가벼운 로션과 밤 큐티클 오일, 짧은 모양을 유지하세요. 땀이 많다면 테크니션에게 알려 주세요.',
   [('말리기?', '자주.'), ('모양?', '짧게.'), ('알리기?', '예.')],
   '天热手出汗,凝胶会更快翘起吗', '适合湿热西贡的小贴士。', '出汗与凝胶 | VESSCA',
   '皮肤长期潮湿可能影响凝胶。常擦干双手并给甲沟涂油。平盛郡 VESSCA。',
   ['手出汗凝胶', '湿热天气美甲', '平盛郡美甲'],
   '甲周长期潮湿可能让凝胶边缘翘起。请经常擦干,用轻薄乳液,晚上涂甲沟油并保持短形。出汗多请告知技师。',
   [('擦干?', '常擦。'), ('形状?', '短。'), ('告知?', '是。')]))

add_color('nail-mau-sage-xanh-xam-diu-nhe', '2027-02-19T08:30:00+07:00',
 AL('sage green muted nails soft', 'Bộ nail xanh sage dịu nhẹ', 'Soft sage green nails', '부드러운 세이지 그린 네일', '柔和鼠尾草绿美甲'), '',
 'Nail xanh sage: xanh xám dịu, sang và tự nhiên',
 'Xanh sage là sắc xanh lá pha xám, dịu và tự nhiên. Bài này gợi ý cách chọn sắc, kiểu sơn và màu phối.',
 'Nail xanh sage: xanh xám dịu, tự nhiên | VESSCA',
 'Nail xanh sage hợp da sáng và trung bình, sơn thạch hoặc trơn, phối trắng ngà, be, nâu nhạt. Giá từ 130.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['nail xanh sage', 'nail xanh xám', 'nail xanh lá dịu', 'nail sage green', 'nail màu tự nhiên'],
 'Xanh sage là xanh lá pha xám, giống màu lá xô thơm: nhẹ, dịu và đầy chất tự nhiên. Đây là màu trung tính trong nhóm xanh, nên dễ mặc hơn nhiều so với xanh lá tươi, và rất hợp những ai thích cảm giác mộc, sạch.',
 '<li><b>Da sáng:</b> sage hơi ngả xám, mềm và thanh.</li>\n<li><b>Da trung bình:</b> sage ngả vàng nhẹ, ấm và tự nhiên.</li>\n<li><b>Da ngăm:</b> sage đậm hơn hoặc ngả olive.</li>',
 'Sơn thạch cho sage trong và mềm; sơn trơn cho màu đặc và gọn. Xem <a href="/blog/nail-mau-xanh-la/">nail màu xanh lá</a> và <a href="/blog/nail-tet-mau-xanh-reu-xanh-ngoc/">nail xanh rêu, xanh ngọc</a>.',
 '<li>Trắng ngà, be kem: nhẹ và sạch.</li>\n<li>Nâu nhạt: đồng tông tự nhiên.</li>\n<li>Hoa khô nhỏ: hợp phong cách mộc. Xem <a href="/blog/charm-hoa-kho-nhu-rac-trang-tri-nail/">charm, hoa khô, nhũ rắc trang trí nail</a>.</li>',
 '<li>Hợp công sở, đi chơi, chụp ảnh ngoài trời.</li>\n<li>Màu xám xanh có thể lên khác nhau trên nền móng; xem màu thật.</li>\n<li>Bề mặt đều giúp màu mịn.</li>\n<li>Giữ lịch fill đúng hạn.</li>',
 [('Xanh sage là màu gì?', 'Xanh lá pha xám, dịu và tự nhiên như lá xô thơm.'), ('Hợp da nào?', 'Hợp da sáng và trung bình; da ngăm chọn sage đậm hơn.'), ('Phối với màu nào?', 'Trắng ngà, be kem hoặc nâu nhạt.'), ('Giá bao nhiêu?', 'Từ 130.000₫ cho phần sơn trơn.')],
 T('Sage Green Nails', 'Muted, calm and natural.', 'Sage Green Nails | VESSCA',
   'Sage green suits fair to medium skin. Solid 130,000₫, jelly 150,000₫. Pair with ivory, beige or light brown. VESSCA, Binh Thanh.',
   ['sage green nails', 'muted green nails', 'nail salon Binh Thanh'],
   'Sage is a gray-green that feels calm and natural. Solid is 130,000₫ and jelly 150,000₫. Pair with ivory, beige or tiny dried flowers.',
   [('Skin?', 'Fair to medium.'), ('Price?', 'From 130,000₫.'), ('Pair?', 'Ivory, beige.')],
   '세이지 그린 네일', '차분하고 자연스러운 컬러.', '세이지 그린 네일 | VESSCA',
   '세이지 그린은 밝은~보통 피부에 어울립니다. 솔리드 130,000₫, 젤리 150,000₫. 빈탄 VESSCA.',
   ['세이지 그린', '뮤트 그린', '빈탄 네일샵'],
   '차분하고 자연스러운 회녹색입니다. 솔리드 130,000₫, 젤리 150,000₫. 아이보리, 베이지, 작은 드라이플라워와 조합하세요.',
   [('피부?', '밝음~보통.'), ('가격?', '130,000₫~.'), ('조합?', '아이보리·베이지.')],
   '鼠尾草绿美甲', '低饱和、平静自然。', '鼠尾草绿美甲 | VESSCA',
   '鼠尾草绿适合肤白到中等。纯色 130,000₫,果冻 150,000₫。平盛郡 VESSCA。',
   ['鼠尾草绿美甲', '灰绿美甲', '平盛郡美甲'],
   '鼠尾草绿是平静自然的灰绿色。纯色 130,000₫,果冻 150,000₫。可搭象牙白、米色或小干花。',
   [('肤色?', '白到中等。'), ('价格?', '130,000₫ 起。'), ('搭配?', '象牙白、米。')]))

bai('goi-dau-cho-nguoi-toc-dai-de-roi-cach-chon-goi', '2027-02-19T17:30:00+07:00', GD,
AL('long hair brushing smooth shiny', 'Mái tóc dài mềm mượt', 'Long, smooth hair', '길고 부드러운 머릿결', '柔顺的长发'),
('Gội đầu cho người tóc dài dễ rối: cách gội nhẹ, gỡ rối và chọn gói',
 'Tóc dài dễ rối và xơ ở phần ngọn. Bài này gợi ý cách gội nhẹ nhàng, gỡ rối đúng cách và gói gội đầu phù hợp.',
 'Gội đầu cho tóc dài dễ rối: gội nhẹ, gỡ rối | VESSCA',
 'Tóc dài dễ rối: gội nhẹ từ da đầu, không vò mạnh, gỡ rối từ ngọn, ủ ngọn tóc. Gói gội từ 99.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['gội đầu tóc dài', 'tóc dài dễ rối', 'gỡ rối tóc', 'chăm tóc dài', 'gội đầu thư giãn'],
'''<p>Tóc dài đẹp nhưng cần chăm kỹ hơn: dễ rối, dễ xơ ở ngọn, và khi gội nếu vò mạnh sẽ làm tóc càng rối. Một vài thay đổi nhỏ trong cách gội giúp tóc mềm và ít gãy rụng hơn.</p>

<h2>Gội đầu đúng cách cho tóc dài</h2>
<ol>
<li><b>Chải gỡ trước khi gội.</b> Chải nhẹ từ ngọn lên để giảm rối khi gặp nước.</li>
<li><b>Làm ướt kỹ tóc</b> trước khi thoa dầu gội.</li>
<li><b>Tập trung gội ở da đầu,</b> massage nhẹ bằng đầu ngón tay, không vò toàn bộ tóc.</li>
<li><b>Để bọt chảy xuống ngọn</b> là đủ làm sạch phần dưới.</li>
<li><b>Xả hoặc ủ ở phần ngọn,</b> tránh bôi lên da đầu.</li>
<li><b>Lau tóc bằng khăn mềm,</b> thấm chứ không chà mạnh.</li>
<li><b>Gỡ rối từ ngọn lên</b> bằng lược thưa khi tóc còn ẩm.</li>
</ol>

<h2>Khi gội ở tiệm</h2>
<p>Gội đầu ở tiệm giúp bạn không phải tự thao tác nhiều, đặc biệt khi tóc dài. Kỹ thuật viên gội nhẹ, massage da đầu và gỡ rối cẩn thận. Báo trước nếu tóc bạn dễ rối hoặc có nhuộm, tẩy, nối. Xem <a href="/blog/goi-dau-toc-nhuom-toc-tay-toc-noi-luu-y/">gội đầu cho tóc nhuộm, tóc tẩy, tóc nối</a>.</p>

<h2>Chọn gói</h2>
<table>
<thead><tr><th>Gói</th><th>Thời gian</th><th>Giá (theo dầu gội)</th></tr></thead>
<tbody>
<tr><td>Gói 1 Gội sạch thơm</td><td>30 phút</td><td>99.000₫ / 129.000₫ / 149.000₫</td></tr>
<tr><td>Gói 2 Massage chăm da đầu</td><td>50 phút</td><td>229.000₫ / 259.000₫ / 279.000₫</td></tr>
<tr><td>Gói 4 Thiên đường</td><td>75 phút</td><td>419.000₫ / 449.000₫ / 469.000₫</td></tr>
</tbody>
</table>
<p>Phụ thu tóc tẩy, nối hoặc nhuộm ra màu là 49.000₫. Xem <a href="/blog/chon-dau-goi-nguyen-xuan-gung-sa-unove/">chọn dầu gội Nguyên Xuân, gừng sả, Unove</a>.</p>

<h2>Mẹo giữ tóc dài ít rối</h2>
<ul>
<li>Buộc lỏng hoặc tết nhẹ khi ngủ.</li>
<li>Dùng gối lụa hoặc vỏ gối mịn nếu bạn thích.</li>
<li>Cắt tỉa ngọn định kỳ.</li>
<li>Hạn chế nhiệt từ máy sấy, máy ép.</li>
</ul>

<h2>Đây là chăm sóc thư giãn</h2>
<p>Gội đầu thư giãn không phải điều trị. Nếu tóc rụng nhiều hoặc da đầu có vấn đề kéo dài, hãy đi khám. Xem thêm <a href="/blog/goi-dau-cho-toc-kho-xo/">gội đầu cho tóc khô xơ</a>.</p>'''+BK,
[('Tóc dài nên gội thế nào?', 'Gội tập trung ở da đầu, không vò mạnh, xả ngọn và gỡ rối từ ngọn lên.'), ('Gội đầu tại tiệm giá bao nhiêu?', 'Từ 99.000₫ đến 469.000₫ tùy gói và dầu gội.'), ('Có phụ thu cho tóc đặc biệt không?', 'Có, 49.000₫ cho tóc tẩy, nối hoặc nhuộm ra màu.'), ('Gỡ rối lúc nào?', 'Khi tóc còn ẩm, bằng lược thưa từ ngọn lên.')]),
*T('Head Wash for Long, Tangle-Prone Hair', 'Gentle washing and detangling.', 'Long Hair Head Wash | VESSCA',
   'Wash at the scalp, do not scrub the lengths, condition the ends and detangle from the bottom. Packages from 99,000₫. VESSCA, Binh Thanh.',
   ['long hair wash', 'detangle hair', 'Binh Thanh'],
   'Focus shampoo on the scalp, let suds run down, condition only the ends and detangle from the tips up. At VESSCA, packages start at 99,000₫; an extra 49,000₫ applies to bleached, extended or color-treated hair.',
   [('Scalp?', 'Focus there.'), ('Extra?', '49,000₫.'), ('Detangle?', 'From the tips.')],
   '엉키기 쉬운 긴 머리 헤드 워시', '순하게 감고 풀어주기.', '긴 머리 헤드 워시 | VESSCA',
   '두피 중심으로 감고 끝부분만 컨디셔닝하세요. 99,000₫부터. 빈탄 VESSCA.',
   ['긴 머리 샴푸', '엉킴 풀기', '빈탄'],
   '샴푸는 두피 중심으로, 거품이 흘러내리게 하고 끝부분만 컨디셔닝한 뒤 끝에서부터 풀어주세요. 탈색·연장·염색 머리는 49,000₫가 추가됩니다.',
   [('두피?', '중심.'), ('추가?', '49,000₫.'), ('풀기?', '끝부터.')],
   '长发易打结的洗头方法', '温和清洗与梳理。', '长发洗头 | VESSCA',
   '洗头集中在头皮,发尾护理,从发梢梳理。套餐 99,000₫ 起。平盛郡 VESSCA。',
   ['长发洗头', '梳理打结', '平盛郡'],
   '洗发水集中在头皮,让泡沫自然流下,只护理发尾并从发梢往上梳。漂染、接发或染色发质加收 49,000₫。',
   [('头皮?', '重点。'), ('加收?', '49,000₫。'), ('梳理?', '从发梢。')]))

add_color('nail-mau-kem-sua-vanilla-diu-dang', '2027-02-20T08:30:00+07:00',
 AL('vanilla cream ivory nails soft elegant', 'Bộ nail kem sữa vanilla dịu dàng', 'Soft vanilla cream nails', '부드러운 바닐라 크림 네일', '柔和香草奶油色美甲'), '',
 'Nail kem sữa vanilla: ấm, sạch và dễ phối mọi trang phục',
 'Kem sữa vanilla là sắc trắng ngà ấm, mềm và sạch. Bài này gợi ý cách chọn, kiểu sơn và những chi tiết nhỏ.',
 'Nail kem sữa vanilla: ấm, sạch, dễ phối | VESSCA',
 'Nail kem sữa vanilla hợp mọi tông da, sơn trơn hoặc thạch, phối nâu trà, champagne. Giá từ 130.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['nail kem sữa', 'nail vanilla', 'nail trắng ngà', 'nail màu kem', 'nail sạch tối giản'],
 'Kem sữa vanilla là sắc trắng ngà ấm, hơi vàng nhẹ như kem vani: mềm, sạch và không lạnh như trắng tinh. Đây là màu dễ chịu, thân thiện, hợp gần như mọi trang phục và mọi dịp.',
 '<li><b>Da sáng:</b> vanilla nhạt, sạch và mềm.</li>\n<li><b>Da trung bình:</b> vanilla ấm, hơi vàng, giúp da trông đều màu.</li>\n<li><b>Da ngăm:</b> vanilla đậm hơn, ngả be để tránh lạt.</li>',
 'Sơn trơn cho màu đều và sạch; sơn thạch kem trong để nhẹ hơn. Xem <a href="/blog/nail-mau-be-kem-nude-am/">nail be kem nude ấm</a> và <a href="/blog/nail-nude-kieu-han/">nail nude kiểu Hàn</a>.',
 '<li>Nâu trà: đồng tông ấm. Xem <a href="/blog/nail-mau-nau-tra/">nail màu nâu trà</a>.</li>\n<li>Champagne: thêm ánh nhẹ.</li>\n<li>Hồng sữa: ngọt, mềm.</li>\n<li>Một đường French mảnh hoặc hoa khô nhỏ.</li>',
 '<li>Màu sáng dễ lộ ố; giữ móng sạch. Xem <a href="/blog/giu-nail-sach-khi-an-uong-ngay-tet/">giữ nail sạch khi nấu nướng</a>.</li>\n<li>Cần bề mặt đều.</li>\n<li>Đi fill đúng hạn để chân móng không lộ rõ.</li>\n<li>Hợp công sở, đám cưới, đi chơi.</li>',
 [('Kem sữa vanilla là màu gì?', 'Trắng ngà ấm, hơi vàng nhẹ như kem vani.'), ('Hợp da nào?', 'Hợp mọi tông da nếu chọn đúng độ ấm.'), ('Phối với màu nào?', 'Nâu trà, champagne hoặc hồng sữa.'), ('Giá bao nhiêu?', 'Từ 130.000₫ cho phần sơn trơn.')],
 T('Vanilla Cream Nails', 'Warm, clean and easy to wear.', 'Vanilla Cream Nails | VESSCA',
   'Vanilla cream suits every skin tone. Solid 130,000₫, jelly 150,000₫. Pair with tea brown or champagne. VESSCA, Binh Thanh.',
   ['vanilla nails', 'cream nails', 'nail salon Binh Thanh'],
   'Vanilla cream is a warm ivory that feels soft and clean. Solid is 130,000₫ and jelly 150,000₫. Pair with tea brown, champagne or milky pink.',
   [('Skin?', 'All.'), ('Price?', 'From 130,000₫.'), ('Pair?', 'Brown, champagne.')],
   '바닐라 크림 네일', '따뜻하고 깨끗하게.', '바닐라 크림 네일 | VESSCA',
   '바닐라 크림은 모든 피부에 어울립니다. 솔리드 130,000₫, 젤리 150,000₫. 빈탄 VESSCA.',
   ['바닐라 네일', '크림 네일', '빈탄 네일샵'],
   '따뜻하고 깨끗한 아이보리입니다. 솔리드 130,000₫, 젤리 150,000₫. 티 브라운, 샴페인, 밀키 핑크와 조합하세요.',
   [('피부?', '모두.'), ('가격?', '130,000₫~.'), ('조합?', '브라운·샴페인.')],
   '香草奶油色美甲', '温暖干净、易搭配。', '香草奶油美甲 | VESSCA',
   '香草奶油色适合各种肤色。纯色 130,000₫,果冻 150,000₫。平盛郡 VESSCA。',
   ['香草美甲', '奶油色美甲', '平盛郡美甲'],
   '香草奶油是柔和干净的暖象牙色。纯色 130,000₫,果冻 150,000₫。可搭茶棕、香槟或奶粉。',
   [('肤色?', '都适合。'), ('价格?', '130,000₫ 起。'), ('搭配?', '棕、香槟。')]))

bai('cat-da-chan-va-foot-ritual-khac-nhau-the-nao', '2027-02-20T17:30:00+07:00', H,
AL('pedicure feet spa soak relaxing', 'Chăm sóc đôi chân thư giãn', 'Relaxing foot care', '편안한 발 케어', '放松的足部护理'),
('Cắt da chân và Foot Ritual khác nhau thế nào: nên chọn dịch vụ nào',
 'Cắt da chân và Foot Ritual đều chăm sóc đôi chân nhưng mục đích khác nhau. Bài này so sánh để bạn chọn đúng nhu cầu.',
 'Cắt da chân và Foot Ritual khác nhau thế nào | VESSCA',
 'Cắt da chân 70.000₫ làm gọn viền móng. Foot Ritual 349.000₫ trong 45 phút là chăm sóc thư giãn cho đôi chân. So sánh và cách chọn. VESSCA Bình Thạnh.',
 ['cắt da chân giá bao nhiêu', 'foot ritual', 'chăm sóc chân', 'khác nhau cắt da chân foot ritual', 'làm móng chân'],
'''<p>Khi nhìn bảng giá, nhiều người thắc mắc: cắt da chân và Foot Ritual khác nhau ở điểm nào, và mình nên chọn gì? Hai dịch vụ này có mục đích khác nhau nhưng có thể làm cùng nhau.</p>

<h2>Cắt da chân (70.000₫)</h2>
<p>Đây là bước làm gọn và sạch vùng quanh móng chân: xử lý da thừa, cắt gọn móng, dũa form. Mục đích chính là vệ sinh và chuẩn bị cho việc sơn gel hoặc để móng gọn gàng. Thường đi kèm khi làm nail chân.</p>

<h2>Foot Ritual (349.000₫, 45 phút)</h2>
<p>Đây là gói chăm sóc thư giãn cho đôi chân, tập trung vào cảm giác nghỉ ngơi: ngâm thư giãn, làm mềm da, massage và dưỡng ẩm. Phù hợp khi bạn muốn nghỉ, sau ngày đứng đi nhiều hoặc chuẩn bị cho dịp đặc biệt. Đây là chăm sóc thư giãn, không phải điều trị.</p>

<h2>Bảng so sánh</h2>
<table>
<thead><tr><th>Tiêu chí</th><th>Cắt da chân</th><th>Foot Ritual</th></tr></thead>
<tbody>
<tr><td>Giá</td><td>70.000₫</td><td>349.000₫</td></tr>
<tr><td>Thời gian</td><td>Ngắn, nằm trong buổi làm nail</td><td>45 phút</td></tr>
<tr><td>Mục đích</td><td>Gọn, sạch quanh móng</td><td>Thư giãn, dưỡng da chân</td></tr>
<tr><td>Hợp khi</td><td>Làm gel chân, cần gọn</td><td>Cần nghỉ, mệt chân, dịp đặc biệt</td></tr>
</tbody>
</table>

<h2>Có thể kết hợp không</h2>
<p>Có. Nhiều người làm Foot Ritual rồi sơn gel móng chân để trọn vẹn. Nếu bạn muốn cả tay và chân, Full Ritual 60 phút giá 549.000₫. Xem <a href="/blog/hand-ritual-foot-ritual-vessca/">Hand Ritual và Foot Ritual</a> và <a href="/blog/lam-nail-tay-chan-cung-luc-gia/">làm nail tay chân cùng lúc giá bao nhiêu</a>.</p>

<h2>Gợi ý chọn</h2>
<ul>
<li>Chỉ cần gọn, đi chơi: cắt da chân và sơn gel.</li>
<li>Mệt chân, muốn nghỉ: Foot Ritual.</li>
<li>Muốn trọn vẹn: Foot Ritual cộng sơn gel chân.</li>
</ul>

<h2>Chăm sóc chân hằng ngày</h2>
<p>Dưỡng ẩm gót, lau khô kẽ ngón, chọn giày vừa chân. Xem <a href="/blog/cham-soc-mong-chan-hang-ngay-don-gian/">chăm sóc móng chân hằng ngày</a> và <a href="/blog/lam-mong-chan-kieu-han/">làm móng chân kiểu Hàn</a>.</p>'''+BK,
[('Cắt da chân giá bao nhiêu?', '70.000₫.'), ('Foot Ritual giá bao nhiêu và bao lâu?', '349.000₫ trong 45 phút.'), ('Hai dịch vụ khác nhau thế nào?', 'Cắt da chân để gọn và sạch; Foot Ritual là chăm sóc thư giãn cho đôi chân.'), ('Có làm cùng nhau được không?', 'Có, và có thể thêm sơn gel hoặc chọn Full Ritual.')]),
*T('Foot Cuticle Care vs Foot Ritual', 'Which should you choose?', 'Foot Cuticle vs Foot Ritual | VESSCA',
   'Foot cuticle care is 70,000₫ and tidies the nail area; Foot Ritual is 349,000₫ for 45 minutes of relaxation. VESSCA, Binh Thanh.',
   ['foot ritual', 'foot care', 'nail salon Binh Thanh'],
   'Cuticle care (70,000₫) neatens the toenail area. The 45-minute Foot Ritual (349,000₫) is relaxation care for tired feet. You can combine them, or choose the 60-minute Full Ritual (549,000₫).',
   [('Cuticle?', '70,000₫.'), ('Ritual?', '349,000₫.'), ('Full?', '549,000₫.')],
   '발 큐티클 케어와 풋 리추얼의 차이', '무엇을 고를까요.', '큐티클 vs 풋 리추얼 | VESSCA',
   '발 큐티클은 70,000₫, 풋 리추얼은 349,000₫(45분). 빈탄 VESSCA.',
   ['풋 리추얼', '발 관리', '빈탄 네일샵'],
   '큐티클 케어(70,000₫)는 발톱 주변을 정리합니다. 45분 풋 리추얼(349,000₫)은 피곤한 발을 위한 휴식 케어입니다. 함께 하거나 60분 풀 리추얼(549,000₫)을 선택할 수 있습니다.',
   [('큐티클?', '70,000₫.'), ('리추얼?', '349,000₫.'), ('풀?', '549,000₫.')],
   '修脚沟与 Foot Ritual 的区别', '该选哪个?', '修脚沟与足部护理 | VESSCA',
   '修脚沟 70,000₫,Foot Ritual 349,000₫(45 分钟)。平盛郡 VESSCA。',
   ['Foot Ritual', '足部护理', '平盛郡美甲'],
   '修脚沟(70,000₫)整理脚趾甲周围。45 分钟 Foot Ritual(349,000₫)是为疲惫双脚准备的放松护理。可以组合,也可选 60 分钟 Full Ritual(549,000₫)。',
   [('修脚沟?', '70,000₫。'), ('Ritual?', '349,000₫。'), ('全套?', '549,000₫。')]))

add_color('nail-mau-coral-do-cam-tuoi-tran-day', '2027-02-21T08:30:00+07:00',
 AL('coral orange pink nails bright summer', 'Bộ nail coral đỏ cam tươi', 'Bright coral nails', '화사한 코랄 네일', '明亮珊瑚色美甲'), '',
 'Nail màu coral san hô: tươi, trẻ trung và rất hợp da ngăm',
 'Coral là sắc cam hồng tươi như san hô, rực rỡ và trẻ trung. Bài này gợi ý cách chọn, kiểu sơn và màu phối.',
 'Nail màu coral san hô: tươi, hợp da ngăm | VESSCA',
 'Nail coral cam hồng hợp da trung bình và ngăm, sơn thạch hoặc trơn, phối trắng, be, vàng đồng. Giá từ 130.000₫ tại VESSCA nail lounge Bình Thạnh.',
 ['nail coral', 'nail san hô', 'nail cam hồng', 'nail màu tươi', 'nail mùa hè'],
 'Coral là sắc cam hồng, rực rỡ như san hô dưới nắng. Đây là màu tươi, nhiều năng lượng, rất hợp mùa nắng và những ai thích bộ nail nổi bật nhưng vẫn trẻ trung, không quá nặng.',
 '<li><b>Da sáng:</b> coral hơi hồng, tươi và mềm.</li>\n<li><b>Da trung bình:</b> coral cam hồng chuẩn, tôn da rất rõ.</li>\n<li><b>Da ngăm:</b> coral đậm hoặc cam cháy nhẹ, sáng và rất đẹp.</li>',
 'Sơn trơn cho coral đặc và rực; sơn thạch cho coral trong và mọng. Xem <a href="/blog/nail-mau-cam-sua/">nail màu cam sữa</a> và <a href="/blog/nail-mau-cam-dat-terracotta-kieu-han/">nail cam đất terracotta</a>.',
 '<li>Trắng, trắng ngà: sạch và tươi.</li>\n<li>Be kem: dịu bớt độ rực.</li>\n<li>Vàng đồng, champagne: ấm hơn.</li>\n<li>Xanh mint: tương phản trẻ trung.</li>',
 '<li>Hợp đi biển, du lịch. Xem <a href="/blog/nail-di-bien-du-lich/">nail đi biển du lịch</a>.</li>\n<li>Màu tươi dễ lộ vết ố; giữ móng sạch.</li>\n<li>Chống nắng cho tay.</li>\n<li>Nên thử màu thật dưới ánh sáng trắng.</li>',
 [('Coral là màu gì?', 'Cam hồng tươi như san hô.'), ('Hợp da nào?', 'Hợp nhất với da trung bình và ngăm.'), ('Phối với màu nào?', 'Trắng, be kem, vàng đồng hoặc xanh mint.'), ('Giá bao nhiêu?', 'Từ 130.000₫ cho phần sơn trơn.')],
 T('Coral Nails', 'Bright, youthful and flattering on deeper skin.', 'Coral Nails | VESSCA',
   'Coral nails suit medium and deeper skin. Solid 130,000₫, jelly 150,000₫. Pair with white, beige or gold. VESSCA, Binh Thanh.',
   ['coral nails', 'summer nails', 'nail salon Binh Thanh'],
   'Coral is a bright orange-pink. It flatters medium and deeper skin. Solid is 130,000₫ and jelly 150,000₫. Pair with white, beige or champagne gold.',
   [('Skin?', 'Medium to deep.'), ('Price?', 'From 130,000₫.'), ('Pair?', 'White, beige.')],
   '코랄 네일', '화사하고 어두운 피부에 잘 어울립니다.', '코랄 네일 | VESSCA',
   '코랄은 보통~어두운 피부에 어울립니다. 솔리드 130,000₫, 젤리 150,000₫. 빈탄 VESSCA.',
   ['코랄 네일', '여름 네일', '빈탄 네일샵'],
   '밝은 오렌지 핑크입니다. 솔리드 130,000₫, 젤리 150,000₫. 화이트, 베이지, 샴페인 골드와 조합하세요.',
   [('피부?', '보통~어두움.'), ('가격?', '130,000₫~.'), ('조합?', '화이트·베이지.')],
   '珊瑚色美甲', '明亮年轻,衬托偏深肤色。', '珊瑚色美甲 | VESSCA',
   '珊瑚色适合中等和偏深肤色。纯色 130,000₫,果冻 150,000₫。平盛郡 VESSCA。',
   ['珊瑚色美甲', '夏日美甲', '平盛郡美甲'],
   '珊瑚色是明亮的橙粉色,衬托中等和偏深肤色。纯色 130,000₫,果冻 150,000₫。可搭白、米或香槟金。',
   [('肤色?', '中等到深。'), ('价格?', '130,000₫ 起。'), ('搭配?', '白、米。')]))

bai('lam-nail-chua-vua-y-noi-voi-ky-thuat-vien-the-nao', '2027-02-21T17:30:00+07:00', H,
AL('polite conversation salon technician customer', 'Trao đổi nhẹ nhàng khi chưa vừa ý', 'Politely asking for an adjustment', '수정을 정중하게 요청하기', '礼貌地提出调整'),
('Làm nail chưa vừa ý thì nói với kỹ thuật viên thế nào cho lịch sự và hiệu quả',
 'Nhiều người ngại nói khi bộ nail chưa đúng ý. Bài này gợi ý cách trao đổi lịch sự, rõ ràng để được điều chỉnh nhanh.',
 'Làm nail chưa vừa ý: nói với kỹ thuật viên thế nào | VESSCA',
 'Chưa vừa ý bộ nail: nói ngay tại ghế, chỉ điểm cụ thể, đưa ảnh mẫu, hỏi hướng sửa. Cách trao đổi lịch sự và hiệu quả. VESSCA nail lounge Bình Thạnh.',
 ['làm nail chưa vừa ý', 'góp ý khi làm nail', 'nói với kỹ thuật viên', 'sửa nail', 'trao đổi tiệm nail'],
'''<p>Có những lúc bộ nail làm xong chưa đúng ý bạn: màu lên khác hình dung, form hơi dài, hoặc một chi tiết lệch. Nhiều người ngại nói vì sợ làm phiền, rồi về nhà mới tiếc. Thực ra góp ý lịch sự là điều bình thường và có lợi cho cả hai bên.</p>

<h2>Vì sao nên nói ngay tại ghế</h2>
<ul>
<li>Sửa nhỏ lúc này nhanh và dễ nhất.</li>
<li>Kỹ thuật viên còn nhớ rõ bạn muốn gì.</li>
<li>Bạn không phải quay lại hoặc mang tâm trạng khó chịu về nhà.</li>
</ul>
<p>Xem <a href="/blog/kiem-tra-bo-mong-sau-khi-lam-xong-can-xem-gi/">kiểm tra bộ móng sau khi làm xong</a>.</p>

<h2>4 bước trao đổi hiệu quả</h2>
<ol>
<li><b>Chỉ rõ điểm cụ thể.</b> Thay vì nói chung chung kiểu chưa đẹp, hãy nói móng ngón áp út hơi dài hoặc màu tối hơn mình nghĩ.</li>
<li><b>Dùng ảnh mẫu để so sánh.</b> Ảnh giúp hai bên hiểu cùng một điều. Xem <a href="/blog/mang-anh-mau-di-lam-nail-sao-cho-dung-y/">mang ảnh mẫu sao cho đúng ý</a>.</li>
<li><b>Hỏi hướng sửa.</b> Hỏi kỹ thuật viên xem có thể chỉnh được không và mất bao lâu.</li>
<li><b>Giữ thái độ nhẹ nhàng.</b> Một câu như bạn có thể giúp mình chỉnh chỗ này không là đủ.</li>
</ol>

<h2>Những điều nên cân nhắc</h2>
<ul>
<li>Một số thay đổi như đổi màu hoàn toàn có thể cần làm lại và có chi phí.</li>
<li>Chỉnh form, độ dài hoặc chi tiết nhỏ thường làm được nhanh.</li>
<li>Màu sơn trên ảnh và thực tế có thể khác nhau; hãy xem màu thật trước khi chốt.</li>
</ul>

<h2>Cách tránh chưa vừa ý ngay từ đầu</h2>
<ol>
<li>Hỏi 7 câu quan trọng trước khi bắt đầu. Xem <a href="/blog/nhung-dieu-nen-hoi-ky-thuat-vien-truoc-khi-bat-dau/">7 câu nên hỏi kỹ thuật viên</a>.</li>
<li>Xem màu thật trên bảng màu.</li>
<li>Thống nhất độ dài, form và chi tiết từ đầu.</li>
<li>Chọn giờ không vội để có thời gian nhìn kỹ.</li>
</ol>

<h2>Nếu phát hiện sau khi về</h2>
<p>Nếu bạn phát hiện vấn đề sau vài ngày, hãy chụp ảnh và liên hệ tiệm sớm. Đừng tự cậy hay bóc. Xem <a href="/blog/gay-mong-gel-phai-lam-sao/">gãy móng gel phải làm sao</a>. Liên hệ qua <a href="/#booking">form</a> hoặc gọi 0933.528.501.</p>'''+BK,
[('Nên nói khi nào nếu chưa vừa ý?', 'Ngay tại ghế, khi sửa nhỏ còn nhanh và dễ.'), ('Nói thế nào cho lịch sự?', 'Chỉ rõ điểm cụ thể, dùng ảnh mẫu và hỏi hướng sửa.'), ('Đổi màu hoàn toàn có được không?', 'Có thể nhưng có thể cần làm lại và phát sinh chi phí.'), ('Phát hiện sau khi về thì sao?', 'Chụp ảnh và liên hệ tiệm sớm, không tự cậy hay bóc.')]),
*T('What to Say If Your Nails Are Not Quite Right', 'Polite and effective communication.', 'Not Happy With Nails | VESSCA',
   'Speak up at the chair, point to a specific detail, show a photo and ask how to fix it. VESSCA nail lounge, Binh Thanh.',
   ['nail feedback', 'adjust nails', 'nail salon Binh Thanh'],
   'Speak up right at the chair, point to the exact detail, show a reference photo and ask how it can be adjusted. Small fixes are quick; a full color change may mean redoing the set.',
   [('When?', 'At the chair.'), ('How?', 'Be specific.'), ('Later?', 'Photo and contact.')],
   '네일이 마음에 들지 않을 때 말하는 법', '정중하고 효과적으로.', '네일 수정 요청 | VESSCA',
   '의자에서 바로 구체적으로 말하고 참고 사진을 보여 주세요. 빈탄 VESSCA.',
   ['네일 수정', '피드백', '빈탄 네일샵'],
   '의자에서 바로, 구체적인 부분을 짚고 참고 사진을 보여 주며 수정 가능 여부를 물어보세요. 작은 수정은 빠르지만 전체 색 변경은 다시 해야 할 수 있습니다.',
   [('언제?', '의자에서.'), ('방법?', '구체적으로.'), ('나중에?', '사진·연락.')],
   '对美甲不满意时如何向技师沟通', '礼貌而有效。', '美甲不满意 | VESSCA',
   '当场提出,指出具体细节,出示参考图并询问如何调整。平盛郡 VESSCA。',
   ['美甲反馈', '调整美甲', '平盛郡美甲'],
   '请当场提出,指出具体细节,出示参考图并询问如何调整。小修很快;若要整体换色,可能需要重做。',
   [('何时?', '当场。'), ('怎么说?', '具体。'), ('之后?', '拍照联系。')]))
