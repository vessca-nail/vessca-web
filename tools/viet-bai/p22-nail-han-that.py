# -*- coding: utf-8 -*-
"""Đợt 44 (16/12/2026) — cụm "nail chuẩn Hàn / riêng tư" theo yêu cầu chủ tiệm,
dùng ẢNH THẬT từ Instagram @vessca.nail (tải qua workflow tai-anh-yeu-cau.yml
về content/media/ig/). Nhịp chủ tiệm chọn 16/12: 2 bài sâu mỗi ngày tới hết 3/2027.

Dữ kiện mới đọc thẳng từ caption IG của tiệm (16/12):
- Bio IG: "Trained & Certified in Korea".
- 04/12 (reel): chủ tiệm đi học ở Hàn Quốc để mang kỹ thuật Hàn về VESSCA – Korean Nail Lounge.
- 13/11: bộ nail là bài thực hành trong khoá học nâng cao tại Hàn; tiêu chuẩn "lớp gel dày
  vừa vặn, form móng ôm sát, độ bám".
- 08/12 (reel): "Nail lounge chuẩn Hàn này phải tìm mới thấy. Và đó là chủ ý." Tiệm trong hẻm nhỏ
  giữa Bình Thạnh; chủ tiệm sang Hàn học kỹ thuật nâng cao và lấy chứng chỉ tận nơi; nguyên liệu
  cao cấp, sơn gel premium, đá Swarovski chính hãng từ Áo; mỗi ngày nhận giới hạn khách, không chờ,
  không ồn.
- 10/12: một khách giữ bộ mắt mèo hơn 2 tháng, lớp sơn vẫn bám, móng mọc dài thành như French.
- Mọi ảnh do tiệm tự chụp tại tiệm.
- Chủ tiệm nhắn 16/12: không gian riêng tư nhưng rộng rãi, thoải mái.
Giá lấy từ bảng app-row trong src/index.html ngày 16/12 (đã đổi so với bảng ở HUONG-DAN mục 6).
Swarovski: hãng pha lê thành lập năm 1895 tại Wattens, Áo (bluestreakcrystals.com).
Trẻ em: Hello Bacsi — nên đợi khoảng 5 tuổi hoặc khi bé bỏ thói quen mút, cắn ngón tay; tránh để
sơn chạm da; ưu tiên móng chân. Seoul mùa đông: lạnh dưới 0°C, khô (trip.com, weatherspark)."""
import json, os, datetime
from lib import bai, A

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'content', 'posts')
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
IG = {
 'chu-tiem-du-hoc-han': 'https://www.instagram.com/vessca.nail/reel/Dghzut5pZC6/',
 'bai-thuc-hanh-khoa-han': 'https://www.instagram.com/vessca.nail/p/DfrhFw8pNor/',
 'korean-nail-lounge': 'https://www.instagram.com/vessca.nail/reel/DgsFEpypIIy/',
 'ke-son': 'https://www.instagram.com/vessca.nail/reel/Dg2R_kZyK_m/',
 'mat-meo-2-thang': 'https://www.instagram.com/vessca.nail/p/DgxfnlGJUD6/',
 'nhu-rac-xanh': 'https://www.instagram.com/vessca.nail/p/Dg4zRsXSlKI/',
 'nail-noel-do': 'https://www.instagram.com/vessca.nail/p/Dg7YjOgpU5_/',
 'an-hoa-hong': 'https://www.instagram.com/vessca.nail/p/DgkjXzimMeA/',
 'pixel': 'https://www.instagram.com/vessca.nail/p/Dgut6mVE1Jq/',
 'xmas-collection': 'https://www.instagram.com/vessca.nail/p/DgpandbmK6b/',
 'mong-chan-noel': 'https://www.instagram.com/vessca.nail/reel/DgmxIdapdRy/',
}
CAP = {'vi': 'Ảnh tiệm tự chụp', 'en': 'Photo by VESSCA', 'ko': 'VESSCA 촬영', 'zh': 'VESSCA 实拍'}

def fig(ten, alt, lang='vi'):
    return (f'<figure><img src="/media/ig/{ten}.jpg" alt="{alt}" width="640" loading="lazy" />'
            f'<figcaption>{alt} · {CAP[lang]}: <a href="{IG[ten]}">Instagram @vessca.nail</a></figcaption></figure>')

def anh_that(slug, ten, alts):
    """Gắn ảnh bìa là ảnh thật IG, đánh dấu xong để cron không tìm ảnh kho."""
    p = os.path.join(B, slug + '.json'); d = json.load(open(p, encoding='utf-8'))
    d['coverImage'] = f'/media/ig/{ten}.jpg'
    d['coverCredit'] = {'ten': 'VESSCA', 'link': IG[ten], 'nguon': 'Instagram', 'id': f'ig:{ten}'}
    d['coverAlt'] = alts[0]
    d['anh'] = {'bia': {'tim': '', 'alt': alts[0], 'altI18n': {'en': alts[1], 'ko': alts[2], 'zh': alts[3]}},
                'trong_bai': [], 'xong': NOW, 'nguon': 'instagram'}
    for i, l in enumerate(('en', 'ko', 'zh')):
        if l in d.get('i18n', {}): d['i18n'][l]['coverAlt'] = alts[i + 1]
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

def A0(alts):
    return A(('nails', *alts), [])

H = 'Hỏi & Đáp'; CS = 'Chăm sóc móng'; KT = 'Kiến thức nghề nail'; HT = 'Hậu trường VESSCA'

# ---------------------------------------------------------------- 1. Sơn base Hàn Quốc
S = 'son-base-han-quoc'
AL = ('Bộ nail sơn trên lớp base Hàn Quốc tại VESSCA', 'A manicure built on a Korean base gel at VESSCA',
      'VESSCA 한국 베이스 젤 위에 올린 네일', 'VESSCA 韩国底胶打底的美甲')
bai(S, '2026-12-17T08:30:00+07:00', KT, A0(AL),
('Sơn base Hàn Quốc là gì, có đáng nâng cấp thêm 60.000₫ không',
 'Lớp base là lớp gel đầu tiên chạm vào móng thật. Bài này giải thích base làm gì, khi nào nên nâng cấp lên base Hàn Quốc ở VESSCA (+60.000₫) và khi nào base thường là đủ.',
 'Sơn base Hàn Quốc là gì, có đáng thêm 60.000₫? | VESSCA',
 'Base gel là lớp quyết định bộ nail bám lâu và móng thật có bị ố hay không. Khi nào nên nâng cấp base Hàn Quốc (+60.000₫) tại VESSCA Bình Thạnh.',
 ['sơn base Hàn Quốc', 'base gel là gì', 'nâng cấp base', 'tiệm nail Hàn', 'base coat top coat'],
f'''<p>Trên bảng giá của VESSCA có một dòng nhiều khách hỏi: <b>"Nâng cấp sơn base Hàn Quốc, +60.000₫"</b>. Câu trả lời ngắn: base là lớp duy nhất chạm trực tiếp vào móng thật của bạn, nên đây là lớp đáng đầu tư nhất trong cả bộ nail. Nhưng không phải ai cũng cần nâng cấp. Bài này giúp bạn tự quyết.</p>

<h2>Lớp base làm gì</h2>
<p>Một bộ sơn gel có ba phần: <b>base</b> (lớp nền), <b>màu</b>, và <b>top</b> (lớp bóng phủ ngoài). Lớp màu là thứ bạn nhìn thấy, nhưng lớp base mới là thứ quyết định ba chuyện:</p>
<ul>
<li><b>Độ bám.</b> Base là lớp "keo" giữa móng thật và lớp màu. Bộ nail bong mép sau vài ngày thường do base bám kém hoặc sơn chưa đúng cách, ít khi do lớp màu.</li>
<li><b>Bảo vệ mặt móng.</b> Base ngăn sắc tố của lớp màu ngấm vào móng thật. Đây là lý do có người tháo gel ra thấy móng ố vàng, nhất là sau các màu đậm.</li>
<li><b>Độ phẳng.</b> Móng thật có gợn, có rãnh. Base đủ độ dày giúp lấp gợn để lớp màu lên phẳng và bóng.</li>
</ul>
<p>Chi tiết về vai trò từng lớp có ở bài <a href="/blog/base-coat-top-coat-la-gi/">base coat và top coat là gì</a>.</p>

<h2>Base Hàn Quốc ở VESSCA khác gì</h2>
<p>Gói sơn gel nào ở VESSCA cũng có lớp base. Dòng "nâng cấp" là đổi lớp base tiêu chuẩn sang <b>base Hàn Quốc</b> do tiệm chọn. Trên bảng giá, tiệm mô tả lớp này là <i>"bảo vệ nền móng tốt hơn, an toàn cho cả mẹ bầu và trẻ em"</i>. Chủ tiệm học khoá nail nâng cao tại Hàn Quốc, và trong bài thực hành của khoá học, tiêu chuẩn được nhắc đầu tiên là <b>"lớp gel dày vừa vặn, form móng ôm sát và độ bám"</b>. Base là nơi cả ba điều này bắt đầu.</p>
{fig('bai-thuc-hanh-khoa-han', 'Bài thực hành trong khoá nail nâng cao tại Hàn Quốc của chủ tiệm VESSCA')}

<h2>Khi nào nên nâng cấp</h2>
<table>
<thead><tr><th>Tình huống của bạn</th><th>Gợi ý</th></tr></thead>
<tbody>
<tr><td>Móng mỏng, yếu, vừa tháo gel xong</td><td>Nên nâng cấp. Lớp nền tốt giúp bảo vệ mặt móng đang yếu.</td></tr>
<tr><td>Hay bị bong mép sau 1 tuần</td><td>Nên nâng cấp, kèm kiểm tra lại thói quen (xem bên dưới).</td></tr>
<tr><td>Hay làm màu đậm: đỏ, đen, nâu</td><td>Nên nâng cấp để hạn chế móng ố.</td></tr>
<tr><td>Đang mang thai hoặc làm cho trẻ nhỏ</td><td>Nên chọn, và đọc thêm phần lưu ý sức khoẻ bên dưới.</td></tr>
<tr><td>Móng khoẻ, chỉ làm màu nhạt, giữ 2–3 tuần là tháo</td><td>Base tiêu chuẩn thường là đủ.</td></tr>
</tbody>
</table>

<h2>Một bộ nail có base Hàn tốn bao nhiêu</h2>
<p>Tính theo bảng giá hiện tại:</p>
<ul>
<li>Cắt da tay 60.000₫ + sơn trơn 130.000₫ + base Hàn 60.000₫ = <b>250.000₫</b></li>
<li>Cắt da tay 60.000₫ + sơn thạch 150.000₫ + base Hàn 60.000₫ = <b>270.000₫</b></li>
<li>Cắt da tay 60.000₫ + mắt mèo, nhũ 170.000₫ + base Hàn 60.000₫ = <b>290.000₫</b></li>
</ul>
<p>Nếu đang có gel cũ trên móng, cộng thêm phá gel 30.000–60.000₫. Bảng giá đầy đủ ở trang <a href="/bang-gia/">bảng giá</a>.</p>

<h2>Base tốt vẫn cần bạn giữ đúng cách</h2>
<p>Một khách của VESSCA giữ bộ mắt mèo hơn hai tháng mà lớp sơn vẫn bám, tới mức móng mọc dài ra trông như kiểu French đầu móng. Tiệm không khuyên để lâu như vậy, vì móng mọc dài làm điểm chịu lực lệch đi và dễ gãy. Nhưng nó cho thấy khi lớp nền làm đúng, bộ nail không tự bong. Để giữ được lâu, bạn nên:</p>
<ul>
<li>Không cạy, bóc mép gel khi thấy hở. Bóc gel là lột theo cả một lớp móng thật.</li>
<li>Đeo găng khi rửa chén, giặt đồ bằng tay.</li>
<li>Thoa dầu dưỡng viền móng mỗi tối. Xem bài <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li>Làm lại hoặc tháo sau 3–4 tuần, kể cả khi gel chưa bong.</li>
</ul>
{fig('mat-meo-2-thang', 'Bộ nail mắt mèo khách giữ hơn hai tháng tại VESSCA')}

<h2>Lưu ý cho mẹ bầu và trẻ nhỏ</h2>
<p>"An toàn hơn" không có nghĩa là không cần cân nhắc. Nếu đang mang thai, có tiền sử dị ứng hoặc làm cho bé, bạn nên báo tiệm trước để kỹ thuật viên chừa viền da rộng hơn, tránh để gel chạm da. Đọc thêm bài <a href="/blog/ba-bau-lam-nail-duoc-khong/">bà bầu làm nail được không</a>.</p>
<p><i>Bài viết chỉ mang tính tham khảo, không thay cho tư vấn của bác sĩ. Nếu da quanh móng đỏ, ngứa, phồng sau khi làm nail, bạn nên tháo gel và đi khám da liễu.</i></p>''',
[('Sơn base Hàn Quốc giá bao nhiêu ở VESSCA?', 'Nâng cấp base Hàn Quốc là +60.000₫, cộng vào gói sơn gel bạn chọn. Ví dụ cắt da tay, sơn trơn và base Hàn là 250.000₫.'),
 ('Không nâng cấp thì bộ nail có base không?', 'Có. Gói sơn gel nào cũng có lớp base tiêu chuẩn. Nâng cấp là đổi sang base Hàn Quốc do tiệm chọn.'),
 ('Ai nên nâng cấp base Hàn?', 'Người móng mỏng, vừa tháo gel, hay bong mép, hay làm màu đậm, mẹ bầu hoặc khi làm cho trẻ nhỏ.'),
 ('Base tốt có giúp móng không bị ố vàng không?', 'Base giúp ngăn sắc tố màu ngấm vào móng thật, nên hạn chế ố. Thời gian để gel quá lâu và màu rất đậm vẫn có thể làm móng ố nhẹ.')]),
('Korean Base Gel: What It Does and Whether the +60,000₫ Upgrade Is Worth It',
 'The base is the only layer that touches your natural nail. When to upgrade to the Korean base at VESSCA (+60,000₫) and when the standard base is enough.',
 'Korean Base Gel: Is the Upgrade Worth It? | VESSCA',
 'The base gel decides how long a manicure holds and whether your natural nail stains. When to add the Korean base (+60,000₫) at VESSCA, Binh Thanh.',
 ['Korean base gel', 'gel manicure base coat', 'Korean nails Saigon', 'nail salon Binh Thanh'],
'''<p>Every gel set at VESSCA has a base layer. The menu line "Korean base upgrade, +60,000₫" swaps the standard base for a Korean base chosen by the salon, described on the menu as "better protection for the nail bed, safe for expecting mothers and children".</p>
<h2>What the base does</h2>
<ul><li><b>Adhesion:</b> lifting edges usually start at the base, not the colour.</li>
<li><b>Protection:</b> it stops pigment from staining the natural nail, especially with dark shades.</li>
<li><b>Levelling:</b> it fills ridges so the colour sits flat and glossy.</li></ul>
<h2>Who should upgrade</h2>
<p>Thin or recently soaked-off nails, frequent lifting, dark colours, pregnancy, or a child's manicure. Healthy nails in light colours worn for 2–3 weeks are usually fine with the standard base.</p>
<h2>Price examples</h2>
<p>Cuticle care 60,000₫ + plain gel 130,000₫ + Korean base 60,000₫ = 250,000₫. With jelly gel: 270,000₫. With cat-eye or glitter: 290,000₫.</p>
<p><i>For reference only. If the skin around the nail becomes red, itchy or blistered, remove the gel and see a dermatologist.</i></p>''',
[('How much is the Korean base upgrade?', '+60,000₫ on top of the gel service you choose.'),
 ('Does a standard set include a base?', 'Yes. The upgrade only swaps it for the Korean base.'),
 ('Who benefits most?', 'Thin or weak nails, frequent lifting, dark colours, pregnancy and children.')]),
('한국 베이스 젤이란? +60,000₫ 업그레이드가 필요한 경우',
 '베이스는 자연 손톱에 직접 닿는 유일한 층입니다. VESSCA의 한국 베이스 업그레이드(+60,000₫)가 필요한 경우와 기본 베이스로 충분한 경우를 정리했습니다.',
 '한국 베이스 젤 업그레이드, 필요할까요? | VESSCA',
 '베이스 젤은 유지력과 손톱 변색을 좌우합니다. 호치민 빈탄 VESSCA 한국 베이스 업그레이드(+60,000₫) 안내.',
 ['한국 베이스 젤', '젤네일 베이스', '호치민 네일샵', '빈탄 네일'],
'''<p>VESSCA의 모든 젤네일에는 베이스가 포함됩니다. "한국 베이스 업그레이드(+60,000₫)"는 기본 베이스를 매장이 고른 한국 베이스로 바꾸는 옵션이며, 메뉴에는 "손톱 바탕을 더 잘 보호하고 임산부와 어린이에게도 안전한" 제품으로 소개되어 있습니다.</p>
<h2>베이스의 역할</h2>
<ul><li><b>밀착력:</b> 들뜸은 대부분 베이스에서 시작됩니다.</li><li><b>보호:</b> 진한 색의 색소가 손톱에 배는 것을 막습니다.</li><li><b>평탄화:</b> 손톱 결을 메워 컬러가 매끈하게 올라갑니다.</li></ul>
<h2>추천 대상</h2>
<p>얇거나 약한 손톱, 잦은 들뜸, 진한 컬러, 임신 중이거나 어린이 시술일 때 추천합니다.</p>
<p>예: 큐티클 케어 60,000₫ + 원컬러 130,000₫ + 한국 베이스 60,000₫ = 250,000₫.</p>
<p><i>참고용 정보입니다. 손톱 주변이 붉어지거나 가렵다면 젤을 제거하고 피부과 진료를 받으세요.</i></p>''',
[('한국 베이스 업그레이드 가격은?', '선택한 젤 시술에 +60,000₫입니다.'), ('기본 시술에도 베이스가 있나요?', '네. 업그레이드는 한국 베이스로 바꾸는 옵션입니다.'), ('누구에게 추천하나요?', '약한 손톱, 잦은 들뜸, 진한 컬러, 임산부와 어린이입니다.')]),
('韩国底胶是什么?加 60,000₫ 升级值得吗',
 '底胶是唯一直接接触真甲的一层。什么情况下值得在 VESSCA 升级韩国底胶(+60,000₫),什么情况下标准底胶就够了。',
 '韩国底胶升级值得吗? | VESSCA',
 '底胶决定美甲的持久度以及真甲是否发黄。胡志明平盛郡 VESSCA 韩国底胶升级(+60,000₫)说明。',
 ['韩国底胶', '美甲底胶', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>VESSCA 所有凝胶美甲都包含底胶。菜单上的"韩国底胶升级 +60,000₫"是把标准底胶换成店里挑选的韩国底胶,菜单描述为"更好地保护甲床,孕妇和儿童也适用"。</p>
<h2>底胶的作用</h2>
<ul><li><b>附着力:</b>翘边多数从底胶开始。</li><li><b>保护:</b>防止深色色素渗入真甲。</li><li><b>找平:</b>填平甲面纹路,颜色更平滑光亮。</li></ul>
<h2>适合谁</h2>
<p>甲面薄弱、刚卸甲、常翘边、爱做深色、孕期或为儿童做美甲时建议升级。</p>
<p>例:修甲皮 60,000₫ + 纯色 130,000₫ + 韩国底胶 60,000₫ = 250,000₫。</p>
<p><i>仅供参考。如甲周红肿、发痒,请卸除凝胶并咨询皮肤科医生。</i></p>''',
[('韩国底胶升级多少钱?', '在所选凝胶项目上加 60,000₫。'), ('标准套餐有底胶吗?', '有,升级只是换成韩国底胶。'), ('适合哪些人?', '甲面薄弱、常翘边、深色、孕妇和儿童。')]))
anh_that(S, 'bai-thuc-hanh-khoa-han', AL)

# ---------------------------------------------------------------- 2. Trẻ em làm nail
S = 'tre-em-lam-nail-duoc-khong'
AL = ('Bộ nail nhẹ nhàng màu nhạt làm tại VESSCA', 'A soft, light-coloured manicure at VESSCA',
      'VESSCA의 연한 컬러 네일', 'VESSCA 的浅色美甲')
bai(S, '2026-12-17T17:30:00+07:00', H, A0(AL),
('Trẻ em làm nail được không: mấy tuổi, sơn gì, cần lưu ý gì trước Tết',
 'Gần Tết nhiều phụ huynh muốn bé có bộ móng xinh đi chúc Tết. Bài này nói rõ trẻ mấy tuổi nên làm, nên chọn sơn thường hay sơn gel, và những điều VESSCA làm khác đi khi khách là trẻ nhỏ.',
 'Trẻ em làm nail được không? Mấy tuổi, sơn gì | VESSCA',
 'Trẻ em làm nail được không, nên đợi mấy tuổi, sơn gel hay sơn thường, cần tránh gì. Gợi ý cho bé đi chúc Tết từ VESSCA Bình Thạnh.',
 ['trẻ em làm nail', 'trẻ em sơn móng tay được không', 'nail cho bé', 'sơn móng tay cho bé', 'nail Tết cho bé'],
f'''<p>Câu trả lời ngắn: <b>được, nhưng nên đợi bé lớn hơn một chút và làm nhẹ tay hơn người lớn</b>. Các trang sức khoẻ cho trẻ thường khuyên đợi khoảng <b>5 tuổi</b>, hoặc tới khi bé đã bỏ thói quen mút, cắn ngón tay. Dưới đây là những gì phụ huynh nên cân nhắc trước khi dẫn bé đi làm nail dịp Tết.</p>

<h2>Vì sao nên đợi bé lớn hơn</h2>
<ul>
<li><b>Bé hay đưa tay lên miệng.</b> Trẻ nhỏ mút tay, cắn móng, nên có nguy cơ nuốt phải sơn.</li>
<li><b>Móng và da quanh móng của bé mỏng.</b> Lớp da mềm dễ bị kích ứng nếu sơn chạm vào.</li>
<li><b>Bé khó ngồi yên.</b> Một bộ sơn gel cần ngồi yên và đặt tay dưới đèn từng lớp. Bé cựa quậy thì sơn dễ lem ra da.</li>
</ul>

<h2>Sơn thường hay sơn gel cho bé</h2>
<table>
<thead><tr><th></th><th>Sơn thường</th><th>Sơn gel</th></tr></thead>
<tbody>
<tr><td>Cách khô</td><td>Tự khô ngoài không khí</td><td>Cần hơ đèn LED/UV từng lớp</td></tr>
<tr><td>Độ bền</td><td>Vài ngày, dễ tróc</td><td>2–3 tuần</td></tr>
<tr><td>Cách tháo</td><td>Lau bằng nước rửa móng</td><td>Phải phá gel, ủ dung dịch khoảng 20 phút</td></tr>
<tr><td>Hợp với</td><td>Bé nhỏ, chỉ cần đẹp vài ngày Tết</td><td>Bé lớn, ngồi yên được, muốn giữ lâu</td></tr>
</tbody>
</table>
<p>Với bé nhỏ, một bộ móng xinh trong mấy ngày Tết là đủ. Với bé lớn hơn đã ngồi yên được, sơn gel bền hơn, nhưng phụ huynh nên tính trước việc tháo gel đúng cách. Đọc thêm về đèn làm móng ở bài <a href="/blog/den-uv-led-lam-nail-co-hai-khong/">đèn UV, LED làm nail có hại không</a>.</p>

<h2>VESSCA làm khác đi thế nào khi khách là trẻ nhỏ</h2>
<ul>
<li><b>Không cắt da sâu.</b> Với trẻ em, kỹ thuật viên chỉ làm sạch nhẹ viền móng, không cắt vào da.</li>
<li><b>Chừa viền da rộng hơn</b> để sơn không chạm da bé.</li>
<li><b>Chọn base Hàn Quốc.</b> Trên bảng giá, tiệm mô tả lớp base Hàn là lựa chọn an toàn cho cả mẹ bầu và trẻ em (+60.000₫). Xem bài <a href="/blog/son-base-han-quoc/">sơn base Hàn Quốc</a>.</li>
<li><b>Màu nhạt, kiểu đơn giản.</b> Hồng nhạt, trắng sữa, thạch trong, thêm một chi tiết nhỏ. Không đính đá, charm vì bé dễ cạy và nuốt.</li>
<li><b>Dụng cụ kim loại tiệt trùng bằng máy</b> sau mỗi khách, như với người lớn.</li>
</ul>
{fig('xmas-collection', 'Bảng mẫu nail mùa lễ cuối năm của VESSCA')}

<h2>Gợi ý cho bé đi chúc Tết</h2>
<ul>
<li><b>Làm móng chân thay vì móng tay</b> nếu bé còn hay mút tay. Bé ít đưa chân lên miệng hơn.</li>
<li><b>Chỉ sơn vài móng</b> thay vì cả mười móng, ví dụ hai ngón áp út.</li>
<li><b>Hẹn lịch buổi sáng</b>, lúc bé tỉnh táo và tiệm vắng hơn, để bé không phải chờ.</li>
<li><b>Đi cùng mẹ.</b> Mẹ và bé làm cùng một buổi thì bé yên tâm hơn. Báo số người khi đặt lịch để tiệm sắp xếp.</li>
</ul>

<h2>Gợi ý theo độ tuổi</h2>
<table>
<thead><tr><th>Độ tuổi</th><th>Nên làm gì</th></tr></thead>
<tbody>
<tr><td>Dưới 5 tuổi</td><td>Chỉ cắt, dũa móng gọn cho sạch. Nếu bé rất thích, sơn thường màu nhạt lên vài móng chân, phụ huynh tự làm ở nhà.</td></tr>
<tr><td>5–9 tuổi</td><td>Sơn thường hoặc sơn gel màu nhạt, kiểu trơn, móng để ngắn. Buổi làm ngắn để bé không mệt.</td></tr>
<tr><td>10 tuổi trở lên</td><td>Có thể làm sơn gel như người lớn nếu bé ngồi yên được, vẫn ưu tiên màu nhẹ, không đắp, không úp móng dài.</td></tr>
</tbody>
</table>
<p>Đây là gợi ý chung để phụ huynh tham khảo. Mỗi bé một khác: bé có da nhạy cảm, hay cắn móng hoặc đang dùng thuốc bôi da thì nên hỏi bác sĩ trước.</p>

<h2>Chuẩn bị trước buổi hẹn</h2>
<ul>
<li><b>Hỏi bé thích màu gì</b> từ ở nhà. Bé tự chọn sẵn thì ngồi ở tiệm ít sốt ruột hơn.</li>
<li><b>Cho bé ăn nhẹ, đi vệ sinh</b> trước khi tới. Đang làm dở mà phải đứng dậy thì sơn dễ lem.</li>
<li><b>Mang theo đồ chơi nhỏ, sách tranh</b> cho bàn tay còn lại hoặc lúc chờ mẹ.</li>
<li><b>Dặn bé không cạy móng</b> sau khi làm, nhất là trong 24 giờ đầu.</li>
<li><b>Hẹn cả lịch tháo</b>: với sơn gel, đưa bé quay lại tiệm tháo sau 2–3 tuần, không tự cạy hay bóc ở nhà.</li>
</ul>

<h2>Khi nào không nên làm</h2>
<p>Không nên làm nail cho bé khi da quanh móng đang trầy, chàm, nấm, hoặc bé từng bị dị ứng sơn. Sau khi làm, nếu thấy vùng da quanh móng đỏ, ngứa hay sưng, phụ huynh nên tháo sơn và đưa bé đi khám.</p>
<p><i>Bài viết chỉ mang tính tham khảo, không thay cho tư vấn của bác sĩ nhi khoa hoặc da liễu.</i></p>''',
[('Trẻ mấy tuổi thì làm nail được?', 'Các trang sức khoẻ cho trẻ thường khuyên đợi khoảng 5 tuổi, hoặc khi bé đã bỏ thói quen mút, cắn ngón tay.'),
 ('Trẻ em có nên sơn gel không?', 'Bé lớn, ngồi yên được thì có thể. Bé nhỏ nên dùng sơn thường hoặc chỉ sơn móng chân, vì sơn gel cần hơ đèn và phải phá gel khi tháo.'),
 ('VESSCA có làm nail cho trẻ em không?', 'Có. Tiệm làm nhẹ tay hơn: không cắt da sâu, chừa viền da rộng, gợi ý base Hàn Quốc và kiểu đơn giản không đính đá.'),
 ('Làm nail cho bé đi chúc Tết nên làm trước mấy ngày?', 'Sơn gel làm trước 2–4 ngày là đẹp suốt Tết. Sơn thường nên làm sát ngày vì dễ tróc.')]),
('Can Children Get Their Nails Done? Age, Polish Type and What to Avoid',
 'Before Tết many parents want a cute manicure for their child. When it is reasonable, regular polish versus gel, and what VESSCA does differently for young guests.',
 'Can Kids Get Their Nails Done? Age and Polish | VESSCA',
 'When children can get a manicure, regular polish vs gel, and how VESSCA adjusts its process for young guests in Binh Thanh, Ho Chi Minh City.',
 ['kids manicure Saigon', 'children nail polish', 'nail salon Binh Thanh'],
'''<p>Yes, with care. Child-health sites commonly suggest waiting until around age 5, or until the child has stopped sucking or biting their fingers.</p>
<h2>Regular polish or gel?</h2>
<p>Regular polish air-dries and wipes off, ideal for a few days of Tết. Gel lasts 2–3 weeks but needs an LED/UV lamp and a 20-minute soak-off, so it suits older children who can sit still.</p>
<h2>What VESSCA changes for children</h2>
<ul><li>No deep cuticle cutting, only light cleaning.</li><li>A wider margin so polish does not touch the skin.</li><li>The Korean base (+60,000₫), described on our menu as suitable for children.</li><li>Light colours, no stones or charms a child could pick off.</li></ul>
<p>Tip: paint toenails instead of fingernails if your child still sucks their fingers.</p>
<p><i>For reference only; consult a paediatrician or dermatologist if irritation appears.</i></p>''',
[('What age can children get a manicure?', 'Commonly around 5, or once they stop sucking or biting their fingers.'), ('Gel or regular polish?', 'Regular polish for young children; gel for older children who can sit still.'), ('Does VESSCA do kids\' nails?', 'Yes, with a gentler process and no stones or charms.')]),
('아이도 네일을 해도 될까요? 나이, 제품, 주의할 점',
 '설 전에 아이에게 예쁜 네일을 해 주고 싶은 부모님을 위해 적당한 나이, 일반 폴리시와 젤의 차이, VESSCA가 아이 시술에서 달리하는 점을 정리했습니다.',
 '아이 네일, 몇 살부터 괜찮을까요? | VESSCA',
 '아이 네일 가능 나이, 일반 폴리시와 젤 비교, 호치민 빈탄 VESSCA의 어린이 시술 방법 안내.',
 ['아이 네일', '어린이 매니큐어', '호치민 네일샵'],
'''<p>가능하지만 조심스럽게 하는 것이 좋습니다. 보통 5세 전후, 또는 손가락을 빨거나 손톱을 물어뜯는 습관이 없어진 뒤를 권합니다.</p>
<h2>일반 폴리시와 젤</h2>
<p>일반 폴리시는 자연 건조되고 쉽게 지워져 명절 며칠용으로 좋습니다. 젤은 2–3주 유지되지만 램프 경화와 약 20분의 제거 과정이 필요합니다.</p>
<h2>VESSCA의 어린이 시술</h2>
<ul><li>큐티클을 깊게 자르지 않습니다.</li><li>피부에 닿지 않도록 여유를 둡니다.</li><li>어린이에게도 안전하다고 소개된 한국 베이스(+60,000₫)를 권합니다.</li><li>스톤이나 파츠는 붙이지 않습니다.</li></ul>
<p><i>참고용 정보입니다. 이상 반응이 있으면 소아과나 피부과 진료를 받으세요.</i></p>''',
[('몇 살부터 가능한가요?', '보통 5세 전후를 권합니다.'), ('젤도 괜찮나요?', '가만히 앉아 있을 수 있는 큰 아이에게 적합합니다.'), ('VESSCA에서 아이 네일이 되나요?', '네, 더 부드러운 방식으로 시술합니다.')]),
('儿童可以做美甲吗?年龄、用什么甲油、注意事项',
 '春节前很多家长想给孩子做漂亮的指甲。几岁合适、普通甲油和凝胶的区别,以及 VESSCA 为小朋友做美甲时的不同做法。',
 '儿童可以做美甲吗?年龄与甲油选择 | VESSCA',
 '儿童美甲几岁合适、普通甲油与凝胶对比,以及胡志明平盛郡 VESSCA 的儿童美甲做法。',
 ['儿童美甲', '小孩涂指甲油', '胡志明 美甲'],
'''<p>可以,但要更温和。儿童健康网站一般建议等到 5 岁左右,或孩子不再吮手指、咬指甲之后。</p>
<h2>普通甲油还是凝胶</h2>
<p>普通甲油自然风干、易卸,适合过年几天。凝胶可保持 2–3 周,但需要照灯固化和约 20 分钟卸甲,更适合能坐得住的大孩子。</p>
<h2>VESSCA 的儿童美甲</h2>
<ul><li>不深剪死皮。</li><li>与皮肤保持更宽距离。</li><li>建议使用菜单注明适合儿童的韩国底胶(+60,000₫)。</li><li>不贴钻、不加饰品。</li></ul>
<p><i>仅供参考,如有不适请咨询儿科或皮肤科医生。</i></p>''',
[('几岁可以做美甲?', '一般建议 5 岁左右。'), ('可以做凝胶吗?', '适合能坐得住的大孩子。'), ('VESSCA 给儿童做美甲吗?', '做,流程更温和。')]))
anh_that(S, 'xmas-collection', AL)

# ---------------------------------------------------------------- 3. Đính đá Swarovski
S = 'dinh-da-nail-swarovski-gia'
AL = ('Bộ nail đính đá nhỏ làm tại VESSCA', 'A manicure with small crystals at VESSCA',
      'VESSCA 스톤 포인트 네일', 'VESSCA 点钻美甲')
bai(S, '2026-12-19T08:30:00+07:00', H, A0(AL),
('Đính đá nail giá bao nhiêu: đá thường, đá Hàn hay Swarovski từ Áo',
 'Ba loại đá trên bảng giá VESSCA khác nhau ở độ sáng, độ bền và giá mỗi viên. Bài này giúp bạn chọn loại đá, số viên và vị trí đính để bộ nail sang mà không vướng.',
 'Đính đá nail giá bao nhiêu: thường, Hàn, Swarovski | VESSCA',
 'Đính đá nail: đá thường 10.000₫, Swarovski từ 20.000₫, đá Hàn cao cấp từ 50.000₫ mỗi viên. Cách chọn số viên, vị trí đính tại VESSCA Bình Thạnh.',
 ['đính đá nail giá bao nhiêu', 'nail đính đá Swarovski', 'đá Swarovski nail', 'nail đính đá', 'đá Hàn cao cấp'],
f'''<p>Đính đá là phần dễ đội giá nhất của một bộ nail, vì tính <b>theo viên</b>. Ở VESSCA có ba nhóm đá, giá mỗi viên chênh nhau nhiều lần. Bài này giải thích vì sao, và cách đính sao cho bộ nail sang mà vẫn đi làm, rửa tay, gõ phím được.</p>

<h2>Bảng giá đá tại VESSCA</h2>
<table>
<thead><tr><th>Loại</th><th>Giá</th><th>Đặc điểm</th></tr></thead>
<tbody>
<tr><td>Đính đá (đá thường)</td><td>10.000–100.000₫ / viên</td><td>Nhiều cỡ, nhiều kiểu; giá theo kích thước</td></tr>
<tr><td>Đá Swarovski (Áo)</td><td>20.000–80.000₫ / viên</td><td>Mặt cắt sắc, ánh sáng trong và đều</td></tr>
<tr><td>Đá Hàn cao cấp</td><td>50.000–250.000₫ / viên</td><td>Viên lớn, kiểu dáng đặc biệt, làm điểm nhấn chính</td></tr>
<tr><td>Rắc đá</td><td>35.000₫</td><td>Nhiều hạt đá nhỏ rắc thành mảng</td></tr>
<tr><td>Charm các loại</td><td>10.000–50.000₫ / viên</td><td>Nơ, ngôi sao, ngọc trai, hình khối</td></tr>
</tbody>
</table>

<h2>Swarovski là gì, vì sao đắt hơn</h2>
<p>Swarovski là hãng pha lê thành lập năm 1895 ở Wattens, Áo, nổi tiếng với cách cắt mài chính xác. Mỗi viên có nhiều mặt cắt đều nhau, nên khi bạn xoay tay, đá bắt sáng sắc và trong, không bị đục như đá thủy tinh rẻ. Trên Instagram, VESSCA giới thiệu đá Swarovski của tiệm là <b>hàng chính hãng từ Áo</b>.</p>
<p>Đá thường không phải là đá xấu. Với các chi tiết rất nhỏ hoặc rắc thành mảng, đá thường cho hiệu ứng đủ đẹp. Swarovski đáng tiền khi viên đá là điểm nhìn chính, ví dụ một viên giữa móng áp út.</p>
{fig('nhu-rac-xanh', 'Bộ nail rắc nhũ phối xanh dịu với điểm đá nhỏ tại VESSCA')}

<h2>Đính bao nhiêu viên là vừa</h2>
<ul>
<li><b>Đi làm hằng ngày:</b> 1–2 viên nhỏ trên hai móng áp út. Đủ lấp lánh, không vướng tóc, không vướng bàn phím.</li>
<li><b>Đi tiệc, chụp ảnh:</b> 3–5 viên tập trung ở chân móng hoặc thành một đường cong nhỏ.</li>
<li><b>Cô dâu, sự kiện lớn:</b> có thể làm một móng đính dày, các móng còn lại để trơn. Đính dày cả mười móng thường làm bàn tay rối khi lên ảnh.</li>
</ul>

<h2>Đặt đá ở đâu để không bong</h2>
<p>Vị trí bền nhất là <b>gần chân móng</b>, phần ít va chạm. Đá đặt sát đầu móng là chỗ hay bị cấn khi mở nắp chai, gõ phím, nên dễ rơi. Kỹ thuật viên cố định đá bằng gel và phủ viền quanh chân đá để không vướng tóc, sợi vải.</p>

<h2>Đá trên móng ngắn và móng dài</h2>
<p>Móng ngắn có ít diện tích, nên một viên đá to dễ làm móng trông ngắn và nặng hơn. Với móng ngắn, VESSCA thường gợi ý <b>đá nhỏ đặt sát chân móng</b>, hoặc rắc vài hạt li ti thành một vệt. Móng dài, nhất là dáng hạnh nhân hay oval, chịu được viên lớn hơn hoặc một cụm 3–5 viên theo đường cong của móng. Nếu bạn muốn đá to trên móng ngắn, có thể úp móng để có thêm diện tích, giá úp móng 130.000₫, Gel X 190.000₫. Xem thêm bài <a href="/blog/form-mong-oval-vuong-almond/">chọn form móng oval, vuông, almond</a>.</p>

<h2>Nhận biết đá tốt ngay khi ngồi ở tiệm</h2>
<ul>
<li><b>Nhìn mặt cắt:</b> đá tốt có các mặt cắt sắc, đều; đá kém nhìn kỹ thấy cạnh tròn, mờ.</li>
<li><b>Xoay dưới đèn:</b> đá tốt bắt sáng thành những tia nhỏ, trong; đá kém sáng đục, lên ảnh trông như nhựa.</li>
<li><b>Xem đáy đá:</b> đá đính móng có lớp tráng bạc ở đáy để phản sáng; lớp này đều thì đá sáng lâu.</li>
<li><b>Hỏi xem khay đá:</b> tiệm dùng đá chính hãng thường để riêng theo loại và cỡ, cho bạn chọn từng viên.</li>
</ul>

<h2>Ví dụ tính tiền</h2>
<ul>
<li>Cắt da tay 60.000₫ + sơn thạch 150.000₫ + 2 viên Swarovski nhỏ (2 × 20.000₫) = <b>250.000₫</b></li>
<li>Cắt da tay 60.000₫ + sơn mắt mèo 170.000₫ + rắc đá 35.000₫ = <b>265.000₫</b></li>
<li>Cắt da tay 60.000₫ + úp móng 130.000₫ + sơn trơn 130.000₫ + 1 viên đá Hàn cao cấp từ 50.000₫ = <b>từ 370.000₫</b></li>
</ul>
<p>Giá viên đá thay đổi theo kích thước, nên bạn có thể xem và chọn trực tiếp trên khay đá trước khi đính. Bảng giá đầy đủ ở trang <a href="/bang-gia/">bảng giá</a>.</p>

<h2>Giữ đá được lâu</h2>
<ul>
<li>Không dùng móng cạy nắp lon, bóc băng keo.</li>
<li>Khi gội đầu, dùng bụng ngón tay thay vì móng để đá không vướng tóc.</li>
<li>Đá rơi trong thời gian bảo hành 5 ngày, bạn quay lại tiệm để được gắn lại.</li>
</ul>
<p>Đọc thêm bài <a href="/blog/nail-dinh-da-kieu-han/">nail đính đá kiểu Hàn</a> để xem các kiểu bố trí đá.</p>''',
[('Đính đá Swarovski bao nhiêu tiền một viên?', 'Tại VESSCA, đá Swarovski từ Áo có giá 20.000–80.000₫ mỗi viên tuỳ kích thước.'),
 ('Đá Swarovski khác đá thường thế nào?', 'Swarovski được cắt mài chính xác, nhiều mặt đều nhau nên bắt sáng sắc và trong hơn đá thủy tinh thông thường.'),
 ('Đi làm nên đính bao nhiêu viên?', 'Một tới hai viên nhỏ trên hai móng áp út, đặt gần chân móng để không vướng.'),
 ('Đá rơi thì có được gắn lại không?', 'Trong thời gian bảo hành 5 ngày, bạn quay lại tiệm để được kiểm tra và gắn lại.')]),
('Nail Crystals Price Guide: Regular Stones, Korean Stones or Swarovski',
 'Three kinds of stones on the VESSCA menu differ in sparkle, durability and price per piece. How to choose the type, number and placement.',
 'Nail Crystals Price: Regular, Korean or Swarovski | VESSCA',
 'Nail crystals at VESSCA: regular from 10,000₫, Swarovski 20,000–80,000₫, premium Korean stones 50,000–250,000₫ each. How many to use and where.',
 ['Swarovski nails Saigon', 'nail crystals price', 'nail salon Binh Thanh', 'Korean nails Saigon'],
'''<p>Stones are priced per piece, which is why they change the bill the most.</p>
<h2>Prices at VESSCA</h2>
<ul><li>Regular stones: 10,000–100,000₫ each</li><li>Swarovski (Austria): 20,000–80,000₫ each</li><li>Premium Korean stones: 50,000–250,000₫ each</li><li>Scattered crystals: 35,000₫; charms 10,000–50,000₫ each</li></ul>
<p>Swarovski was founded in 1895 in Wattens, Austria, and is known for precise cutting, so each stone catches light cleanly. VESSCA uses genuine Swarovski crystals from Austria.</p>
<h2>How many?</h2>
<p>For everyday wear, one or two small stones on the ring fingers, placed near the base of the nail where they are least likely to catch. For events, three to five clustered stones.</p>
<p>Example: cuticle care 60,000₫ + jelly gel 150,000₫ + two small Swarovski stones = 250,000₫. Stones that fall off within our 5-day warranty are reattached.</p>''',
[('How much is a Swarovski stone?', '20,000–80,000₫ each depending on size.'), ('Where should stones go?', 'Near the base of the nail, where they last longest.'), ('What if a stone falls off?', 'Come back within the 5-day warranty to have it reattached.')]),
('네일 스톤 가격: 일반 스톤, 한국 스톤, 스와로브스키',
 'VESSCA의 세 가지 스톤은 반짝임, 내구성, 개당 가격이 다릅니다. 종류와 개수, 위치를 고르는 방법을 정리했습니다.',
 '네일 스톤 가격 비교: 스와로브스키 | VESSCA',
 'VESSCA 네일 스톤: 일반 10,000₫부터, 스와로브스키 20,000–80,000₫, 한국 프리미엄 50,000–250,000₫(개당). 호치민 빈탄.',
 ['스와로브스키 네일', '네일 스톤 가격', '호치민 네일샵', '빈탄 네일'],
'''<p>스톤은 개당 가격이라 총액에 가장 큰 영향을 줍니다.</p>
<ul><li>일반 스톤: 개당 10,000–100,000₫</li><li>스와로브스키(오스트리아): 개당 20,000–80,000₫</li><li>한국 프리미엄 스톤: 개당 50,000–250,000₫</li></ul>
<p>스와로브스키는 1895년 오스트리아 바텐스에서 시작된 크리스털 브랜드로, 정밀한 커팅 덕분에 빛을 선명하게 반사합니다. VESSCA는 오스트리아 정품을 사용합니다.</p>
<p>출근용이라면 약지에 작은 스톤 1–2개를 손톱 뿌리 쪽에 붙이는 것을 권합니다. 5일 보증 기간 안에 떨어지면 다시 붙여 드립니다.</p>''',
[('스와로브스키는 개당 얼마인가요?', '크기에 따라 20,000–80,000₫입니다.'), ('어디에 붙이면 오래가나요?', '손톱 뿌리 쪽이 가장 오래갑니다.'), ('떨어지면요?', '5일 보증 기간 안에 다시 붙여 드립니다.')]),
('美甲贴钻多少钱:普通钻、韩国钻还是施华洛世奇',
 'VESSCA 菜单上的三种钻在亮度、耐久度和单价上都不同。如何选择种类、数量和位置。',
 '美甲贴钻价格:施华洛世奇对比 | VESSCA',
 'VESSCA 贴钻:普通钻 10,000₫ 起,施华洛世奇 20,000–80,000₫,韩国高级钻 50,000–250,000₫(每颗)。胡志明平盛郡。',
 ['施华洛世奇美甲', '美甲贴钻价格', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>贴钻按颗计价,所以对总价影响最大。</p>
<ul><li>普通钻:每颗 10,000–100,000₫</li><li>施华洛世奇(奥地利):每颗 20,000–80,000₫</li><li>韩国高级钻:每颗 50,000–250,000₫</li></ul>
<p>施华洛世奇 1895 年创立于奥地利瓦腾斯,以精准切割著称,折光清透。VESSCA 使用奥地利正品。</p>
<p>日常上班建议在无名指甲根附近贴 1–2 颗小钻。5 天保修期内掉钻可回店补贴。</p>''',
[('施华洛世奇一颗多少钱?', '按大小每颗 20,000–80,000₫。'), ('贴在哪里最持久?', '靠近甲根处。'), ('掉钻怎么办?', '5 天保修期内回店补贴。')]))
anh_that(S, 'nhu-rac-xanh', AL)

# ---------------------------------------------------------------- 4. Gãy móng
S = 'gay-mong-gel-phai-lam-sao'
AL = ('Móng tay bị gãy khi đang sơn gel', 'A broken nail with gel polish',
      '젤네일 중 부러진 손톱', '做凝胶时断裂的指甲')
bai(S, '2026-12-19T17:30:00+07:00', H, A(('broken nail manicure', *AL), []),
('Gãy một móng khi đang làm gel: xử lý tại nhà thế nào, khi nào ra tiệm',
 'Móng gãy giữa chừng là chuyện hay gặp, nhất là mùa cuối năm bận rộn. Bài này phân biệt ba kiểu gãy, cách xử lý tạm ở nhà, và những gì tiệm có thể làm mà không phải làm lại cả bộ.',
 'Gãy móng gel phải làm sao? Xử lý ở nhà, sửa ở tiệm | VESSCA',
 'Gãy móng khi đang làm gel: phân biệt nứt gel, gãy đầu móng, gãy sát da. Xử lý tạm tại nhà và sửa một móng ở VESSCA từ 40.000₫.',
 ['gãy móng gel', 'gãy móng tay phải làm sao', 'sửa một móng', 'móng úp bị gãy', 'dặm móng'],
f'''<p>Bạn đang có một bộ nail đẹp thì một móng gãy. Phần lớn trường hợp <b>không cần làm lại cả bộ</b>, chỉ cần sửa đúng móng đó. Việc đầu tiên là xem móng gãy kiểu gì, vì mỗi kiểu xử lý khác nhau.</p>

<h2>Ba kiểu gãy thường gặp</h2>
<table>
<thead><tr><th>Kiểu</th><th>Dấu hiệu</th><th>Mức độ</th></tr></thead>
<tbody>
<tr><td>Nứt lớp gel</td><td>Một đường nứt trên mặt sơn, móng thật bên dưới vẫn nguyên</td><td>Nhẹ, sửa nhanh</td></tr>
<tr><td>Gãy đầu móng</td><td>Phần móng dài (móng thật hoặc móng úp) gãy ra, chưa tới da</td><td>Vừa, sửa một móng</td></tr>
<tr><td>Gãy sát hoặc rách vào da</td><td>Đau, có thể chảy máu, lộ phần thịt dưới móng</td><td>Cần chăm sóc vết thương trước</td></tr>
</tbody>
</table>

<h2>Xử lý tạm ở nhà</h2>
<ol>
<li><b>Không bóc, không cạy phần gel đang hở.</b> Bóc gel kéo theo cả lớp móng thật, làm móng mỏng và đau hơn.</li>
<li><b>Dũa nhẹ cạnh sắc</b> theo một chiều để móng không móc vào tóc, quần áo.</li>
<li><b>Dán băng keo cá nhân</b> quanh móng nếu vết nứt đang lan.</li>
<li><b>Nếu gãy vào da và chảy máu:</b> rửa sạch, ép nhẹ cầm máu, băng lại. Không sơn hay đắp gì lên vết thương. Nếu vết rách sâu, sưng, nóng, có mủ hoặc đau nhiều, bạn nên đi khám.</li>
</ol>

<h2>Tiệm sửa thế nào</h2>
<p>Ở VESSCA, một móng gãy thường được sửa bằng một trong các dịch vụ sau, tùy tình trạng:</p>
<ul>
<li><b>Dặm che khuyết điểm móng</b>, 40.000₫: lấp chỗ nứt, chỗ mẻ trên một móng rồi phủ lại màu.</li>
<li><b>Tạo cầu móng</b>, 60.000–80.000₫: đắp lại điểm chịu lực cho móng mỏng hoặc móng dài hay gãy cùng một chỗ. Xem bài <a href="/blog/tao-cau-mong-la-gi/">tạo cầu móng là gì</a>.</li>
<li><b>Úp lại một móng</b> nếu móng úp bị gãy rời.</li>
<li><b>Phá gel</b>, 30.000–60.000₫, khi móng gãy sâu và nên để móng thật nghỉ.</li>
</ul>
<p>Nếu bộ nail làm tại VESSCA và móng gãy, bong trong <b>5 ngày bảo hành</b>, bạn quay lại để tiệm kiểm tra và xử lý.</p>
{fig('mat-meo-2-thang', 'Móng mọc dài sau nhiều tuần, điểm chịu lực dịch ra phía đầu móng')}

<h2>Gãy móng thật và gãy móng úp khác nhau</h2>
<p><b>Móng thật gãy</b> (khi bạn chỉ sơn gel trên móng tự nhiên) thường để lại cạnh nham nhở, và phần gel ở chỗ gãy dễ bong theo. Nếu chỗ gãy còn cách da, tiệm có thể dũa lại cả bộ cho đều độ dài rồi dặm phần gel bị hở. Nếu bạn không muốn ngắn cả bộ, một móng ngắn hơn các móng khác vẫn có thể làm đẹp bằng cách dũa form giống nhau và để móng đó tự mọc lại.</p>
<p><b>Móng úp gãy</b> (Gel X, móng úp) thì đơn giản hơn: phần gãy là móng giả, móng thật bên dưới thường vẫn nguyên. Tiệm tháo móng úp hỏng ở ngón đó và úp lại một móng mới cùng form, cùng màu. Điều cần chú ý là kiểm tra mặt móng thật bên dưới có bị kéo theo không. Nếu móng thật có vết trầy, tiệm sẽ gợi ý để ngón đó nghỉ một thời gian.</p>

<h2>Khi nào nên để móng nghỉ</h2>
<ul>
<li>Móng thật mỏng tới mức ấn nhẹ đã cong.</li>
<li>Bề mặt móng có vệt trắng, vàng hoặc tách lớp sau nhiều lần làm liên tục.</li>
<li>Vùng da quanh móng đang đau, sưng, hay bị xước măng rô nhiều.</li>
</ul>
<p>Trong thời gian nghỉ, bạn có thể làm sơn cứng móng (40.000₫) hoặc chỉ cắt da, chỉnh form (60.000₫) để tay vẫn gọn. Đọc thêm bài <a href="/blog/duong-mong-sau-khi-thao-gel/">sau khi tháo gel nên làm gì</a>.</p>

<h2>Vì sao móng hay gãy và cách phòng</h2>
<ul>
<li><b>Để gel quá lâu.</b> Móng mọc dài, phần nặng dịch ra đầu móng nên dễ gãy. Tiệm khuyên làm lại sau 3–4 tuần.</li>
<li><b>Móng quá dài so với móng thật mỏng.</b> Chọn độ dài vừa phải, hoặc làm thêm tạo cầu.</li>
<li><b>Dùng móng làm dụng cụ:</b> cạy nắp lon, bóc nhãn, gỡ băng keo.</li>
<li><b>Tay khô.</b> Móng khô giòn dễ nứt. Thoa dầu dưỡng viền móng mỗi tối. Đọc thêm bài <a href="/blog/cham-soc-mong-mua-kho/">chăm móng mùa khô</a>.</li>
</ul>
<p><i>Bài viết chỉ mang tính tham khảo. Với vết thương sâu hoặc có dấu hiệu nhiễm trùng, hãy gặp bác sĩ.</i></p>''',
[('Gãy một móng có phải làm lại cả bộ không?', 'Thường là không. Tiệm có thể sửa riêng móng đó bằng dặm che khuyết điểm (40.000₫), tạo cầu (60.000–80.000₫) hoặc úp lại một móng.'),
 ('Móng gãy có nên tự bóc gel ra không?', 'Không. Bóc gel kéo theo lớp móng thật. Hãy dũa nhẹ cạnh sắc, dán băng keo và ra tiệm.'),
 ('Gãy móng chảy máu phải làm sao?', 'Rửa sạch, cầm máu, băng lại và không sơn lên vết thương. Đi khám nếu sưng, nóng, có mủ hoặc đau nhiều.'),
 ('Móng gãy trong thời gian bảo hành thì sao?', 'Bộ nail làm tại VESSCA được bảo hành 5 ngày. Bạn quay lại để tiệm kiểm tra và xử lý.')]),
('Broke a Nail With Gel On? What to Do at Home and at the Salon',
 'Most broken nails do not need a full redo. Three kinds of breaks, a temporary fix at home, and how VESSCA repairs a single nail.',
 'Broken Gel Nail: Home Fix and Salon Repair | VESSCA',
 'Broken gel nail: cracked gel, broken tip, or a break into the skin. Temporary fixes at home and single-nail repair at VESSCA from 40,000₫.',
 ['broken gel nail', 'single nail repair Saigon', 'nail salon Binh Thanh'],
'''<p>Most of the time you only need to fix the one nail.</p>
<h2>At home</h2>
<ul><li>Do not peel the gel; it pulls off natural nail layers.</li><li>File the sharp edge gently in one direction.</li><li>Tape it if the crack is spreading.</li><li>If it broke into the skin and bleeds, clean, press and bandage it. See a doctor if it swells, feels hot or shows pus.</li></ul>
<h2>At VESSCA</h2>
<ul><li>Nail defect repair: 40,000₫</li><li>Apex building (structure): 60,000–80,000₫</li><li>Soak-off: 30,000–60,000₫ if the nail needs a rest</li></ul>
<p>Sets done at VESSCA have a 5-day warranty. Redo gel every 3–4 weeks so the weight does not shift to the tip.</p>''',
[('Do I need a full new set?', 'Usually not; single-nail repair starts at 40,000₫.'), ('Should I peel the gel off?', 'No, it damages the natural nail.'), ('Is there a warranty?', 'Yes, 5 days for sets done at VESSCA.')]),
('젤네일 중 손톱이 부러졌을 때: 집에서 할 일과 샵에서 할 일',
 '대부분은 전체를 다시 할 필요 없이 한 손가락만 고치면 됩니다. 부러진 유형별 대처와 VESSCA의 한 손가락 보수를 정리했습니다.',
 '젤네일 손톱 부러짐, 이렇게 대처하세요 | VESSCA',
 '젤 크랙, 끝 부러짐, 살까지 찢어진 경우별 대처와 VESSCA 한 손가락 보수 40,000₫부터. 호치민 빈탄.',
 ['젤네일 부러짐', '손톱 보수', '호치민 네일샵'],
'''<p>대부분 해당 손톱 하나만 보수하면 됩니다.</p>
<ul><li>젤을 뜯지 마세요. 자연 손톱이 함께 벗겨집니다.</li><li>날카로운 부분은 한 방향으로 살짝 파일링하세요.</li><li>피가 나면 소독 후 지혈하고, 붓거나 고름이 생기면 진료를 받으세요.</li></ul>
<p>VESSCA: 손톱 보수 40,000₫, 아치(구조) 보강 60,000–80,000₫, 제거 30,000–60,000₫. VESSCA에서 받은 시술은 5일 보증입니다.</p>''',
[('전체를 다시 해야 하나요?', '보통은 한 손가락 보수로 충분합니다.'), ('젤을 뜯어도 되나요?', '안 됩니다.'), ('보증이 있나요?', '5일 보증입니다.')]),
('做着凝胶时断了一个指甲:在家怎么处理,何时回店',
 '大多数情况不需要整套重做,只修一个指甲。三种断甲情况、在家临时处理,以及 VESSCA 的单甲修补。',
 '凝胶美甲断甲怎么办 | VESSCA',
 '凝胶裂、甲尖断、断到皮肉的处理方法,以及 VESSCA 单甲修补 40,000₫ 起。胡志明平盛郡。',
 ['断甲修补', '凝胶美甲断了', '胡志明 美甲'],
'''<p>大多数情况只需修补那一个指甲。</p>
<ul><li>不要撕凝胶,会连真甲一起撕掉。</li><li>把锋利边缘朝一个方向轻轻磨平。</li><li>出血时清洁、止血、包扎;红肿发热或化脓请就医。</li></ul>
<p>VESSCA:修补瑕疵 40,000₫,加固甲桥 60,000–80,000₫,卸甲 30,000–60,000₫。在 VESSCA 做的美甲有 5 天保修。</p>''',
[('需要整套重做吗?', '通常只修一个指甲。'), ('可以撕掉凝胶吗?', '不可以。'), ('有保修吗?', '有,5 天。')]))

# ---------------------------------------------------------------- 5. Tạo cầu móng
S = 'tao-cau-mong-la-gi'
AL = ('Bộ nail form móng ôm sát, mặt gel đều làm tại VESSCA', 'A close-fitting nail shape with even gel at VESSCA',
      'VESSCA의 밀착된 쉐입 네일', 'VESSCA 贴合甲型的美甲')
bai(S, '2026-12-20T08:30:00+07:00', KT, A0(AL),
('Tạo cầu móng là gì: vì sao móng dài không gãy và ai nên làm',
 'Cầu móng (apex) là điểm dày nhất trên mặt móng, đặt đúng chỗ chịu lực. Bài này giải thích bằng hình dung đơn giản, khi nào bạn cần tạo cầu và giá tại VESSCA.',
 'Tạo cầu móng là gì? Ai nên làm, giá bao nhiêu | VESSCA',
 'Tạo cầu móng (apex) giúp móng dài, móng mỏng không gãy ở chỗ chịu lực. Khi nào cần tạo cầu, khác gì đắp gel, giá 60.000–80.000₫ tại VESSCA.',
 ['tạo cầu móng', 'cầu móng là gì', 'apex móng', 'móng hay gãy', 'tiệm nail Hàn'],
f'''<p>Nếu nhìn nghiêng một bộ móng đẹp, bạn sẽ thấy mặt móng không phẳng mà hơi cong lên ở khoảng giữa, rồi thoải dần về hai đầu. Điểm cao nhất đó gọi là <b>cầu móng</b> (tiếng Anh: apex). <b>Tạo cầu móng</b> là đắp gel để có điểm cao này ở đúng chỗ, giúp móng chịu lực tốt mà vẫn trông mỏng, tự nhiên.</p>

<h2>Cầu móng hoạt động thế nào</h2>
<p>Hình dung móng như một tấm ván chìa ra khỏi mép bàn. Khi bạn ấn đầu ván, chỗ dễ gãy nhất là chỗ ván rời khỏi mép bàn. Với móng tay, đó là đoạn móng vừa rời khỏi phần da đầu ngón, gọi là <b>điểm chịu lực</b>. Cầu móng đặt lớp gel dày nhất ngay trên điểm này, còn chân móng và đầu móng giữ mỏng.</p>
<ul>
<li><b>Cầu đúng chỗ:</b> móng chịu va chạm tốt, nhìn nghiêng có đường cong mềm.</li>
<li><b>Cầu lệch ra đầu móng:</b> móng nặng đầu, dễ bật khỏi móng thật.</li>
<li><b>Không có cầu, gel phẳng:</b> móng dài dễ gãy ngang ở điểm chịu lực.</li>
</ul>

<h2>Ai nên tạo cầu</h2>
<table>
<thead><tr><th>Bạn đang gặp</th><th>Tạo cầu có giúp không</th></tr></thead>
<tbody>
<tr><td>Móng dài tự nhiên, hay gãy ở cùng một chỗ</td><td>Có, đây là trường hợp hợp nhất</td></tr>
<tr><td>Móng mỏng, mềm, cong vênh khi ấn</td><td>Có, kết hợp với base tốt</td></tr>
<tr><td>Úp móng, Gel X dài</td><td>Có, giúp móng úp bám và ít bật</td></tr>
<tr><td>Móng ngắn sát đầu ngón, làm màu trơn</td><td>Thường không cần</td></tr>
</tbody>
</table>

<h2>Tạo cầu khác đắp gel thế nào</h2>
<p><b>Đắp gel</b> (250.000–300.000₫) là dựng hẳn một lớp gel cứng phủ cả móng, có thể nối dài. <b>Tạo cầu</b> (60.000–80.000₫) là bước thêm vào một bộ sơn gel hoặc úp móng, chỉ bồi dày đúng vùng chịu lực. Nếu móng bạn đủ khoẻ và chỉ hay gãy ở một chỗ, tạo cầu là cách nhẹ và rẻ hơn. Đọc thêm bài <a href="/blog/gel-builder-lam-cung-mong/">gel builder làm cứng móng</a>.</p>
{fig('bai-thuc-hanh-khoa-han', 'Bài thực hành form móng trong khoá nail nâng cao tại Hàn Quốc của chủ tiệm VESSCA')}

<h2>Vì sao đây là kỹ thuật "chuẩn Hàn"</h2>
<p>Khi chia sẻ bài thực hành trong khoá học nâng cao tại Hàn Quốc, chủ tiệm VESSCA tóm lại tiêu chuẩn kỹ thuật là: <b>lớp gel dày vừa vặn, form móng ôm sát và độ bám</b>. Tạo cầu chính là chỗ ba điều này gặp nhau. Gel quá dày thì móng thô, quá mỏng thì gãy. Cầu đặt đúng thì nhìn từ trên xuống móng mảnh và trong, nhìn nghiêng có độ cong mềm, và móng không bật vì lực dồn đúng chỗ.</p>

<h2>Tự kiểm tra cầu móng ở nhà</h2>
<p>Sau khi làm, bạn có thể tự xem cầu móng có đúng không bằng ba góc nhìn:</p>
<ol>
<li><b>Nhìn nghiêng:</b> đặt ngón tay ngang tầm mắt. Mặt móng nên cong lên nhẹ ở khoảng giữa, không gồ ở đầu móng, không lõm ở chân móng.</li>
<li><b>Nhìn từ đầu móng vào:</b> đầu móng nên mỏng và đều, giống viền một chiếc vỏ sò, không dày cộm như miếng nhựa.</li>
<li><b>Nhìn từ trên xuống:</b> móng trong, màu đều, không thấy vệt gel đọng thành gờ.</li>
</ol>
<p>Nếu móng gồ ở đầu, sau vài ngày bạn sẽ thấy móng hay cấn vào đồ vật và dễ bật. Hãy quay lại trong thời gian bảo hành 5 ngày để tiệm chỉnh.</p>

<h2>Tạo cầu trên móng thật và móng úp</h2>
<p>Trên <b>móng thật</b>, tạo cầu chủ yếu để gia cố: lớp gel bồi thêm ở vùng chịu lực giúp móng mỏng không gãy ngang. Trên <b>móng úp</b> hay Gel X, cầu móng còn giúp phần móng giả liền khối với móng thật, lực ấn vào đầu móng được truyền đều về chân móng thay vì dồn vào chỗ tiếp giáp. Đó là lý do móng úp dài không có cầu thường hay bật ở chân. Đọc thêm về các kiểu nối móng ở bài <a href="/blog/up-mong-va-dap-gel-khac-nhau/">úp móng và đắp gel khác nhau thế nào</a>.</p>

<h2>Giá và thời gian</h2>
<ul>
<li>Tạo cầu móng: <b>60.000–80.000₫</b> cho cả bộ, tùy độ dài và tình trạng móng.</li>
<li>Ví dụ: cắt da tay 60.000₫ + sơn thạch 150.000₫ + tạo cầu từ 60.000₫ = <b>từ 270.000₫</b>.</li>
<li>Nếu móng gãy chỉ một ngón, xem bài <a href="/blog/gay-mong-gel-phai-lam-sao/">gãy một móng gel phải làm sao</a>.</li>
</ul>''',
[('Tạo cầu móng là gì?', 'Là đắp gel để có điểm dày nhất trên mặt móng đặt đúng vùng chịu lực, giúp móng dài, móng mỏng không gãy ngang.'),
 ('Tạo cầu móng giá bao nhiêu?', 'Tại VESSCA là 60.000–80.000₫ cho cả bộ, cộng vào dịch vụ sơn gel hoặc úp móng.'),
 ('Móng ngắn có cần tạo cầu không?', 'Thường không. Tạo cầu cần nhất cho móng dài, móng mỏng hoặc móng úp dài.'),
 ('Tạo cầu khác đắp gel thế nào?', 'Đắp gel phủ cả móng bằng gel cứng; tạo cầu chỉ bồi dày vùng chịu lực, nhẹ và rẻ hơn.')]),
('What Is Apex Building and Who Needs It',
 'The apex is the thickest point on the nail, placed over the stress zone. Why it stops long nails from breaking, who needs it, and the price at VESSCA.',
 'Apex Building on Nails: Who Needs It | VESSCA',
 'Apex building strengthens long or thin nails at the stress point. Who needs it, how it differs from builder gel, 60,000–80,000₫ at VESSCA Binh Thanh.',
 ['apex nails', 'nail structure Saigon', 'Korean nails Saigon', 'nail salon Binh Thanh'],
'''<p>Seen from the side, a well-built nail curves up in the middle. That high point is the apex, placed over the stress zone where the nail leaves the fingertip.</p>
<ul><li>Right place: strong and natural-looking.</li><li>Too far forward: top-heavy and prone to lifting.</li><li>No apex: long nails snap across the stress zone.</li></ul>
<p>Best for naturally long nails that break in the same spot, thin bendy nails, and long extensions. Short nails usually do not need it.</p>
<p>Our owner's Korean training summed up the standard as "the right gel thickness, a close-fitting shape and adhesion". Apex building is where those meet.</p>
<p>Price: 60,000–80,000₫ per set, added to a gel or extension service.</p>''',
[('What is an apex?', 'The thickest point of the nail, over the stress zone.'), ('How much?', '60,000–80,000₫ per set.'), ('Do short nails need it?', 'Usually not.')]),
('네일 아치(구조) 만들기란? 누가 필요할까요',
 '아치는 손톱의 가장 두꺼운 지점으로, 힘이 걸리는 부위에 위치합니다. 긴 손톱이 부러지지 않는 이유와 VESSCA 가격을 안내합니다.',
 '네일 아치 보강, 누가 필요할까요? | VESSCA',
 '긴 손톱, 얇은 손톱을 스트레스 포인트에서 보강하는 아치 만들기. 빌더젤과의 차이, VESSCA 60,000–80,000₫.',
 ['네일 아치', '손톱 보강', '호치민 네일샵', '빈탄 네일'],
'''<p>옆에서 보면 잘 만든 네일은 가운데가 살짝 솟아 있습니다. 이 가장 높은 지점이 아치이며, 손톱이 손끝을 벗어나는 스트레스 포인트 위에 둡니다.</p>
<p>같은 자리에서 자주 부러지는 긴 손톱, 얇은 손톱, 긴 연장에 적합하고 짧은 손톱은 보통 필요 없습니다.</p>
<p>오너의 한국 연수에서 강조된 기준은 "적당한 젤 두께, 밀착된 쉐입, 밀착력"이며, 아치는 이 세 가지가 만나는 곳입니다.</p>
<p>가격: 세트당 60,000–80,000₫.</p>''',
[('아치란?', '스트레스 포인트 위의 가장 두꺼운 지점입니다.'), ('가격은?', '세트당 60,000–80,000₫입니다.'), ('짧은 손톱도 필요한가요?', '보통은 필요 없습니다.')]),
('美甲"甲桥"是什么?谁需要做',
 '甲桥是甲面最厚的点,位于受力处。为什么长甲不易断、谁需要做,以及 VESSCA 的价格。',
 '美甲甲桥是什么?谁需要 | VESSCA',
 '甲桥加固让长甲、薄甲在受力点不易折断。与建构胶的区别,VESSCA 价格 60,000–80,000₫。',
 ['美甲甲桥', '指甲加固', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>从侧面看,做得好的指甲中间微微隆起,这个最高点就是甲桥,位于指甲离开指尖的受力区。</p>
<p>适合同一位置常断的长甲、薄软的指甲以及长款延长甲;短甲通常不需要。</p>
<p>店主在韩国进修时总结的标准是"凝胶厚度适中、甲型贴合、附着牢固",甲桥正是三者的交汇点。</p>
<p>价格:每套 60,000–80,000₫。</p>''',
[('甲桥是什么?', '受力区上方最厚的点。'), ('多少钱?', '每套 60,000–80,000₫。'), ('短甲需要吗?', '通常不需要。')]))
anh_that(S, 'pixel', AL)

# ---------------------------------------------------------------- 6. Đi Hàn mùa đông
S = 'lam-nail-truoc-khi-di-han-quoc'
AL = ('Bộ nail đỏ nhung làm tại VESSCA trước chuyến đi mùa đông', 'A red winter manicure done at VESSCA before a trip',
      '겨울 여행 전 VESSCA에서 한 레드 네일', '冬季出行前在 VESSCA 做的红色美甲')
bai(S, '2026-12-20T17:30:00+07:00', H, A0(AL),
('Làm nail trước khi đi Hàn Quốc mùa đông: chọn gì để bền, đẹp ảnh và không khô móng',
 'Mùa đông ở Hàn lạnh dưới 0°C và rất khô, khác hẳn Sài Gòn. Bài này giúp bạn chọn kiểu nail, độ dài và lịch làm trước chuyến bay, kèm cách giữ móng khỏi nứt trong suốt chuyến đi.',
 'Làm nail trước khi đi Hàn Quốc mùa đông chọn gì | VESSCA',
 'Đi Hàn Quốc mùa đông nên làm nail gì: độ dài, màu lên ảnh tuyết, làm trước mấy ngày, cách giữ móng không khô nứt khi trời dưới 0°C. Gợi ý từ VESSCA.',
 ['làm nail trước khi đi Hàn Quốc', 'nail đi Hàn Quốc mùa đông', 'nail đi du lịch', 'nail mùa đông', 'tiệm nail Hàn'],
f'''<p>Tháng 12 tới tháng 2 là mùa nhiều người Sài Gòn bay sang Hàn Quốc ngắm tuyết, nhất là dịp nghỉ Tết. Mùa đông ở Seoul thường <b>lạnh dưới 0°C</b> và <b>không khí rất khô</b>, cộng thêm sưởi trong nhà. Bàn tay quen khí hậu ẩm của Sài Gòn sẽ khô rất nhanh: da quanh móng nứt, xước măng rô, móng giòn. Chọn bộ nail cho chuyến đi vì vậy khác hẳn chọn nail đi chơi trong thành phố.</p>

<h2>Bốn điều nên chọn</h2>
<ul>
<li><b>Độ dài ngắn tới vừa.</b> Bạn sẽ đeo găng, kéo khoá áo phao, cầm điện thoại bằng tay lạnh. Móng quá dài dễ vướng găng và gãy. Móng ngắn hoặc dài vừa đầu ngón là hợp nhất.</li>
<li><b>Sơn gel thay vì sơn thường.</b> Chuyến đi 5–10 ngày, sơn thường tróc sau vài hôm. Sơn gel giữ được 2–3 tuần.</li>
<li><b>Cân nhắc base Hàn Quốc.</b> Móng khô giòn dễ bong mép. Lớp base tốt giúp độ bám ổn hơn (+60.000₫). Xem bài <a href="/blog/son-base-han-quoc/">sơn base Hàn Quốc</a>.</li>
<li><b>Hạn chế đá to.</b> Đá lớn dễ móc vào găng len và khăn quàng. Nếu thích lấp lánh, chọn nhũ, mắt mèo, hoặc 1–2 viên đá nhỏ gần chân móng.</li>
</ul>

<h2>Màu lên ảnh đẹp với nền tuyết và áo mùa đông</h2>
<table>
<thead><tr><th>Bối cảnh</th><th>Màu gợi ý</th></tr></thead>
<tbody>
<tr><td>Nền tuyết trắng, trời xám</td><td>Đỏ rượu, đỏ nhung, nâu sô-cô-la: nổi bật trên nền trắng</td></tr>
<tr><td>Áo khoác be, nâu, len kem</td><td>Nude ấm, thạch nâu sữa, mắt mèo champagne</td></tr>
<tr><td>Đường phố đèn Giáng sinh, cuối năm</td><td>Mắt mèo bạc, nhũ, tráng gương nhẹ</td></tr>
<tr><td>Muốn trông "đúng kiểu Hàn"</td><td>Thạch trong, hồng sữa, ombre má hồng</td></tr>
</tbody>
</table>
{fig('nail-noel-do', 'Bộ nail đỏ mùa lễ làm tại VESSCA, màu lên ảnh nổi trên nền trắng')}

<h2>Làm trước chuyến bay bao lâu</h2>
<p>Hẹn làm <b>1–3 ngày trước khi bay</b>. Sớm hơn thì tới cuối chuyến, chân móng đã mọc ra lộ trong ảnh. Làm đúng hôm bay thì không còn thời gian sửa nếu có móng chưa ưng. Nếu đi trong kỳ nghỉ Tết, nên đặt lịch sớm vì cuối năm tiệm kín giờ.</p>
<p>Nếu đang có gel cũ, nhớ báo khi đặt lịch để tiệm giữ thêm thời gian phá gel.</p>

<h2>Lịch chuẩn bị hai tuần trước chuyến đi</h2>
<table>
<thead><tr><th>Thời điểm</th><th>Việc nên làm</th></tr></thead>
<tbody>
<tr><td>10–14 ngày trước</td><td>Đặt lịch làm nail, nhất là khi bay dịp lễ, Tết. Nếu móng đang yếu, hỏi tiệm có nên nâng cấp base hay tạo cầu không.</td></tr>
<tr><td>7 ngày trước</td><td>Bắt đầu thoa dầu dưỡng viền móng mỗi tối để da quanh móng mềm, ít xước măng rô.</td></tr>
<tr><td>3–5 ngày trước</td><td>Nếu muốn gội đầu, chăm sóc da mặt trước chuyến đi, có thể hẹn chung một buổi với nail. Xem bài <a href="/blog/nail-va-goi-dau-cung-mot-buoi/">nail và gội đầu cùng một buổi</a>.</td></tr>
<tr><td>1–3 ngày trước</td><td>Làm nail. Kiểm tra lại từng móng ngay tại tiệm, nhất là mép móng.</td></tr>
<tr><td>Ngày bay</td><td>Bỏ dầu dưỡng, kem tay dạng nhỏ vào túi xách tay. Không khí trên máy bay cũng rất khô.</td></tr>
</tbody>
</table>

<h2>Nếu bạn đi trượt tuyết hoặc vui chơi ngoài trời</h2>
<p>Găng trượt tuyết dày và chật, cầm gậy, kéo dây suốt nhiều giờ. Với lịch trình như vậy, móng ngắn sát đầu ngón là lựa chọn an toàn nhất. Không nên úp móng dài hay đính đá. Màu đậm như đỏ rượu hay nâu sẽ giúp tay vẫn đẹp trong ảnh mà không cần trang trí nhiều.</p>

<h2>Mang gì theo để giữ móng</h2>
<ul>
<li><b>Dầu dưỡng viền móng</b> dạng bút, thoa sáng tối. Đọc bài <a href="/blog/dau-duong-vien-mong-cuticle-oil/">dầu dưỡng viền móng</a>.</li>
<li><b>Kem tay</b> dày, thoa sau mỗi lần rửa tay.</li>
<li><b>Găng tay</b> khi ra ngoài. Tay lạnh cóng làm da nứt nhanh hơn.</li>
<li><b>Dũa móng nhỏ</b> để xử lý cạnh sắc nếu lỡ mẻ móng. Không cạy gel.</li>
</ul>

<h2>Về tới Sài Gòn</h2>
<p>Sau chuyến đi, da tay và móng thường khô hơn bình thường. Nếu gel đã 3 tuần, nên tháo đúng cách và để móng nghỉ, hoặc làm một buổi chăm sóc tay. Xem bài <a href="/blog/phuc-hoi-mong-sau-mua-tiec/">phục hồi móng sau mùa tiệc</a>.</p>''',
[('Đi Hàn mùa đông nên làm nail dài hay ngắn?', 'Ngắn tới vừa. Bạn sẽ đeo găng, kéo khoá áo nhiều; móng quá dài dễ vướng và gãy.'),
 ('Nên làm nail trước khi bay mấy ngày?', 'Từ 1 tới 3 ngày trước khi bay để chân móng chưa mọc ra trong ảnh cuối chuyến.'),
 ('Màu nail nào lên ảnh tuyết đẹp?', 'Đỏ rượu, đỏ nhung, nâu sô-cô-la nổi bật trên nền trắng; nude ấm hợp áo khoác be, nâu.'),
 ('Làm sao để móng không khô nứt khi ở Hàn?', 'Thoa dầu dưỡng viền móng sáng tối, kem tay sau khi rửa tay và đeo găng khi ra ngoài.')]),
('Getting Your Nails Done Before a Winter Trip to Korea',
 'Korean winters drop below freezing and are very dry. Length, colours and timing for a manicure that survives the trip.',
 'Nails Before a Winter Trip to Korea | VESSCA',
 'Planning a winter trip to Korea? Best nail length, photo-friendly colours for snow, when to book, and how to stop nails cracking in dry cold.',
 ['nails before Korea trip', 'winter nails', 'Korean nails Saigon', 'nail salon Binh Thanh'],
'''<p>Seoul winters are often below 0°C and very dry. Hands used to Saigon's humidity dry out fast.</p>
<ul><li><b>Short to medium length</b> so nails do not catch on gloves and zips.</li><li><b>Gel</b> rather than regular polish for a 5–10 day trip.</li><li><b>Korean base</b> (+60,000₫) for better adhesion on dry nails.</li><li><b>Small or no stones</b> so they do not snag knitwear.</li></ul>
<p>Colours: wine red, velvet red or chocolate pop against snow; warm nude and champagne cat-eye suit beige coats.</p>
<p>Book 1–3 days before your flight and pack cuticle oil, a rich hand cream and gloves.</p>''',
[('Long or short nails for a Korean winter?', 'Short to medium.'), ('When should I book?', '1–3 days before the flight.'), ('How do I prevent cracking?', 'Cuticle oil twice a day, hand cream and gloves.')]),
('겨울 한국 여행 전 네일: 길이, 컬러, 시기',
 '한국의 겨울은 영하로 내려가고 매우 건조합니다. 여행 내내 버티는 네일을 위한 길이, 컬러, 예약 시기를 정리했습니다.',
 '겨울 한국 여행 전 네일 고르는 법 | VESSCA',
 '겨울 한국 여행 전 네일: 적당한 길이, 눈 배경에 잘 나오는 컬러, 예약 시기, 건조한 추위에 손톱 갈라짐 예방법.',
 ['한국 여행 네일', '겨울 네일', '호치민 네일샵'],
'''<p>호치민의 습한 기후에 익숙한 손은 한국의 건조한 겨울에 빨리 갈라집니다.</p>
<ul><li>장갑과 지퍼에 걸리지 않게 짧거나 중간 길이</li><li>5–10일 여행이면 젤네일</li><li>밀착력을 위한 한국 베이스(+60,000₫)</li><li>니트에 걸리지 않게 큰 스톤은 피하기</li></ul>
<p>눈 배경에는 와인, 벨벳 레드, 초콜릿 브라운이 잘 어울립니다. 출국 1–3일 전에 예약하고 큐티클 오일과 핸드크림을 챙기세요.</p>''',
[('길이는?', '짧거나 중간 길이를 권합니다.'), ('언제 예약하나요?', '출국 1–3일 전입니다.'), ('갈라짐 예방은?', '큐티클 오일, 핸드크림, 장갑입니다.')]),
('冬季去韩国前做美甲:长度、颜色和时间',
 '韩国冬季常在零度以下且非常干燥。选择能撑完整趟旅程的美甲长度、颜色和预约时间。',
 '冬季去韩国前的美甲建议 | VESSCA',
 '冬季去韩国旅行前做美甲:合适长度、雪景上镜颜色、何时预约,以及如何防止指甲在干冷中开裂。',
 ['韩国旅行美甲', '冬季美甲', '胡志明 美甲'],
'''<p>习惯胡志明潮湿气候的双手,到了韩国干冷的冬天很快会干裂。</p>
<ul><li>短到中等长度,不勾手套和拉链</li><li>5–10 天行程选凝胶</li><li>韩国底胶(+60,000₫)增强附着</li><li>避免大颗钻,以免勾到毛衣</li></ul>
<p>雪景中酒红、丝绒红、巧克力棕最上镜。出发前 1–3 天预约,并带上指缘油、护手霜和手套。</p>''',
[('留长还是短?', '短到中等。'), ('何时预约?', '出发前 1–3 天。'), ('如何防开裂?', '指缘油、护手霜和手套。')]))
anh_that(S, 'nail-noel-do', AL)

# ---------------------------------------------------------------- 7. Mẫu nail Hàn kèm giá
S = 'mau-nail-han-quoc-kem-gia'
AL = ('Mẫu nail ẩn hoa hồng rắc nhũ làm tại VESSCA', 'A pressed-rose glitter manicure done at VESSCA',
      'VESSCA 장미 압화 글리터 네일', 'VESSCA 藏花洒闪美甲')
bai(S, '2026-12-22T08:30:00+07:00', H, A0(AL),
('5 mẫu nail Hàn Quốc tiệm làm tháng 12 và cách tính giá từng bộ',
 'Năm bộ nail thật VESSCA làm và chụp tại tiệm trong tháng 12, kèm cách tính từng khoản theo bảng giá, để bạn mang ảnh đi đặt lịch mà biết trước khoảng tiền.',
 '5 mẫu nail Hàn Quốc kèm giá từng bộ | VESSCA',
 'Năm mẫu nail Hàn thật làm tại VESSCA tháng 12/2026: ẩn hoa hồng rắc nhũ, nhũ xanh, Noel đỏ, pixel, mắt mèo. Cách tính giá từng khoản theo bảng giá.',
 ['mẫu nail Hàn Quốc', 'mẫu nail kèm giá', 'nail Hàn Quốc giá bao nhiêu', 'tiệm nail Hàn', 'mẫu nail tháng 12'],
f'''<p>Ảnh mẫu trên mạng thường không kèm giá, nên bạn chỉ biết tổng tiền khi ngồi vào ghế. Bài này lấy <b>năm bộ nail thật VESSCA làm và tự chụp tại tiệm trong tháng 12</b>, rồi tách từng khoản theo bảng giá để bạn ước lượng trước. Con số là ước tính cho bộ <i>tương tự</i>: móng mỗi người một khác, nên giá cuối cùng tiệm báo khi xem móng.</p>
<p>Mọi bộ đều cộng <b>cắt da, chỉnh form, dưỡng viền tay 60.000₫</b>. Nếu đang có gel cũ, cộng phá gel 30.000–60.000₫.</p>

<h2>1. Ẩn hoa hồng rắc nhũ</h2>
{fig('an-hoa-hong', 'Mẫu nail ẩn hoa hồng rắc nhũ làm tại VESSCA')}
<p>Nền thạch trong, cánh hoa khô ẩn dưới lớp gel, rắc nhũ mịn. Đây là kiểu đang được hỏi nhiều nhất tháng này.</p>
<ul><li>Sơn thạch 150.000₫</li><li>Ẩn hoa khô 10.000–25.000₫</li><li>Rắc nhũ 10.000–25.000₫</li></ul>
<p><b>Ước tính: 230.000–260.000₫.</b></p>

<h2>2. Nhũ rắc phối xanh dịu</h2>
{fig('nhu-rac-xanh', 'Mẫu nail nhũ rắc phối xanh dịu làm tại VESSCA')}
<p>Biến thể của kiểu rắc nhũ, đổi tông hồng sang xanh nhạt cho người thích cảm giác mát, nhẹ.</p>
<ul><li>Sơn thạch 150.000₫, mix 2 màu +10.000₫</li><li>Rắc nhũ 10.000–25.000₫</li><li>Vài viên đá nhỏ: từ 10.000₫/viên</li></ul>
<p><b>Ước tính: từ 240.000₫</b>, tùy số viên đá.</p>

<h2>3. Nail Noel đỏ</h2>
{fig('nail-noel-do', 'Mẫu nail Noel đỏ làm tại VESSCA')}
<p>Đỏ trơn xen móng nền nhạt có hoạ tiết vẽ tay nhỏ. Hợp đi tiệc cuối năm mà vẫn đi làm được.</p>
<ul><li>Sơn trơn 130.000₫, mix 2 màu +10.000₫</li><li>Vẽ hoạ tiết: từ 10.000₫, tùy độ chi tiết</li></ul>
<p><b>Ước tính: từ 210.000₫.</b></p>

<h2>4. Pixel đen trắng hoặc pastel</h2>
{fig('pixel', 'Mẫu nail pixel làm tại VESSCA')}
<p>Cùng một kiểu pixel nhưng đổi màu là đổi tính cách: đen trắng thì cá tính, pastel thì dịu dàng.</p>
<ul><li>Sơn trơn 130.000₫, mix màu +10.000₫ mỗi màu</li><li>Vẽ pixel: tính theo độ chi tiết, 10.000–300.000₫ cho cả bộ</li></ul>
<p><b>Ước tính: từ 220.000₫</b>, vẽ càng nhiều móng càng cao.</p>

<h2>5. Mắt mèo bền hơn hai tháng</h2>
{fig('mat-meo-2-thang', 'Bộ nail mắt mèo khách giữ hơn hai tháng tại VESSCA')}
<p>Bộ mắt mèo này đặc biệt vì khách giữ <b>hơn hai tháng</b> mà lớp sơn vẫn bám; móng mọc dài tới mức trông như kiểu French đầu móng. Tiệm vẫn khuyên làm lại sau 3–4 tuần cho móng khoẻ, nhưng đây là ví dụ tốt về độ bám khi làm đúng kỹ thuật.</p>
<ul><li>Sơn mắt mèo 170.000₫, hoặc mắt mèo KISS NY 280.000₫</li></ul>
<p><b>Ước tính: 230.000₫ hoặc 340.000₫</b> với dòng KISS NY.</p>

<h2>Ba điều làm giá thay đổi so với ảnh</h2>
<ul>
<li><b>Độ dài và form móng của bạn.</b> Ảnh mẫu thường là móng dài dáng hạnh nhân. Nếu móng bạn ngắn mà muốn giống hệt ảnh, cần úp móng (130.000₫) hoặc Gel X (190.000₫).</li>
<li><b>Số móng có trang trí.</b> Ảnh có thể vẽ cả mười móng; bạn chỉ vẽ hai móng thì giá thấp hơn nhiều. Ngược lại, thêm đá, charm là cộng theo viên.</li>
<li><b>Dòng sơn.</b> Cùng hiệu ứng mắt mèo nhưng sơn cơ bản 170.000₫ và dòng Hàn cao cấp KISS NY 280.000₫. Kỹ thuật viên sẽ cho bạn xem hai bảng màu để so.</li>
</ul>
<p>Một mẹo nhỏ: khi gửi ảnh, nói luôn ngân sách bạn muốn. Kỹ thuật viên có thể gợi ý giữ phần chính của mẫu và lược bớt chi tiết để vừa ngân sách mà bộ nail vẫn ra đúng tinh thần ảnh.</p>

<h2>Cách đặt lịch với ảnh mẫu</h2>
<ol>
<li>Lưu ảnh mẫu bạn thích (từ bài này hoặc Instagram <a href="https://www.instagram.com/vessca.nail/">@vessca.nail</a>).</li>
<li>Gửi ảnh khi đặt lịch qua <a href="/#booking">form đặt lịch</a>, điện thoại hoặc tin nhắn. Ghi rõ có gel cũ hay không.</li>
<li>Tại tiệm, kỹ thuật viên xem móng và báo giá trước khi làm.</li>
</ol>
<p>Muốn hiểu vì sao một bộ có nhiều khoản, đọc bài <a href="/blog/gia-lam-nail-binh-thanh/">giá làm nail ở Bình Thạnh</a>.</p>''',
[('Mẫu nail ẩn hoa hồng rắc nhũ giá bao nhiêu?', 'Ước tính 230.000–260.000₫ cho bộ tương tự, gồm cắt da, sơn thạch, ẩn hoa khô và rắc nhũ.'),
 ('Mang ảnh mẫu tới tiệm có làm giống được không?', 'Được. Gửi ảnh khi đặt lịch; kỹ thuật viên xem móng thật và báo giá trước khi làm.'),
 ('Giá trong bài đã gồm cắt da chưa?', 'Đã gồm cắt da, chỉnh form tay 60.000₫. Chưa gồm phá gel cũ 30.000–60.000₫.'),
 ('Ảnh trong bài có phải ảnh thật của tiệm không?', 'Có. Tất cả là bộ nail VESSCA làm và tự chụp tại tiệm, đăng trên Instagram @vessca.nail.')]),
('5 Korean Nail Designs From Our December Book, With Price Breakdowns',
 'Five real sets done and photographed at VESSCA in December, each broken down by the menu so you know the range before booking.',
 '5 Korean Nail Designs With Prices | VESSCA',
 'Five real Korean-style sets done at VESSCA in December 2026: pressed rose, blue glitter, red Christmas, pixel and cat-eye, with price breakdowns.',
 ['Korean nail designs price', 'Korean nails Saigon', 'nail salon Binh Thanh'],
'''<p>All five sets were done and photographed in our salon. Each estimate includes cuticle care (60,000₫); add 30,000–60,000₫ if you have old gel.</p>
<ul><li><b>Pressed rose with glitter:</b> jelly gel + dried flower + glitter, about 230,000–260,000₫.</li>
<li><b>Soft blue glitter:</b> from 240,000₫ depending on stones.</li>
<li><b>Red Christmas:</b> plain gel, two colours and simple hand-painting, from 210,000₫.</li>
<li><b>Pixel:</b> from 220,000₫, more painted nails cost more.</li>
<li><b>Cat-eye that lasted two months:</b> 230,000₫, or 340,000₫ with KISS NY cat-eye. We still recommend a redo every 3–4 weeks.</li></ul>
<p>Send the photo when booking and your technician will quote after seeing your nails.</p>''',
[('Are these real salon photos?', 'Yes, all were done and photographed at VESSCA.'), ('Do prices include cuticle care?', 'Yes, 60,000₫; old gel removal is extra.'), ('Can you copy a photo?', 'Yes, send it when booking.')]),
('VESSCA 12월 한국 네일 디자인 5가지와 가격',
 'VESSCA가 12월에 매장에서 직접 시술하고 촬영한 다섯 가지 디자인을 메뉴 가격으로 나누어 계산했습니다.',
 '한국 네일 디자인 5가지와 가격 | VESSCA',
 'VESSCA 2026년 12월 실제 시술: 장미 압화, 블루 글리터, 레드 크리스마스, 픽셀, 자석 네일 가격 안내.',
 ['한국 네일 디자인 가격', '호치민 네일샵', '빈탄 네일'],
'''<p>모두 매장에서 직접 시술하고 촬영한 디자인입니다. 큐티클 케어 60,000₫ 포함, 기존 젤 제거는 별도(30,000–60,000₫)입니다.</p>
<ul><li>장미 압화 글리터: 약 230,000–260,000₫</li><li>블루 글리터: 240,000₫부터</li><li>레드 크리스마스: 210,000₫부터</li><li>픽셀: 220,000₫부터</li><li>두 달 유지된 자석 네일: 230,000₫, KISS NY 사용 시 340,000₫</li></ul>
<p>예약 시 사진을 보내 주시면 손톱 상태를 보고 견적을 안내해 드립니다.</p>''',
[('실제 매장 사진인가요?', '네, 모두 VESSCA에서 촬영했습니다.'), ('케어 포함인가요?', '네, 60,000₫ 포함입니다.'), ('사진 디자인 그대로 가능한가요?', '네, 예약 시 사진을 보내 주세요.')]),
('VESSCA 12 月 5 款韩式美甲及价格',
 'VESSCA 12 月在店内实拍的五款美甲,按菜单逐项计算,预约前就能心里有数。',
 '5 款韩式美甲及价格 | VESSCA',
 'VESSCA 2026 年 12 月实拍:藏花洒闪、蓝色闪粉、红色圣诞、像素、猫眼,逐项价格说明。',
 ['韩式美甲价格', '胡志明 美甲', '平盛郡 美甲店'],
'''<p>以下均为 VESSCA 店内实做实拍。估价含修甲皮 60,000₫,卸旧甲另计 30,000–60,000₫。</p>
<ul><li>藏花洒闪:约 230,000–260,000₫</li><li>蓝色闪粉:240,000₫ 起</li><li>红色圣诞:210,000₫ 起</li><li>像素:220,000₫ 起</li><li>保持两个月的猫眼:230,000₫,KISS NY 猫眼 340,000₫</li></ul>
<p>预约时发图片,技师看过指甲后报价。</p>''',
[('是店内实拍吗?', '是,全部在 VESSCA 拍摄。'), ('含修甲皮吗?', '含 60,000₫。'), ('能照图做吗?', '可以,预约时发图。')]))
anh_that(S, 'an-hoa-hong', AL)
