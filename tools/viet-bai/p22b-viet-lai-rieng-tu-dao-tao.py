# -*- coding: utf-8 -*-
"""Đợt 44 (16/12/2026) — viết lại sâu 2 bài ngắn đang chưa được Google lập chỉ mục,
giữ nguyên địa chỉ: tiem-nail-rieng-tu-yen-tinh-binh-thanh (318 chữ),
chu-tiem-dao-tao-tai-han-quoc (333 chữ). Chủ tiệm yêu cầu 16/12 nhấn: riêng tư nhưng
rộng rãi thoải mái; nail chuyên Hàn; chủ tiệm học và lấy chứng chỉ tại Hàn; sơn, dụng cụ Hàn.
Dữ kiện IG xem đầu file p22-nail-han-that.py. KHÔNG nêu tên khoá/tên chứng chỉ,
KHÔNG nói nhân viên có chứng chỉ Hàn, nhân viên không nói tiếng Hàn."""
import json, os, datetime, importlib.util
spec = importlib.util.spec_from_file_location('p22', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p22-nail-han-that.py'))
# chỉ lấy hàm tiện ích, không chạy lại các bài: đọc phần đầu file
src = open(spec.origin, encoding='utf-8').read().split('# ---------------------------------------------------------------- 1.')[0]
ns = {'__file__': spec.origin}; exec(src, ns)
fig, anh_that, B, F = ns['fig'], ns['anh_that'], ns['B'], None
from lib import F, EN_END, KO_END, ZH_END

UPD = '2026-12-16T12:00:00+07:00'

def viet_lai(slug, vi, en, ko, zh):
    p = os.path.join(B, slug + '.json'); d = json.load(open(p, encoding='utf-8'))
    d.update({'title': vi[0], 'excerpt': vi[1], 'metaTitle': vi[2], 'metaDescription': vi[3],
              'keywords': vi[4], 'content': vi[5].strip(), 'faq': F(vi[6]), 'updatedAt': UPD})
    for l, X, end in (('en', en, EN_END), ('ko', ko, KO_END), ('zh', zh, ZH_END)):
        d.setdefault('i18n', {}).setdefault(l, {}).update({'title': X[0], 'excerpt': X[1], 'metaTitle': X[2],
            'metaDescription': X[3], 'keywords': X[4], 'content': X[5].strip() + f'\n<p>{end}</p>', 'faq': F(X[6])})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('viet lai', slug, len(vi[5].split()))

# ---------------------------------------------------------------- R1. Riêng tư
S = 'tiem-nail-rieng-tu-yen-tinh-binh-thanh'
viet_lai(S,
('Tiệm nail riêng tư ở Bình Thạnh: yên tĩnh trong hẻm mà vẫn rộng rãi',
 'VESSCA nằm trong một con hẻm nhỏ ở Bình Thạnh, nhận giới hạn khách mỗi ngày, không gian riêng tư nhưng không chật. Bài này kể rõ một buổi làm nail ở đây khác tiệm đông khách thế nào.',
 'Tiệm nail riêng tư ở Bình Thạnh, yên tĩnh, rộng rãi | VESSCA',
 'Korean private nail lounge trong hẻm 251 Lê Quang Định: giới hạn khách mỗi ngày, không chờ, không ồn, không gian rộng rãi. Cách đặt lịch để có giờ chắc chắn.',
 ['nail riêng tư', 'tiệm nail yên tĩnh', 'private nail Bình Thạnh', 'tiệm nail ít khách', 'tiệm nail Hàn'],
f'''<p>"Nail lounge chuẩn Hàn này phải tìm mới thấy. Và đó là chủ ý." Đó là cách VESSCA tự giới thiệu trên Instagram. Tiệm nằm trong hẻm 251 Lê Quang Định, phường Gia Định (Bình Thạnh cũ), không mặt tiền ồn ào, không biển đèn nhấp nháy. Nếu bạn đang tìm một <b>tiệm nail riêng tư</b> ở Bình Thạnh, bài này nói rõ "riêng tư" ở VESSCA nghĩa là gì, và vì sao riêng tư mà không chật.</p>

<h2>Riêng tư nhưng không chật</h2>
<p>Nhiều người nghĩ tiệm "private" là một căn phòng nhỏ, vài cái ghế sát nhau. VESSCA chọn cách ngược lại: <b>không gian rộng rãi, thoải mái, nhưng ít khách cùng lúc</b>. Sự riêng tư đến từ việc tiệm chỉ nhận một số khách giới hạn mỗi ngày, chứ không đến từ việc ngăn phòng hẹp.</p>
<ul>
<li><b>Chỗ ngồi giãn cách.</b> Bạn không phải ngồi sát vai người lạ, nói chuyện với kỹ thuật viên mà không ngại người bên cạnh nghe.</li>
<li><b>Không có hàng chờ.</b> Tiệm ưu tiên khách đặt lịch, nên không có cảnh khách đứng kín lối chờ tới lượt.</li>
<li><b>Yên.</b> Không loa nhạc to, không tiếng gọi khách liên tục. Nhiều khách tranh thủ nghỉ, nhắm mắt trong lúc làm.</li>
</ul>
{fig('korean-nail-lounge', 'Không gian VESSCA Korean Nail Lounge trong hẻm 251 Lê Quang Định')}

<h2>Vì sao tiệm giới hạn khách</h2>
<p>Một bộ sơn gel làm đủ bước, từ cắt da, chuẩn bị bề mặt, base, từng lớp màu mỏng hơ đèn tới top, cần thời gian. Khi kỹ thuật viên phải làm cùng lúc nhiều khách, bước bị cắt bớt đầu tiên thường là chăm sóc viền da và sơn lớp mỏng, cũng là hai bước quyết định bộ nail bền hay bong. Giới hạn khách là cách để mỗi bộ được làm đủ bước. Lý do đầy đủ ở bài <a href="/blog/vi-sao-vessca-gioi-han-so-khach/">vì sao VESSCA giới hạn số khách</a>.</p>

<h2>So với một tiệm đông khách</h2>
<table>
<thead><tr><th>Ở tiệm đông khách</th><th>Ở VESSCA</th></tr></thead>
<tbody>
<tr><td>Tới nơi phải chờ</td><td>Đặt lịch trước, tới là làm</td></tr>
<tr><td>Ghế sát nhau, ồn</td><td>Không gian rộng, ít khách cùng lúc, nói chuyện thoải mái</td></tr>
<tr><td>Kỹ thuật viên làm vội để kịp khách sau</td><td>Có thời gian cắt da, chỉnh form, sơn từng lớp mỏng</td></tr>
<tr><td>Dụng cụ xoay vòng nhanh</td><td>Dụng cụ kim loại tiệt trùng bằng máy sau mỗi khách</td></tr>
<tr><td>Khó hỏi kỹ về màu, form</td><td>Kỹ thuật viên đưa bảng màu, chai sơn để bạn xem tận tay</td></tr>
</tbody>
</table>

<h2>Một buổi ở VESSCA diễn ra thế nào</h2>
<ol>
<li><b>Đặt lịch.</b> Qua <a href="/#booking">form đặt lịch</a> trên web, gọi 0933.528.501, hoặc nhắn Instagram. Tiệm gọi lại xác nhận giờ.</li>
<li><b>Tới tiệm.</b> Vào hẻm 251 Lê Quang Định, có chỗ để xe trước tiệm. Đường đi chi tiết ở bài <a href="/blog/den-vessca-gui-xe-dat-lich/">đến VESSCA: tìm hẻm, gửi xe</a>.</li>
<li><b>Chọn màu.</b> Kệ sơn của tiệm có các dòng tiệm tự chọn và mang về từ Hàn Quốc: KISS NY Tinker Gel, Snow Velvet, Snow Velvet Candy (Sweet Candy), Aurora Queen.</li>
<li><b>Làm và nghỉ.</b> Kỹ thuật viên làm theo quy trình chủ tiệm học tại Hàn: cắt da gọn, sơn nhiều lớp mỏng, hơ đèn từng lớp.</li>
<li><b>Kiểm tra và về.</b> Bạn xem lại từng móng ngay tại tiệm. Dịch vụ được bảo hành 5 ngày.</li>
</ol>
{fig('ke-son', 'Kệ sơn Hàn Quốc tại VESSCA')}

<h2>Riêng tư cho cả gội đầu</h2>
<p>VESSCA có thêm dịch vụ gội đầu dưỡng sinh từ tháng 11/2026, cũng theo cách phục vụ ít khách. Bạn có thể làm nail và gội đầu trong cùng một buổi, không phải chuyển tiệm. Xem bài <a href="/blog/nail-va-goi-dau-cung-mot-buoi/">nail và gội đầu cùng một buổi</a> và bảng giá ở trang <a href="/goi-dau/">gội đầu</a>.</p>

<h2>Đặt lịch để có giờ chắc chắn</h2>
<p>Vì số khách mỗi ngày có hạn, buổi tối và cuối tuần thường kín trước, nhất là tháng cuối năm. Bạn nên đặt trước 1–2 ngày. Nếu đi cùng bạn bè hoặc người nhà, báo số người khi đặt để tiệm sắp chỗ ngồi gần nhau. Nếu tới muộn hoặc cần đổi giờ, báo sớm để tiệm sắp xếp cho khách khác.</p>''',
[('Tiệm nail riêng tư ở Bình Thạnh là tiệm nào?', 'VESSCA Korean Nail Lounge ở hẻm 251 Lê Quang Định, phường Gia Định, nhận giới hạn khách mỗi ngày để không phải chờ và không ồn.'),
 ('Tiệm riêng tư có chật không?', 'Không. VESSCA giữ không gian rộng rãi; sự riêng tư đến từ việc ít khách cùng lúc, không phải từ phòng nhỏ.'),
 ('Có cần đặt lịch trước không?', 'Nên đặt trước 1–2 ngày, nhất là buổi tối, cuối tuần và tháng cuối năm.'),
 ('Đi nhóm bạn có được không?', 'Được. Báo số người khi đặt lịch để tiệm sắp xếp chỗ ngồi gần nhau.')]),
('A Private Nail Salon in Binh Thanh: Quiet, Tucked Away, Still Spacious',
 'VESSCA sits in a small alley in Binh Thanh and takes a limited number of guests a day. Private without being cramped.',
 'Private Nail Salon in Binh Thanh, Quiet & Spacious | VESSCA',
 'A Korean private nail lounge in alley 251 Le Quang Dinh: limited guests a day, no waiting, no noise, spacious seating. How to book.',
 ['private nail salon Saigon', 'quiet nail salon Binh Thanh', 'Korean nails Saigon'],
f'''<p>"A Korean nail lounge you have to look for. That's on purpose." VESSCA is tucked into alley 251 Le Quang Dinh, Gia Dinh ward (Binh Thanh).</p>
<h2>Private, not cramped</h2>
<p>Privacy here comes from taking a limited number of guests each day, not from a tiny room. The space is roomy, seats are spaced out, there is no queue and no loud music.</p>
{fig('korean-nail-lounge', 'VESSCA Korean Nail Lounge in alley 251 Le Quang Dinh', 'en')}
<h2>Why limit guests</h2>
<p>A proper gel set takes time: cuticle care, thin layers cured one by one. Fewer guests means no step gets skipped. Metal tools are machine-sterilised after every guest.</p>
<h2>Booking</h2>
<p>Book 1–2 days ahead via the website, by phone (0933.528.501) or Instagram, especially for evenings and weekends. Our team speaks Vietnamese, English and Chinese.</p>''',
[('Is VESSCA a private nail salon?', 'Yes. It takes limited guests a day in a quiet alley.'), ('Is it cramped?', 'No, the space is roomy with few guests at once.'), ('Do I need to book?', 'Yes, ideally 1–2 days ahead.')]),
('빈탄의 프라이빗 네일샵: 골목 안 조용하지만 넓은 공간',
 'VESSCA는 빈탄의 작은 골목에 있으며 하루 예약 인원을 제한합니다. 프라이빗하지만 답답하지 않은 공간입니다.',
 '빈탄 프라이빗 네일샵, 조용하고 넓은 | VESSCA',
 '251 Lê Quang Định 골목 안 한국식 프라이빗 네일 라운지. 하루 인원 제한, 대기 없음, 넓은 좌석. 예약 방법 안내.',
 ['프라이빗 네일샵', '호치민 네일샵', '빈탄 네일'],
f'''<p>"찾아야 보이는 한국식 네일 라운지, 그게 의도입니다." VESSCA는 Lê Quang Định 251번 골목 안에 있습니다.</p>
<h2>프라이빗하지만 넓은 공간</h2>
<p>작은 방이 아니라 하루 예약 인원을 제한해 프라이버시를 지킵니다. 좌석 간격이 넓고 대기 줄이나 시끄러운 음악이 없습니다.</p>
{fig('korean-nail-lounge', 'Lê Quang Định 251 골목의 VESSCA 매장', 'ko')}
<p>금속 도구는 손님마다 기계로 멸균합니다. 저녁과 주말은 1–2일 전 예약을 권합니다. 직원은 베트남어, 영어, 중국어를 합니다(한국어 불가).</p>''',
[('프라이빗 네일샵인가요?', '네, 하루 인원을 제한합니다.'), ('좁지 않나요?', '넓은 공간에 손님이 적습니다.'), ('예약이 필요한가요?', '1–2일 전 예약을 권합니다.')]),
('平盛郡私密美甲店:巷子里安静又宽敞',
 'VESSCA 位于平盛郡一条小巷内,每天限量接待。私密而不拥挤。',
 '平盛郡私密美甲店,安静宽敞 | VESSCA',
 'Lê Quang Định 251 巷内的韩式私密美甲沙龙:每日限量、无需排队、安静宽敞。预约方式说明。',
 ['私密美甲', '胡志明 美甲', '平盛郡 美甲店'],
f'''<p>"要找才找得到的韩式美甲沙龙,这是刻意的。" VESSCA 位于 Lê Quang Định 251 巷内。</p>
<h2>私密而不拥挤</h2>
<p>私密来自每日限量接待,而不是小房间。空间宽敞、座位间隔大,不用排队,也没有嘈杂音乐。</p>
{fig('korean-nail-lounge', 'Lê Quang Định 251 巷内的 VESSCA', 'zh')}
<p>金属工具每位客人后均用机器消毒。晚上和周末建议提前 1–2 天预约。店员会说越南语、英语和中文。</p>''',
[('是私密美甲店吗?', '是,每日限量接待。'), ('会拥挤吗?', '不会,空间宽敞、客人少。'), ('需要预约吗?', '建议提前 1–2 天。')]))
anh_that(S, 'korean-nail-lounge', ('Không gian VESSCA Korean Nail Lounge trong hẻm 251 Lê Quang Định',
    'VESSCA Korean Nail Lounge in alley 251 Le Quang Dinh', 'Lê Quang Định 251 골목의 VESSCA', 'Lê Quang Định 251 巷内的 VESSCA'))

# ---------------------------------------------------------------- R2. Chủ tiệm đào tạo tại Hàn
S = 'chu-tiem-dao-tao-tai-han-quoc'
viet_lai(S,
('Chủ tiệm học nail tại Hàn Quốc: chứng chỉ ấy đổi gì trên bộ móng của bạn',
 'Chủ tiệm VESSCA sang Hàn Quốc học khoá nail nâng cao và lấy chứng chỉ tại đó. Bài này nói cụ thể những tiêu chuẩn mang về, chúng hiện ra ở bước nào khi bạn làm nail, và điều gì không nên kỳ vọng.',
 'Chủ tiệm học nail tại Hàn Quốc: đổi gì trên bộ móng | VESSCA',
 'Nail chuẩn Hàn ở Bình Thạnh: chủ tiệm VESSCA học khoá nâng cao và lấy chứng chỉ tại Hàn Quốc. Tiêu chuẩn gel vừa, form ôm sát, độ bám, sơn mang về từ Hàn.',
 ['nail chuẩn Hàn', 'học nail tại Hàn Quốc', 'chứng chỉ nail Hàn Quốc', 'tiệm nail Hàn', 'tiệm nail Hàn Quốc Bình Thạnh'],
f'''<p>Rất nhiều tiệm gọi mình là "nail Hàn". Phần lớn là vì bảng màu nhẹ hoặc ảnh mẫu lấy từ Instagram Hàn Quốc. Ở VESSCA, chữ "chuẩn Hàn" có một nguồn gốc cụ thể: <b>chủ tiệm bay sang Hàn Quốc học khoá nail nâng cao và lấy chứng chỉ ngay tại đó</b>, rồi mang cách làm về tiệm. Trang Instagram của tiệm ghi gọn: <i>Trained & Certified in Korea</i>. Bài này nói rõ điều đó hiện ra ở đâu trên bộ móng của bạn.</p>
{fig('chu-tiem-du-hoc-han', 'Chủ tiệm VESSCA trong chuyến đi học nail tại Hàn Quốc')}

<h2>Ba tiêu chuẩn mang về từ khoá học</h2>
<p>Khi chia sẻ một bộ nail là bài thực hành trong khoá học, chủ tiệm viết rằng học kỹ thuật Hàn "không chỉ là học mẫu đẹp", mà là học tiêu chuẩn kỹ thuật. Ba tiêu chuẩn được nhắc đến là:</p>
<ol>
<li><b>Lớp gel dày vừa vặn.</b> Không dày cộm cho "chắc", không mỏng tới mức thấy gợn móng. Gel vừa đủ thì móng nhìn mảnh, trong, và cứng hoàn toàn dưới đèn.</li>
<li><b>Form móng ôm sát.</b> Lớp gel bám theo đường cong tự nhiên của từng móng, viền chân móng gọn, không đọng gel thành gờ.</li>
<li><b>Độ bám.</b> Bộ nail không tự bong mép sau một tuần. Một khách của tiệm giữ bộ mắt mèo hơn hai tháng mà lớp sơn vẫn bám, tới mức móng mọc dài ra trông như French đầu móng.</li>
</ol>
{fig('bai-thuc-hanh-khoa-han', 'Bài thực hành trong khoá nail nâng cao tại Hàn Quốc của chủ tiệm VESSCA')}

<h2>Những gì thay đổi ở từng bước</h2>
<table>
<thead><tr><th>Bước</th><th>Cách VESSCA làm</th><th>Bạn sẽ thấy</th></tr></thead>
<tbody>
<tr><td>Cắt da</td><td>Cắt da kiểu Hàn: làm sạch viền gọn, không cắt sâu, dưỡng viền sau khi cắt</td><td>Viền móng sạch lâu, ít xước măng rô</td></tr>
<tr><td>Base</td><td>Base đủ độ dày để lấp gợn; có lựa chọn base Hàn Quốc</td><td>Mặt móng phẳng, ít bong mép</td></tr>
<tr><td>Màu</td><td>Nhiều lớp mỏng, hơ đèn từng lớp</td><td>Màu trong, đều, không dày</td></tr>
<tr><td>Cấu trúc</td><td>Tạo cầu đúng vùng chịu lực khi móng dài hoặc mỏng</td><td>Móng nhìn mảnh mà không gãy</td></tr>
<tr><td>Sơn</td><td>Các dòng tiệm tự chọn và mang về từ Hàn</td><td>Hiệu ứng thạch, mắt mèo, nhung rõ và ít ố</td></tr>
</tbody>
</table>
<p>Đọc thêm: <a href="/blog/cat-da-kieu-han/">cắt da kiểu Hàn</a>, <a href="/blog/nail-han-quoc-khac-gi-nail-thuong/">nail Hàn Quốc khác gì nail thường</a>.</p>

<h2>Sơn và nguyên liệu mang về từ Hàn</h2>
<p>Tiệm dùng KISS NY Tinker Gel, 눈서림 Snow Velvet, Snow Velvet Candy (Sweet Candy) và Aurora Queen, cùng đá Swarovski chính hãng từ Áo. Đây là các dòng chủ tiệm tự chọn, không phải sơn mua sẵn trong nước. Chai sơn luôn nguyên nhãn, bạn có thể hỏi xem bất kỳ chai nào. Chi tiết từng dòng ở bài <a href="/blog/son-gel-han-quoc-chinh-hang/">sơn gel Hàn Quốc chính hãng</a>.</p>

<h2>Từ một người thành quy trình chung của tiệm</h2>
<p>Một người giỏi chưa đủ để cả tiệm làm đều. Chủ tiệm là người đặt ra quy trình chung: thứ tự các bước, độ dày từng lớp, thời gian hơ đèn, cách tiệt trùng dụng cụ kim loại bằng máy sau mỗi khách. Mọi kỹ thuật viên làm theo cùng trình tự, nên lần thứ hai bạn quay lại vẫn nhận được bộ nail giống lần đầu. Quy trình từng bước có ở bài <a href="/blog/quy-trinh-lam-nail-tai-vessca/">quy trình làm nail tại VESSCA</a>.</p>

<h2>Điều nên biết trước khi đến</h2>
<ul>
<li>Chứng chỉ Hàn Quốc là của chủ tiệm. Kỹ thuật viên được chủ tiệm hướng dẫn theo quy trình chung.</li>
<li>Nhân viên nói tiếng Việt, Anh và Trung, không nói tiếng Hàn.</li>
<li>Tiệm phục vụ số khách giới hạn mỗi ngày, nên đặt lịch trước.</li>
<li>Bảo hành 5 ngày. Giá sơn gel trơn từ 130.000₫; dòng sơn Hàn cao cấp như Aurora Queen, mắt mèo KISS NY 280.000₫. Bảng giá đầy đủ ở trang <a href="/bang-gia/">bảng giá</a>.</li>
</ul>''',
[('Chủ tiệm VESSCA học nail ở đâu?', 'Chủ tiệm sang Hàn Quốc học khoá nail nâng cao và lấy chứng chỉ chuyên môn tại đó.'),
 ('Nail chuẩn Hàn khác gì ở VESSCA?', 'Ba tiêu chuẩn: lớp gel dày vừa vặn, form móng ôm sát và độ bám, cộng cắt da kiểu Hàn và sơn mang về từ Hàn.'),
 ('Kỹ thuật viên có chứng chỉ Hàn không?', 'Chứng chỉ là của chủ tiệm. Kỹ thuật viên làm theo quy trình chung do chủ tiệm đặt ra và hướng dẫn.'),
 ('Nhân viên có nói tiếng Hàn không?', 'Không. Nhân viên nói tiếng Việt, Anh và Trung.')]),
('Trained and Certified in Korea: What It Changes on Your Nails',
 'The owner of VESSCA completed an advanced nail course in Korea and was certified there. The standards brought back from that course and where you will notice them.',
 'Owner Trained & Certified in Korea | VESSCA',
 'Korean nails in Binh Thanh: the VESSCA owner completed an advanced course and certification in Korea. Right gel thickness, close-fitting shape, adhesion.',
 ['Korean trained nail salon Saigon', 'Korean nails Saigon', 'nail salon Binh Thanh'],
f'''<p>Many salons call themselves "Korean". At VESSCA it has a specific origin: the owner flew to Korea for an advanced nail course and was certified there.</p>
{fig('bai-thuc-hanh-khoa-han', 'A practice set from the owner’s advanced course in Korea', 'en')}
<h2>Three standards from the course</h2>
<ol><li><b>The right gel thickness:</b> slim and clear, fully cured.</li><li><b>A close-fitting shape:</b> gel follows each nail's curve with a clean edge.</li><li><b>Adhesion:</b> no lifting after a week. One guest kept a cat-eye set for over two months.</li></ol>
<p>Polishes are chosen in Korea by the salon: KISS NY Tinker Gel, Snow Velvet, Snow Velvet Candy and Aurora Queen, plus genuine Swarovski crystals from Austria.</p>
<p>The certification belongs to the owner, who trains the team on one shared process. Staff speak Vietnamese, English and Chinese (not Korean). 5-day warranty.</p>''',
[('Where did the owner train?', 'An advanced nail course in Korea, with certification there.'), ('Are technicians Korean-certified?', 'The certificate is the owner\'s; the team follows the owner\'s process.'), ('Do staff speak Korean?', 'No; Vietnamese, English and Chinese.')]),
('한국에서 연수·자격을 받은 오너: 내 네일에서 달라지는 점',
 'VESSCA 오너는 한국에서 네일 심화 과정을 수료하고 자격을 취득했습니다. 가져온 기준과 시술에서 느낄 수 있는 차이를 정리했습니다.',
 '한국 연수·자격 오너의 네일샵 | VESSCA',
 '빈탄의 한국식 네일: VESSCA 오너는 한국에서 심화 과정과 자격을 취득했습니다. 적당한 젤 두께, 밀착 쉐입, 밀착력.',
 ['한국 연수 네일', '호치민 네일샵', '빈탄 네일'],
f'''<p>VESSCA의 "한국식"은 출처가 분명합니다. 오너가 한국에서 네일 심화 과정을 수료하고 현지에서 자격을 취득했습니다.</p>
{fig('bai-thuc-hanh-khoa-han', '오너의 한국 심화 과정 실습 네일', 'ko')}
<ol><li>적당한 젤 두께</li><li>손톱 곡선에 밀착된 쉐입</li><li>들뜨지 않는 밀착력: 두 달 넘게 유지된 자석 네일 사례도 있습니다.</li></ol>
<p>KISS NY Tinker Gel, 눈서림 Snow Velvet, Sweet Candy, Aurora Queen 등 한국에서 직접 고른 제품과 오스트리아 정품 스와로브스키를 사용합니다.</p>
<p>자격은 오너의 것이며, 직원은 오너가 정한 공통 프로세스로 시술합니다. 직원은 한국어를 하지 않습니다.</p>''',
[('오너는 어디서 배웠나요?', '한국 심화 과정에서 자격을 취득했습니다.'), ('직원도 한국 자격이 있나요?', '자격은 오너의 것이며 직원은 공통 프로세스를 따릅니다.'), ('한국어가 되나요?', '아니요.')]),
('店主在韩国进修并取得证书:对您的指甲有何不同',
 'VESSCA 店主赴韩国完成美甲进阶课程并在当地取得证书。她带回的标准,以及您在做甲时能感受到的区别。',
 '店主韩国进修认证的美甲店 | VESSCA',
 '平盛郡韩式美甲:VESSCA 店主在韩国完成进阶课程并取得证书。凝胶厚度适中、甲型贴合、附着牢固。',
 ['韩国进修美甲', '胡志明 美甲', '平盛郡 美甲店'],
f'''<p>VESSCA 的"韩式"有明确来源:店主赴韩国完成进阶美甲课程,并在当地取得证书。</p>
{fig('bai-thuc-hanh-khoa-han', '店主在韩国进阶课程中的练习作品', 'zh')}
<ol><li>凝胶厚度适中</li><li>甲型贴合每个指甲的弧度</li><li>附着牢固:有客人的猫眼美甲保持了两个多月。</li></ol>
<p>使用店主在韩国挑选的 KISS NY Tinker Gel、Snow Velvet、Sweet Candy、Aurora Queen,以及奥地利正品施华洛世奇。</p>
<p>证书属于店主,团队按店主制定的统一流程操作。店员会说越南语、英语和中文。</p>''',
[('店主在哪里进修?', '在韩国完成进阶课程并取得证书。'), ('技师有韩国证书吗?', '证书属于店主,技师按统一流程操作。'), ('会说韩语吗?', '不会;会说越南语、英语和中文。')]))
anh_that(S, 'chu-tiem-du-hoc-han', ('Chủ tiệm VESSCA trong chuyến đi học nail tại Hàn Quốc',
    'VESSCA owner on a nail training trip to Korea', '한국 네일 연수 중인 VESSCA 오너', 'VESSCA 店主赴韩进修美甲'))
