# -*- coding: utf-8 -*-
"""Đợt 44b (16/12/2026) — 5 bài, nhịp 2 bài/ngày (08:30 · 17:30) do chủ tiệm chọn 16/12.
Chủ đề còn chờ trong ghi chú bàn giao 10/12: nail chân Tết, gội đầu ngày Tết có kiêng không
(chỉ phong tục), màu nail theo mệnh (ghi rõ quan niệm dân gian), nail đi tiệc cưới (khách mời);
thêm "làm nail mất bao lâu" (ý định đặt lịch).
Nguồn đã đọc 16/12:
- VnExpress "Có nên gội đầu ba ngày Tết?": quan niệm kiêng gội 3 ngày đầu năm vì sợ "trôi" may mắn,
  không có cơ sở khoa học; BS.CKI Quách Thị Bích Vân (BV Tâm Anh TP.HCM): miền Nam Tết nóng nên gội
  hằng ngày, da dầu gội hằng ngày hoặc cách ngày, dầu xả chỉ thoa thân tóc, không ngủ khi tóc ướt.
- Vietcetera "Đi đám cưới mặc gì": hạn chế mặc trắng vì dễ bị xem là át cô dâu, theo dress code chủ tiệc,
  tông nude an toàn.
- Thời gian: bộ sơn gel cơ bản 60–75 phút, có phá gel hoặc úp móng khoảng 90 phút (bài
  vi-sao-vessca-gioi-han-so-khach); phá gel ~20 phút; Ritual 30/45/60 phút; gội 30/50/50/75 phút
  (lib/goi-dau.mjs). Giá theo src/index.html và lib/goi-dau.mjs ngày 16/12.
KHÔNG ghi lịch mở cửa Tết."""
import os, importlib.util
from lib import bai, A
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p22-nail-han-that.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p22-nail-han-that.py')}
exec(src.split('# ---------------------------------------------------------------- 1.')[0], ns)
fig, anh_that = ns['fig'], ns['anh_that']
H = 'Hỏi & Đáp'; GD = 'Gội đầu & Thư giãn'; CS = 'Chăm sóc móng'

# ---------------------------------------------------------------- 1. Đi đám cưới (khách mời)
S = 'nail-di-dam-cuoi-khach-moi'
bai(S, '2026-12-18T17:30:00+07:00', H,
A(('elegant nude nails ring', 'Bàn tay khách mời làm nail nude thanh lịch đi đám cưới', 'An elegant nude manicure for a wedding guest', '하객 누드 네일', '婚礼宾客的裸色美甲'), []),
('Đi đám cưới làm nail gì: khách mời nên chọn màu nào, tránh màu nào',
 'Mùa cưới cuối năm, khách mời cũng muốn bàn tay đẹp khi nâng ly, chụp ảnh với cô dâu. Bài này gợi ý màu nail theo trang phục và dress code, những điều nên tránh để không át cô dâu, và lịch làm trước tiệc.',
 'Đi đám cưới làm nail gì? Màu nên chọn, nên tránh | VESSCA',
 'Khách mời đi đám cưới nên làm nail màu gì: theo dress code, theo váy, tránh trắng tinh và đính đá dày. Làm trước tiệc mấy ngày. Gợi ý từ VESSCA Bình Thạnh.',
 ['đi đám cưới làm nail gì', 'nail đi đám cưới', 'nail khách mời đám cưới', 'nail cưới', 'nail đi tiệc'],
f'''<p>Tháng 12 tới Tết là mùa cưới dày nhất trong năm. Nhiều người có hai, ba đám cưới trong một tháng. Khách mời không cần bộ nail cầu kỳ, nhưng bàn tay xuất hiện nhiều hơn bạn nghĩ: cầm phong bì, nâng ly, chụp ảnh cùng cô dâu chú rể. Nguyên tắc chung là <b>đẹp, sạch, hợp trang phục, và không nổi hơn cô dâu</b>.</p>

<h2>Nguyên tắc số một: đừng át cô dâu</h2>
<p>Ở Việt Nam, khách mời thường được khuyên hạn chế mặc trắng vì dễ bị xem là át cô dâu. Với móng tay, tinh thần cũng vậy:</p>
<ul>
<li><b>Tránh trắng tinh, tráng gương bạc toàn bộ, đính đá dày cả mười móng.</b> Đây là những kiểu cô dâu hay chọn.</li>
<li><b>Tránh móng quá dài, nhọn.</b> Bạn sẽ cầm ly, cầm đũa, bắt tay nhiều người.</li>
<li><b>Theo dress code nếu có.</b> Thiệp ghi tông màu nào thì để móng hợp tông đó, hoặc chọn nude trung tính.</li>
</ul>

<h2>Chọn màu theo trang phục</h2>
<table>
<thead><tr><th>Trang phục</th><th>Màu nail gợi ý</th></tr></thead>
<tbody>
<tr><td>Váy pastel, hồng, xanh nhạt</td><td>Hồng sữa, thạch trong, nude ánh hồng</td></tr>
<tr><td>Váy đen, xanh than</td><td>Đỏ rượu, nude bóng, mắt mèo champagne</td></tr>
<tr><td>Váy đỏ, cam đất</td><td>Nude be, nâu sữa. Tránh đỏ lệch sắc với váy</td></tr>
<tr><td>Áo dài truyền thống</td><td>Một màu trơn lấy từ hoạ tiết áo, hoặc nude</td></tr>
<tr><td>Vest, quần tây (đi làm về dự tiệc)</td><td>Nude, hồng đất, French mảnh</td></tr>
<tr><td>Dress code tông xanh lá, xanh dương</td><td>Thạch xanh nhạt, nhũ xanh dịu</td></tr>
</tbody>
</table>
{fig('nhu-rac-xanh', 'Bộ nail nhũ rắc phối xanh dịu, hợp dress code tông xanh')}

<h2>Muốn có chút lấp lánh</h2>
<p>Lấp lánh vừa đủ là ở <b>một hoặc hai móng</b>: một viên đá nhỏ ở chân móng áp út, hoặc một móng nhũ mịn. Mắt mèo cũng là lựa chọn tốt: bắt đèn tiệc mà không cần đính gì. Nếu bạn thích đá, VESSCA có đá Swarovski từ Áo 20.000–80.000₫ mỗi viên. Xem bài <a href="/blog/dinh-da-nail-swarovski-gia/">đính đá nail giá bao nhiêu</a>.</p>

<h2>Nhiều đám cưới trong một tháng</h2>
<p>Nếu tháng này bạn dự nhiều tiệc, chọn một bộ dùng được cho tất cả: <b>nude bóng, thạch hồng sữa hoặc mắt mèo champagne</b>. Các tông này hợp hầu hết màu váy và giữ đẹp 2–3 tuần. Đọc thêm bài <a href="/blog/cach-giu-nail-lau-bong/">cách giữ nail lâu bong</a>.</p>

<h2>Ba khoảnh khắc bàn tay lộ nhiều nhất</h2>
<ul>
<li><b>Lúc trao phong bì, bắt tay cô dâu chú rể.</b> Đây là cận cảnh gần nhất. Viền da sạch quan trọng hơn màu: một bộ nude gọn gàng đẹp hơn bộ màu nổi mà viền da khô, xước.</li>
<li><b>Lúc chụp ảnh chung.</b> Khách thường đặt tay lên vai nhau hoặc cầm hoa, cầm ly. Móng bóng, phẳng bắt đèn đẹp; móng sần hoặc bong mép lộ rất rõ trên ảnh cận.</li>
<li><b>Lúc nâng ly "một, hai, ba, dô".</b> Bàn tay nằm ngay giữa khung hình của mọi máy quay. Móng có độ dài vừa phải giúp cầm ly chắc, không cấn.</li>
</ul>
<p>Nếu da tay khô vào mùa cưới (trùng mùa khô ở Sài Gòn), thoa dầu dưỡng viền móng mỗi tối vài ngày trước tiệc. Đọc bài <a href="/blog/da-tay-kho-nut-ne/">da tay khô, nứt nẻ</a>.</p>

<h2>Đám cưới ban ngày và tiệc tối</h2>
<p><b>Lễ gia tiên, tiệc trưa</b> dưới ánh sáng tự nhiên: màu nhẹ, thạch, nude ánh hồng lên ảnh trong và tươi. <b>Tiệc tối ở nhà hàng</b> dưới đèn vàng: mắt mèo, nhũ mịn, đỏ rượu bắt đèn tốt hơn; màu quá nhạt dưới đèn vàng dễ trông nhợt. Nếu bạn dự cả hai, chọn thạch hồng sữa hoặc mắt mèo champagne là vừa cả ngày lẫn đêm.</p>

<h2>Làm trước tiệc bao lâu</h2>
<ul>
<li><b>1–3 ngày trước tiệc</b> là đẹp nhất: móng mới, chân móng chưa mọc.</li>
<li>Không nên làm sát giờ tiệc: lỡ có móng chưa ưng thì không kịp sửa.</li>
<li>Cuối tuần mùa cưới tiệm kín lịch sớm. Nên đặt trước vài ngày qua <a href="/#booking">form đặt lịch</a> hoặc gọi 0933.528.501.</li>
<li>Muốn tóc cũng gọn gàng, có thể <a href="/blog/nail-va-goi-dau-cung-mot-buoi/">làm nail và gội đầu cùng một buổi</a>.</li>
</ul>

<h2>Giá tham khảo</h2>
<ul>
<li>Cắt da tay 60.000₫ + sơn thạch 150.000₫ = <b>210.000₫</b></li>
<li>Cắt da tay 60.000₫ + mắt mèo 170.000₫ = <b>230.000₫</b></li>
<li>Cắt da tay 60.000₫ + sơn trơn 130.000₫ + French đầu móng 15.000₫ = <b>205.000₫</b></li>
</ul>
<p>Nếu bạn là phù dâu thay vì khách mời, xem bài <a href="/blog/nail-phu-dau-di-dam-cuoi/">nail phù dâu đi đám cưới</a>.</p>''',
[('Khách mời đi đám cưới nên làm nail màu gì?', 'Nude, hồng sữa, thạch trong hoặc mắt mèo champagne là an toàn. Nếu thiệp có dress code thì chọn màu hợp tông đó.'),
 ('Đi đám cưới có nên làm nail trắng không?', 'Nên hạn chế trắng tinh và tráng gương bạc toàn bộ, vì đó thường là kiểu của cô dâu.'),
 ('Nên làm nail trước đám cưới mấy ngày?', 'Một tới ba ngày trước tiệc. Cuối tuần mùa cưới nên đặt lịch sớm.'),
 ('Một bộ nail dùng cho nhiều đám cưới được không?', 'Được, nếu chọn nude bóng, thạch hồng sữa hoặc mắt mèo champagne và các tiệc cách nhau dưới 3 tuần.')]),
('What Nails to Wear as a Wedding Guest: Colours to Choose and Avoid',
 'Wedding season is here. Nail colours by outfit and dress code, what to avoid so you do not outshine the bride, and when to book.',
 'Wedding Guest Nails: What to Choose and Avoid | VESSCA',
 'Wedding guest nails: colours by outfit and dress code, avoid stark white and heavy stones, book 1–3 days before. Tips from VESSCA, Binh Thanh.',
 ['wedding guest nails', 'nail salon Binh Thanh', 'Korean nails Saigon'],
'''<p>The rule: polished, clean, matching your outfit, and never louder than the bride.</p>
<ul><li>Avoid stark white, full silver chrome and heavy stones on all ten nails.</li><li>Keep length practical; you will hold glasses and shake hands.</li><li>Follow the dress code on the invitation.</li></ul>
<p>Pastel dresses: milky pink or clear jelly. Black dresses: wine red or champagne cat-eye. Red dresses: beige nude. For several weddings in a month, pick one versatile set.</p>
<p>Book 1–3 days before. Example: cuticle care 60,000₫ + jelly gel 150,000₫ = 210,000₫.</p>''',
[('What colour for a wedding guest?', 'Nude, milky pink, clear jelly or champagne cat-eye.'), ('Is white OK?', 'Better to avoid stark white.'), ('When to book?', '1–3 days before.')]),
('결혼식 하객 네일: 고를 색과 피할 색',
 '연말 결혼 시즌, 하객으로서 의상과 드레스 코드에 맞는 네일 색, 신부보다 튀지 않는 법, 예약 시기를 정리했습니다.',
 '결혼식 하객 네일 고르는 법 | VESSCA',
 '하객 네일: 의상·드레스 코드별 컬러, 새하얀 색과 과한 스톤은 피하기, 1–3일 전 예약. 호치민 빈탄 VESSCA.',
 ['하객 네일', '호치민 네일샵', '빈탄 네일'],
'''<p>원칙은 깔끔하고 의상과 어울리되 신부보다 튀지 않는 것입니다.</p>
<ul><li>새하얀 색, 전체 실버 크롬, 열 손가락 가득한 스톤은 피하세요.</li><li>청첩장의 드레스 코드를 따르세요.</li></ul>
<p>파스텔 드레스엔 밀키 핑크, 블랙 드레스엔 와인이나 샴페인 자석 네일이 좋습니다. 예약은 1–3일 전을 권합니다.</p>''',
[('하객 네일 색은?', '누드, 밀키 핑크, 샴페인 자석 네일이 무난합니다.'), ('흰색은?', '피하는 것이 좋습니다.'), ('언제 예약하나요?', '1–3일 전입니다.')]),
('参加婚礼做什么美甲:宾客该选和该避的颜色',
 '年底婚礼季,宾客的美甲如何搭配服装和着装要求、不抢新娘风头,以及何时预约。',
 '婚礼宾客美甲怎么选 | VESSCA',
 '婚礼宾客美甲:按服装和着装要求选色,避免纯白和满钻,提前 1–3 天预约。胡志明平盛郡 VESSCA。',
 ['婚礼宾客美甲', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>原则:干净得体、配合服装、不抢新娘风头。</p>
<ul><li>避免纯白、整手银色镜面和十指满钻。</li><li>遵循请柬上的着装要求。</li></ul>
<p>粉彩礼服配奶粉色,黑色礼服配酒红或香槟猫眼。建议提前 1–3 天预约。</p>''',
[('宾客美甲选什么色?', '裸色、奶粉色、香槟猫眼。'), ('可以做白色吗?', '最好避免纯白。'), ('何时预约?', '提前 1–3 天。')]))

# ---------------------------------------------------------------- 2. Làm nail mất bao lâu
S = 'lam-nail-mat-bao-lau'
AL = ('Kệ sơn tại VESSCA, nơi khách chọn màu trước khi làm', 'The polish wall at VESSCA where guests choose colours',
      'VESSCA 컬러 선반', 'VESSCA 的色板墙')
bai(S, '2026-12-21T17:30:00+07:00', H, A(('nails', *AL), []),
('Làm nail mất bao lâu: thời gian từng dịch vụ để bạn xếp lịch cho vừa',
 'Bạn có một tiếng nghỉ trưa hay cả buổi chiều? Bảng thời gian từng dịch vụ ở VESSCA, những gì làm buổi làm nail kéo dài, và cách đặt lịch để không phải vội.',
 'Làm nail mất bao lâu? Thời gian từng dịch vụ | VESSCA',
 'Sơn gel cơ bản 60–75 phút, có phá gel hoặc úp móng khoảng 90 phút, Ritual 30–60 phút. Cách xếp lịch làm nail cho vừa tại VESSCA Bình Thạnh.',
 ['làm nail mất bao lâu', 'làm nail bao lâu', 'sơn gel mất bao lâu', 'đặt lịch làm nail', 'tiệm nail Hàn'],
f'''<p>Câu trả lời ngắn: <b>một bộ sơn gel cơ bản mất khoảng 60–75 phút, có phá gel cũ hoặc úp móng thì khoảng 90 phút</b>. Con số cụ thể phụ thuộc bạn làm những gì. Bảng dưới giúp bạn ước tính trước để chọn khung giờ cho vừa, nhất là khi tranh thủ giờ nghỉ trưa hoặc trước một buổi hẹn.</p>

<h2>Thời gian từng dịch vụ</h2>
<table>
<thead><tr><th>Dịch vụ</th><th>Thời gian ước tính</th></tr></thead>
<tbody>
<tr><td>Phá gel, móng úp cũ</td><td>Khoảng 20 phút</td></tr>
<tr><td>Bộ sơn gel cơ bản (cắt da, chỉnh form, sơn màu)</td><td>60–75 phút</td></tr>
<tr><td>Bộ có phá gel cũ hoặc úp móng</td><td>Khoảng 90 phút</td></tr>
<tr><td>Hand Ritual (chăm sóc tay)</td><td>30 phút</td></tr>
<tr><td>Foot Ritual (chăm sóc chân)</td><td>45 phút</td></tr>
<tr><td>Full Ritual (tay và chân)</td><td>60 phút</td></tr>
<tr><td>Gội đầu dưỡng sinh</td><td>30, 50 hoặc 75 phút tuỳ gói</td></tr>
</tbody>
</table>
<p>Vẽ chi tiết, nặn 3D, đính nhiều đá sẽ cộng thêm thời gian tuỳ mẫu. Khi đặt lịch, bạn gửi ảnh mẫu để tiệm ước tính và giữ đủ giờ.</p>

<h2>Vì sao không làm nhanh hơn</h2>
<p>Một bộ sơn gel làm đủ bước gồm: xem móng và chọn màu, chăm sóc viền da, chỉnh form, làm sạch bề mặt, base, hai tới ba lớp màu mỏng hơ đèn từng lớp, top, rồi kiểm tra. Hai bước hay bị làm vội nhất ở tiệm đông khách là <b>chăm sóc viền da</b> và <b>sơn lớp mỏng</b>. Đây lại là hai bước quyết định bộ nail bám lâu hay bong sau vài ngày. Chủ tiệm VESSCA học ở Hàn với tiêu chuẩn "lớp gel dày vừa vặn, form ôm sát, độ bám", và cả ba đều cần thời gian. Đọc thêm bài <a href="/blog/quy-trinh-lam-nail-tai-vessca/">quy trình làm nail tại VESSCA</a>.</p>
{fig('ke-son', 'Kệ sơn tại VESSCA, khách chọn màu trước khi làm')}

<h2>Những gì làm buổi làm nail kéo dài</h2>
<ul>
<li><b>Chọn màu tại chỗ.</b> Kệ sơn có rất nhiều màu, chọn lâu là chuyện thường. Lưu sẵn ảnh mẫu giúp bạn tiết kiệm 10–15 phút.</li>
<li><b>Gel cũ chưa báo trước.</b> Phá gel mất khoảng 20 phút. Báo khi đặt lịch để tiệm giữ đủ giờ.</li>
<li><b>Đổi ý giữa chừng.</b> Đổi màu khi đã sơn base, màu đầu tiên là phải làm lại.</li>
<li><b>Tới muộn.</b> Tiệm giới hạn khách mỗi ngày, lịch sau có thể không lùi được, nên phần trang trí có thể phải rút gọn.</li>
</ul>

<h2>Một buổi làm nail diễn ra theo thứ tự nào</h2>
<ol>
<li><b>Xem móng, chọn màu</b> (5–15 phút): kỹ thuật viên xem tình trạng móng, gợi ý form, bạn chọn màu trên kệ.</li>
<li><b>Phá gel cũ nếu có</b> (khoảng 20 phút).</li>
<li><b>Chăm sóc viền da, chỉnh form</b> (15–20 phút): đẩy da, cắt da kiểu Hàn, dũa form.</li>
<li><b>Chuẩn bị bề mặt, base</b>: làm sạch dầu, sơn base mỏng, hơ đèn.</li>
<li><b>Lớp màu</b>: hai tới ba lớp mỏng, hơ đèn từng lớp. Mắt mèo, thạch cần thêm thao tác.</li>
<li><b>Trang trí nếu có</b>: vẽ, đính đá, French.</li>
<li><b>Top, kiểm tra, dưỡng</b>: phủ bóng, lau lớp dính, thoa dầu dưỡng viền.</li>
</ol>
<p>Biết trước thứ tự này giúp bạn hiểu vì sao một bộ "chỉ sơn màu" vẫn cần gần một tiếng.</p>

<h2>Xếp lịch theo quỹ thời gian của bạn</h2>
<table>
<thead><tr><th>Bạn có</th><th>Nên làm</th></tr></thead>
<tbody>
<tr><td>Khoảng 1 tiếng</td><td>Sơn gel trơn hoặc thạch trên móng không có gel cũ</td></tr>
<tr><td>Khoảng 1,5 tiếng</td><td>Phá gel cũ rồi làm bộ mới, hoặc úp móng sơn trơn</td></tr>
<tr><td>2 tiếng trở lên</td><td>Bộ có vẽ, đính đá; hoặc nail kèm Hand Ritual, kèm gội đầu</td></tr>
</tbody>
</table>
<p>Tiệm mở 9:00–20:30 mỗi ngày. Buổi sáng thường thong thả hơn buổi tối và cuối tuần.</p>

<h2>Đặt lịch để không phải chờ</h2>
<p>Đặt qua <a href="/#booking">form đặt lịch</a>, gọi 0933.528.501 hoặc nhắn Instagram. Ghi rõ dịch vụ, có gel cũ không và gửi ảnh mẫu nếu có. Tiệm gọi lại xác nhận. Lý do tiệm khuyên đặt trước có ở bài <a href="/blog/vi-sao-vessca-gioi-han-so-khach/">vì sao VESSCA giới hạn số khách</a>.</p>''',
[('Làm nail sơn gel mất bao lâu?', 'Một bộ sơn gel cơ bản mất khoảng 60–75 phút; có phá gel cũ hoặc úp móng khoảng 90 phút.'),
 ('Phá gel mất bao lâu?', 'Khoảng 20 phút cho cả bộ.'),
 ('Giờ nghỉ trưa một tiếng có kịp làm nail không?', 'Kịp nếu làm sơn trơn hoặc thạch trên móng không có gel cũ, và bạn chọn mẫu trước.'),
 ('Làm nail kèm gội đầu mất bao lâu?', 'Cộng thời gian hai dịch vụ: nail 60–90 phút, gội đầu 30–75 phút tuỳ gói.')]),
('How Long Does a Manicure Take? Timing for Each Service',
 'Timing for each service at VESSCA so you can book the right slot, plus what makes an appointment run long.',
 'How Long Does a Manicure Take? | VESSCA',
 'Basic gel set 60–75 minutes, about 90 with soak-off or extensions, rituals 30–60 minutes. Plan your visit to VESSCA, Binh Thanh.',
 ['how long manicure takes', 'gel manicure time', 'nail salon Binh Thanh'],
'''<ul><li>Soak-off: about 20 minutes</li><li>Basic gel set: 60–75 minutes</li><li>With soak-off or extensions: about 90 minutes</li><li>Hand / Foot / Full Ritual: 30 / 45 / 60 minutes</li><li>Head spa: 30, 50 or 75 minutes</li></ul>
<p>We do not rush cuticle care or thin gel layers, which decide whether a set lasts. Save a reference photo and mention old gel when booking to save time. Open 9:00–20:30 daily; mornings are usually calmer.</p>''',
[('How long is a gel manicure?', '60–75 minutes; about 90 with soak-off or extensions.'), ('How long is soak-off?', 'About 20 minutes.'), ('Can I do it in a lunch hour?', 'Yes, a plain or jelly set without old gel.')]),
('네일 시술 시간은? 서비스별 소요 시간',
 'VESSCA 서비스별 소요 시간과 시술이 길어지는 이유, 예약 팁을 정리했습니다.',
 '네일 시술 시간 안내 | VESSCA',
 '기본 젤 60–75분, 제거나 연장 포함 약 90분, 리추얼 30–60분. 호치민 빈탄 VESSCA 예약 팁.',
 ['네일 시술 시간', '호치민 네일샵', '빈탄 네일'],
'''<ul><li>젤 제거: 약 20분</li><li>기본 젤: 60–75분</li><li>제거·연장 포함: 약 90분</li><li>핸드/풋/풀 리추얼: 30/45/60분</li><li>헤드 스파: 30, 50, 75분</li></ul>
<p>큐티클 케어와 얇은 레이어는 서두르지 않습니다. 참고 사진을 미리 준비하고 기존 젤 여부를 알려 주세요. 매일 9:00–20:30 영업, 오전이 비교적 여유롭습니다.</p>''',
[('젤네일은 얼마나 걸리나요?', '60–75분, 제거 포함 약 90분입니다.'), ('제거 시간은?', '약 20분입니다.'), ('점심시간에 가능한가요?', '기존 젤이 없는 원컬러는 가능합니다.')]),
('做美甲要多久?各项服务所需时间',
 'VESSCA 各项服务的时间,以及哪些情况会让做甲时间变长、如何预约。',
 '做美甲需要多长时间 | VESSCA',
 '基础凝胶 60–75 分钟,含卸甲或延长约 90 分钟,护理 30–60 分钟。胡志明平盛郡 VESSCA 预约建议。',
 ['做美甲多久', '胡志明 美甲', '平盛郡 美甲店'],
'''<ul><li>卸甲:约 20 分钟</li><li>基础凝胶:60–75 分钟</li><li>含卸甲或延长:约 90 分钟</li><li>手部/足部/全套护理:30/45/60 分钟</li><li>头部护理:30、50 或 75 分钟</li></ul>
<p>我们不会省略甲周护理和薄涂步骤。预约时提前准备参考图并告知是否有旧甲。每天 9:00–20:30 营业,上午通常较空。</p>''',
[('凝胶美甲要多久?', '60–75 分钟,含卸甲约 90 分钟。'), ('卸甲多久?', '约 20 分钟。'), ('午休时间够吗?', '无旧甲的纯色款可以。')]))
anh_that(S, 'ke-son', AL)

# ---------------------------------------------------------------- 3. Nail chân Tết
S = 'nail-chan-tet'
AL = ('Bộ nail chân làm tại VESSCA', 'A pedicure set done at VESSCA', 'VESSCA 페디큐어', 'VESSCA 足部美甲')
bai(S, '2026-12-22T17:30:00+07:00', CS, A(('pedicure', *AL), []),
('Nail chân Tết: làm trước bao lâu, chọn màu gì để đi dép cả tuần vẫn đẹp',
 'Tết ở Sài Gòn là mùa đi sandal, dép quai mảnh, ngồi bệt chúc Tết. Bàn chân lộ ra nhiều hơn bàn tay. Bài này gợi ý màu, cách chăm gót chân và lịch làm nail chân trước Tết.',
 'Nail chân Tết: làm trước bao lâu, chọn màu gì | VESSCA',
 'Nail chân đón Tết: màu đỏ, nude, đồng bộ với tay; chăm gót chân nứt; làm trước Tết 3–7 ngày. Foot Ritual 45 phút và bảng giá tại VESSCA Bình Thạnh.',
 ['nail chân Tết', 'sơn móng chân Tết', 'nail chân đẹp', 'làm móng chân', 'nail tay chân đồng bộ'],
f'''<p>Ở Sài Gòn, Tết là mùa nắng, mùa sandal và dép quai mảnh. Đi chùa, đi chúc Tết, ngồi bệt trên chiếu ăn bánh mứt, bàn chân lộ ra nhiều hơn cả bàn tay. Vậy mà nhiều người chỉ nhớ làm nail tay. Bài này giúp bạn chuẩn bị nail chân cho cả tuần Tết.</p>

<h2>Làm nail chân trước Tết bao lâu</h2>
<p>Móng chân mọc chậm hơn móng tay nhiều, nên nail chân giữ được lâu hơn. Bạn có thể làm <b>3–7 ngày trước Tết</b> mà vẫn đẹp suốt những ngày đầu năm. Làm sớm còn tránh được cảnh tiệm kín lịch những ngày sát Tết. Nếu muốn làm cả tay lẫn chân, có thể làm chân trước một tuần, tay làm sau, gần ngày hơn.</p>

<h2>Màu nail chân hợp Tết</h2>
<table>
<thead><tr><th>Màu</th><th>Hợp với</th></tr></thead>
<tbody>
<tr><td>Đỏ tươi, đỏ rượu</td><td>Áo dài đỏ, vàng; không khí Tết rõ nhất, lên hình nổi trên nền gạch, chiếu</td></tr>
<tr><td>Nude be, hồng đất</td><td>Đi làm sau Tết vẫn dùng được, hợp mọi màu dép</td></tr>
<tr><td>Thạch hồng, thạch cam</td><td>Trẻ trung, nhẹ, hợp sandal quai mảnh</td></tr>
<tr><td>Nhũ vàng nhẹ, mắt mèo vàng</td><td>Một chút sang cho ngày mùng 1, đi chùa</td></tr>
</tbody>
</table>
<p>Móng chân ngắn và nhỏ nên màu trơn thường đẹp hơn hoạ tiết cầu kỳ. Nếu muốn có điểm nhấn, chỉ trang trí ngón cái. Đọc thêm bài <a href="/blog/nail-tay-chan-dong-bo/">nail tay chân đồng bộ</a> nếu bạn muốn tay chân cùng tông.</p>
{fig('mong-chan-noel', 'Bộ nail chân làm tại VESSCA mùa lễ cuối năm')}

<h2>Đừng quên gót chân</h2>
<p>Mùa khô từ tháng 12, gót chân dễ khô và nứt. Móng chân đẹp mà gót nứt thì đi sandal vẫn lộ. Bạn có thể:</p>
<ul>
<li>Thoa kem dưỡng gót mỗi tối, mang vớ mỏng khi ngủ để kem thấm.</li>
<li>Không tự cắt da chết ở gót bằng dao lam: dễ chảy máu, nhiễm trùng.</li>
<li>Làm <b>Foot Ritual</b> (45 phút, 349.000₫) tại VESSCA: ngâm chân thảo mộc, ủ dưỡng, chà gót, tẩy tế bào chết, massage, đắp mặt nạ chân và dưỡng da. Xem bài <a href="/blog/hand-ritual-foot-ritual-vessca/">Hand Ritual, Foot Ritual</a>.</li>
</ul>

<h2>Làm nail chân ở tiệm khác làm ở nhà thế nào</h2>
<p>Móng chân khó tự làm hơn móng tay: khó với tới, khó thấy góc móng, và móng cái hay dày, cong. Tự cắt sâu ở hai góc móng là nguyên nhân hay gặp của móng chân mọc quặp. Ở tiệm, kỹ thuật viên cắt móng chân <b>thẳng ngang</b>, chỉ bo nhẹ góc, và đẩy da thay vì cắt sâu. Nếu bạn từng bị móng quặp, đọc bài <a href="/blog/mong-chan-moc-quap/">móng chân mọc quặp</a> và báo tiệm trước khi làm.</p>

<h2>Tay và chân cùng một buổi</h2>
<p>Làm tay và chân cùng buổi tiết kiệm công đi lại, nhưng cần khoảng 2 tiếng hoặc hơn. Khi đặt lịch, bạn ghi rõ làm cả tay lẫn chân để tiệm giữ đủ giờ. Nếu muốn tay chân đồng bộ mà không quá giống nhau, có thể chọn cùng tông nhưng khác hiệu ứng: tay thạch hồng, chân hồng đậm trơn.</p>

<h2>Giá tham khảo</h2>
<ul>
<li>Cắt da chân 70.000₫ + sơn trơn 130.000₫ = <b>200.000₫</b></li>
<li>Cắt da chân 70.000₫ + sơn thạch 150.000₫ = <b>220.000₫</b></li>
<li>Foot Ritual 349.000₫ + sơn trơn 130.000₫ = <b>479.000₫</b></li>
</ul>
<p>Nếu đang có gel cũ ở chân, cộng phá gel 30.000–60.000₫.</p>

<h2>Giữ nail chân suốt Tết</h2>
<ul>
<li>Sau khi làm, tránh giày bít mũi chật trong 24 giờ đầu.</li>
<li>Khi lau nhà, dọn dẹp ngày cuối năm, mang dép để móng không va đập.</li>
<li>Thoa dầu dưỡng quanh móng chân như móng tay.</li>
<li>Không tự cạy gel chân khi bong. Móng chân cũng cần phá gel đúng cách. Xem bài <a href="/blog/lam-mong-chan-kieu-han/">làm móng chân kiểu Hàn</a>.</li>
</ul>
<p>Lịch mở cửa dịp Tết tiệm sẽ thông báo sau. Bạn nên gọi 0933.528.501 để hỏi và đặt lịch sớm.</p>''',
[('Làm nail chân trước Tết mấy ngày là vừa?', 'Từ 3 tới 7 ngày trước Tết. Móng chân mọc chậm nên vẫn đẹp suốt những ngày đầu năm.'),
 ('Nail chân Tết nên chọn màu gì?', 'Đỏ tươi, đỏ rượu cho không khí Tết; nude be nếu muốn dùng tiếp khi đi làm; thạch hồng cho sandal quai mảnh.'),
 ('Gót chân nứt có làm được không?', 'Được. Foot Ritual 45 phút có ngâm, ủ, chà gót và dưỡng da, giá 349.000₫.'),
 ('Sơn gel chân giá bao nhiêu?', 'Cắt da chân 70.000₫ cộng sơn trơn 130.000₫ là 200.000₫.')]),
('Tết Pedicure: When to Book and Which Colours Last All Week in Sandals',
 'Tết in Saigon means sandals and sitting on the floor visiting family. Colours, heel care and timing for a Tết pedicure.',
 'Tết Pedicure: Timing and Colours | VESSCA',
 'Pedicure for Tết: red, nude or matching your hands; heel care; book 3–7 days before Tết. Foot Ritual and prices at VESSCA, Binh Thanh.',
 ['Tet pedicure', 'pedicure Saigon', 'nail salon Binh Thanh'],
'''<p>Toenails grow slowly, so book 3–7 days before Tết and avoid the last-minute rush.</p>
<p>Colours: bright or wine red for áo dài, beige nude to carry on after Tết, pink or orange jelly for strappy sandals, a light gold shimmer for temple visits.</p>
<p>Do not cut heel skin with a blade. The Foot Ritual (45 minutes, 349,000₫) includes a herbal soak, heel scrub, massage and mask.</p>
<p>Prices: foot cuticle care 70,000₫ + plain gel 130,000₫ = 200,000₫. Please call 0933 528 501 for Tết opening hours.</p>''',
[('When should I get a Tết pedicure?', '3–7 days before Tết.'), ('Which colours?', 'Red, beige nude or pink jelly.'), ('How much?', 'From 200,000₫ for cuticle care and plain gel.')]),
('설 페디큐어: 예약 시기와 일주일 내내 예쁜 컬러',
 '호치민의 설은 샌들의 계절입니다. 설 페디큐어 컬러, 뒤꿈치 관리, 예약 시기를 정리했습니다.',
 '설 페디큐어 시기와 컬러 | VESSCA',
 '설 페디큐어: 레드, 누드, 손과 맞춘 컬러, 뒤꿈치 관리, 설 3–7일 전 예약. VESSCA 풋 리추얼과 가격.',
 ['설 페디큐어', '호치민 네일샵', '빈탄 네일'],
'''<p>발톱은 천천히 자라므로 설 3–7일 전에 받으셔도 충분합니다.</p>
<p>아오자이엔 레드, 출근까지 고려하면 베이지 누드, 샌들엔 핑크 젤리가 잘 어울립니다.</p>
<p>풋 리추얼(45분, 349,000₫)은 허브 족욕, 뒤꿈치 각질 케어, 마사지, 마스크를 포함합니다. 예: 발 케어 70,000₫ + 원컬러 130,000₫ = 200,000₫.</p>''',
[('언제 받나요?', '설 3–7일 전입니다.'), ('추천 컬러는?', '레드, 베이지 누드, 핑크 젤리입니다.'), ('가격은?', '200,000₫부터입니다.')]),
('春节足部美甲:何时预约、选什么颜色整周穿凉鞋都好看',
 '胡志明的春节是穿凉鞋的季节。春节足部美甲的颜色、脚跟护理和预约时间。',
 '春节足部美甲:时间与颜色 | VESSCA',
 '春节足部美甲:红色、裸色或与手部同色;脚跟护理;春节前 3–7 天预约。VESSCA 足部护理与价格。',
 ['春节足部美甲', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>脚指甲长得慢,春节前 3–7 天做即可,也能避开节前高峰。</p>
<p>配奥黛选红色,节后上班选米色裸色,细带凉鞋选粉色果冻。</p>
<p>足部护理(45 分钟,349,000₫)含草本泡脚、去脚跟角质、按摩和足膜。例:足部修甲皮 70,000₫ + 纯色 130,000₫ = 200,000₫。</p>''',
[('什么时候做?', '春节前 3–7 天。'), ('选什么颜色?', '红色、米色裸色、粉色果冻。'), ('多少钱?', '200,000₫ 起。')]))
anh_that(S, 'mong-chan-noel', AL)

# ---------------------------------------------------------------- 4. Màu nail hợp mệnh 2027
S = 'mau-nail-hop-menh'
bai(S, '2026-12-23T08:30:00+07:00', H,
A(('red gold nails', 'Bộ nail đỏ ánh vàng đón năm mới', 'Red and gold nails for the new year', '새해 레드 골드 네일', '新年红金色美甲'), []),
('Màu nail hợp mệnh đón năm mới: bảng màu theo ngũ hành và cách chọn cho đẹp',
 'Nhiều người chọn màu nail đầu năm theo mệnh để lấy may. Bài này tổng hợp bảng màu theo quan niệm ngũ hành dân gian, kèm cách biến mỗi màu thành một bộ nail hợp da, hợp trang phục.',
 'Màu nail hợp mệnh: Kim, Mộc, Thuỷ, Hoả, Thổ | VESSCA',
 'Màu nail hợp mệnh Kim, Mộc, Thuỷ, Hoả, Thổ theo quan niệm ngũ hành dân gian, và cách chọn hiệu ứng thạch, mắt mèo, nhũ cho đẹp. Gợi ý từ VESSCA.',
 ['màu nail hợp mệnh', 'nail hợp mệnh', 'màu nail theo mệnh', 'nail Tết hợp mệnh', 'nail năm mới'],
'''<p>Đầu năm, nhiều người chọn màu nail theo mệnh với mong muốn một năm suôn sẻ. Bài này tổng hợp bảng màu theo <b>quan niệm ngũ hành dân gian</b> để bạn tham khảo. Đây là phong tục, không có cơ sở khoa học. Điều VESSCA có thể giúp chắc chắn là biến màu bạn chọn thành một bộ nail hợp da, hợp trang phục và đẹp suốt Tết.</p>

<h2>Bảng màu theo ngũ hành</h2>
<p>Theo quan niệm phổ biến, mỗi mệnh có <b>màu bản mệnh</b> (cùng hành) và <b>màu tương sinh</b> (hành sinh ra hành của mệnh), được xem là hợp.</p>
<table>
<thead><tr><th>Mệnh</th><th>Màu bản mệnh</th><th>Màu tương sinh</th></tr></thead>
<tbody>
<tr><td>Kim</td><td>Trắng, bạc, xám</td><td>Vàng, nâu đất (Thổ sinh Kim)</td></tr>
<tr><td>Mộc</td><td>Xanh lá</td><td>Đen, xanh dương (Thuỷ sinh Mộc)</td></tr>
<tr><td>Thuỷ</td><td>Đen, xanh dương</td><td>Trắng, bạc, xám (Kim sinh Thuỷ)</td></tr>
<tr><td>Hoả</td><td>Đỏ, hồng, tím</td><td>Xanh lá (Mộc sinh Hoả)</td></tr>
<tr><td>Thổ</td><td>Vàng, nâu đất, cam đất</td><td>Đỏ, hồng, tím (Hoả sinh Thổ)</td></tr>
</tbody>
</table>
<p>Muốn biết mình mệnh gì, bạn tra theo năm sinh âm lịch. Các bảng tra này có sẵn rất nhiều trên mạng.</p>

<h2>Biến màu hợp mệnh thành bộ nail đẹp</h2>
<p>Màu hợp mệnh không có nghĩa phải sơn màu đậm, chói. Mỗi màu có nhiều cách làm nhẹ nhàng kiểu Hàn:</p>
<ul>
<li><b>Mệnh Kim:</b> trắng sữa, mắt mèo bạc, tráng gương bạc mảnh ở đầu móng. Nếu chọn màu tương sinh, nâu sữa ánh vàng rất hợp da châu Á.</li>
<li><b>Mệnh Mộc:</b> thạch xanh lá nhạt, xanh rêu cho người thích trầm. Màu tương sinh xanh dương có thể làm thạch xanh biển nhẹ.</li>
<li><b>Mệnh Thuỷ:</b> đen trơn bóng cho móng ngắn, hoặc mắt mèo xanh đen. Nếu ngại đen, chọn tương sinh: trắng sữa, bạc.</li>
<li><b>Mệnh Hoả:</b> đỏ, đỏ rượu là lựa chọn Tết sẵn có. Hồng thạch, tím khoai môn nhẹ cho người thích dịu.</li>
<li><b>Mệnh Thổ:</b> nâu sô-cô-la, cam đất, nhũ vàng. Tương sinh đỏ cũng hợp không khí Tết.</li>
</ul>

<h2>Khi màu hợp mệnh không hợp da</h2>
<p>Đôi khi màu hợp mệnh lại không hợp tông da hoặc công việc. Vài cách dung hoà:</p>
<ul>
<li><b>Chỉ một móng:</b> sơn nền nude hợp da, móng áp út mang màu hợp mệnh.</li>
<li><b>Dùng hiệu ứng:</b> mắt mèo, nhũ có thể mang ánh màu hợp mệnh trên nền trung tính.</li>
<li><b>Chọn màu tương sinh</b> thay vì màu bản mệnh nếu màu tương sinh hợp da hơn.</li>
</ul>
<p>Muốn chọn theo tông da, đọc bài <a href="/blog/nail-mau-gi-hop-tong-da/">nail màu gì hợp tông da</a>. Kỹ thuật viên VESSCA cũng có thể đặt thử chai sơn cạnh tay bạn trước khi làm.</p>

<h2>Năm mới Đinh Mùi 2027</h2>
<p>Tết Nguyên Đán 2027 rơi vào ngày 6/2/2027, năm Đinh Mùi. Một số trang phong thuỷ còn gợi ý màu may mắn riêng theo năm, nhưng mỗi nơi nói một khác. Cách đơn giản và phổ biến nhất vẫn là chọn theo mệnh của chính bạn như bảng trên. Nếu không tin vào mệnh, đỏ và vàng vẫn là cặp màu Tết truyền thống, ai mặc cũng hợp không khí năm mới.</p>

<h2>Gợi ý theo dịp trong mấy ngày Tết</h2>
<ul>
<li><b>Đi chùa đầu năm:</b> màu trơn nhẹ nhàng, không đính đá to, phù hợp nơi trang nghiêm.</li>
<li><b>Chụp ảnh áo dài:</b> chọn màu hợp chất vải và màu áo. Xem bài <a href="/blog/nail-tet-chup-anh-ao-dai/">mặc áo dài làm nail gì</a>.</li>
<li><b>Đi chúc Tết, gặp họ hàng:</b> móng ngắn vừa, gọn gàng, tiện bóc kẹo, rót trà.</li>
<li><b>Đi làm lại sau Tết:</b> màu hợp mệnh dạng mắt mèo, nhũ trên nền nude vẫn kín đáo nơi công sở.</li>
</ul>

<h2>Giá tham khảo</h2>
<ul>
<li>Cắt da tay 60.000₫ + sơn trơn 130.000₫ = <b>190.000₫</b></li>
<li>Cắt da tay 60.000₫ + mắt mèo, nhũ 170.000₫ = <b>230.000₫</b></li>
<li>Cắt da tay 60.000₫ + nhũ Aurora Queen hoặc mắt mèo KISS NY 280.000₫ = <b>340.000₫</b></li>
</ul>
<p>Nên làm nail Tết sớm vì cuối năm tiệm kín lịch. Xem bài <a href="/blog/chuan-bi-nail-tet-2027/">chuẩn bị nail Tết 2027</a>.</p>''',
[('Mệnh Kim nên làm nail màu gì?', 'Theo quan niệm dân gian: trắng, bạc, xám, hoặc màu tương sinh vàng, nâu đất.'),
 ('Mệnh Hoả hợp màu nail nào?', 'Đỏ, hồng, tím là màu bản mệnh; xanh lá là màu tương sinh.'),
 ('Chọn màu nail theo mệnh có cơ sở khoa học không?', 'Không. Đây là quan niệm ngũ hành dân gian, bạn tham khảo cho vui và chọn màu mình thích.'),
 ('Màu hợp mệnh không hợp da thì sao?', 'Có thể chỉ sơn một móng màu hợp mệnh, dùng hiệu ứng mắt mèo, nhũ, hoặc chọn màu tương sinh.')]),
('Lucky Nail Colours by Element for the New Year',
 'Many Vietnamese choose new-year nail colours by their Five Elements sign. The folk colour chart, and how to turn each colour into a flattering set.',
 'Lucky Nail Colours by Element (Five Elements) | VESSCA',
 'New-year nail colours by Metal, Wood, Water, Fire and Earth according to Vietnamese folk belief, and how to wear them well. Tips from VESSCA.',
 ['lucky nail colours', 'Tet nails', 'Korean nails Saigon', 'nail salon Binh Thanh'],
'''<p>This is a folk custom, not science, but a fun way to choose a Tết colour.</p>
<ul><li><b>Metal:</b> white, silver, grey; supportive: gold, earthy brown.</li><li><b>Wood:</b> green; supportive: black, blue.</li><li><b>Water:</b> black, blue; supportive: white, silver.</li><li><b>Fire:</b> red, pink, purple; supportive: green.</li><li><b>Earth:</b> yellow, brown, terracotta; supportive: red, pink, purple.</li></ul>
<p>If your colour does not suit your skin, use it on one accent nail or as a cat-eye or shimmer over a neutral base.</p>
<p>Cuticle care 60,000₫ + plain gel 130,000₫ = 190,000₫; with Aurora Queen or KISS NY cat-eye: 340,000₫.</p>''',
[('Is this scientific?', 'No, it is a folk custom.'), ('Fire element colours?', 'Red, pink and purple; green is supportive.'), ('What if it does not suit me?', 'Use it on one accent nail.')]),
('오행으로 고르는 새해 네일 컬러',
 '베트남에서는 새해 네일 컬러를 오행에 맞춰 고르기도 합니다. 민간 속설의 컬러표와 예쁘게 소화하는 방법입니다.',
 '오행별 새해 행운 네일 컬러 | VESSCA',
 '금·목·수·화·토 오행별 새해 네일 컬러(민간 속설)와 자석, 글리터로 예쁘게 표현하는 법. VESSCA 추천.',
 ['오행 네일 컬러', '설 네일', '호치민 네일샵'],
'''<p>과학적 근거는 없는 민간 풍습이지만 설 컬러를 고르는 재미있는 방법입니다.</p>
<ul><li>금: 흰색, 은색, 회색 / 상생: 금색, 브라운</li><li>목: 초록 / 상생: 검정, 파랑</li><li>수: 검정, 파랑 / 상생: 흰색, 은색</li><li>화: 빨강, 핑크, 보라 / 상생: 초록</li><li>토: 노랑, 브라운 / 상생: 빨강, 핑크</li></ul>
<p>피부톤과 맞지 않으면 포인트 손가락 하나에만 쓰거나 자석, 글리터로 은은하게 표현하세요.</p>''',
[('과학적 근거가 있나요?', '없습니다. 민간 풍습입니다.'), ('화(火)는?', '빨강, 핑크, 보라입니다.'), ('피부톤과 안 맞으면?', '포인트 하나에만 쓰세요.')]),
('按五行挑选新年美甲颜色',
 '不少越南人会按五行挑选新年美甲颜色。民间说法的颜色表,以及如何把颜色做得好看。',
 '按五行选新年幸运美甲色 | VESSCA',
 '金木水火土五行对应的新年美甲颜色(民间说法),以及用猫眼、闪粉把颜色做得好看的方法。VESSCA 建议。',
 ['五行美甲颜色', '春节美甲', '胡志明 美甲'],
'''<p>这是民间习俗,并无科学依据,但不失为挑选春节颜色的乐趣。</p>
<ul><li>金:白、银、灰;相生:金黄、土棕</li><li>木:绿;相生:黑、蓝</li><li>水:黑、蓝;相生:白、银</li><li>火:红、粉、紫;相生:绿</li><li>土:黄、棕、陶土色;相生:红、粉、紫</li></ul>
<p>若颜色不衬肤色,可只做一根点缀甲,或用猫眼、闪粉在中性底色上表现。</p>''',
[('有科学依据吗?', '没有,是民间习俗。'), ('火命选什么色?', '红、粉、紫。'), ('不衬肤色怎么办?', '只做一根点缀甲。')]))

# ---------------------------------------------------------------- 5. Gội đầu ngày Tết có kiêng không
S = 'goi-dau-ngay-tet-co-kieng-khong'
bai(S, '2026-12-23T17:30:00+07:00', GD,
A(('hair wash salon', 'Gội đầu ở tiệm trước ngày Tết', 'A salon hair wash before Tết', '설 전 헤어 워시', '春节前在店里洗头'), []),
('Gội đầu ngày Tết có kiêng không: phong tục, lời khuyên bác sĩ và lịch gội trước Tết',
 'Nhiều gia đình vẫn giữ tục kiêng gội đầu ba ngày đầu năm. Bài này giải thích quan niệm đó, bác sĩ da liễu khuyên gì cho Tết nóng ở miền Nam, và cách sắp lịch gội để vừa giữ phong tục vừa sạch sẽ.',
 'Gội đầu ngày Tết có kiêng không? Lời khuyên bác sĩ | VESSCA',
 'Kiêng gội đầu mùng 1–3 Tết là quan niệm dân gian. Bác sĩ khuyên gì cho Tết nóng ở miền Nam, gội trước Tết lúc nào, gội dưỡng sinh ở VESSCA Bình Thạnh.',
 ['gội đầu ngày Tết', 'mùng 1 Tết có nên gội đầu', 'kiêng gội đầu ngày Tết', 'gội đầu trước Tết', 'gội đầu Bình Thạnh'],
'''<p>Câu trả lời ngắn: <b>kiêng gội đầu ba ngày đầu năm là quan niệm dân gian, không có cơ sở khoa học</b>. Bạn có thể giữ hoặc không, tuỳ gia đình. Nếu muốn giữ, cách hợp lý nhất là gội thật kỹ ngay trước giao thừa. Bài này nói rõ cả hai phía.</p>

<h2>Vì sao có tục kiêng gội đầu ngày Tết</h2>
<p>Theo quan niệm của nhiều gia đình Việt, gội đầu trong ba ngày đầu năm, nhất là mùng 1, sẽ làm "trôi" đi may mắn, tài lộc của cả năm. Đây là tục lệ truyền miệng, giống "mùng 1 quét ra, mùng 3 quét vào". Theo báo VnExpress, chưa có nghiên cứu khoa học nào ủng hộ quan niệm này, nên mỗi người có thể tự chọn có theo hay không.</p>

<h2>Bác sĩ da liễu nói gì</h2>
<p>Trao đổi với VnExpress, bác sĩ chuyên khoa da liễu Quách Thị Bích Vân (Bệnh viện Đa khoa Tâm Anh TP.HCM) không đưa ra quy tắc riêng cho ngày Tết, mà khuyên gội theo tình trạng da đầu và thời tiết:</p>
<ul>
<li><b>Miền Nam Tết nóng</b> nên gội hằng ngày. Vệ sinh kém dễ gây nấm da, chốc lở, viêm nang lông, nhất là ở trẻ nhỏ.</li>
<li><b>Da đầu dầu</b> nên gội hằng ngày hoặc cách ngày.</li>
<li><b>Tóc khô, xơ</b> gội khoảng ba lần mỗi tuần, hạn chế sấy, uốn bằng nhiệt.</li>
<li><b>Dầu xả</b> chỉ thoa lên thân tóc, không thoa lên da đầu.</li>
<li><b>Không đi ngủ khi tóc còn ướt.</b></li>
</ul>

<h2>Giữ phong tục mà vẫn sạch sẽ</h2>
<p>Nếu gia đình bạn kiêng gội mùng 1–3, bạn có thể:</p>
<ul>
<li><b>Gội kỹ chiều 30 hoặc trước giao thừa</b>, làm sạch sâu da đầu và sấy khô hoàn toàn.</li>
<li><b>Hạn chế sản phẩm tạo kiểu</b> (gel, sáp, keo xịt) những ngày kiêng, vì phải gội mới sạch.</li>
<li><b>Buộc tóc gọn</b> khi đi ngoài trời nắng, bụi.</li>
<li><b>Không lạm dụng dầu gội khô</b> liên tục nhiều ngày: cặn sản phẩm có thể làm bít lỗ chân lông da đầu.</li>
<li>Nếu da đầu dầu nhiều, ngứa, hoặc trời quá nóng, ưu tiên sức khoẻ: gội đầu vẫn là lựa chọn hợp lý.</li>
</ul>

<h2>Lịch gội trước Tết gợi ý</h2>
<table>
<thead><tr><th>Thời điểm</th><th>Nên làm</th></tr></thead>
<tbody>
<tr><td>1–2 tuần trước Tết</td><td>Gội dưỡng sinh có massage da đầu, cổ vai gáy sau những ngày dọn nhà, chạy việc cuối năm</td></tr>
<tr><td>Ngày cuối năm</td><td>Gội sạch kỹ, sấy khô, chuẩn bị tóc cho ngày mùng 1</td></tr>
<tr><td>Mùng 4 trở đi</td><td>Gội làm sạch lại da đầu sau mấy ngày Tết</td></tr>
</tbody>
</table>

<h2>Những phong tục khác liên quan tới tóc ngày Tết</h2>
<p>Bên cạnh kiêng gội, nhiều gia đình còn giữ thói quen <b>cắt tóc, nhuộm tóc trước Tết</b> để "tóc mới đón năm mới", và kiêng cắt tóc trong những ngày đầu năm. Vì vậy các tiệm tóc, tiệm gội thường rất đông trong tuần cuối tháng Chạp. Nếu bạn định làm tóc, gội dưỡng sinh và làm nail trước Tết, nên chia ra hai buổi hoặc đặt lịch sớm từ giữa tháng Chạp để không phải chờ.</p>

<h2>Gội đầu sau những ngày Tết</h2>
<p>Sau mấy ngày đi chơi ngoài trời, nắng, bụi, khói nhang và sản phẩm tạo kiểu, da đầu thường nhiều dầu và bết hơn. Lần gội đầu tiên sau Tết nên làm sạch kỹ, massage nhẹ da đầu để lấy hết cặn. Nếu tóc dầu nhanh, đọc bài <a href="/blog/goi-dau-cho-toc-dau-nhanh-bet/">gội đầu cho tóc dầu nhanh bết</a>; tóc khô xơ thì đọc bài <a href="/blog/goi-dau-cho-toc-kho-xo/">gội đầu cho tóc khô xơ</a>.</p>

<h2>Gội đầu dưỡng sinh ở VESSCA</h2>
<p>VESSCA có bốn gói gội đầu, chọn dầu gội Nguyên Xuân, gừng sả thiên nhiên hoặc Unove Hàn Quốc:</p>
<ul>
<li><b>Gội sạch thơm</b>, 30 phút: 99.000–149.000₫.</li>
<li><b>Gội kèm massage chăm da đầu</b>, 50 phút: 229.000–279.000₫.</li>
<li><b>Gội kèm chăm da mặt</b>, 50 phút: 269.000–319.000₫.</li>
<li><b>Gói Thiên đường</b>, 75 phút: 419.000–469.000₫.</li>
</ul>
<p>Bảng giá chi tiết ở trang <a href="/goi-dau/">gội đầu</a>. Đọc thêm bài <a href="/blog/goi-dau-duong-sinh-binh-thanh/">gội đầu dưỡng sinh Bình Thạnh</a>. Những ngày sát Tết thường kín lịch, bạn nên đặt sớm và gọi 0933.528.501 để hỏi lịch mở cửa dịp Tết.</p>
<p><i>Bài viết chỉ mang tính tham khảo. Nếu da đầu ngứa nhiều, đỏ, có mụn mủ hoặc rụng tóc bất thường, bạn nên gặp bác sĩ da liễu.</i></p>''',
[('Mùng 1 Tết có nên gội đầu không?', 'Kiêng gội đầu mùng 1 là quan niệm dân gian, không có cơ sở khoa học. Nếu muốn giữ tục, hãy gội kỹ trước giao thừa.'),
 ('Vì sao người ta kiêng gội đầu ngày Tết?', 'Theo quan niệm truyền miệng, gội đầu đầu năm sẽ làm trôi may mắn, tài lộc.'),
 ('Tết ở miền Nam có nên gội đầu hằng ngày?', 'Bác sĩ da liễu khuyên miền Nam Tết nóng nên gội hằng ngày để tránh nấm da, viêm nang lông.'),
 ('Gội đầu dưỡng sinh ở VESSCA giá bao nhiêu?', 'Từ 99.000₫ cho gói 30 phút tới 469.000₫ cho gói Thiên đường 75 phút, tuỳ dầu gội.')]),
('Should You Wash Your Hair During Tết? The Custom and a Dermatologist’s View',
 'Many Vietnamese families avoid washing hair on the first three days of the lunar new year. What the custom means and what a dermatologist advises for hot southern Tết.',
 'Washing Hair During Tết: Custom and Advice | VESSCA',
 'Avoiding hair washing on days 1–3 of Tết is folk belief. A dermatologist’s advice for hot southern Tết, and pre-Tết head spa at VESSCA, Binh Thanh.',
 ['hair wash Tet', 'head spa Saigon', 'head spa Binh Thanh'],
'''<p>The belief: washing your hair early in the new year washes away luck. There is no scientific basis; follow it or not as your family prefers.</p>
<p>A dermatologist quoted by VnExpress advises daily washing in the hot south, daily or every other day for oily scalps, conditioner on lengths only, and never sleeping with wet hair.</p>
<p>To keep the custom, wash thoroughly on New Year's Eve, avoid styling products, and do not overuse dry shampoo.</p>
<p>VESSCA head spa: 30 minutes from 99,000₫ up to the 75-minute Paradise Ritual at 419,000–469,000₫. Please call for Tết opening hours.</p>''',
[('Can I wash my hair on day 1 of Tết?', 'The taboo is folk belief; wash before New Year\'s Eve if you keep it.'), ('What do doctors say?', 'Daily washing in hot weather.'), ('Head spa price?', 'From 99,000₫.')]),
('설날에 머리를 감으면 안 될까? 풍습과 피부과 조언',
 '베트남에는 설 첫 3일 동안 머리를 감지 않는 풍습이 있습니다. 그 의미와 더운 남부 설에 대한 피부과 조언입니다.',
 '설날 머리 감기, 풍습과 조언 | VESSCA',
 '설 1–3일 머리 감기 금기는 민간 풍습입니다. 더운 남부 설 피부과 조언과 VESSCA 설 전 헤드 스파.',
 ['설날 머리 감기', '호치민 헤드스파', '빈탄 헤드스파'],
'''<p>새해 초 머리를 감으면 복이 씻겨 나간다는 민간 속설이며 과학적 근거는 없습니다.</p>
<p>VnExpress에 인용된 피부과 전문의는 더운 남부에서는 매일 감고, 린스는 모발에만, 젖은 머리로 자지 말 것을 권합니다.</p>
<p>풍습을 지키려면 섣달그믐에 꼼꼼히 감으세요. VESSCA 헤드 스파는 30분 99,000₫부터입니다.</p>''',
[('설 첫날 감아도 되나요?', '민간 속설일 뿐입니다.'), ('의사 조언은?', '더운 날씨엔 매일 감으세요.'), ('가격은?', '99,000₫부터입니다.')]),
('春节能洗头吗?习俗与皮肤科医生的建议',
 '许多越南家庭在新年头三天不洗头。这一习俗的含义,以及皮肤科医生对南方炎热春节的建议。',
 '春节洗头:习俗与建议 | VESSCA',
 '春节初一至初三不洗头是民间说法。皮肤科医生对南方炎热春节的建议,以及 VESSCA 节前头部护理。',
 ['春节洗头', '胡志明 头疗', '平盛郡 洗头'],
'''<p>民间认为新年初洗头会把好运洗走,但并无科学依据。</p>
<p>VnExpress 引述的皮肤科医生建议:南方天气炎热应每天洗头,护发素只抹发干,不要湿发睡觉。</p>
<p>若想守习俗,可在除夕前彻底洗净。VESSCA 头部护理 30 分钟 99,000₫ 起。</p>''',
[('初一能洗头吗?', '这是民间说法,可在除夕前洗。'), ('医生怎么说?', '炎热天气每天洗。'), ('价格?', '99,000₫ 起。')]))
