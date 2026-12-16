# -*- coding: utf-8 -*-
"""Bổ sung (16/12/2026): thêm một mục nội dung cho các bài ngắn (<440 chữ) của đợt 46–47 để đạt chuẩn ~500+ chữ."""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'posts')
ADD = {
'nail-mau-xam-khoi-sang-trong': '''<h2>Xám khói theo dịp</h2>
<ul>
<li><b>Đi làm:</b> xám trơn hoặc greige, form oval ngắn, bóng mịn. Không cần thêm chi tiết.</li>
<li><b>Đi tiệc tối:</b> xám mắt mèo hoặc nhũ bạc ở một móng; dưới đèn vàng ánh bạc lên rất rõ.</li>
<li><b>Chụp ảnh, sự kiện:</b> xám thạch kèm một viên đá nhỏ ở chân móng, nhìn mờ ảo mà vẫn nổi.</li>
<li><b>Mùa mưa, trời âm u:</b> xám khói hợp không khí trầm, giúp tay không bị "lạc tông".</li>
</ul>
<h2>Những điều dễ nhầm với màu xám</h2>
<p>Xám có thể bị nhầm với "bẩn" nếu sơn không đều hoặc có bụi. Lý do nhiều người ngại màu xám là từng gặp bộ xám loang, đục. Khi lớp màu mỏng, đều và bề mặt phẳng, xám trông sạch và sang. Đây cũng là chỗ hiểu vì sao bước chuẩn bị bề mặt quan trọng: xem bài <a href="/blog/son-gel-bi-nhan-nho-hat-nguyen-nhan/">sơn gel bị nhăn, nổi hạt, loang</a>. Nếu da tay của bạn đang xỉn hoặc sạm, hãy dưỡng ẩm và chống nắng, vì xám làm lộ tông da nhiều hơn các màu ấm.</p>''',
'nail-mau-be-kem-nude-am': '''<h2>Lỗi thường gặp khi chọn nude</h2>
<ul>
<li><b>Chọn theo ảnh mạng.</b> Màu nude trên màn hình khác nhiều so với thực tế; hãy xem trên kệ sơn tại tiệm.</li>
<li><b>Chọn nude quá nhạt hơn da.</b> Móng trông như thiếu máu; nude nên cùng tông hoặc đậm hơn da nửa tông.</li>
<li><b>Bỏ qua viền da.</b> Nude càng nhạt, viền da khô, xước càng lộ. Dưỡng viền mỗi tối. Xem <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li><b>Chọn một lần, dùng mãi.</b> Da thay đổi theo mùa; sau kỳ nắng, sắc nude hợp có thể khác.</li>
</ul>
<h2>Nude cho từng dịp</h2>
<p>Đi làm: be trơn bóng. Dự cưới: hồng nude hoặc be thạch. Chụp ảnh: nude kèm ánh mắt mèo champagne. Du lịch: nude ấm, ít lộ chân móng khi mọc dài. Đây cũng là bộ nên chọn khi bạn muốn "ít phải nghĩ" mà vẫn gọn.</p>''',
'cham-soc-nail-khi-tap-gym-boi-loi': '''<h2>Chuẩn bị trước buổi tập</h2>
<ul>
<li>Cắt gọn, dũa mịn đầu móng để không có cạnh sắc mắc vào dụng cụ.</li>
<li>Kiểm tra mép gel: nếu thấy hở, xử lý trước khi bơi hoặc tập nặng.</li>
<li>Mang găng tập, nhất là khi tập tạ, kéo xà.</li>
<li>Mang dầu dưỡng viền móng để thoa sau khi tắm.</li>
</ul>
<h2>Thói quen sau khi tập</h2>
<p>Sau buổi tập, tay thường ra mồ hôi và tiếp xúc với dụng cụ dùng chung. Rửa tay sạch, lau khô, dưỡng ẩm. Với móng chân, thay tất, để giày thông thoáng. Nếu bạn nhận thấy móng chân đau, đen hoặc bong sau khi chạy nhiều, hãy giảm cường độ và gặp bác sĩ nếu không hết. Đây là chuyện của sức khoẻ, không phải của nail.</p>''',
'son-gel-hay-son-thuong-cho-mong-chan': '''<h2>Chọn màu cho móng chân</h2>
<p>Màu sáng, thạch, nude và đỏ đất đều hợp móng chân và dễ đồng bộ với tay. Mùa dép hở, màu tươi như cam đất, đỏ, xanh biển nhìn nổi; mùa mưa, màu nude, tông trầm thực tế hơn. Mắt mèo và nhũ cũng lên rất đẹp trên móng chân dưới ánh nắng. Xem bài <a href="/blog/nail-di-bien-du-lich/">nail đi biển, du lịch</a> để chọn màu cho chuyến đi.</p>
<h2>Lưu ý khi đi giày ngay sau khi làm</h2>
<p>Gel đã khô sau khi hơ đèn nên bạn có thể mang dép ngay. Nhưng nếu đi giày bó chặt ngay sau khi làm, ngón dễ bị ép, lớp gel có thể mòn ở đầu móng. Hãy chọn giày rộng rãi trong ngày đầu, nhất là khi vừa làm chân kèm Foot Ritual để da còn mềm. Làm chân trước chuyến đi, dịp mặc váy hoặc sự kiện là hợp lý.</p>''',
'mong-moc-cham-lam-sao-de-dai-ra': '''<h2>Chế độ chăm sóc gợi ý trong 12 tuần</h2>
<table>
<thead><tr><th>Giai đoạn</th><th>Việc làm</th></tr></thead>
<tbody>
<tr><td>Tuần 1–4</td><td>Dưỡng viền mỗi tối, giữ móng ngắn gọn, bo tròn đầu móng; không bóc gel</td></tr>
<tr><td>Tuần 5–8</td><td>Có thể gia cố nhẹ bằng sơn cứng móng nếu móng hay mẻ; dặm đúng hạn</td></tr>
<tr><td>Tuần 9–12</td><td>Móng dài thêm vài milimét; vẫn giữ bo tròn, đeo găng, không dùng móng thay dụng cụ</td></tr>
</tbody>
</table>
<h2>Những điều không nên kỳ vọng</h2>
<p>Không có loại dầu, thuốc nào làm móng mọc nhanh gấp đôi; đừng tin các lời quảng cáo như vậy. Thay đổi lớn nhất đến từ việc giảm các tác nhân làm gãy. Nếu bạn nuôi móng nhưng móng vẫn tách lớp nhiều, hãy xem lại các thói quen ở bài <a href="/blog/mong-bi-tach-lop-nguyen-nhan/">móng bị tách lớp</a> hoặc nhờ thợ xem móng của bạn khi đặt lịch.</p>''',
'chon-mau-nail-cong-so-theo-trang-phuc': '''<h2>Nail đi làm theo mùa</h2>
<ul>
<li><b>Mùa nắng nóng:</b> thạch sáng, hồng sữa, nude be; nhẹ và mát mắt.</li>
<li><b>Mùa mưa:</b> màu trầm hơn như nâu sữa, xám khói, đỏ rượu mờ.</li>
<li><b>Cuối năm, mùa tiệc:</b> mắt mèo champagne hoặc nhũ nhẹ ở một móng, dùng được cả công sở và tiệc.</li>
</ul>
<h2>Khi nào nên đổi màu</h2>
<p>Nếu công việc cần hình ảnh nhất quán, hãy chọn một "bộ nền" như nude hoặc hồng sữa rồi chỉ đổi chi tiết nhỏ mỗi lần dặm: French mảnh, một móng nhũ. Cách này tiết kiệm hơn đổi cả màu, mà tay vẫn có cảm giác mới. Xem <a href="/blog/nail-mau-be-kem-nude-am/">nail be kem, nude ấm</a> và <a href="/blog/nail-mau-xam-khoi-sang-trong/">nail xám khói</a> để có thêm lựa chọn nền.</p>''',
'nail-mau-hong-sua-kieu-han': '''<h2>Hồng sữa theo từng sắc</h2>
<ul>
<li><b>Hồng sữa trắng:</b> nhẹ như sữa, gần với "móng sạch"; hợp tay trắng và dáng tay thon.</li>
<li><b>Hồng sữa đào:</b> ánh cam nhẹ, tươi, hợp tông da vàng.</li>
<li><b>Hồng sữa lạnh:</b> ánh tím nhẹ, mát, hợp tông da sáng lạnh.</li>
<li><b>Hồng sữa nâu:</b> ngả đất, trưởng thành, hợp da ngăm.</li>
</ul>
<h2>Phối với chi tiết nhỏ</h2>
<p>Hồng sữa nền đẹp cho French mảnh trắng hoặc bạc (15.000₫), hoa khô nhỏ (10.000–25.000₫) hoặc một viên đá Swarovski ở chân móng (20.000–80.000₫ mỗi viên). Chỉ nên chọn một chi tiết để giữ vẻ sạch của màu nền. Đọc <a href="/blog/charm-hoa-kho-nhu-rac-trang-tri-nail/">hoa khô, nhũ rắc, charm, đá</a> để chọn kiểu trang trí.</p>''',
'form-mong-cho-ngon-tay-to-ban-tay-nho-hay-lon': '''<h2>Những sai lầm hay gặp khi chọn form</h2>
<ul>
<li><b>Chọn form theo xu hướng, không theo tay.</b> Móng vuông sắc đẹp trên tay mẫu nhưng có thể làm ngón ngắn, to trông ngắn hơn.</li>
<li><b>Cắt móng sát viền hai bên.</b> Làm bản móng trông hẹp, ngón thô hơn.</li>
<li><b>Chọn độ dài cực đoan.</b> Quá ngắn khiến ngón ngắn; quá dài khiến tay nhỏ trông yếu.</li>
<li><b>Bỏ qua viền da.</b> Viền da gọn, sạch làm móng trông sáng và đầy đặn hơn nhiều.</li>
</ul>
<h2>Thử trước, chỉnh sau</h2>
<p>Form có thể chỉnh dần. Ở lần đầu, chọn form vừa phải, quan sát cảm giác sau vài ngày, rồi nói với thợ ở lần dặm để điều chỉnh. Cách này an toàn hơn đổi form hẳn trong một lần. Cắt da, chỉnh form và dưỡng viền móng có sẵn tại tiệm, tay 60.000₫.</p>''',
}
for slug, html in ADD.items():
    p = os.path.join(B, slug + '.json'); d = json.load(open(p, encoding='utf-8'))
    c = d['content']; i = c.rfind('<p>')
    if 'bs-skip' in c: continue
    d['content'] = c[:i] + html.strip() + '\n' + c[i:]
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); print('ok', slug)
