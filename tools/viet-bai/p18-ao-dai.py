# -*- coding: utf-8 -*-
"""Đợt 43 (8/12/2026) — viết lại sâu bài nail-tet-chup-anh-ao-dai thành bài
"Mặc áo dài làm nail gì". Giữ nguyên địa chỉ bài (đã có lịch sử trên Google),
thay vì đẻ thêm một bài trùng ý.

Lý do: chủ tiệm nhận xét bài đợt 42 hời hợt (bài cũ 333 chữ, một khuôn chung với
9 bài Tết khác). Google cũng chấm vậy: 47/112 bài đăng từ 14/11 không được lập
chỉ mục. Từ đợt 43, mỗi bài bám một khoảnh khắc thật của khách và viết sâu.

Từ khoá (Google autocomplete 8/12): "nail áo dài", "mẫu nail áo dài",
"nail chụp áo dài", "nail mặc áo dài", "nail cho áo dài".

Dữ kiện dùng trong bài, đã đối chiếu nguồn báo 8/12:
- Năm hướng áo dài Tết các thương hiệu lăng xê: lụa đơn sắc dáng suông kiểu
  thập niên 1930, đính kết sequin, hoạ tiết cách điệu từ cổ phục, gấm hoa văn,
  cách điệu từ trang phục phương Tây (VnExpress).
- Kim sa, ren, chất liệu bắt sáng được nhiều thương hiệu dùng (Nhân Dân).
- Tết 2027 đến sớm hơn khoảng hai tuần so với mọi năm (VnExpress).
- Lăng Ông Bà Chiểu là điểm chụp áo dài Tết đông khách, nên đi sáng sớm hoặc
  xế chiều; áo trơn tông trung tính hoặc trầm lên hình hợp (PLO, Vietcetera).
Không nhắc lịch mở cửa Tết của tiệm — chủ tiệm chưa chốt (8/12).
"""
import json, os, re

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                 'content', 'posts', 'nail-tet-chup-anh-ao-dai.json')
d = json.load(open(P, encoding='utf-8'))

VI_CONTENT = '''<p>Trong một bộ ảnh áo dài, bàn tay xuất hiện nhiều hơn bạn nghĩ: tay cầm nón lá, tay giữ cành mai, tay vuốt tà áo, tay đặt lên lan can gỗ, tay chắp trước ngực. Ảnh cận tay gần như bộ nào cũng có. Vì vậy chọn nail cho áo dài không phải chuyện phụ, và cũng không nên chọn theo ảnh mẫu trên mạng.</p>
<p>Cách chọn đúng là đi theo thứ tự: <b>chất vải trước, màu áo sau, trang sức cuối cùng</b>. Bài này đi lần lượt từng bước.</p>

<h2>Bước 1: nhìn chất vải trước</h2>
<p>Hai cái áo cùng màu đỏ nhưng một cái lụa trơn, một cái gấm hoa văn, thì bộ nail hợp với mỗi cái khác hẳn nhau. Chất vải quyết định bộ nail nên lấp lánh hay nên trơn.</p>

<h3>Lụa trơn, tơ, dáng suông kiểu thập niên 1930</h3>
<p>Đây là một trong những hướng áo dài Tết được các thương hiệu đẩy mạnh. Lụa có bề mặt mềm, bắt sáng nhẹ và đều. Nail hợp nhất là loại có cùng tính chất đó: <b>sơn thạch</b>, nude bóng, hoặc <b>ánh xà cừ</b>. Ba loại này bắt sáng mềm giống mặt lụa. Tránh nhũ hạt to, vì nhũ thô đặt cạnh lụa trơn trông như hai bộ đồ khác nhau.</p>

<h3>Gấm hoa văn</h3>
<p>Áo gấm đã có sẵn rất nhiều chi tiết. Nail mà thêm hoạ tiết nữa là tranh nhau. Cách làm hay nhất: <b>sơn trơn một màu, lấy đúng một màu phụ trong hoa văn của áo</b>. Ví dụ áo gấm đỏ có hoa văn vàng thì nail vàng champagne trơn; áo gấm xanh có hoa hồng nhạt thì nail hồng sữa trơn. Người xem ảnh sẽ thấy bàn tay và áo "cùng một bộ" mà không biết vì sao.</p>

<h3>Nhung</h3>
<p>Nhung hút sáng, trông trầm và dày. Nail hợp với nhung là loại có chiều sâu: <b>nail velvet</b>, <b>mắt mèo</b>, hoặc màu đậm bóng như burgundy, xanh rêu, nâu socola. Màu pastel nhạt đặt cạnh nhung thường bị lép.</p>

<h3>Kim sa, sequin, ren</h3>
<p>Kim sa và chất liệu bắt sáng đang được nhiều thương hiệu dùng cho áo dài Tết. Với loại áo này, nguyên tắc ngược lại hoàn toàn: <b>áo đã lấp lánh thì nail phải trơn</b>. Không đính đá, không nhũ to. Nude bóng hoặc một màu trơn cùng tông với áo là đủ. Nếu vẫn muốn có chút ánh, chọn mắt mèo ánh rất nhẹ, cùng tông với áo.</p>

<h3>Voan, hoa nhí, áo in hoạ tiết cổ phục</h3>
<p>Chất nhẹ và vui mắt. Nail pastel đục hợp nhất: hồng sữa, kem, xanh bạc hà nhạt. Nếu muốn có chi tiết, vẽ một bông hoa nhí thật nhỏ ở đúng một móng, lấy màu từ hoạ tiết của áo.</p>

<h2>Bước 2: màu nail theo màu áo</h2>
<ul>
<li><b>Áo đỏ, đỏ gạch:</b> nail nhạt — nude ngả be hoặc trắng sữa. Lỗi hay gặp nhất là đỏ cạnh đỏ nhưng lệch sắc: áo đỏ cam mà móng đỏ thẫm, lên ảnh thấy rõ hai màu đánh nhau. Nếu nhất định muốn móng đỏ, mang vạt áo theo khi đi làm nail để so màu tại chỗ.</li>
<li><b>Áo hồng phấn:</b> nail trắng sữa, hồng sữa nhạt hơn áo một bậc, hoặc ánh xà cừ. Tránh hồng đậm hơn áo.</li>
<li><b>Áo xanh ngọc, xanh da trời:</b> nude hoặc trắng sữa. Nếu áo trơn, có thể thêm một móng nhũ bạc mảnh. Tránh nail xanh trùng nhóm với áo.</li>
<li><b>Áo xanh mạ non, xanh lá:</b> nude ngả be, nâu trà nhạt. Hai màu ấm này làm nổi xanh lá mà không tranh.</li>
<li><b>Áo trắng, kem:</b> đây là lúc móng được nổi. Đỏ, burgundy, đỏ rượu đều đẹp, vì nền áo trơn và sáng.</li>
<li><b>Áo vàng, cam:</b> nude ngả be hoặc nâu trà. Tránh hồng lạnh, vì hồng lạnh cạnh vàng làm tay trông xám.</li>
<li><b>Áo đen, tím than:</b> đỏ rượu, đỏ thẫm, hoặc nude bóng. Áo tối làm màu móng nổi gấp đôi.</li>
<li><b>Áo nhiều màu, hoạ tiết đậm:</b> chọn một màu phụ trong áo, sơn trơn. Không chọn màu chính, vì móng sẽ lẫn vào áo.</li>
</ul>

<h2>Bước 3: trang sức và phụ kiện</h2>
<p>Trang sức đeo kèm quyết định nên dùng ánh kim gì trên móng.</p>
<ul>
<li><b>Trang sức vàng</b> (kiềng, vòng, nhẫn vàng): nail champagne, nhũ vàng mịn, hoặc đường viền vàng mảnh. Tránh nhũ bạc, vì vàng và bạc cạnh nhau trong ảnh cận tay rất dễ lộ.</li>
<li><b>Ngọc trai:</b> ánh xà cừ hoặc trắng sữa. Hai loại này cùng họ ánh sáng với ngọc trai.</li>
<li><b>Trang sức bạc:</b> nude lạnh, xám khói, hoặc nhũ bạc mịn.</li>
<li><b>Nón lá, quạt, cành mai, cành đào:</b> tay phải cầm nắm nhiều. Móng dài vừa phải, form oval hoặc almond nhẹ. Móng quá dài vừa khó cầm, vừa che mất đường ngón tay trong ảnh.</li>
</ul>

<h2>Bước 4: kiểu áo</h2>
<p><b>Áo dài truyền thống</b> hợp nail tối giản: trơn một màu, form oval. Cái đẹp của áo truyền thống nằm ở sự chỉn chu, nail cầu kỳ làm lệch tinh thần đó.</p>
<p><b>Áo cách tân</b> cho phép nail mạnh tay hơn: mắt mèo, tráng gương, một móng có chi tiết.</p>
<p><b>Phong cách "phú bà"</b> — gấm, trang sức vàng, màu đậm — hợp burgundy hoặc đỏ rượu bóng, thêm một đường nhũ vàng mảnh ở chân móng. Đậm nhưng vẫn sang.</p>

<h2>Làm nail trước buổi chụp bao lâu</h2>
<p>Trước buổi chụp <b>một tới hai ngày</b>. Không làm cùng ngày, vì nếu có chỗ cần sửa thì không kịp. Không làm quá sớm, vì phần chân móng mọc ra sẽ lộ rõ trong ảnh cận.</p>
<p>Tết 2027 đến sớm hơn mọi năm khoảng hai tuần, nên nhiều người chụp ảnh áo dài ngay từ tháng 12. Nếu buổi chụp cách Tết hơn hai tuần mà Tết bạn vẫn mặc áo dài đi chơi, thường phải làm nail hai lần. Cách tiết kiệm: chọn một màu dùng được cho cả buổi chụp lẫn ngày Tết, như nude bóng, trắng sữa hoặc burgundy.</p>

<h2>Đừng quên tóc và da tay</h2>
<p>Ảnh cận tay không chỉ có móng. Da tay khô, viền móng xước măng rô lộ rất rõ dưới ánh sáng chụp ảnh. Một buổi chăm sóc da tay trước hôm chụp làm khác biệt nhiều hơn người ta nghĩ.</p>
<p>Tóc cũng vậy: tóc gội sạch và sấy phồng chân tóc từ hôm trước giữ nếp tốt hơn tóc gội sáng sớm hôm chụp. Nếu bạn làm nail và gội đầu dưỡng sinh cùng một buổi tại VESSCA, nói trước khi đặt lịch để tiệm xếp liền giờ.</p>

<h2>Tóm tắt nhanh</h2>
<ul>
<li>Áo trơn, lụa: nail có ánh mềm — thạch, xà cừ, nude bóng.</li>
<li>Áo gấm, nhiều hoạ tiết: nail trơn, lấy một màu phụ của áo.</li>
<li>Áo kim sa, sequin: nail trơn, không đá.</li>
<li>Áo nhung: nail có chiều sâu — velvet, mắt mèo, màu đậm.</li>
<li>Áo trắng, kem: lúc duy nhất nên để móng đỏ nổi.</li>
<li>Trang sức vàng thì ánh vàng; ngọc trai thì xà cừ.</li>
</ul>
<p>Muốn đi chụp ở đâu quanh Bình Thạnh và chuẩn bị ra sao, xem bài <a href="/blog/duong-dua-ao-dai-tet/">gia nhập đường đua áo dài Tết</a>. Chi tiết từng loại ở các bài <a href="/blog/nail-velvet-han-quoc/">nail velvet</a>, <a href="/blog/nail-xa-cu-anh-trai/">nail xà cừ ánh trai</a>, <a href="/blog/nail-tet-mau-do/">nail Tết màu đỏ</a>. Bảng giá ở trang <a href="/bang-gia/">Bảng giá</a>, gói gội đầu ở trang <a href="/goi-dau/">Gội đầu dưỡng sinh</a>.</p>'''

d.update({
  'title': 'Mặc áo dài làm nail gì? Chọn theo chất vải, màu áo và trang sức',
  'excerpt': 'Cách chọn nail cho áo dài theo đúng thứ tự: chất vải trước, màu áo sau, trang sức cuối cùng. Kèm bảng ghép màu áo với màu nail và lịch làm trước buổi chụp.',
  'metaTitle': 'Mặc áo dài làm nail gì? Chọn theo vải và màu áo | VESSCA',
  'metaDescription': 'Nail cho áo dài: chọn theo chất vải (lụa, gấm, nhung, kim sa), theo màu áo và trang sức đi kèm. Làm trước buổi chụp bao lâu, móng dài bao nhiêu là vừa.',
  'keywords': ['nail áo dài','mẫu nail áo dài','nail chụp áo dài','nail mặc áo dài','nail cho áo dài','nail áo dài tết'],
  'coverAlt': 'Bàn tay làm nail đi cùng áo dài',
  'content': VI_CONTENT,
  'faq': [
    {'q':'Mặc áo dài đỏ nên làm nail màu gì?','a':'Nude ngả be hoặc trắng sữa. Nếu muốn móng đỏ, mang vạt áo theo khi đi làm nail để so màu tại chỗ, vì đỏ cạnh đỏ mà lệch sắc rất lộ trong ảnh.'},
    {'q':'Áo dài kim sa có nên làm nail đính đá không?','a':'Không. Áo đã lấp lánh thì nail nên trơn. Nude bóng hoặc một màu trơn cùng tông với áo là đủ.'},
    {'q':'Nên làm nail trước buổi chụp áo dài bao lâu?','a':'Một tới hai ngày. Làm cùng ngày thì không kịp sửa, làm quá sớm thì chân móng mọc ra lộ trong ảnh cận.'},
    {'q':'Một bộ nail dùng cho cả buổi chụp và ngày Tết được không?','a':'Được nếu hai dịp cách nhau dưới hai tuần và chọn màu dùng được lâu như nude bóng, trắng sữa hoặc burgundy.'},
  ],
  'updatedAt': '2026-12-08T09:00:00+07:00',
})

d['i18n']['en'].update({
  'title': 'What Nails to Wear With an Áo Dài: Choose by Fabric, Colour and Jewellery',
  'excerpt': 'How to choose nails for an áo dài in the right order: fabric first, colour second, jewellery last — with a colour pairing guide and when to book before a photo shoot.',
  'metaTitle': 'Nails for an Áo Dài — By Fabric, Colour, Jewellery | VESSCA',
  'metaDescription': 'Nails to wear with an áo dài: choose by fabric (silk, brocade, velvet, sequins), by dress colour and by jewellery. When to book before a shoot.',
  'keywords': ['ao dai nails','nails for ao dai','tet photoshoot nails','vietnamese dress manicure'],
  'coverAlt': 'Hands with a manicure matched to an áo dài',
  'content': '''<p>In an áo dài photo set your hands appear constantly: holding a conical hat, a branch of apricot blossom, smoothing the panel of the dress. Close-ups of hands are in almost every set. The right order is <b>fabric first, colour second, jewellery last</b>.</p>
<h2>Fabric first</h2>
<ul>
<li><b>Plain silk, 1930s straight cut:</b> silk catches light softly. Jelly polish, glossy nude or mother-of-pearl match that. Avoid chunky glitter.</li>
<li><b>Patterned brocade:</b> the dress already has plenty of detail. Use one plain colour taken from a secondary colour in the pattern.</li>
<li><b>Velvet:</b> absorbs light and reads deep. Velvet-effect nails, cat-eye, or a deep glossy burgundy, moss or chocolate. Pale pastels look flat beside it.</li>
<li><b>Sequins, beading, lace:</b> the dress already sparkles, so the nails stay plain. No stones.</li>
<li><b>Chiffon, small florals:</b> soft opaque pastels; if you want detail, one tiny flower on a single nail.</li>
</ul>
<h2>Colour by dress</h2>
<ul>
<li><b>Red or brick red:</b> nude or milky white. Red beside red in a slightly different red is the most visible mistake on camera — bring a swatch of the fabric if you insist on red.</li>
<li><b>Powder pink:</b> milky white, a pink one step lighter, or mother-of-pearl.</li>
<li><b>Jade or sky blue:</b> nude or milky white.</li>
<li><b>Fresh green:</b> beige nude or light tea brown.</li>
<li><b>White or cream:</b> the one time a red or burgundy nail should stand out.</li>
<li><b>Black or navy:</b> wine red, deep red or glossy nude.</li>
</ul>
<h2>Jewellery</h2>
<p>Gold jewellery calls for champagne or fine gold shimmer; pearls call for mother-of-pearl or milky white; silver calls for cool nude or fine silver. Since you will be holding a hat, fan or blossom branch, keep length moderate with a soft oval or almond.</p>
<h2>When to book</h2>
<p>One to two days before the shoot. Lunar New Year 2027 comes about two weeks earlier than usual, so many people shoot in December; if the shoot and the holiday are more than two weeks apart you will usually need two sets, unless you pick a long-wearing shade like glossy nude, milky white or burgundy.</p>
<p>Prices on the <a href="/en/bang-gia/">price list</a>; head spa packages on the <a href="/en/goi-dau/">head spa page</a>.</p>''',
  'faq': [
    {'q':'What nail colour goes with a red áo dài?','a':'Beige nude or milky white. If you want red, bring the fabric to match on the spot.'},
    {'q':'Should I add stones with a sequinned áo dài?','a':'No — the dress already sparkles, so keep the nails plain.'},
    {'q':'How long before the shoot should I book?','a':'One to two days before.'},
  ],
})

d['i18n']['ko'].update({
  'title': '아오자이에는 어떤 네일? 원단, 색, 장신구 순서로 고르기',
  'excerpt': '아오자이에 맞는 네일을 고르는 순서: 원단이 먼저, 색이 다음, 장신구가 마지막. 색 조합 가이드와 촬영 전 예약 시점.',
  'metaTitle': '아오자이 네일 — 원단·색·장신구로 고르기 | VESSCA',
  'metaDescription': '아오자이에 맞는 네일: 실크, 브로케이드, 벨벳, 스팽글 등 원단별, 옷 색별, 장신구별 선택법과 촬영 전 예약 시점.',
  'keywords': ['아오자이 네일','베트남 전통의상 네일','설 촬영 네일','호치민 네일'],
  'coverAlt': '아오자이에 맞춘 네일',
  'content': '''<p>아오자이 사진에는 손이 자주 등장합니다. 논라(삿갓)를 들거나, 매화 가지를 잡거나, 옷자락을 쓸어내리는 장면입니다. 순서는 <b>원단 먼저, 색 다음, 장신구 마지막</b>입니다.</p>
<h2>원단 먼저</h2>
<ul>
<li><b>무지 실크, 1930년대풍 일자 실루엣:</b> 부드럽게 빛을 받습니다. 젤리, 광택 누드, 자개 펄이 맞고 굵은 글리터는 피하십시오.</li>
<li><b>문양 브로케이드:</b> 옷에 디테일이 많으니 네일은 단색, 문양 속 보조색 하나를 가져옵니다.</li>
<li><b>벨벳:</b> 깊은 느낌이라 벨벳 네일, 캣아이, 진한 버건디가 맞습니다.</li>
<li><b>스팽글, 비즈, 레이스:</b> 옷이 반짝이므로 네일은 단색, 큐빅 없이.</li>
</ul>
<h2>옷 색별</h2>
<ul>
<li><b>빨강:</b> 누드나 밀키 화이트. 톤이 다른 빨강끼리 붙으면 사진에서 바로 보입니다.</li>
<li><b>파우더 핑크:</b> 밀키 화이트, 한 톤 연한 핑크, 자개 펄.</li>
<li><b>옥색, 하늘색:</b> 누드나 밀키 화이트.</li>
<li><b>흰색, 크림:</b> 빨강이나 버건디가 돋보이는 유일한 경우입니다.</li>
</ul>
<h2>장신구</h2>
<p>금 장신구에는 샴페인 골드, 진주에는 자개 펄이나 밀키 화이트, 은에는 쿨 누드가 맞습니다. 삿갓이나 부채를 들어야 하니 길이는 적당히, 오벌이나 부드러운 아몬드가 좋습니다.</p>
<h2>예약 시점</h2>
<p>촬영 1~2일 전입니다. 2027년 설은 평소보다 약 2주 이르기 때문에 12월에 촬영하는 분이 많습니다.</p>
<p>금액은 <a href="/ko/bang-gia/">가격표</a>에 있습니다.</p>''',
  'faq': [
    {'q':'빨간 아오자이에는 어떤 색이 맞나요?','a':'누드나 밀키 화이트입니다.'},
    {'q':'스팽글 아오자이에 큐빅을 올려도 될까요?','a':'권하지 않습니다. 옷이 이미 반짝이므로 네일은 단색으로 두십시오.'},
  ],
})

d['i18n']['zh'].update({
  'title': '穿長衫（奧黛）配什麼美甲？依布料、顏色與首飾挑選',
  'excerpt': '為長衫挑選美甲的順序：先看布料，再看顏色，最後看首飾。附配色建議與拍攝前的預約時機。',
  'metaTitle': '長衫（奧黛）美甲 — 依布料、顏色、首飾挑選 | VESSCA',
  'metaDescription': '長衫美甲：依絲綢、織錦、絲絨、亮片等布料，依衣服顏色與首飾挑選，以及拍攝前何時預約。',
  'keywords': ['奧黛美甲','長衫美甲','越南傳統服裝美甲','胡志明美甲'],
  'coverAlt': '搭配長衫的美甲',
  'content': '''<p>長衫寫真裡，手出現的次數很多：拿斗笠、握梅花枝、撫衣襬。順序是<b>先看布料，再看顏色，最後看首飾</b>。</p>
<h2>先看布料</h2>
<ul>
<li><b>素面絲綢、1930 年代直筒剪裁：</b>光澤柔和，適合果凍色、亮面裸色或貝殼光。避開大顆亮片。</li>
<li><b>有花紋的織錦：</b>衣服細節已多，美甲做素色，取花紋中的一個輔色。</li>
<li><b>絲絨：</b>沉穩厚實，適合絲絨美甲、貓眼或深酒紅。</li>
<li><b>亮片、串珠、蕾絲：</b>衣服已經閃亮，美甲維持素色、不貼鑽。</li>
</ul>
<h2>依衣服顏色</h2>
<ul>
<li><b>紅色：</b>裸色或牛奶白。色調不同的兩種紅放在一起，在照片裡非常明顯。</li>
<li><b>粉嫩粉：</b>牛奶白、淡一階的粉或貝殼光。</li>
<li><b>玉色、天藍：</b>裸色或牛奶白。</li>
<li><b>白色、奶油色：</b>這是唯一適合讓紅色或酒紅跳出來的時候。</li>
</ul>
<h2>首飾</h2>
<p>金飾配香檳金或細金珠光，珍珠配貝殼光或牛奶白，銀飾配冷調裸色。要拿斗笠或扇子，長度適中、橢圓或柔和杏仁形較好。</p>
<h2>預約時機</h2>
<p>拍攝前一到兩天。2027 年農曆新年比往年早約兩週，許多人在 12 月就拍。</p>
<p>價格請見<a href="/zh/bang-gia/">價目表</a>。</p>''',
  'faq': [
    {'q':'紅色長衫配什麼顏色的美甲？','a':'裸色或牛奶白。'},
    {'q':'亮片長衫可以貼鑽嗎？','a':'不建議，衣服已經閃亮，美甲維持素色即可。'},
  ],
})

# giữ nguyên chữ không hợp lệ: soát nhanh
for k in ('content',):
    assert '<h2>' in d[k]
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
txt = re.sub('<[^>]+>', ' ', d['content'])
print('ok — so chu VI:', len(txt.split()))
