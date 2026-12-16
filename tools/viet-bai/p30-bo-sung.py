# -*- coding: utf-8 -*-
"""Bổ sung (16/12/2026): thêm mục nội dung cho các bài ngắn của đợt 6 (15–26/01/2027). Chỉ chạy một lần: có kiểm tra tiêu đề mục."""
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'posts')
ADD = {
'nail-mau-lavender-tim-nhat-kieu-han': ('Cách giữ màu lavender sạch và đẹp lâu', '''<h2>Cách giữ màu lavender sạch và đẹp lâu</h2>
<ul>
<li>Màu nhạt dễ lộ vết ố, nên hạn chế để móng tiếp xúc nghệ, cà ri, nước màu đậm khi vừa làm xong.</li>
<li>Dưỡng viền móng mỗi tối để viền da không khô, vì lavender làm viền da nổi rõ hơn.</li>
<li>Đến fill đúng hạn, vì phần móng mới mọc sẽ lộ rõ dưới lớp màu trong. Xem <a href="/blog/lich-duong-mong-giua-hai-lan-lam-nail/">lịch dưỡng móng giữa hai lần làm nail</a>.</li>
<li>Nếu thích điểm nhấn, một móng áp út rắc nhũ nhẹ hoặc vẽ đường mảnh màu trắng là đủ; không cần thêm nhiều chi tiết.</li>
</ul>
<p>Khi chưa chắc về sắc tím, bạn có thể nhờ kỹ thuật viên đặt thử hai đến ba chai cạnh nhau trên bàn tay trước khi chốt. Mất thêm một phút nhưng giúp bạn khỏi băn khoăn sau đó.</p>'''),
'nail-mau-xanh-mint-bac-ha-mat-lanh': ('Giữ màu mint luôn tươi', '''<h2>Giữ màu mint luôn tươi</h2>
<ul>
<li>Màu xanh nhạt trông sạch nhất khi bề mặt móng phẳng và lớp gel đều, nên hãy yêu cầu làm bề mặt kỹ trước khi sơn.</li>
<li>Tránh để móng tiếp xúc lâu với thuốc nhuộm tóc, thực phẩm màu đậm trong những ngày đầu.</li>
<li>Dùng kem chống nắng cho tay khi ra đường để da tay không sạm làm màu nail nhìn lạc tông. Xem <a href="/blog/chong-nang-cho-tay-sau-khi-lam-nail/">chống nắng cho tay sau khi làm nail</a>.</li>
</ul>
<h2>Gợi ý chi tiết nhỏ đi kèm</h2>
<p>Một đường French mảnh màu trắng, vài hạt nhũ bạc ở chân móng hoặc một chấm hoa khô nhỏ đều hợp với màu mint. Hoa khô có giá từ 10.000₫ đến 25.000₫ mỗi móng. Xem <a href="/blog/charm-hoa-kho-nhu-rac-trang-tri-nail/">charm, hoa khô, nhũ rắc trang trí nail</a>.</p>'''),
'nail-mau-vang-bo-butter-yellow-kieu-han': ('Cách phối trang phục với nail vàng bơ', '''<h2>Cách phối trang phục với nail vàng bơ</h2>
<ul>
<li><b>Áo trắng, kem:</b> cùng họ màu, nhìn thanh và đồng bộ.</li>
<li><b>Xanh nhạt, xanh denim:</b> tạo tương phản mát, vàng bơ nổi bật nhẹ.</li>
<li><b>Nâu, be đất:</b> cảm giác ấm, mộc.</li>
<li><b>Đen:</b> vàng bơ làm điểm sáng trên nền trang phục tối.</li>
</ul>
<h2>Vài lưu ý nhỏ</h2>
<p>Vàng nhạt rất dễ ngả sang ố nếu tiếp xúc nhiều với thực phẩm nhuộm màu, nên hãy dưỡng và giữ móng sạch. Nếu bạn muốn màu bền đẹp lâu, đừng để quá hạn fill. Xem <a href="/blog/cach-giu-nail-lau-bong/">cách giữ nail lâu bong</a>. Khi chọn lần đầu, bạn có thể thử trên một móng hoặc xem mẫu sơn thật tại tiệm trước khi quyết định cả bộ.</p>'''),
'nail-mau-nau-socola-sang-trong': ('Biến tấu để bộ nâu không bị nặng', '''<h2>Biến tấu để bộ nâu không bị nặng</h2>
<ul>
<li>Dùng sơn thạch thay vì sơn trơn để màu có độ trong, nhìn nhẹ hơn.</li>
<li>Phối một móng be hoặc trắng ngà làm điểm sáng.</li>
<li>Chọn form oval ngắn thay vì dài, để màu đậm không gây cảm giác nặng tay.</li>
<li>Thêm một đường vẽ mảnh màu vàng đồng hoặc rắc nhũ nhẹ ở chân móng. Vẽ có giá từ 10.000₫ và rắc nhũ từ 10.000₫ đến 25.000₫.</li>
</ul>
<p>Màu nâu cũng rất hợp để làm French ngược hoặc French màu. Xem <a href="/blog/nail-french-kieu-han/">nail French kiểu Hàn</a>. Nếu bạn phân vân giữa nâu socola và nâu trà, hãy xem cả hai trên tay trước khi chốt.</p>'''),
'nail-mau-cam-dat-terracotta-kieu-han': ('Chi tiết nhỏ hợp với màu cam đất', '''<h2>Chi tiết nhỏ hợp với màu cam đất</h2>
<ul>
<li>Một đường vẽ mảnh màu be hoặc trắng ngà tạo cảm giác tối giản.</li>
<li>Nhũ vàng đồng hoặc xà cừ nhẹ làm màu ấm hơn dưới nắng.</li>
<li>Hoa khô nhỏ ở một móng tạo cảm giác mộc, hợp tông đất.</li>
</ul>
<h2>Những điều nên cân nhắc trước khi chọn</h2>
<p>Cam đất đậm trông rất đẹp nhưng cần bề mặt móng đều; nếu móng có gợn, màu dễ lộ. Hãy nói với kỹ thuật viên nếu móng bạn có vân, sọc. Xem <a href="/blog/mong-soc-doc-dom-trang/">móng sọc dọc, đốm trắng</a>. Trong ngày đầu, tránh nước nóng và hóa chất để màu giữ đẹp. Xem <a href="/blog/lam-nail-xong-bao-lau-rua-tay/">làm nail xong bao lâu rửa tay</a>.</p>'''),
'mong-tay-mem-de-uon-nguyen-nhan-cach-cham-soc': ('Một ngày chăm móng mềm có thể trông như thế nào', '''<h2>Một ngày chăm móng mềm có thể trông như thế nào</h2>
<table>
<thead><tr><th>Thời điểm</th><th>Việc làm</th></tr></thead>
<tbody>
<tr><td>Sáng</td><td>Thoa kem tay, chống nắng cho tay trước khi ra ngoài</td></tr>
<tr><td>Trong ngày</td><td>Đeo găng khi rửa chén, lau nhà; không dùng móng cạy đồ</td></tr>
<tr><td>Tối</td><td>Dưỡng viền móng, massage nhẹ quanh móng một phút</td></tr>
<tr><td>Mỗi 3 đến 4 tuần</td><td>Đi fill hoặc làm lại đúng hạn, không cố giữ quá lâu</td></tr>
</tbody>
</table>
<p>Những việc này nhỏ, nhưng khi làm đều, móng ít bị bong gel hơn và cảm giác chắc hơn. Nếu bạn thấy móng mềm đột ngột kèm các dấu hiệu khác, hãy đi khám thay vì tự xử lý.</p>'''),
'goi-dau-cho-nguoi-ngoi-may-lanh-nhieu': ('Một buổi gội thư giãn diễn ra thế nào', '''<h2>Một buổi gội thư giãn diễn ra thế nào</h2>
<p>Bạn ngả lưng, được gội nhẹ nhàng, massage da đầu, rồi (tùy gói) đến cổ, vai, gáy, hoặc chăm da mặt. Gói 2 kéo dài 50 phút, gói 4 kéo dài 75 phút. Tiệm nhận khách giới hạn mỗi ngày nên không gian yên tĩnh, bạn có thể nhắm mắt nghỉ thật sự.</p>
<h2>Gợi ý chọn theo thời gian bạn có</h2>
<ul>
<li>Có khoảng 30 phút: Gói 1 gội sạch thơm, nhẹ nhàng.</li>
<li>Có khoảng 50 phút: Gói 2 massage chăm da đầu, hợp người làm văn phòng.</li>
<li>Có hơn một tiếng: Gói 4 Thiên đường 75 phút để nghỉ trọn vẹn.</li>
</ul>
<p>Xem thêm <a href="/blog/goi-thien-duong-75-phut/">gói Thiên đường 75 phút</a> và <a href="/blog/goi-dau-duong-sinh-gom-nhung-buoc-nao/">gội đầu dưỡng sinh gồm những bước nào</a>.</p>'''),
'cham-soc-mong-chan-hang-ngay-don-gian': ('Những thói quen nên bỏ', '''<h2>Những thói quen nên bỏ</h2>
<ul>
<li>Cắt da chân quá sâu hoặc tự cắt bằng dụng cụ không sạch.</li>
<li>Đi chân trần ở nơi ẩm ướt công cộng.</li>
<li>Đi đôi giày ướt cả ngày.</li>
<li>Chà gót bằng lực mạnh làm da trầy xước.</li>
<li>Bỏ qua cơn đau hoặc đổi màu móng chân mà không đi khám.</li>
</ul>
<h2>Gợi ý lịch chăm sóc</h2>
<table>
<thead><tr><th>Tần suất</th><th>Việc làm</th></tr></thead>
<tbody>
<tr><td>Hằng ngày</td><td>Rửa, lau khô, dưỡng ẩm</td></tr>
<tr><td>Hằng tuần</td><td>Tẩy nhẹ, kiểm tra móng và da</td></tr>
<tr><td>Hằng tháng</td><td>Cắt móng, làm sạch viền móng, hoặc đến tiệm</td></tr>
</tbody>
</table>'''),
'hand-ritual-khac-gi-massage-tay-thuong': ('Chuẩn bị để buổi Hand Ritual trọn vẹn', '''<h2>Chuẩn bị để buổi Hand Ritual trọn vẹn</h2>
<ul>
<li>Báo trước nếu da tay có vết thương, kích ứng hoặc đang nhạy cảm để kỹ thuật viên điều chỉnh.</li>
<li>Mặc áo dễ xắn tay.</li>
<li>Tháo trang sức ở tay trước khi bắt đầu.</li>
<li>Để điện thoại im lặng; 30 phút này là thời gian của bạn.</li>
</ul>
<h2>Sau khi làm xong</h2>
<p>Da tay sẽ mềm và đã được bôi chống nắng. Bạn có thể đi tiếp ngay mà không cần chờ khô lâu. Để giữ độ mềm, hãy dưỡng ẩm mỗi tối và đeo găng khi rửa chén. Nếu muốn bổ sung cho đôi chân, xem <a href="/blog/got-chan-nut-ne-mua-kho-foot-ritual/">gót chân nứt nẻ mùa khô, Foot Ritual</a>.</p>'''),
'kiem-tra-bo-mong-sau-khi-lam-xong-can-xem-gi': ('Khi phát hiện vấn đề sau vài ngày', '''<h2>Khi phát hiện vấn đề sau vài ngày</h2>
<p>Nếu sau vài ngày bạn thấy một móng bong ở viền hoặc gel nhấc lên, đừng bóc hay cậy. Hãy chụp ảnh và liên hệ tiệm sớm để được hướng dẫn. Nhấc sớm thường xử lý đơn giản, còn để lâu nước và bụi lọt vào sẽ khó hơn.</p>
<ul>
<li>Không dùng móng cạy đồ vật.</li>
<li>Thoa dầu dưỡng viền móng mỗi tối.</li>
<li>Nếu bị đau, đỏ hoặc sưng quanh móng, hãy đi khám.</li>
</ul>
<p>Xem thêm <a href="/blog/gay-mong-gel-phai-lam-sao/">gãy móng gel phải làm sao</a> và <a href="/blog/mong-bi-tach-lop-nguyen-nhan/">móng bị tách lớp</a>.</p>'''),
'nail-cho-buoi-hen-dau-tien': ('Những điều nên tránh', '''<h2>Những điều nên tránh</h2>
<ul>
<li>Thử một màu hoàn toàn mới sát ngày hẹn mà chưa chắc nhìn có hợp không.</li>
<li>Móng quá dài khiến bạn lóng ngóng khi cầm ly, dùng đũa.</li>
<li>Đính nhiều đá, charm lớn làm bạn mất tự nhiên.</li>
<li>Để viền gel bong hoặc móng mọc ra quá nhiều trước hôm hẹn.</li>
</ul>
<h2>Lời nhắc nhỏ</h2>
<p>Buổi hẹn tốt nhất khi bạn thấy thoải mái. Bộ nail chỉ là một chi tiết giúp bạn tự tin, đừng để nó thành áp lực. Nếu cần, hãy nhờ kỹ thuật viên tư vấn dựa trên trang phục và địa điểm bạn sẽ đến.</p>'''),
'lam-nail-di-cung-ban-be-nhom-nho': ('Khi đi cùng người thân lớn tuổi hoặc trẻ nhỏ', '''<h2>Khi đi cùng người thân lớn tuổi hoặc trẻ nhỏ</h2>
<p>Nếu bạn đi cùng mẹ hoặc người thân lớn tuổi, hãy báo trước để tiệm sắp xếp chỗ ngồi thoải mái và chọn dịch vụ nhẹ nhàng như Hand Ritual. Xem <a href="/blog/nail-cho-me-nguoi-lon-tuoi/">nail cho mẹ, người lớn tuổi</a>. Với trẻ nhỏ, nên hỏi trước tiệm về việc đi cùng để buổi hẹn không bị gián đoạn.</p>
<h2>Chia sẻ hóa đơn thế nào</h2>
<p>Nếu đi nhóm, hãy thống nhất cách thanh toán từ đầu để tránh nhầm khi tính tiền. Mỗi người có thể thanh toán riêng theo dịch vụ đã chọn.</p>'''),
}
for slug,(h,html) in ADD.items():
    p=os.path.join(B,slug+'.json'); d=json.load(open(p,encoding='utf-8'))
    if h in d['content']: print('skip',slug); continue
    d['content']=d['content'].rstrip()+'\n'+html
    json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2); print('ok',slug)
