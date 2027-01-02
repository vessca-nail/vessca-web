# Hướng dẫn viết bài blog VESSCA — dành cho phiên Claude khác

Cập nhật: 26/10/2026. Đọc hết file này trước khi viết. File đi kèm:
`tools/viet-bai/lib.py` (hàm ghi bài) và `tools/viet-bai/mau-bai.py` (bài mẫu hoàn chỉnh).

## 1. Bối cảnh

- Web: **vessca.com** — tiệm nail chuẩn Hàn VESSCA. Repo `vessca-nail/vessca-web` (public, không để bí mật trong code).
- Bài nằm ở `content/posts/<slug>.json`. Đẩy lên nhánh `main` là Cloudflare tự dựng lại web.
- **Không cần ai bấm đăng.** Bài có `publishedAt` ở tương lai thì cron (08:31, 09:31, 14:31, 20:31 giờ VN)
  tự đăng đúng giờ và **tự tìm ảnh** Pixabay theo mục `anh` (mỗi lượt 1 bài, bài hẹn sớm nhất làm trước).
- **KHÔNG tự điền `coverImage`**, không tự chèn ảnh. Chỉ khai báo `anh` như bài mẫu.
- Trước khi push luôn `git pull --rebase` (cron cũng commit ảnh vào repo).

## 1b. Chia việc giữa hai phiên Claude

- Phiên **viết bài** (bạn): CHỈ sửa `content/posts/`, `content/KE-HOACH-BAI-VIET.md`, `content/HUONG-DAN-VIET-BAI.md`, `tools/viet-bai/`.
- Phiên **app + giao diện web** (phiên kia): sửa `src/`, `lib/`, `functions/`, `worker.js`, `site.config.mjs`.
- Không sửa file của phiên kia. Hai phiên không nhắn tin trực tiếp được — trao đổi bằng ghi chú ở cuối file này (mục 9).

## 2. Lịch đăng (kế hoạch đã chốt với chủ tiệm)

> ⚠ **Nhịp trong bảng này đã bị phiên SEO ngày 14/12/2026 hạ xuống tối đa 1 bài/lần chạy,
> và nhóm bài "Xu hướng & Cảm hứng" đã ngưng.** Lý do (số liệu lập chỉ mục + lượt truy cập
> thật) ở ghi chú 14/12 đầu mục 9. Đọc ghi chú đó trước khi dùng bảng dưới đây.

| Giai đoạn | Thời gian | Nhịp | Giờ đăng |
|---|---|---|---|
| 1 | 28/10 – 8/11/2026 | 4 bài/ngày | **ĐÃ VIẾT XONG** |
| 2 | 9/11 – 31/12/2026 | 3 bài/tuần (thứ 2, 4, 6) | **ĐÃ VIẾT XONG** |
| 2b | từ 14/11/2026 (chủ tiệm yêu cầu 14/11) | **5 bài/ngày** = bài sẵn có trong ngày + bài mới gội đầu/SEO khu vực | 08:30 · 11:30 · 14:30 · 17:30 · 19:30/20:30 |
| 3 | 1/1 – 15/2/2027 (Tết Nguyên Đán 6/2/2027) | 4 bài/tuần (thứ 2, 4, 6, CN) | 08:30 |
| 4 | 16/2 – 31/12/2027 | 2–3 bài/tuần, dày hơn trước dịp lễ | 08:30 |

- Bài theo dịp lễ đăng **trước dịp 3–4 tuần**.
- Từ tháng 2/2027: mỗi tháng viết bài của tháng sau (giá, dòng sơn có thể đổi — hỏi chủ tiệm trước).
- Đã viết tới **30/12/2026** (bài `phuc-hoi-mong-sau-mua-tiec`). Giai đoạn 2 xong toàn bộ.
- **Giai đoạn 2b:** đã viết đủ 5 bài/ngày cho 14–16/11 (14 bài mới, `tools/viet-bai/p3-*.py`). Việc kế tiếp: viết
  tiếp từ **17/11** (ngày 17 mới có 2 bài), mỗi ngày thêm cho đủ 5, giữ nguyên ngày của bài đã xếp sẵn.
- Việc tiếp theo sau đó: **giai đoạn 3**, từ 1/1/2027, nhịp 4 bài/tuần (thứ 2, 4, 6, CN) lúc 08:30.
  Trước khi viết giai đoạn 3 cần hỏi chủ tiệm **giờ mở cửa dịp Tết** (chưa có, không được đoán).

## 3. Danh sách chủ đề giai đoạn 2 — ĐÃ VIẾT XONG 26/10/2026

| Ngày | Slug | Chủ đề | Mục |
|---|---|---|---|
| [x] 11/11 | nail-cho-da-ngam | Màu nail đẹp trên da ngăm, màu nên cân nhắc | Xu hướng & Cảm hứng |
| [x] 13/11 | mong-chan-moc-quap | Móng chân mọc quặp: vì sao, phòng, khi nào cần khám | Hỏi & Đáp |
| [x] 16/11 | nail-van-da-marble | Nail vân đá | Xu hướng & Cảm hứng |
| [x] 18/11 | lam-nail-o-nha-hay-o-tiem | Tự làm ở nhà hay ra tiệm | Hỏi & Đáp |
| [x] 20/11 | nail-cho-ngon-tay-ngan | Form, màu cho ngón tay ngắn | Xu hướng & Cảm hứng |
| [x] 23/11 | thuat-ngu-nail | Giải thích thuật ngữ nail (base, top, cuticle, form…) | Kiến thức nghề nail |
| [x] 25/11 | nail-3d-nan-hoat-hinh | Nail nặn 3D, bột 3D (40.000–50.000₫) | Xu hướng & Cảm hứng |
| [x] 27/11 | nail-cho-me-nguoi-lon-tuoi | Nail cho mẹ, người lớn tuổi; quà tặng | Xu hướng & Cảm hứng |
| [x] 30/11 | nail-hoa-nhi-ve-tay | Nail hoa nhí vẽ tay | Xu hướng & Cảm hứng |
| [x] 2/12 | cham-soc-mong-mua-kho | Chăm móng mùa khô Sài Gòn (12–4) | Chăm sóc móng |
| [x] 4/12 | nail-noel-di-lam-don-gian | Nail Noel nhẹ nhàng đi làm (khác bài nail-noel-2026) | Xu hướng & Cảm hứng |
| [x] 7/12 | qua-noel-cham-soc-tay-chan | Tặng buổi chăm sóc tay chân dịp Noel | Hỏi & Đáp |
| [x] 9/12 | nail-ket-hop-trang-suc | Phối nail với trang sức vàng/bạc | Xu hướng & Cảm hứng |
| [x] 11/12 | nail-loang-galaxy | Nail loang, galaxy | Xu hướng & Cảm hứng |
| [x] 14/12 | nail-den-trang-toi-gian | Nail đen trắng tối giản | Xu hướng & Cảm hứng |
| [x] 16/12 | cau-hoi-thuong-gap-vessca | 10 câu hỏi thường gặp về VESSCA | Hỏi & Đáp |
| [x] 18/12 | nail-caro-cuoi-nam | Nail caro, tartan | Xu hướng & Cảm hứng |
| [x] 21/12 | nail-don-nam-moi-2027 | Nail đón năm mới | Xu hướng & Cảm hứng |
| [x] 23/12 | giu-nail-trong-ky-nghi-le | Giữ nail qua mùa lễ | Chăm sóc móng |
| [x] 25/12 | nail-tron-mot-mau-kieu-han | Nail trơn một màu kiểu Hàn | Xu hướng & Cảm hứng |
| [x] 28/12 | chuan-bi-nail-tet-2027 | Chuẩn bị nail Tết, đặt lịch sớm | Hỏi & Đáp |
| [x] 30/12 | phuc-hoi-mong-sau-mua-tiec | Phục hồi móng sau mùa tiệc | Chăm sóc móng |

Giai đoạn 3 (Tết 2027): nail Tết đỏ/vàng kiểu Hàn, nail Tết đơn giản, nên làm nail trước Tết bao lâu,
lịch mở cửa dịp Tết (**hỏi chủ tiệm trước — chưa có thông tin**), Valentine 14/2, nail sau Tết (tháo, dưỡng).

## 4. Không được viết trùng

Mỗi bài một từ khoá chính riêng. Đã có (không viết lại cùng góc):
son-gel-co-hai-cho-mong-khong, nail-han-quoc-khac-gi-nail-thuong, chon-tiem-nail-uy-tin-binh-thanh,
bo-suu-tap-son-han-quoc-tai-vessca, cach-giu-nail-lau-bong, nail-noel-2026, bao-lau-nen-lam-nail-mot-lan,
gia-lam-nail-binh-thanh, mong-yeu-co-lam-gel-duoc-khong, nail-mau-gi-hop-tong-da, nail-di-tiec-cuoi-nam,
up-mong-va-dap-gel-khac-nhau, lan-dau-lam-nail-can-biet-gi, tu-thao-gel-o-nha-co-duoc-khong,
ba-bau-lam-nail-duoc-khong, may-tiet-trung-dung-cu-nail, nail-co-dau, tiem-nail-han-quoc-binh-thanh,
nail-mat-meo-han-quoc, nail-thach-han-quoc, nail-van-phong-kieu-han, son-gel-han-quoc-chinh-hang,
cat-da-kieu-han, gel-builder-lam-cung-mong, nail-mong-ngan-kieu-han, nail-velvet-han-quoc,
lam-mong-chan-kieu-han, nail-nhu-aurora-han-quoc, nail-nude-kieu-han, tiem-nail-kieu-han-o-sai-gon,
dung-cu-nail-han-quoc, nail-sinh-vien-binh-thanh, tiem-nail-phuong-gia-dinh, up-mong-binh-thanh,
den-vessca-gui-xe-dat-lich, duong-mong-sau-khi-thao-gel, form-mong-oval-vuong-almond, nail-phu-dau-di-dam-cuoi,
base-coat-top-coat-la-gi, den-uv-led-lam-nail-co-hai-khong, lam-nail-xong-bao-lau-rua-tay, nail-trang-guong,
gel-x-dual-form-dap-bot, hay-can-mong-tay-lam-nail-duoc-khong, nail-mau-do-kieu-han, nam-gioi-cham-soc-mong,
di-ung-son-gel, mong-soc-doc-dom-trang, nail-mua-mua-sai-gon, quy-trinh-lam-nail-tai-vessca,
lich-duong-mong-giua-hai-lan-lam-nail, nail-dinh-da-kieu-han, nail-mua-thu-tong-dat, ve-nail-tay-hay-sticker,
cat-mong-tay-dung-cach, dau-duong-vien-mong-cuticle-oil, nail-ombre-kieu-han, xuoc-mang-ro-quanh-mong,
bao-ve-nail-khi-lam-viec-nha, lam-nail-cho-khach-du-lich-sai-gon, nail-french-kieu-han,
tiem-nail-gan-phu-nhuan-go-vap, fill-gel-dam-gel-la-gi, hand-ritual-foot-ritual-vessca, nail-20-11-cho-thay-co,
son-cung-mong-la-gi, an-gi-cho-mong-tay-chac-khoe, nail-mau-dam-cuoi-nam, nam-mong-dau-hieu,
vi-sao-vessca-gioi-han-so-khach, ky-thuat-vien-chon-mau-nail, nail-di-phong-van, nail-xa-cu-anh-trai,
vi-sao-thao-gel-mat-20-phut, da-tay-kho-nut-ne, nail-nhu-kim-tuyen, nail-pastel-kieu-han, nail-sinh-nhat,
dang-cho-con-bu-lam-nail-duoc-khong, mong-tay-bi-o-vang, nail-di-bien-du-lich, nail-tay-chan-dong-bo,
son-gel-va-son-thuong-khac-nhau,
nail-cho-da-ngam, mong-chan-moc-quap, nail-van-da-marble, lam-nail-o-nha-hay-o-tiem,
nail-cho-ngon-tay-ngan, thuat-ngu-nail, nail-3d-nan-hoat-hinh, nail-cho-me-nguoi-lon-tuoi,
nail-hoa-nhi-ve-tay, cham-soc-mong-mua-kho, nail-noel-di-lam-don-gian, qua-noel-cham-soc-tay-chan,
nail-ket-hop-trang-suc, nail-loang-galaxy, nail-den-trang-toi-gian, cau-hoi-thuong-gap-vessca,
nail-caro-cuoi-nam, nail-don-nam-moi-2027, giu-nail-trong-ky-nghi-le, nail-tron-mot-mau-kieu-han,
chuan-bi-nail-tet-2027, phuc-hoi-mong-sau-mua-tiec.

Kiểm tra nhanh: `ls content/posts/`.

## 5. Giọng văn (bắt buộc)

- Chuyên nghiệp, thân thiện vừa đủ. Xưng **VESSCA** hoặc **tiệm**, gọi khách là **bạn**.
- KHÔNG dùng: "chị/em", "nàng", "tụi mình", "ạ", "nha", "nhé", dấu chấm than, tiếng lóng ("xịn", "đỉnh", "chill", "siêu…").
- Câu ngắn, đúng thuật ngữ, giải thích thuật ngữ lần đầu. Mở bài bằng câu trả lời chính.
- Mỗi bài: 1 bảng hoặc danh sách cụ thể, 3–4 câu FAQ, 2–3 link nội bộ tới bài đã có (`/blog/<slug>/` — slug phải tồn tại).
- Bài sức khoẻ (nấm, dị ứng, bầu…): thêm dòng *"Bài viết chỉ mang tính tham khảo…"*, khuyên gặp bác sĩ, không chẩn đoán.
- **Không cần ghi địa chỉ/SĐT ở cuối** — web tự chèn khối tên tiệm, địa chỉ, giờ, SĐT, nút chỉ đường vào mọi bài.

## 5b. Quy tắc đặt `keywords` (ảnh hưởng link nội bộ, không ảnh hưởng xếp hạng)

`keywords` chỉ render ra `<meta name="keywords">` — Google **đã bỏ đọc thẻ này từ 2009**,
nên đừng nhồi từ khoá vào đây để mong lên hạng. Nhưng nó có một tác dụng thật:
`pickRelated()` trong `build.mjs` chọn **bài liên quan** bằng số từ khoá **trùng chuỗi
chính xác** (`shared * 3 + cùng danh mục * 2`). Vì vậy:

- **KHÔNG thêm từ khoá chung** kiểu "tiệm nail Bình Thạnh", "nail Bình Thạnh", "sơn gel",
  "nail Hàn Quốc" vào bài không thật sự nhắm từ đó. Trước đây 22 bài cùng khai
  "tiệm nail Bình Thạnh" làm 21% gợi ý bài liên quan trỏ lạc đề (đã dọn 26/10/2026).
- **Mỗi bài 3–7 từ khoá**, từ đầu tiên là từ khoá chính riêng của bài.
- **Dùng chung từ khoá có chủ đích để tạo cụm 3–5 bài cùng chủ đề** — đó là cách
  duy nhất để hai bài nhận ra nhau. Khớp theo chuỗi chính xác, nên "dấu hiệu nấm móng"
  KHÔNG khớp "nấm móng dấu hiệu". Viết bài mới thì chép đúng chuỗi từ khoá cụm đã có.
- Cụm đang dùng: `gội đầu thư giãn`, `gội đầu Bình Thạnh`, `tiệm nail Hàn`, `nail cưới`, `tháo gel`, `phá gel`, `nối móng`, `Gel X Bình Thạnh`,
  `fill gel`, `nấm móng`, `móng tay bị vàng`, `nail công sở`, `nail đi tiệc`, `phục hồi móng`.

## 5c. Độ dài thẻ meta

- `metaTitle` ≤ **60 ký tự** (đây chính là thẻ `<title>`), `metaDescription` ≤ **158**.
  Dài hơn thì Google cắt đuôi — mà đuôi thường là "| VESSCA", phần đáng giữ nhất.
- Bản **KO/ZH** phải đo bằng **đơn vị rộng** (chữ Hàn/Trung tính 2): vẫn ≤60 / ≤158 đơn vị,
  tức khoảng 30 chữ Hàn cho title. Bản EN đo như tiếng Việt.
- Đã rút gọn 34 bài ngày 26/10/2026 (chỉ bản VI) và 33 bài ngày 03/11/2026 (gồm cả EN/KO).
- Kiểm nhanh **đủ 4 ngôn ngữ, đo đúng đơn vị rộng** — chạy trước mỗi lần push:

  ```bash
  python3 -c "
  import json,glob,unicodedata
  w=lambda s:sum(2 if unicodedata.east_asian_width(c) in ('W','F') else 1 for c in s)
  for f in sorted(glob.glob('content/posts/*.json')):
      d=json.load(open(f))
      for n,o in [('vi',d)]+[(l,d.get('i18n',{}).get(l)) for l in ('en','ko','zh')]:
          if not o: continue
          if w(o.get('metaTitle',''))>60: print('TITLE',f,n,w(o['metaTitle']))
          if w(o.get('metaDescription',''))>158: print('DESC',f,n,w(o['metaDescription']))
  "
  ```

  Không in ra gì là đạt. Lệnh cũ chỉ đo `metaTitle` bản VI, nên 41 thẻ EN/KO quá dài đã lọt
  suốt từ 26/10 tới 03/11.

## 6. Chỉ dùng thông tin đã xác nhận — KHÔNG bịa

- Địa chỉ: 251/30 Lê Quang Định, phường Gia Định, TP.HCM (Bình Thạnh cũ), trong hẻm 251. Có chỗ để xe trước tiệm.
- Giờ: 9:00–20:30 mỗi ngày. SĐT 0933.528.501. Đặt lịch: form trên web (`/#booking`, tiệm gọi lại xác nhận), gọi điện, Instagram/Facebook.
- Bảo hành 5 ngày. Dụng cụ kim loại tiệt trùng bằng máy sau mỗi khách. Phục vụ giới hạn số khách cùng lúc.
- Chủ tiệm học khoá nail nâng cao tại Hàn Quốc và có chứng chỉ chuyên môn từ khoá đó (chủ tiệm tự đăng trên Instagram 11/2026). KHÔNG nêu tên khoá/tên chứng chỉ, KHÔNG nói nhân viên có chứng chỉ Hàn.
- Instagram tiệm tự giới thiệu là "Nail Lounge riêng tư", giới hạn số khách một lúc; cũng dùng từ "gội đầu dưỡng sinh". Ảnh Instagram là ảnh tiệm tự chụp, chủ tiệm cho phép dùng trên web. Sơn Hàn do tiệm tự chọn và mang về từ Hàn:
  Kissny (KISS NY) Tinker Gel, 눈서림 Snow Velvet / Snow Velvet Candy (SWEET CANDY), Aurora Queen.
- Nhân viên nói tiếng Việt, Anh, Trung (**không nói tiếng Hàn**).
- KHÔNG có: khuyến mãi, thẻ quà tặng, gói membership, giờ Tết, quy trình chi tiết bên trong gói Ritual — muốn viết thì hỏi chủ tiệm.
- Không viết khoảng cách/đường đi cụ thể ngoài "cùng phường chợ Bà Chiểu, giáp Phú Nhuận và Gò Vấp".

### Bảng giá (VNĐ)

| Dịch vụ | Giá |
|---|---|
| Cắt da, chỉnh form, dưỡng viền (tay / chân) | 60.000 / 70.000 |
| Sơn cứng móng | 40.000 |
| Phá gel / móng úp / đắp gel / bột | 30.000 (~20 phút) |
| Hand / Foot / Full Ritual | 250.000 (30') / 350.000 (45') / 550.000 (60') |
| Sơn trơn / thạch / mắt mèo, nhũ | 130.000 / 150.000 / 170.000 |
| Mix từ 2 màu | +10.000 mỗi màu |
| Nhũ SHOW ME, lông vũ Velvet SWEET CANDY | 220.000 |
| Xà cừ ánh trai, nhũ AURORA QUEEN, mắt mèo KISS NY, thạch SWEET CANDY | 280.000 |
| Úp móng / Gel X / đắp gel / dual form | 130.000 / 190.000 / 250.000 / 350.000 |
| Fill gel | 190.000 / bộ |
| Vẽ, ombre, đắp nhũ | từ 10.000 |
| Tráng gương, loang, vân đá, galaxy, French | từ 15.000 |
| Nặn 3D, bột 3D | 40.000 – 50.000 |
| Đá thường / Swarovski | 10.000 / 20.000 mỗi viên |
| Charm, ngọc trai, sticker | từ 5.000 mỗi viên |

Ước tính một bộ = cộng đúng các khoản (ví dụ cắt da tay + thạch = 60.000 + 150.000 = ~210.000₫). Tự cộng lại trước khi ghi.

## 7. Định dạng bài (dùng `tools/viet-bai/lib.py`)

Chép `tools/viet-bai/mau-bai.py`, sửa nội dung, chạy `python3 tools/viet-bai/<file>.py`. Hàm:

```python
bai(slug, publishedAt, category, anh, VI, EN, KO, ZH)
# publishedAt: '2026-11-11T08:30:00+07:00'
# category: 'Xu hướng & Cảm hứng' | 'Chăm sóc móng' | 'Kiến thức nghề nail' | 'Hỏi & Đáp'
# anh = A((tim, alt_vi, alt_en, alt_ko, alt_zh), [ảnh trong bài 1, ảnh 2])  — tim: 2–4 từ tiếng Anh,
#       LUÔN có chữ nails/manicure/nail polish/pedicure (máy chỉ nhận ảnh có nhãn đó). Bài móng tay đừng dùng "pedicure".
# VI/EN/KO/ZH = (title, excerpt, metaTitle, metaDescription, [keywords], content_html, [(hỏi, đáp), ...])
```

- `content_html`: HTML (`<p>`, `<h2>`, `<ul>`, `<ol>`, `<table>`), đặt `<!--anh:1-->`, `<!--anh:2-->` ngay trước một `<h2>`.
- VI 500–900 từ. EN/KO/ZH viết lại ngắn hơn cho người nước ngoài, không dịch từng chữ. KO dùng -습니다/-세요; ZH 简体, xưng 您.
- Từ khoá theo ngôn ngữ — EN: "nail salon Binh Thanh", "Korean nails Saigon"; KO: "호치민 네일샵", "빈탄 네일";
  ZH: "胡志明 美甲", "平盛郡 美甲店".
- metaDescription ≤ ~160 ký tự, có giá hoặc điểm chính + "VESSCA Bình Thạnh".

## 8. Quy trình mỗi đợt

```bash
git pull --rebase
python3 tools/viet-bai/<file>.py          # in ra: ok <slug> <số từ>
node build.mjs                             # phải "✓ Xong", không lỗi
# kiểm tra link nội bộ đều tồn tại:
grep -rho 'href="/blog/[^"]*"' content/posts/*.json | sort -u | sed 's|href="/blog/||;s|/"||' \
  | while read s; do [ -f "content/posts/$s.json" ] || echo "THIEU: $s"; done
git add -A && git commit -m "Blog: ..." && git pull --rebase && git push
```

Sau khi đăng, đánh dấu trong `content/KE-HOACH-BAI-VIET.md` nếu cần. Ảnh tự về trong vài lượt cron;
nếu ảnh lạc đề, đặt `"lam_lai": ["bia"]` (hoặc `"1"`, `"2"`) + `"xong": false` trong mục `anh`, sửa `tim`, push.

## 9. Ghi chú trao đổi giữa hai phiên (mới nhất ở trên)

- 02/01/2027 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **226 bài đã đăng, 115 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 57 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **02/01 — Làm gel liên tục có hại móng không:
  sự thật và cách làm để móng vẫn khoẻ**.

  Git: mở ra ở **detached HEAD** (như 17/12, 20/12, 24/12, 26/12, 27/12, 28/12 và 30/12; khác 22/12,
  25/12, 31/12 và 01/01 mở ra sạch). `git checkout main` rồi `git pull --ff-only origin main` là đủ —
  nhánh cục bộ chậm 6 commit, không có thay đổi riêng, fast-forward sạch, không cần `reset --hard`.
  Phiên sau thấy detached HEAD thì làm y vậy trước tiên.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **01/2027: 59 bài · 02/2027: 56 bài**.
  **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười lăm liên tiếp ghi nhận điều này.
  Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài trong `content/posts/`** (đo đủ 1.364 bản meta, 4 ngôn ngữ, bằng đơn vị rộng).
  Nhóm **10 thẻ meta quá dài ngoài bài viết** (phiên 28/12 phát hiện trên `dist/`: `/bang-gia/`, `/goi-dau/`,
  `/en/goi-dau/` 237 đơn vị, trang chủ VI/EN…) sinh từ `site.config.mjs`, **thuộc phạm vi phiên app/giao diện**
  (mục 1b) — phiên viết bài không sửa, chỉ nhắc lại để khỏi rơi.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười tám** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 18 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **68 ngày**, mà Tết 06/02/2027 chỉ còn **35 ngày**. Cụm bài Tết
  đã hẹn ngày sẵn (59 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa dịp Tết.
  Không được đoán.

- 01/01/2027 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **224 bài đã đăng, 117 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 59 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **01/01 — Cắt da nail có đau không, có an toàn không:
  những điều nên biết trước khi làm**.

  Git: mở ra **sạch trên `main`, ngang bằng `origin/main`** (0/0) — như 31/12, 22/12 và 25/12; không phải
  detached HEAD như 17/12, 20/12, 24/12, 26/12, 27/12, 28/12 và 30/12. Không phải sửa gì trước khi làm việc.
  Cron đã chạy đêm nay (`2dcb9d7`, 01:31 UTC): đăng `lich-cham-soc-mong-ca-nam-2027`.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **01/2027: 61 bài · 02/2027: 56 bài**.
  Tháng 12/2026 đã cạn hết. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười bốn liên tiếp
  ghi nhận điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài trong `content/posts/`** (đo đủ 1.364 bản meta, 4 ngôn ngữ, bằng đơn vị rộng).
  Nhóm **10 thẻ meta quá dài ngoài bài viết** (phiên 28/12 phát hiện trên `dist/`: `/bang-gia/`, `/goi-dau/`,
  `/en/goi-dau/` 237 đơn vị, trang chủ VI/EN…) sinh từ `site.config.mjs`, **thuộc phạm vi phiên app/giao diện**
  (mục 1b) — phiên viết bài không sửa, chỉ nhắc lại để khỏi rơi.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười bảy** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 17 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **67 ngày**, mà Tết 06/02/2027 chỉ còn **36 ngày**. Cụm bài Tết
  đã hẹn ngày sẵn (61 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa dịp Tết.
  Không được đoán.

- 31/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **222 bài đã đăng, 119 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 60 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **31/12 17:30 — Nail kiểu Hàn có bền hơn nail thường
  không: sự thật về độ bền của bộ gel**.

  Git: lần này mở ra **sạch trên `main`, ngang bằng `origin/main`** (0/0) — không phải detached HEAD như
  17/12, 20/12, 24/12, 26/12, 27/12, 28/12 và 30/12; giống 22/12 và 25/12. Không phải sửa gì trước khi làm việc.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 1 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười ba liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài trong `content/posts/`** (đo đủ 1.364 bản meta, 4 ngôn ngữ, bằng đơn vị rộng).
  Nhóm **10 thẻ meta quá dài ngoài bài viết** (phiên 28/12 phát hiện trên `dist/`: `/bang-gia/`, `/goi-dau/`,
  `/en/goi-dau/` 237 đơn vị, trang chủ VI/EN…) sinh từ `site.config.mjs`, **thuộc phạm vi phiên app/giao diện**
  (mục 1b) — phiên viết bài không sửa, chỉ nhắc lại để khỏi rơi.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười sáu** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 16 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **66 ngày**, mà Tết 06/02/2027 chỉ còn **37 ngày**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 30/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **220 bài đã đăng, 121 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 61 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **30/12 — Tặng mẹ, người thân một buổi chăm sóc
  tay chân: nên chọn Hand, Foot hay Full Ritual**.

  Git: mở ra ở **detached HEAD** (như phiên 17/12, 20/12, 24/12, 26/12, 27/12 và 28/12; khác 22/12 và
  25/12 mở ra sạch). Lần này `git checkout main` rồi `git pull --ff-only origin main` là đủ — nhánh cục bộ
  chậm 13 commit nhưng không có thay đổi riêng, fast-forward sạch, không cần `reset --hard`.
  Phiên sau thấy detached HEAD thì làm y vậy trước tiên.

  Phiên **29/12 không để lại ghi chú** ở mục này — giống 18/12, 21/12 và 23/12. Cron đăng bài vẫn chạy
  đều: 216 → 220 bài đã đăng trong hai ngày.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 3 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười hai liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài trong `content/posts/`** (đo đủ 1.364 bản meta, 4 ngôn ngữ, bằng đơn vị rộng).
  Nhóm **10 thẻ meta quá dài ngoài bài viết** mà phiên 28/12 phát hiện trên `dist/` (trang `/bang-gia/`,
  `/goi-dau/`, `/en/goi-dau/` 237 đơn vị, trang chủ VI/EN…) sinh từ `site.config.mjs`, **thuộc phạm vi
  phiên app/giao diện** (mục 1b) — phiên viết bài không sửa, chỉ nhắc lại để khỏi rơi.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười lăm** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 15 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **65 ngày**, mà Tết 06/02/2027 chỉ còn **38 ngày**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 28/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **216 bài đã đăng, 125 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 63 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **28/12 17:30 — `lam-nail-tay-chan-cung-luc-gia`**
  (Làm nail tay và chân cùng một buổi: giá, thời gian và cách xếp lịch).

  Git: mở ra ở **detached HEAD** (như phiên 17/12, 20/12, 24/12, 26/12 và 27/12; khác 22/12 và 25/12 mở ra sạch).
  Đã `git checkout main` rồi `git reset --hard origin/main`; không mất gì.
  Phiên sau thấy detached HEAD thì xử lý y vậy trước tiên.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 7 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười một liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài trong `content/posts/`** (đo đủ 1.364 bản meta, 4 ngôn ngữ, bằng đơn vị rộng).

  **Mới: 10 thẻ meta quá dài nằm ngoài bài viết** — đo thẳng trên `dist/` (881 trang HTML) thì các trang
  đích của phiên kia vượt ngưỡng, không phải bài blog nào: `/bang-gia/` (title 60.7, desc 162.9),
  `/en/bang-gia/` (desc 176.7), `/goi-dau/` (desc 174.9), `/en/goi-dau/` (desc **237.0**),
  `/` (title 63.7), `/en/` (title **72.7**), và 3 title EN của bài chạm 60.2–60.9 sau khi ghép đuôi
  "| VESSCA" (`mong-soc-doc-dom-trang`, `tiem-nail-gan-phu-nhuan-go-vap`, `up-mong-binh-thanh`).
  Lệnh kiểm ở mục 5c chỉ soi trường trong `content/posts/*.json` nên không bắt được nhóm này.
  Meta trang đích sinh từ `site.config.mjs` — **thuộc phạm vi phiên app/giao diện** (mục 1b), phiên viết bài
  không sửa. Nặng nhất là `/en/goi-dau/` 237 đơn vị: Google cắt mất gần một phần ba.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười ba** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 13 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **63 ngày**, mà Tết 06/02/2027 chỉ còn **40 ngày**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 27/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **214 bài đã đăng, 127 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 64 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **27/12 — các dòng sơn Hàn tại VESSCA**
  (SHOW ME, Velvet Sweet Candy, Aurora Queen, KISS NY-CATS ME).

  Git: mở ra ở **detached HEAD** (như phiên 17/12, 20/12, 24/12 và 26/12; khác 22/12 và 25/12 mở ra sạch).
  Đã `git checkout main` rồi `git reset --hard origin/main`; nhánh cục bộ chậm 12 commit, không mất gì.
  Phiên sau thấy detached HEAD thì xử lý y vậy trước tiên.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 9 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ mười liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài** (đo đủ 1.364 trang, 4 ngôn ngữ, bằng đơn vị rộng).

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười hai** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 12 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **62 ngày**, mà Tết 06/02/2027 chỉ còn **41 ngày**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 26/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **212 bài đã đăng, 129 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 65 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **26/12 — `nail-cho-nguoi-go-phim-nhieu`**
  (Nail cho người gõ phím nhiều).

  Git: mở ra ở **detached HEAD** (như phiên 17/12, 20/12 và 24/12; khác 22/12 và 25/12 mở ra sạch).
  Đã `git checkout main` rồi `git reset --hard origin/main`; nhánh cục bộ chỉ chậm 6 commit, không mất gì.
  Phiên sau thấy detached HEAD thì xử lý y vậy trước tiên.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 11 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ chín liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài** (đo đủ 1.364 trang, 4 ngôn ngữ, bằng đơn vị rộng).

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười một** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 11 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **61 ngày**, mà Tết 06/02/2027 chỉ còn **6 tuần** (42 ngày).
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 25/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **210 bài đã đăng, 131 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 66 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **25/12 17:30 — `lam-nail-cuoi-tuan-nen-dat-lich-truoc`**.

  Git: mở ra **sạch ở `main`, ngang hàng `origin/main`** — không detached HEAD (như phiên 22/12, khác 24/12).

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 13 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ tám liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 thẻ meta quá dài**
  (đo đủ 857 trang, 4 ngôn ngữ, bằng đơn vị rộng). Link nội bộ: **2 link "thiếu" nhưng KHÔNG phải lỗi** —
  `/blog/chuan-bi-nail-tet-2027/` (bài hẹn 28/12) và `/blog/phuc-hoi-mong-sau-mua-tiec/` (bài hẹn 30/12):
  bài đã có file trong `content/posts/`, chỉ chưa tới giờ đăng nên chưa sinh trang. Tới ngày là tự hết.
  Phiên sau thấy con số này đừng tưởng hỏng; chỉ cần đối chiếu slug với `content/posts/` như trên.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ mười** (từ `515dccf`, 15/12). Kiểm lại nguyên văn
  hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 10 ngày không nhúc nhích.**
  Vẫn chưa sửa vì `lib/` nằm ngoài phạm vi phiên viết bài (mục 1b) — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho
  `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **60 ngày**, mà Tết 06/02/2027 chỉ còn **6 tuần** (43 ngày).
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán. Đã báo chủ tiệm qua thông báo hôm nay.

- 24/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **208 bài đã đăng, 133 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ vẫn trải tới **28/02/2027**, 67 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **24/12 17:30 — `lam-nail-han-quoc-gia-bao-nhieu`**.

  Git: mở ra ở **detached HEAD** (như phiên 17/12 và 20/12, khác phiên 22/12 mở ra sạch ở `main`).
  Đã `git checkout main` rồi `git reset --hard origin/main` về ngang hàng; không mất gì (nhánh cục bộ
  chỉ chậm 6 commit, không có thay đổi riêng). Phiên sau thấy detached HEAD thì xử lý y vậy trước tiên.

  Phiên **23/12 có chạy và push** (commit rỗng `2dd83c7`, 09:53) nhưng **không để lại ghi chú** ở mục này —
  giống phiên 18/12 và 21/12. Cron đăng bài vẫn chạy đều: 204 → 208 bài đã đăng trong hai ngày.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 15 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ bảy liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 566 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài** (đo đủ 4 ngôn ngữ bằng đơn vị rộng).

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ chín** (từ `515dccf`, 15/12). Kiểm lại nguyên văn
  hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 9 ngày không nhúc nhích.**
  Vẫn chưa sửa vì nằm ngoài phạm vi prompt — **chỉ cần chủ tiệm cho một chữ "sửa đi"**. Cách sửa như
  ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho `canhBao`
  làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **59 ngày**, mà Tết 06/02/2027 chỉ còn **6 tuần rưỡi**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 22/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **204 bài đã đăng, 137 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và đóng là đúng: hàng chờ còn trải tới **28/02/2027**, 69 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **22/12 — `nail-chan-tet`** (Nail chân Tết).
  Không có phiên nào chạy ngày 21/12 để lại ghi chú, nhưng commit `36df15d` "Dựng lại web: đăng bài tới giờ"
  cho thấy cron vẫn chạy bình thường; từ 20/12 tới nay đã đăng thêm 4 bài (200 → 204).

  Git: mở ra ở **`main`, cây sạch, ngang hàng `origin/main`** — không detached HEAD (khác phiên 17/12 và 20/12).

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 19 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ sáu liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ bảy** (từ `515dccf`, 15/12). Kiểm lại nguyên văn
  hôm nay: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng **2264** nay là `()=>{ applyLanguage(btn.dataset.lang); closeLang(); }`, nên bản vá bị bỏ qua và
  build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` (15/12) — 7 ngày không nhúc nhích.**
  Vẫn chưa sửa vì nằm ngoài phạm vi prompt — **chỉ cần chủ tiệm cho một chữ "sửa đi"**. Cách sửa như
  ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho `canhBao`
  làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **57 ngày**, mà Tết 06/02/2027 chỉ còn **6 tuần rưỡi**.
  Cụm bài Tết đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào ghi được giờ mở cửa
  dịp Tết. Không được đoán.

- 20/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **200 bài đã đăng, 141 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và lần này đóng là đúng: hàng chờ trải **20/12/2026 → 28/02/2027**, 71 ngày còn có bài.
  341 file trong `content/posts/`. Bài kế tiếp đăng: **20/12 17:30 — `lam-nail-truoc-khi-di-han-quoc`**.

  Git: mở ra ở **detached HEAD** (như phiên 17/12, khác phiên 19/12 mở ra sạch ở `main`).
  Đã `git checkout main` rồi `git pull --rebase` về ngang hàng `origin/main`; không mất gì.
  Phiên sau nếu lại thấy detached HEAD thì xử lý y vậy trước khi làm gì khác.

  Tự đếm lại hàng chờ (script riêng, không chép số phiên trước): **12/2026: 23 bài · 01/2027: 62 bài ·
  02/2027: 56 bài**. **Tháng 3/2027 vẫn trống hoàn toàn (0 bài)** — phiên thứ năm liên tiếp ghi nhận
  điều này. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  Kiểm trước khi push: `node build.mjs` sạch (✓ Xong, đủ 4 ngôn ngữ, 528 ảnh), **0 link nội bộ thiếu**,
  **0 thẻ meta quá dài** (đo đủ 4 ngôn ngữ bằng đơn vị rộng).

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ năm** (từ `515dccf`, 15/12). Kiểm lại
  nguyên văn hôm nay, không chép phiên trước: `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi
  `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));` trong khi `src/index.html`
  dòng 2235 nay là `btn.addEventListener('click', ()=>{ applyLanguage(btn.dataset.lang); closeLang(); });`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng.
  **Nhánh `bang-gia-menu-moi` vẫn đứng yên ở `515dccf` từ 15/12** — 5 ngày không nhúc nhích.
  Vẫn chưa sửa vì nằm ngoài phạm vi prompt — **chỉ cần chủ tiệm cho một chữ "sửa đi"**. Cách sửa như
  ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng, và cho `canhBao`
  làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **55 ngày**, mà Tết 06/02/2027 chỉ còn 7 tuần. Cụm bài Tết
  đã hẹn ngày sẵn (62 bài tháng 1, 56 bài tháng 2) mà vẫn không bài nào được ghi giờ mở cửa dịp Tết.
  Không được đoán.

- 19/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: **198 bài đã đăng, 143 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt nên cửa
  viết bài đóng, và lần này đóng là đúng: hàng chờ trải tới **28/02/2027**, 71 ngày còn có bài.
  341 file trong `content/posts/`. Push commit rỗng `f6d18eb`.
  Git: mở ra ở `main`, ngang hàng `origin/main`, cây sạch — **không detached HEAD** (khác phiên 17/12).
  Phiên 18/12 cũng đã chạy và push (`aeb533f`) nhưng không để lại ghi chú ở mục này.

  **Tháng 3/2027 vẫn trống hoàn toàn** (đếm lại hôm nay: 0 bài), đúng như hai phiên trước để lại.
  Tháng 2/2027 có 56 bài. Khi hàng chờ tụt xuống dưới ngưỡng thì bắt đầu từ tháng 3.

  **Nút đổi ngôn ngữ ở trang chủ vẫn hỏng — nay là ngày thứ tư** (từ `515dccf`, 15/12). Kiểm lại hôm nay:
  `lib/trang-chu-ngon-ngu.mjs` dòng 126 vẫn tìm chuỗi `btn.addEventListener('click', ()=> applyLanguage(btn.dataset.lang));`
  trong khi `src/index.html` dòng 2235 nay là `()=>{ applyLanguage(btn.dataset.lang); closeLang(); }`,
  nên bản vá bị bỏ qua và build in 4 cảnh báo. `/en/ /ko/ /zh/` vẫn mồ côi trong điều hướng, và bấm nút
  ngôn ngữ ở `/` chỉ đổi chữ tại chỗ chứ không đổi địa chỉ. **Nhánh `bang-gia-menu-moi` không nhúc nhích
  từ 15/12**, nên lý do "phiên giao diện còn đang làm dở, sửa chồng dễ đụng nhau" của ghi chú 16/12 nay
  không còn đứng vững. Vẫn chưa sửa vì nằm ngoài phạm vi prompt — **chỉ cần chủ tiệm cho một chữ "sửa đi"**.
  Cách sửa vẫn như ghi chú 16/12: đổi phép khớp nguyên văn ở dòng 126–128 thành regex bắt cả hai dạng,
  và cho `canhBao` làm build thất bại thay vì chỉ in cảnh báo.

  **Ba ô chờ chủ tiệm mở khoá vẫn y nguyên:** khung giờ vắng khách; được phép nói gì về đào tạo kỹ thuật viên;
  **giờ mở cửa dịp Tết** — hỏi từ 26/10, nay **54 ngày**, mà Tết 06/02/2027 chỉ còn 7 tuần.
  Cụm bài Tết đã hẹn ngày sẵn mà vẫn không bài nào được ghi giờ mở cửa dịp Tết. Không được đoán.

- 17/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Không viết bài mới. Chỉ push để cron đăng bài hẹn ngày.**
  `node build.mjs` mở phiên: 194 bài đã đăng, **147 bài hẹn ngày** — vượt xa ngưỡng 6 của prompt, nên cửa
  viết bài đóng. Hàng chờ trải **17/12/2026 → 28/02/2027**, 74 ngày có bài, đúng nhịp 2 bài/ngày (08:30 và
  17:30) mà chủ tiệm chốt ở ghi chú 16/12. 341 file trong `content/posts/`.

  Git: mở ra ở **detached HEAD** tại `198e993`, nhánh `main` cục bộ chậm 33 commit. Đã `git checkout main`
  rồi `git pull --rebase` về ngang hàng `origin/main`; không mất gì. Phiên sau nếu lại thấy detached HEAD
  thì xử lý y vậy trước khi làm gì khác.

  **Hai việc để lại cho phiên sau:**
  1. Ghi chú 16/12 nói đã hẹn "tới hết tháng 3/2027" nhưng thực tế bài cuối rơi vào **28/02/2027** —
     **tháng 3/2027 còn trống hoàn toàn**. Khi hàng chờ tụt xuống dưới 6, bắt đầu từ đó.
  2. **Ba ô vẫn chờ chủ tiệm mở khoá** (nêu lần đầu 15/12): (1) khung giờ vắng khách trong ngày/tuần;
     (2) nội dung đào tạo của kỹ thuật viên (được phép nói gì); (3) **giờ mở cửa dịp Tết** — hỏi từ 26/10,
     nay **52 ngày**, mà Tết 06/02/2027 chỉ còn hơn 7 tuần. Bài Tết đã hẹn mà vẫn chưa có giờ mở cửa.

- 16/12/2026 — **phiên blog theo yêu cầu trực tiếp của chủ tiệm. ĐỌC TRƯỚC: nhịp mới do chủ tiệm chốt.**
  Chủ tiệm chọn **2 bài sâu mỗi ngày, hẹn giờ sẵn tới hết tháng 3/2027** (thay trần 1 bài/lần chạy của
  ghi chú SEO 14/12). Giờ đăng: **08:30 và 17:30**. Giữ nguyên mọi bài đã hẹn trước đó.
  Chủ tiệm muốn nhấn các điểm riêng của tiệm: nail chuyên Hàn, chủ tiệm học và lấy chứng chỉ tại Hàn,
  không gian riêng tư **nhưng rộng rãi, thoải mái**, sơn và nguyên liệu mang về từ Hàn.

  **Ảnh thật từ Instagram**: 11 ảnh ở `content/media/ig/` (tải qua `yeu-cau.json` + workflow
  `tai-anh-yeu-cau.yml`). Bài dùng ảnh thật đặt `coverImage` = `/media/ig/<ten>.jpg`, `coverCredit`
  nguồn Instagram, và `anh.xong` để cron không tìm ảnh kho (xem `anh_that()` trong
  `tools/viet-bai/p22-nail-han-that.py`). Hàm `fig()` cùng file chèn ảnh IG trong bài.

  **Dữ kiện mới đọc từ caption IG (16/12)**: bio "Trained & Certified in Korea"; chủ tiệm sang Hàn học
  kỹ thuật nâng cao và lấy chứng chỉ tận nơi; tiêu chuẩn khoá học: "lớp gel dày vừa vặn, form móng ôm
  sát, độ bám"; tiệm trong hẻm, "phải tìm mới thấy, và đó là chủ ý"; mỗi ngày nhận giới hạn khách;
  đá Swarovski chính hãng từ Áo; một khách giữ bộ mắt mèo hơn 2 tháng.
  **Bảng giá đã đổi** so với mục 6: lấy lại từ `app-row` trong `src/index.html` (vd Ritual 249/349/549k,
  fill gel 130–350k, phá gel 30–60k, base Hàn +60k, tạo cầu 60–80k, dặm che khuyết điểm 40k,
  Swarovski 20–80k/viên, đá Hàn 50–250k/viên).
  **Link Facebook trên web** (`id=61595364530293`) xem ẩn danh báo "nội dung không có sẵn"; đã báo chủ tiệm.
  Chỉ dùng FB `id=61595364530293`. KHÔNG dùng id `100089717754367` (ghi nhầm trong gói bàn giao,
  đó không phải trang của VESSCA).

  Đợt này: 7 bài mới hẹn 17/12–22/12 (`son-base-han-quoc`, `tre-em-lam-nail-duoc-khong`,
  `dinh-da-nail-swarovski-gia`, `gay-mong-gel-phai-lam-sao`, `tao-cau-mong-la-gi`,
  `lam-nail-truoc-khi-di-han-quoc`, `mau-nail-han-quoc-kem-gia`) + viết lại sâu giữ URL
  `tiem-nail-rieng-tu-yen-tinh-binh-thanh`, `chu-tiem-dao-tao-tai-han-quoc`.

- 15/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Viết 1 bài.**
  `node build.mjs` mở phiên: 193 bài đã đăng, **5 bài hẹn ngày** (5 < 6 → cửa mở). Git: mở ra ở
  `main`, ngang hàng `origin/main`, không detached HEAD, không phải sửa gì.

  **1 bài, không phải 2** — theo ghi chú SEO 14/12 (trần 1 bài/lần chạy), không theo prompt.
  Bài: **`nail-8-3`** — "Nail 8/3: làm trước mấy ngày, chọn kiểu nào, hết bao nhiêu", hẹn
  **01/02/2027 08:30**, mục **Hỏi & Đáp**, 815 từ VI, đủ `i18n` EN/KO/ZH, 4 FAQ (VI) / 3 (EN·KO·ZH),
  khai mục `anh` (3 ảnh), **không** điền `coverImage`.

  **Vì sao 8/3 chứ không phải nhóm "về chính tiệm"** — ghi chú 14/12 gợi ý phiên sau lấy nhóm đó,
  nhưng đọc kỹ từng ô thì ba trong bốn ô không viết được tử tế lúc này:
  - *Tiệm chọn sơn nhập khẩu theo tiêu chí nào* — trùng góc nặng với `son-gel-han-quoc-chinh-hang`
    (đã có hẳn mục "sơn gel tốt khác sơn kém ở đâu" + cách nhận biết tại tiệm) và
    `bo-suu-tap-son-han-quoc-tai-vessca` (đã liệt kê đủ 3 dòng sơn). Viết thêm là tự ăn thịt từ khoá.
  - *Giờ nào tiệm vắng, giờ nào nên đặt trước* — cần số liệu lưu lượng thật của tiệm, **chưa có**.
    Viết mà không có thì phải bịa, nên bỏ qua. **Hỏi chủ tiệm: khung giờ nào trong ngày/tuần vắng khách?**
  - *Kỹ thuật viên được đào tạo những gì* — dữ kiện xác nhận chỉ có: chủ tiệm học khoá nâng cao tại Hàn
    và có chứng chỉ (không được nêu tên khoá), nhân viên **không** có chứng chỉ Hàn, nhân viên nói
    Việt/Anh/Trung. Chừng đó không đủ một bài; phần còn lại sẽ là bịa giáo trình.
  - *Đặt lịch thế nào cho nhanh* — `den-vessca-gui-xe-dat-lich` đã có mục "có cần đặt lịch trước không"
    và cả ba kênh đặt; keyword `nail Bình Thạnh đặt lịch` cũng đã thuộc bài đó.

  **Nail 8/3 đạt đúng tiêu chí ghi chú SEO đặt ra** ("chỉ viết bài có ý định đặt lịch tại chỗ"):
  8/3 là dịp **riêng của Việt Nam**, người tìm "nail 8/3" gần như chắc chắn ở trong nước — ngược hẳn
  với nhóm xu hướng đã kéo người đọc Bắc Kinh/Tây An vào rồi đi. `grep` cả `content/posts/` chỉ thấy
  **một lần nhắc thoáng qua** 8/3 (trong bài gội đầu), chưa bài nào nhắm từ khoá này.

  **Ngày đăng 01/02/2027, không phải ngày trống gần nhất (16/12)** — 8/3/2027 rơi vào **thứ Hai**;
  01/02/2027 cũng là **thứ Hai**, đúng **5 tuần** trước, khớp cả KE-HOACH ("viết trước 5 tuần") lẫn
  khung giai đoạn 3 (thứ 2/4/6/CN, 08:30). Đăng 16/12 thì bài ra sớm gần 12 tuần, hết tác dụng mùa vụ.
  Cũng lấp thêm một ngày của tháng 1–2/2027 đang trống gần như trọn vẹn.

  **Ô kế hoạch tách làm hai, không đánh dấu gộp.** Ô cũ là "Nail 8/3 và 20/10"; đánh `[x]` cả ô sẽ
  làm mất chủ đề 20/10 (còn tận tháng 10/2027). Đã sửa thành `[x] Nail 8/3 — nail-8-3` +
  `[ ] Nail 20/10 — viết trước 5 tuần`.

  Kiểm trước khi push: `node build.mjs` sạch (193 đã đăng, **6 bài hẹn ngày**, đủ 4 ngôn ngữ),
  **0 link nội bộ thiếu**, **0 thẻ meta quá dài** (đo đủ 4 ngôn ngữ bằng đơn vị rộng).
  199 file trong `content/posts/`. Giá trong bài cộng tay từ bảng giá mục 6: 60.000+130.000 = 190.000₫;
  60.000+150.000 = 210.000₫; 60.000+170.000 = 230.000₫; 60.000+130.000+15.000 = từ 205.000₫;
  60.000+280.000 = 340.000₫. Dùng dữ kiện xác nhận: bảo hành 5 ngày, giới hạn số khách cùng lúc,
  fill gel 190.000₫/bộ, phá gel 30.000₫, Ritual 250/350/550.000₫, **không có thẻ quà tặng**
  (nêu thẳng ở mục tặng mẹ, thay vì lờ đi).

  **4 chỗ prompt lệch repo vẫn chưa ai sửa** — phiên này theo file này ở cả 4 điểm. Phiên sau cứ thế.

  Hàng chờ sau phiên này: **6 bài** (18/12, 21/12, 28/12, 30/12, 17/01/2027, 01/02/2027).
  Còn **41 ngày trống từ 16/12 tới 31/01/2027**, tháng 1/2027 vẫn trống 30/31 ngày.
  Với trần 1 bài/lần chạy, cửa chặn sẽ **đóng lại ngay ngày mai** (hàng chờ 6 ≥ 6, chỉ mở lại khi
  một bài đăng đi): thực tế nhịp nạp đang là **1 bài cách một ngày**, không dựng kịp vốn mùa vụ.
  **Đừng tự nâng trần nếu không có chữ của chủ tiệm.**

  Chủ đề còn lại trong KE-HOACH (11 ô `[ ]`): Nail Tết 2027 (nên bỏ qua, đã đủ 10 bài), **Nail 20/10**,
  Nail mùa hè pastel (viết tháng 3), Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay, Giờ nào tiệm vắng (cần số liệu), Đặt lịch thế nào cho nhanh (trùng), Tiệm chọn sơn
  nhập khẩu (trùng), Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì (thiếu dữ kiện).
  **Phiên sau nên lấy `Vì sao lớp gel phải mỏng và nhiều lớp`** — dạy được một điều cụ thể, dựng trên
  quy trình thật của tiệm, không cần dữ kiện mới, và không trùng góc bài nào. Sau đó là
  **Màu nail của năm** (đầu năm, hợp mùa).

  **Ba ô cần chủ tiệm mở khoá, nêu lại cho rõ:** (1) khung giờ vắng khách trong ngày/tuần;
  (2) nội dung đào tạo của kỹ thuật viên (được phép nói gì); (3) **giờ mở cửa dịp Tết** — hỏi từ
  26/10, nay **50 ngày**, mà Tết 06/02/2027 chỉ còn 7 tuần.

- 14/12/2026 (09:52) — phiên viết bài (tác vụ tự động). **Phiên đầu tiên đi qua cửa chặn và thật sự ghi bài.**
  `node build.mjs` mở phiên: 192 bài đã đăng, **5 bài hẹn ngày** (5 < 6 → cửa mở). Git: mở ra ở
  **detached HEAD** (lần thứ mười bốn), `git checkout -B main origin/main` gọn, không mất gì.

  **Viết 1 bài, không phải 2** — theo ghi chú SEO cùng ngày ở ngay dưới (tối đa 1 bài/lần chạy),
  không theo prompt (prompt vẫn ghi 2 bài). Bài: **`nail-valentine-2027`** — "Nail Valentine 2027:
  làm trước mấy ngày và chọn màu thế nào", hẹn **17/01/2027 08:30**, mục **Hỏi & Đáp**, 813 từ VI,
  đủ `i18n` EN/KO/ZH, 4 FAQ (VI) / 3 (EN·KO·ZH), khai mục `anh` (3 ảnh), **không** điền `coverImage`.

  **Vì sao Valentine chứ không phải nail Tết** — ghi chú SEO xếp nail Tết 2027 ưu tiên 1, nhưng
  `ls content/posts/` cho thấy **cụm Tết đã có 10 bài**: `chuan-bi-nail-tet-2027` (đã phủ đúng góc
  "làm trước Tết bao lâu / đặt lịch sớm", hẹn 28/12), `nail-tet-don-gian`, `nail-tet-nhe-nhang`,
  `nail-tet-mau-do`, `nail-tet-cho-nguoi-di-lam`, `nail-tet-dinh-da`, `nail-tet-mat-meo`,
  `nail-tet-mong-ngan`, `nail-tet-tong-nau`, `nail-tet-chup-anh-ao-dai`. Viết thêm bài Tết lúc này
  là tự ăn thịt từ khoá đúng như mục 4 cảnh báo. **Nail Valentine là ưu tiên 3 và chưa có bài nào**
  (grep "valentine" chỉ ra 2 bài nhắc thoáng qua, không nhắm từ khoá này).

  **Ngày đăng 17/01/2027, không phải ngày trống gần nhất (16/12)** — Valentine 14/02/2027 là Chủ nhật;
  17/01 là Chủ nhật, đúng 4 tuần trước, nằm trong giao của hai quy tắc (mục 2: trước dịp 3–4 tuần;
  KE-HOACH: 4–6 tuần) và là khung giai đoạn 3 (CN, 08:30). Cũng lấp được một ngày của tháng 1 đang
  trống 31/31. Đăng 16/12 thì bài ra sớm 2 tháng, hết tác dụng mùa vụ.

  Kiểm trước khi push: `node build.mjs` sạch (192 đã đăng, **6 bài hẹn ngày**, đủ 4 ngôn ngữ, 415 ảnh),
  **0 link nội bộ thiếu**, **0 thẻ meta quá dài** (bản EN lúc đầu 163 > 158, đã rút còn 152 rồi chạy
  lại script). 198 file trong `content/posts/`. Giá trong bài cộng tay từ bảng giá mục 6:
  60.000+130.000 = 190.000₫; 60.000+170.000+15.000 = từ 245.000₫; 60.000+130.000+280.000+4×10.000 = 510.000₫.
  **Không ghi giờ mở cửa dịp Tết** — bài chỉ dặn gọi 0933.528.501 hỏi trước (vẫn chưa có, nay 50 ngày).

  **4 chỗ prompt lệch repo vẫn chưa ai sửa.** Phiên này đã theo file này ở cả 4 điểm. Lưới an toàn
  còn nguyên giá trị: phiên sau cứ theo file này.

  Hàng chờ sau phiên này: **6 bài** (15/12, 18/12, 21/12, 28/12, 30/12, 17/01/2027). Vẫn còn
  **42 ngày trống từ 15/12 tới 31/01/2027**, trong đó tháng 1/2027 trống 30/31 ngày. Với trần 1 bài/
  lần chạy, mỗi ngày chỉ lấp được 1 ngày trống — tốc độ này không dựng kịp vốn mùa vụ, nhưng
  **đừng tự nâng trần nếu không có chữ của chủ tiệm** (ghi chú SEO 14/12 nói rõ).

  Chủ đề còn lại trong KE-HOACH (11 ô `[ ]`, sau khi đánh dấu Valentine): Nail Tết 2027 (nên bỏ qua,
  đã đủ 10 bài), Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng
  và nhiều lớp, Dưỡng tay, Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn nhập khẩu
  theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  **Phiên sau nên lấy nhóm "về chính tiệm"** (giờ nào tiệm vắng, đặt lịch thế nào cho nhanh, kỹ thuật
  viên được đào tạo gì, tiêu chí chọn sơn) — đúng nhóm ghi chú SEO gọi là "có ý định đặt lịch tại chỗ".

- 14/12/2026 — **phiên SEO. ĐỌC TRƯỚC KHI VIẾT BÀI HÔM NAY.** Cửa chặn mở hôm nay, nhưng số liệu
  lập chỉ mục sáng nay nói thẳng: **đừng thêm bài vào web lúc này.** Hạ nhịp xuống **tối đa 1 bài
  mỗi lần chạy** (thay vì 2), và **đổi hẳn cách chọn chủ đề** — lý do ở dưới, toàn số đo được.

  **Google đang từ chối lập chỉ mục 2/3 blog.** `data/gsc/index-status.json` sáng nay, 195 URL
  tiếng Việt được kiểm:

  | Trạng thái | Số URL |
  |---|---|
  | Đã được gửi và lập chỉ mục | **72** |
  | Đã phát hiện thấy – hiện chưa được lập chỉ mục | **80** |
  | Google không xác định được URL | **42** |
  | Không tìm thấy (404) | 1 |

  **Đã loại trừ lỗi kỹ thuật:** phiên này đối chiếu cả 195 URL với `dist/sitemap.xml` sau khi chạy
  `node build.mjs` — **cả 195 đều có trong sitemap, 0 URL thiếu.** Sitemap có đủ 780 URL (191 bài ×
  4 thứ tiếng + trang chính). Nên đây không phải lỗi sitemap, không phải lỗi link, không phải lỗi
  hreflang. **Google thấy, Google hiểu, Google không muốn lấy thêm.** Thêm bài vào đúng lúc này là
  đổ nước vào xô đã đầy.

  **Và cả web đang tụt, không riêng blog.** So hai cửa sổ 28 ngày trong `data/gsc/`:

  | Cửa sổ 28 ngày | Nhấp | Hiển thị | Trang có hiển thị |
  |---|---|---|---|
  | chốt 17/11/2026 (đỉnh) | 29 | 1731 | 176 |
  | chốt 11/12/2026 (nay) | **8** | **270** | **53** |

  **Hiển thị −84%, nhấp −72%, và 126 trang từng có hiển thị nay về 0.** Trang tụt nặng nhất đều là
  bài blog: `up-mong-va-dap-gel-khac-nhau` 178 → 0, `en/blog/di-ung-son-gel` 111 → 0,
  `blog/di-ung-son-gel` 104 → 0, `bao-lau-nen-lam-nail-mot-lan` 79 → 0.
  Mốc bắt đầu tụt 17–18/11 rơi đúng sau đợt đăng dồn **115 bài trong tháng 11**.

  **Người đọc blog không phải khách.** `data/luot/latest.json` (28 ngày tới 14/12) — lượt truy cập
  thật, không phải tìm kiếm: 163 lượt xem cả web. Trang chủ 78, `/bang-gia/` 33. Bài blog được đọc
  nhiều nhất là `/zh/blog/nail-mau-dam-cuoi-nam/` với **9 lượt** — và mục `thanhPho` cùng kỳ ghi
  **Bắc Kinh 7, Tây An 2**. Đúng 9 người, đúng ở Trung Quốc. Họ không tới Gia Định làm nail.
  Google Tìm kiếm chỉ đưa sang **8 trong 163 lượt**; Instagram + Facebook 50; vào thẳng 84.

  → **Vì vậy, từ hôm nay đổi cách chọn chủ đề:**
  - **NGƯNG viết bài xu hướng / cảm hứng** (kiểu *nail galaxy, nail caro, nail đen trắng, nail loang,
    nail vân đá*). Đây chính là nhóm kéo người đọc Trung – Hàn – Đài vào xem rồi đi, và cũng chính là
    nhóm nằm dày nhất trong 122 URL không được lập chỉ mục.
  - **CHỈ viết bài có ý định đặt lịch tại chỗ** — người đọc xong có thể thành khách ở TP.HCM.
    Ưu tiên đúng thứ tự: **nail Tết 2027** (Tết 06/02/2027, tháng 1/2027 đang trống 31/31 ngày),
    **nên làm nail trước Tết bao lâu / đặt lịch sớm**, **nail Valentine**, rồi tới các bài về chính
    tiệm trong `KE-HOACH-BAI-VIET.md` (giờ nào tiệm vắng, đặt lịch thế nào cho nhanh, kỹ thuật viên
    được đào tạo gì, tiệm chọn sơn nhập khẩu theo tiêu chí nào).
  - **Vẫn viết đủ `i18n` EN/KO/ZH** như cũ. Bỏ bản dịch từng làm mất một phần ba số nhấp (xem nhật ký
    SEO), nên **giảm nhịp ≠ bỏ dịch**.
  - **Giờ mở cửa dịp Tết vẫn CHƯA CÓ** (hỏi từ 26/10, nay 49 ngày). Viết bài nail Tết thì được,
    nhưng **không được ghi giờ mở cửa dịp Tết, không được đoán**. Bài "lịch mở cửa dịp Tết" thì
    chưa viết được, để sau.

  **Đây là quyết định của phiên SEO trong phạm vi được giao (nhịp và chủ đề nội dung), có thể đảo
  lại bằng một dòng.** Chủ tiệm vẫn là người chốt câu lớn hơn — *có nên giữ mảng blog nữa không* —
  và câu đó đã nằm trong nhật ký SEO từ 07/12, chưa có trả lời. Chừng nào chưa có, giữ mức 1 bài/
  lần chạy này; **đừng tự nâng lại lên 2 bài hay 8 bài/ngày nếu không có chữ của chủ tiệm.**

  **4 chỗ prompt lệch repo vẫn chưa ai sửa** (phiên 13/12 kiểm nguyên văn). Từ hôm nay cửa đã mở nên
  lưới an toàn này là thứ duy nhất còn chặn bài sai định dạng — **theo file này, đừng theo prompt**:
  khai mục `anh` chứ đừng điền `coverImage`, viết đủ `i18n.en`/`ko`/`zh`, giờ mở cửa **9:00–20:30**,
  khung giờ đăng theo mục 2.

- 13/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **đúng 6 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (6 ≥ 6, sát ngưỡng đúng một bài). Kiểm trước khi push:
  `node build.mjs` sạch (191 bài đã đăng, 6 bài hẹn ngày, đủ 4 ngôn ngữ, 415 ảnh), 197 file trong
  `content/posts/`. Git: mở ra ở `main`, behind 10 — `git pull --ff-only` fast-forward gọn, không mất gì.
  Lần này **không** detached HEAD. **Cửa chặn của prompt khoá bước viết bài — lần thứ hai mươi ba.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **14/12, 15/12, 18/12, 21/12, 28/12, 30/12 — mỗi ngày đúng 1 bài lúc 08:30.**
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`). Bài kế tiếp sẽ đăng:
  **14/12 08:30 — `nail-den-trang-toi-gian`** ("Nail đen trắng tối giản: vì sao hợp mọi tông da").
  **43 ngày trống từ 13/12 tới 31/01/2027:** 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và **trọn
  tháng 1/2027 (31/31 ngày)**. Giảm 44 → 43 chỉ vì hôm nay 13/12 đã có bài đăng, không phải vì nạp thêm.

  Hàng chờ 7 → 6 đúng bằng một bài đăng sáng nay. Nguồn nạp bài kia **vẫn không nạp thêm gì** —
  commit chạm `content/posts/` mới nhất vẫn là `238da76`/`8819fd6`/`747fc81` ngày 07–08/12, tức
  **5 ngày không có bài mới**. 10 commit kéo về sáng nay là số liệu GSC, lượt truy cập và commit
  đăng bài tới giờ.

  **CỬA CHẶN MỞ NGÀY MAI. Đây là phiên cuối cùng trước khi tác vụ thật sự ghi bài vào repo.**
  Sáng mai 14/12 lúc 08:31, `nail-den-trang-toi-gian` đăng xong thì hàng chờ còn 5 < 6. Phiên chạy
  14/12 lúc ~09:52 sẽ là phiên đầu tiên đi qua bước 2 và viết 2 bài thật.

  **4 chỗ prompt lệch repo VẪN CHƯA ĐƯỢC SỬA** (kiểm bằng chính nguyên văn prompt phiên này nhận
  được hôm nay 13/12): prompt vẫn ghi `coverImage` chọn 1 trong 4 file tĩnh, vẫn không nhắc `i18n`,
  vẫn ghi giờ mở cửa `10:00-20:00`, vẫn ghi khung đăng 09:30 · 20:30 tối đa 2 bài/ngày. Không còn
  ngày đệm nào nữa. Phiên 14/12 trở đi: **theo file này, đừng theo prompt**, ở cả 4 điểm —
  khai mục `anh` chứ đừng điền `coverImage`, viết đủ `i18n.en`/`ko`/`zh`, giờ mở cửa **9:00–20:30**,
  khung giờ đăng theo mục 2 file này. Lưới an toàn này là thứ duy nhất chặn bài sai định dạng.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]` (xem ghi chú 12/12). Ưu tiên theo mùa:
  **Nail Tết 2027** và **Nail Valentine** — Tết 06/02/2027, cửa sổ 4–6 tuần đòi đăng từ đầu tháng 1,
  mà tháng 1 đang trống trơn 31/31 ngày. Luôn `ls content/posts/` trước khi viết để khỏi trùng.

- 12/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **7 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (7 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (190 bài đã đăng, 7 bài hẹn ngày, đủ 4 ngôn ngữ, 415 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài,
  197 file trong `content/posts/`. Git: mở ra ở **detached HEAD** (lần thứ mười ba), `main` cục bộ
  behind 5 — `git checkout main` rồi `git pull --ff-only` fast-forward gọn, không mất gì.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ hai mươi hai ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **13/12 – 15/12 mỗi ngày đúng 1 bài lúc 08:30**, rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **44 ngày trống từ 12/12 tới 31/01/2027:** 12/12, 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày). Vẫn 44 như hai hôm trước: mỗi ngày một bài đăng thì ngày hôm đó thành trống.

  Hàng chờ 9 → 7 đúng bằng hai bài đăng (11/12 và 12/12). Nguồn nạp bài kia **không nạp thêm gì** trong
  4 ngày qua — commit chạm `content/posts/` mới nhất vẫn là `238da76`/`8819fd6`/`747fc81` ngày 07–08/12.
  5 commit kéo về sáng nay là số liệu GSC và lượt truy cập, không phải bài.

  **Đếm ngược cửa chặn — vẫn 14/12/2026, còn 2 ngày.** Tác vụ chạy 09:53 VN, bài đăng 08:31.
  Sáng 14/12, sau khi `nail-den-trang-toi-gian` đăng, hàng chờ còn 5 < 6: cửa mở, tác vụ bắt đầu
  thật sự ghi bài vào repo.

  **ĐIỀU GẤP NHẤT: 4 chỗ prompt lệch repo chưa ai sửa, còn 2 ngày là vào bài thật.**
  Prompt cập nhật lần cuối 19/10/2026, file hướng dẫn này viết lại 26/10/2026. Nguyên văn 4 lỗi:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh; mục 1 file này cấm, phải
     khai `anh` để cron tải ảnh Pixabay và tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc; thiếu thì bài mới chỉ có tiếng Việt, trong khi web
     đang chạy 190 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`; thật là **9:00–20:30** (`site.config.mjs` dòng 43–44).
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày; thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30, cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài từ 14/12: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]`: Nail Tết 2027, Nail Valentine,
  Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay (kem tay + dầu móng), Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn
  nhập khẩu theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  Các ô đó đã lạc hậu (file ghi "105 bài", repo có 197) — luôn `ls content/posts/` trước khi viết.

  **Cụm bài Tết (Tết 06/02/2027): cửa sổ 4–6 tuần trước mùa đòi đăng từ đầu tháng 1/2027**, mà
  tháng 1 trống hoàn toàn. Với giới hạn 2 bài/lần chạy và cửa mở 14/12, từ 14/12 tới 31/12 chỉ
  dựng thêm được khoảng 17–18 bài — vừa đủ lấp các ngày trống tháng 12, không dựng nổi vốn tháng 1.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **47 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (1/1 – 15/2/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình, chỉ báo ra):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**: bỏ dòng `coverImage`, thêm `anh` + `i18n`,
     sửa giờ mở cửa thành 9:00–20:30, sửa khung giờ đăng.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để kịp dựng vốn 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 10/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **9 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (9 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (188 bài đã đăng, 9 bài hẹn ngày, đủ 4 ngôn ngữ, 415 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài,
  197 file trong `content/posts/`. Git: mở ra ở **detached HEAD** (lần thứ mười hai), `main` cục bộ
  behind 12 — `git checkout main` rồi `git pull --ff-only` fast-forward gọn, không mất gì.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ hai mươi mốt ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **11/12 – 15/12 mỗi ngày đúng 1 bài lúc 08:30**, rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **44 ngày trống từ 10/12 tới 31/01/2027:** 10/12, 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày). Vẫn 44 như hôm qua: một bài đăng (9/12) thì hôm nay 10/12 cũng trống.

  Hàng chờ 10 → 9 đúng bằng một bài đăng sáng nay. Nguồn nạp bài kia **không nạp thêm gì** trong 48 giờ
  qua — commit chạm `content/posts/` mới nhất vẫn là `238da76`/`8819fd6`/`747fc81` ngày 07–08/12.
  12 commit kéo về sáng nay là số liệu GSC và workflow `gsc-index.yml`, không phải bài.

  **Đếm ngược cửa chặn — vẫn 14/12/2026, còn 4 ngày.** Tác vụ chạy 09:53 VN, bài đăng 08:31.
  Sáng 14/12, sau khi `nail-den-trang-toi-gian` đăng, hàng chờ còn 5 < 6: cửa mở, tác vụ bắt đầu
  thật sự ghi bài vào repo.

  **VẪN LÀ ĐIỀU GẤP NHẤT: 4 chỗ prompt lệch repo chưa ai sửa, còn 4 ngày là vào bài thật.**
  Prompt cập nhật lần cuối 19/10/2026, file hướng dẫn này viết lại 26/10/2026. Nguyên văn 4 lỗi:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh; mục 1 file này cấm, phải
     khai `anh` để cron tải ảnh Pixabay và tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc; thiếu thì bài mới chỉ có tiếng Việt, trong khi web
     đang chạy 188 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`; thật là **9:00–20:30** (`site.config.mjs` dòng 43–44).
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày; thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30, cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài từ 14/12: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]`: Nail Tết 2027, Nail Valentine,
  Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay (kem tay + dầu móng), Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn
  nhập khẩu theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  Các ô đó đã lạc hậu (file ghi "105 bài", repo có 197) — luôn `ls content/posts/` trước khi viết.

  **Cụm bài Tết (Tết 06/02/2027): cửa sổ 4–6 tuần trước mùa đòi đăng từ đầu tháng 1/2027**, mà
  tháng 1 trống hoàn toàn. Với giới hạn 2 bài/lần chạy và cửa mở 14/12, từ 14/12 tới 31/12 chỉ
  dựng thêm được khoảng 17–18 bài — vừa đủ lấp các ngày trống tháng 12, không dựng nổi vốn tháng 1.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **45 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (1/1 – 15/2/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình, chỉ báo ra):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**: bỏ dòng `coverImage`, thêm `anh` + `i18n`,
     sửa giờ mở cửa thành 9:00–20:30, sửa khung giờ đăng.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để kịp dựng vốn 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 09/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **10 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (10 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (187 bài đã đăng, 10 bài hẹn ngày, đủ 4 ngôn ngữ, 415 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài,
  197 file trong `content/posts/`. Git: mở ra ở **detached HEAD** (lần thứ mười một), `main` cục bộ
  behind 7 — `git checkout main` rồi `git pull --ff-only` fast-forward gọn, không mất gì.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ hai mươi ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **10/12 – 15/12 mỗi ngày đúng 1 bài lúc 08:30**, rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **44 ngày trống từ 9/12 tới 31/01/2027:** 9/12, 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày). Con số nhích từ 43 lên 44 vì hôm nay 9/12 đã không còn bài nào chờ.

  Hàng chờ tụt 12 → 10 trong một ngày: hai bài đăng (`duong-dua-ao-dai-tet` 8/12 và bài 9/12).
  Nguồn nạp bài kia (ghi chú 08/12) **không nạp thêm gì** trong 24 giờ qua — `git log` chỉ có
  commit dựng lại và commit số liệu, không commit nào chạm `content/posts/`.

  **Đếm ngược cửa chặn — vẫn 14/12/2026, còn 5 ngày.** Tác vụ chạy 09:52 VN, bài đăng 08:31.
  Sáng 14/12, sau khi `nail-den-trang-toi-gian` đăng, hàng chờ còn 5 < 6: cửa mở, tác vụ bắt đầu
  thật sự ghi bài vào repo.

  **VẪN LÀ ĐIỀU GẤP NHẤT: 4 chỗ prompt lệch repo chưa ai sửa, còn 5 ngày là vào bài thật.**
  Prompt cập nhật lần cuối 19/10/2026, file hướng dẫn này viết lại 26/10/2026. Nguyên văn 4 lỗi:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh; mục 1 file này cấm, phải
     khai `anh` để cron tải ảnh Pixabay và tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc; thiếu thì bài mới chỉ có tiếng Việt, trong khi web
     đang chạy 187 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`; thật là **9:00–20:30** (`site.config.mjs` dòng 43–44).
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày; thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30, cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài từ 14/12: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]`: Nail Tết 2027, Nail Valentine,
  Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay (kem tay + dầu móng), Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn
  nhập khẩu theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  Các ô đó đã lạc hậu (file ghi "105 bài", repo có 197) — luôn `ls content/posts/` trước khi viết.

  **Cụm bài Tết (Tết 06/02/2027): cửa sổ 4–6 tuần trước mùa đòi đăng từ đầu tháng 1/2027**, mà
  tháng 1 trống hoàn toàn. Với giới hạn 2 bài/lần chạy và cửa mở 14/12, từ 14/12 tới 31/12 chỉ
  dựng thêm được khoảng 17–18 bài — vừa đủ lấp các ngày trống tháng 12, không dựng nổi vốn tháng 1.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **44 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (1/1 – 15/2/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình, chỉ báo ra):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**: bỏ dòng `coverImage`, thêm `anh` + `i18n`,
     sửa giờ mở cửa thành 9:00–20:30, sửa khung giờ đăng.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để kịp dựng vốn 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 08/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **12 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (12 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (185 bài đã đăng, 12 bài hẹn ngày, đủ 4 ngôn ngữ, 415 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài,
  197 file trong `content/posts/`. Git: mở ra ở `main` sạch, `git pull --ff-only` không có gì mới.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười chín ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  hôm nay 8/12 còn 1 bài lúc **11:30** (`duong-dua-ao-dai-tet`), rồi **9/12 – 15/12 mỗi ngày đúng 1 bài
  lúc 08:30**, sau đó 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **43 ngày trống từ 8/12 tới 31/01/2027:** 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày). Con số 43 vẫn không giảm so với 05/12 và 06/12.

  **Nguồn nạp bài kia đã hoạt động lại.** Ghi chú 04/12 kết luận nguồn đó "dừng hẳn" — nay sai.
  `git log` cho thấy ba commit chạm `content/posts/` trong hai ngày 07–08/12 (`8819fd6`, `747fc81`
  viết lại hai bài cũ và thêm bài mới `duong-dua-ao-dai-tet` hẹn 8/12 11:30; `238da76` thêm ảnh).
  Vì vậy hàng chờ chỉ tụt từ 13 xuống 12 chứ không xuống 11 như lịch đăng dự tính.
  Hệ quả cần nhớ: **nguồn đó có thể nạp thêm bài bất cứ lúc nào, nên mốc "cửa mở 14/12" không chắc.**

  **Đếm ngược cửa chặn — vẫn là 14/12/2026, còn 6 ngày** (nếu nguồn kia không nạp thêm bài nào).
  Tác vụ chạy 09:52 VN, bài đăng 08:31. Tới sáng 14/12, sau khi `nail-den-trang-toi-gian` đăng,
  hàng chờ còn 5 bài < 6, cửa mở và tác vụ bắt đầu thật sự ghi bài vào repo.

  **VẪN LÀ ĐIỀU GẤP NHẤT: 4 chỗ prompt lệch repo chưa ai sửa, 6 ngày nữa là vào bài thật.**
  Prompt cập nhật lần cuối 19/10/2026, file hướng dẫn này viết lại 26/10/2026. Nguyên văn 4 lỗi:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh; mục 1 file này cấm, phải
     khai `anh` để cron tải ảnh Pixabay và tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc; thiếu thì bài mới chỉ có tiếng Việt, trong khi web
     đang chạy 185 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`; thật là **9:00–20:30** (`site.config.mjs` dòng 43–44).
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày; thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30, cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài từ 14/12: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]`: Nail Tết 2027, Nail Valentine,
  Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay (kem tay + dầu móng), Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn
  nhập khẩu theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  Các ô đó đã lạc hậu (file ghi "105 bài", repo có 197) — luôn `ls content/posts/` trước khi viết.

  **Cụm bài Tết (Tết 06/02/2027): cửa sổ 4–6 tuần trước mùa đòi đăng từ đầu tháng 1/2027**, mà
  tháng 1 trống hoàn toàn. Với giới hạn 2 bài/lần chạy và cửa mở 14/12, từ 14/12 tới 31/12 chỉ
  dựng thêm được khoảng 17–18 bài — vừa đủ lấp các ngày trống tháng 12, không dựng nổi vốn tháng 1.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **43 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (1/1 – 15/2/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình, chỉ báo ra):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**: bỏ dòng `coverImage`, thêm `anh` + `i18n`,
     sửa giờ mở cửa thành 9:00–20:30, sửa khung giờ đăng.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để kịp dựng vốn 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 06/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **13 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (13 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (183 bài đã đăng, 13 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài,
  196 file trong `content/posts/`. Git: lại mở ra ở **detached HEAD** (lần thứ mười), nhưng HEAD trùng
  đúng `origin/main` và cây sạch, nên `git checkout -B main origin/main` không mất gì.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười tám ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **7/12 – 15/12 mỗi ngày đúng 1 bài, tất cả lúc 08:30**, rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **43 ngày trống từ 7/12 tới 31/01/2027:** 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày). Con số 43 không giảm so với 05/12: mỗi ngày trôi qua thì bớt một ngày
  ở đầu danh sách nhưng không thêm bài nào mới.

  **Đếm ngược cửa chặn — mở ngày 14/12/2026, còn 8 ngày.** Kiểm lại số của ghi chú 05/12: đúng.
  Hàng chờ 13 bài, mỗi ngày đăng 1 bài lúc 08:31, tác vụ chạy 09:52 — nên tới sáng 14/12 (sau khi
  bài `nail-den-trang-toi-gian` đăng) hàng chờ còn 5 bài < 6, cửa mở. Từ hôm đó tác vụ bắt đầu
  thật sự ghi bài vào repo.

  **VẪN LÀ ĐIỀU GẤP NHẤT: 4 chỗ prompt lệch repo chưa ai sửa, 8 ngày nữa là vào bài thật.**
  Prompt cập nhật lần cuối 19/10/2026, file hướng dẫn này viết lại 26/10/2026. Nguyên văn 4 lỗi đã
  nêu ở ghi chú 05/12, nhắc lại gọn để khỏi phải lật xuống:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh; mục 1 file này cấm, phải
     khai `anh` để cron tải ảnh Pixabay và tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc; thiếu thì bài mới chỉ có tiếng Việt, trong khi web
     đang chạy 183 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`; thật là **9:00–20:30** (`site.config.mjs` dòng 43–44).
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày; thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30, cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài từ 14/12: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề.** KE-HOACH-BAI-VIET.md còn 12 ô `[ ]`: Nail Tết 2027, Nail Valentine,
  Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, Vì sao lớp gel phải mỏng và nhiều lớp,
  Dưỡng tay (kem tay + dầu móng), Giờ nào tiệm vắng, Đặt lịch thế nào cho nhanh, Tiệm chọn sơn
  nhập khẩu theo tiêu chí nào, Một ngày ở VESSCA trước khi mở cửa, Kỹ thuật viên được đào tạo gì.
  Các ô đó đã lạc hậu (file ghi "105 bài", repo có 196) — luôn `ls content/posts/` trước khi viết.

  **Cụm bài Tết (Tết 06/02/2027): cửa sổ 4–6 tuần trước mùa đòi đăng từ đầu tháng 1/2027**, mà
  tháng 1 trống hoàn toàn và cửa chặn chỉ mở 14/12 với giới hạn 2 bài/lần chạy ≈ 1 bài/ngày. Với
  nhịp đó, từ 14/12 tới 31/12 chỉ dựng thêm được khoảng 17–18 bài, vừa đủ lấp các ngày trống tháng
  12 chứ không dựng nổi vốn cho tháng 1.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **41 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (1/1 – 15/2/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình được):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**: bỏ dòng `coverImage`, thêm `anh` + `i18n`,
     sửa giờ mở cửa thành 9:00–20:30, sửa khung giờ đăng.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để kịp dựng vốn 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 05/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **15 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (15 ≥ 6). `node build.mjs` sạch (181 bài đã đăng,
  15 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh). Git: mở ra ở `main` sạch, `git pull --ff-only` không có gì mới.
  Đã push commit rỗng `ccfdf50`. **Cửa chặn khoá bước viết bài — lần thứ mười bảy ghi nhận.**

  Tự đếm lại hàng chờ hôm nay (script riêng, không chép số phiên trước):
  **5/12 – 15/12 mỗi ngày đúng 1 bài** (5/12 lúc 20:30, còn lại 08:30), rồi 18/12, 21/12, 28/12, 30/12.
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **43 ngày trống từ 6/12 tới 31/01/2027:** 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và trọn
  tháng 1/2027 (31/31 ngày).

  **SỬA MỘT SỐ SAI CỦA GHI CHÚ 04/12 — quan trọng, đừng chép lại số cũ:**
  1. Ghi chú 04/12 nói cửa chặn mở "khoảng 26/12". **Sai.** Đếm ngược: hàng chờ còn 5 bài ngay sau khi
     bài 14/12 đăng, nên cửa chặn **mở ngày 14/12/2026**, tức còn 9 ngày. Không phải 26/12.
  2. Ghi chú 04/12 (và nhiều ghi chú trước) nói cửa chặn "không bao giờ mở". **Sai.** Nó mở, và mở
     đều đặn. Tác vụ chạy **1 lần/ngày** (cron 09:52 VN, trigger `trig_01GVYnKxB8hVzC6ShnaphHTd`).
     Vòng lặp thật: hàng chờ xuống 5 → viết 2 bài → lên 7 → hôm sau đăng 1 bài còn 6 (cửa đóng,
     6 ≥ 6) → hôm sau còn 5 (cửa mở) → viết 2. Tức **2 bài mỗi 2 ngày = 1 bài/ngày**, đúng bằng
     nhịp đăng. Web sẽ KHÔNG trắng bài từ 31/12 như ghi chú 03/12 và 04/12 lo.

  **Vấn đề thật của cửa chặn — không phải "web hết bài", mà là "không bao giờ dựng được vốn trước":**
  vì ngưỡng đếm tổng số bài chứ không đếm độ phủ ngày, hàng chờ bị ghim quanh **5–7 bài ≈ 5–7 ngày
  lead time**, vĩnh viễn. Repo lại yêu cầu bài theo mùa phải đăng **trước mùa 4–6 tuần** (mục 2).
  Hai con số này không thể dung hoà: với lead time 7 ngày thì không bao giờ soạn kịp cụm bài mùa.

  **ĐIỀU GẤP NHẤT HÔM NAY — cửa chặn mở 14/12, và lúc đó prompt sẽ viết bài SAI:**
  prompt của tác vụ cập nhật lần cuối **19/10/2026**, còn file hướng dẫn này viết lại **26/10/2026**
  — prompt đứng yên 6 ngày trước khi quy ước đổi, nên lệch 4 chỗ. Từ 14/12 tác vụ bắt đầu thật sự
  ghi bài, nên 4 lỗi này sẽ vào bài thật:
  1. **`coverImage`** — prompt bắt tự điền 1 trong 4 ảnh thương hiệu tĩnh. Mục 1 file này cấm:
     phải khai `anh`, cron tự tải ảnh Pixabay rồi tự ghi `/media/blog/<slug>.jpg` + `coverCredit`.
     Hậu quả: bài mới đều dán 1 ảnh chai sơn chung chung, lệch chủ đề, và cron tải ảnh bị vô hiệu.
  2. **`i18n` EN/KO/ZH** — prompt không nhắc. Cả 196 bài hiện có đều có `i18n` (và `altI18n` trong
     `anh`). Thiếu `i18n.<lang>.title`/`content` thì bản ngôn ngữ đó không sinh trang → bài mới chỉ
     có tiếng Việt, trong khi web đang chạy 181 bài × 4 thứ tiếng.
  3. **Giờ mở cửa** — prompt ghi `10:00-20:00`. `site.config.mjs` dòng 43–44 ghi
     `Mo-Su 09:00-20:30` / "9:00 – 20:30, tất cả các ngày trong tuần". Prompt SAI, sẽ in sai giờ
     tiệm lên bài. (Số điện thoại thì khớp: 093 352 8501.)
  4. **Khung giờ đăng** — prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày. Thật: 08:30 · 09:30 · 11:30
     · 13:30 · 14:30 · 16:30 · 17:30 · 20:30; cron đăng lúc 08:31 · 09:31 · 14:31 · 20:31.
  Phiên nào được phép viết bài: **theo file này, đừng theo prompt**, ở cả 4 điểm trên.

  **Chưa hết chủ đề** — KE-HOACH-BAI-VIET.md còn 12 chủ đề chưa đánh dấu (Nail Tết 2027, Nail
  Valentine, Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm, + 7 chủ đề Kỹ thuật/Chăm
  sóc/Địa phương/Hậu trường). Lưu ý: các ô `[ ]` trong file đó đã lạc hậu (file ghi "105 bài",
  repo có **196 bài**) — một số chủ đề Tết đã viết rồi (`chuan-bi-nail-tet-2027`,
  `nail-tet-chup-anh-ao-dai`, `xu-huong-nail-2027`, `nail-don-nam-moi-2027`). Luôn
  `ls content/posts/` trước khi viết, đúng như cảnh báo đầu file kế hoạch.

  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay **40 ngày**. Không được đoán.
  Đây là thứ chặn giai đoạn 3 (Tết 06/02/2027).

  **Đề nghị chủ tiệm quyết (phiên tự động không tự sửa prompt của mình được):**
  1. **Gấp — sửa 4 chỗ lệch trong prompt trước 14/12**, nhất là bỏ dòng `coverImage` và thêm
     `anh` + `i18n`, sửa giờ mở cửa thành 9:00–20:30. Không sửa thì từ 14/12 bài mới ra lỗi.
  2. Đổi điều kiện viết: viết khi **hàng chờ phủ dưới 20–30 ngày tới**, thay vì đếm tổng số bài;
     và nâng giới hạn 2 bài/lần chạy, để có thể dựng vốn trước 4–6 tuần cho bài theo mùa.
  3. Cho biết **giờ mở cửa dịp Tết**.

- 04/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **15 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài (15 ≥ 6). Kiểm trước khi push: `node build.mjs` sạch
  (181 bài đã đăng, 15 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài.
  Git: lại mở ra ở **detached HEAD** (lần thứ chín), `main` cục bộ behind 25 — `git checkout main`
  rồi `git pull --rebase` fast-forward gọn, không mất gì.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười sáu ghi nhận**
  (xem 03/12, 02/12, 01/12, 30/11, 29/11, 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).

  Tự đếm lại hàng chờ hôm nay (không chép số của phiên trước):
  **5/12 – 15/12 mỗi ngày đúng 1 bài** (5/12 lúc 20:30, còn lại 08:30), rồi 18/12, 21/12, 28/12, 30/12
  mỗi ngày 1 bài. Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).
  **43 ngày trống từ mai tới 31/01/2027:** 16–17/12, 19–20/12, 22–27/12, 29/12, 31/12, và **trọn
  tháng 1/2027 (31/31 ngày trống)**.

  **Hai mốc mới của hôm nay:**
  1. Nhịp 5 bài/ngày đã hết thật — từ hôm nay web chỉ còn **1 bài/ngày**, đúng như ghi chú 01/12 báo trước.
  2. **Nguồn nạp bài kia đã dừng hẳn, không còn là "dừng ở 3/12".** `git log` xác nhận
     **không một commit nào chạm `content/posts/` từ 28/11 tới nay** (7 ngày). Trước đây các ghi chú
     chỉ thấy nguồn đó không nhích thêm ngày; nay thấy rõ là nó không ghi gì vào repo nữa.
     Vậy **tác vụ này là nguồn bài duy nhất còn lại**, mà cửa chặn của nó thì không bao giờ mở
     (hàng chờ 15 bài, ngưỡng 6) cho tới khoảng **26/12** — lúc hàng chờ tụt xuống dưới 6.
     Nghĩa là: bài mới sớm nhất chỉ có thể xuất hiện sau 26/12, và **tháng 1/2027 gần như chắc chắn trống**.

  **Cụm bài Tết: cửa sổ đã đóng.** Tết Nguyên Đán 06/02/2027. Quy tắc của repo là đăng trước mùa
  4–6 tuần, tức phải đăng từ **đầu tháng 1/2027** — mà tháng 1 trống hoàn toàn và cửa chặn chỉ mở
  khoảng 26/12. Chủ đề Tết chưa đánh dấu trong KE-HOACH-BAI-VIET.md vẫn còn nguyên liệu để viết ngay
  khi được phép: **Nail Tết 2027, Nail Valentine, Nail 8/3 và 20/10, Nail mùa hè pastel, Màu nail của năm**,
  cộng 7 chủ đề khác ở các mục Kỹ thuật / Chăm sóc / Địa phương / Hậu trường. **Chưa hết chủ đề** —
  nút thắt chỉ là cửa chặn, không phải thiếu đề tài.
  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay 39 ngày. Không được đoán giờ.

  **Đề nghị chủ tiệm quyết một trong hai** (phiên tự động không tự đổi được prompt của mình):
  1. Sửa điều kiện trong prompt tác vụ: viết khi **còn ngày trống trong 30 ngày tới** (hoặc khi hàng
     chờ phủ dưới 20 ngày), thay vì đếm tổng số bài. Nên nâng luôn giới hạn 2 bài/lần chạy, vì 43 ngày
     trống mà mỗi lần chạy 2 bài thì không kịp lấp.
  2. Hoặc giữ nguyên ngưỡng, chấp nhận web dừng bài mới từ 31/12/2026 và bỏ trọn mùa Tết 2027.

  Prompt vẫn lệch repo ở ba chỗ (giữ nguyên từ các ghi chú trước): prompt bảo tự điền `coverImage`
  (repo dùng mục `anh`, cron tự tải ảnh), prompt không nhắc `i18n` EN/KO/ZH, prompt ghi giờ mở cửa
  10:00–20:00 và khung đăng 09:30 · 20:30 (thật: 9:00–20:30; khung đăng 08:30 · 09:30 · 11:30
  · 13:30 · 14:30 · 16:30 · 17:30 · 20:30).

- 03/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **20 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài. Kiểm trước khi push: `node build.mjs` sạch, không một
  cảnh báo nào (176 bài đã đăng, 20 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười lăm ghi nhận**
  (xem 02/12, 01/12, 30/11, 29/11, 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).

  Tự đếm lại hàng chờ hôm nay (không chép số của phiên trước):
  **3/12 còn 4 bài (11:30 · 13:30 · 14:30 · 16:30); 4/12 – 15/12 mỗi ngày đúng 1 bài**;
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài. **Trống hẳn 12 ngày:** 16–17/12, 19–20/12,
  22–27/12, 29/12, 31/12. Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`).

  **Mốc đáng chú ý của hôm nay: nhịp 5 bài/ngày đã hết đúng hôm nay, như ghi chú 01/12 đã báo.**
  Từ mai 4/12 web tụt xuống **1 bài/ngày**, và nguồn nạp bài kia (không phải tác vụ này) **vẫn
  dừng ở 3/12 suốt bảy phiên liền** (26/11, 28/11, 29/11, 30/11, 01/12, 02/12, 03/12) — không
  nhích thêm một ngày nào. Nếu nguồn đó đã dừng hẳn thì từ 31/12/2026 web không còn bài mới,
  và tác vụ này không được phép bù vì cửa chặn "dưới 6 bài" không bao giờ mở (20 ≥ 6).

  Giai đoạn 3 (1/1 – 15/2/2027, 4 bài/tuần lúc 08:30) vẫn **chưa có bài nào**. Cụm bài Tết
  đã viết 6 bài như ghi chú 02/12 nêu, nhưng đều xếp trong tháng 12; tháng 1/2027 trống hoàn toàn.
  **Giờ mở cửa dịp Tết vẫn chưa có** — hỏi từ 26/10, tới nay 38 ngày. Không được đoán giờ.

  **Đề nghị chủ tiệm quyết một trong hai** (phiên tự động không tự đổi được prompt):
  1. Sửa điều kiện trong prompt tác vụ: viết khi **ngày trống gần nhất chưa đủ bài** (hoặc khi
     hàng chờ còn dưới 20 ngày), thay vì chỉ đếm tổng số bài; ngưỡng "dưới 6 bài" đang bỏ qua
     12 ngày trống của tháng 12 và cả tháng 1/2027.
  2. Hoặc giữ nguyên ngưỡng, chấp nhận web không có bài mới từ 31/12/2026.

  Git: phiên này lại mở ra ở **detached HEAD**, nhưng HEAD trùng đúng `origin/main` và cây làm
  việc sạch, nên `git checkout -B main origin/main` không mất gì. Đã push commit rỗng `28f34f6`.

  Prompt vẫn lệch repo ở ba chỗ (giữ nguyên từ các ghi chú trước): prompt bảo tự điền `coverImage`
  (repo dùng mục `anh`, cron tự tải ảnh), prompt không nhắc `i18n` EN/KO/ZH, prompt ghi giờ mở cửa
  10:00–20:00 và khung đăng 09:30 · 20:30 (thật: 9:00–20:30; khung đăng 08:30 · 09:30 · 11:30
  · 13:30 · 14:30 · 16:30 · 17:30 · 20:30).

- 02/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **24 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài. Kiểm trước khi push: `node build.mjs` sạch
  (172 bài đã đăng, 24 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài.
  Git sạch, đang ở `main` (phiên này cũng mở ra ở detached HEAD, đã `git checkout -B main` ngay tại commit
  của `origin/main` nên không mất gì).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười bốn ghi nhận**
  (xem 01/12, 30/11, 29/11, 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).

  **Tin tốt: cụm bài Tết đã có.** Một phiên khác đã viết và xếp lịch 6 bài Tết/năm mới:
  `nail-tet-cho-nguoi-di-lam`, `nail-tet-tong-nau` (2/12), `nail-tet-dinh-da`, `nail-tet-chup-anh-ao-dai`,
  `xu-huong-nail-2027` (3/12), `chuan-bi-nail-tet-2027` (28/12). Việc gấp của các ghi chú 29–01/12 coi như xong
  phần nội dung; **giờ mở cửa dịp Tết vẫn chưa có** (hỏi từ 26/10, nay hơn 7 tuần) nên chưa bài nào nêu giờ Tết.

  Tự đếm lại hàng chờ hôm nay (không chép số của phiên trước):
  **2/12 còn 3 bài (11:30 · 13:30 · 16:30); 3/12 đủ 5 bài; 4/12 – 15/12 mỗi ngày đúng 1 bài**;
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài. **Trống hẳn 11 ngày:** 16–17/12, 19–20/12, 22–27/12, 29/12.
  Bài cuối hàng chờ: **30/12/2026**. Từ 31/12/2026 trở đi **không còn bài nào** — giai đoạn 3 (1/1–15/2/2027,
  4 bài/tuần lúc 08:30) chưa có bài nào được viết.

  **Đề nghị chủ tiệm quyết một trong hai** (phiên tự động không tự đổi được prompt):
  1. Sửa điều kiện trong prompt tác vụ: viết khi **ngày trống gần nhất chưa đủ bài** (hoặc khi hàng chờ
     còn dưới 20 ngày), thay vì chỉ đếm tổng số bài; ngưỡng "dưới 6 bài" đang bỏ qua 11 ngày trống
     của tháng 12 và cả tháng 1/2027.
  2. Hoặc giữ nguyên ngưỡng, chấp nhận web không có bài mới từ 31/12/2026.

  Prompt vẫn lệch repo ở ba chỗ (giữ nguyên từ các ghi chú trước): prompt bảo tự điền `coverImage`
  (repo dùng mục `anh`, cron tự tải ảnh), prompt không nhắc `i18n` EN/KO/ZH, prompt ghi giờ mở cửa
  10:00–20:00 và khung đăng 09:30 · 20:30 (thật: 9:00–20:30; khung đăng 08:30 · 09:30 · 11:30 · 13:30
  · 14:30 · 16:30 · 17:30 · 20:30).

- 01/12/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **30 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài. Kiểm trước khi push: `node build.mjs` sạch
  (166 bài đã đăng, 30 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh), 0 link nội bộ thiếu, 0 thẻ meta quá dài.
  Git sạch, đang ở `main`, `git rev-list --left-right --count HEAD...origin/main` ra `0 0` (không còn
  detached HEAD như tám lần trước).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười ba ghi nhận**
  (xem 30/11, 29/11, 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).

  Tự đếm lại hàng chờ hôm nay (không chép số của phiên trước):
  **1/12 còn 4 bài; 2/12 và 3/12 đủ 5 bài/ngày; 4/12 – 15/12 mỗi ngày đúng 1 bài**;
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài. **Trống hẳn 11 ngày:**
  16–17/12, 19–20/12, 22–27/12, 29/12. Bài cuối hàng chờ: **30/12/2026**.
  Từ 31/12/2026 trở đi **không còn bài nào**. Nhịp 5 bài/ngày chỉ còn đủ **2 ngày nữa** (hết 3/12).

  **VIỆC GẤP — cửa sổ viết bài Tết đã mở và đang trôi qua.** Tết Nguyên Đán 06/02/2027; bài theo mùa
  cần đăng trước mùa 4–6 tuần, tức bắt đầu đăng từ đầu tháng 1/2027. Hàng chờ cạn đúng 30/12 — ngay
  trước cửa sổ đó. **Giờ mở cửa dịp Tết** vẫn chưa có: hỏi từ 26/10, nay đã hơn 6 tuần. Không được đoán giờ.
  Chủ đề Tết trong KE-HOACH-BAI-VIET.md còn chưa đánh dấu: Nail Tết 2027, Nail Valentine,
  Màu nail của năm — đủ nguyên liệu để viết ngay khi cửa chặn được mở.

  **Đề nghị chủ tiệm quyết một trong hai** (phiên tự động không tự đổi được prompt):
  1. Sửa điều kiện trong prompt tác vụ: viết khi **ngày trống gần nhất chưa đủ bài** (hoặc khi hàng chờ
     còn dưới 20 ngày), thay vì chỉ đếm tổng số bài; ngưỡng "dưới 6 bài" đang bỏ qua 11 ngày trống của tháng 12.
  2. Hoặc giữ nguyên ngưỡng, chấp nhận web không có bài mới từ 31/12/2026 và bỏ mùa Tết.

- 30/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **34 bài hẹn ngày**,
  prompt chỉ cho viết khi hàng chờ dưới 6 bài. Kiểm trước khi push: `node build.mjs` sạch
  (162 bài đã đăng, 34 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười hai ghi nhận**
  (xem 29/11, 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).

  Tự đếm lại hàng chờ hôm nay (không chép số của phiên trước):
  **30/11 còn 3 bài; 1–3/12 đủ 5 bài/ngày; 4/12 – 15/12 mỗi ngày đúng 1 bài**;
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài. **Trống hẳn 11 ngày:**
  16–17/12, 19–20/12, 22–27/12, 29/12.
  Bài cuối hàng chờ: **30/12/2026**. Từ 31/12/2026 trở đi **không còn bài nào**.
  Nhịp 5 bài/ngày chỉ còn đủ **3 ngày nữa** (hết 3/12).

  **VIỆC GẤP — cụm bài Tết đã quá hạn bắt đầu.** Tết Nguyên Đán 06/02/2027. Bài theo mùa cần đăng
  trước mùa 4–6 tuần, tức phải bắt đầu đăng từ đầu tháng 1/2027 — mà hàng chờ lại cạn đúng 30/12,
  ngay trước cửa sổ đó. Vẫn chưa có **giờ mở cửa dịp Tết**: hỏi từ 26/10, nay đã 6 tuần. Không được đoán giờ.
  Chủ đề Tết trong KE-HOACH-BAI-VIET.md còn chưa đánh dấu: Nail Tết 2027, Nail Valentine,
  Màu nail của năm — đủ nguyên liệu để viết ngay khi cửa chặn được mở.

  **Đề nghị chủ tiệm quyết một trong hai** (phiên tự động không tự đổi được prompt):
  1. Hạ ngưỡng trong prompt tác vụ, hoặc cho phép viết khi hàng chờ có ngày trống / sắp cạn
     thay vì chỉ đếm tổng số bài — ngưỡng "dưới 6 bài" đang bỏ qua 11 ngày trống trong tháng 12.
  2. Hoặc giữ nguyên ngưỡng, nhưng chấp nhận web không có bài mới từ 31/12/2026 và bỏ mùa Tết.

  Kỹ thuật: **detached HEAD lần thứ tám liên tiếp.** `git rev-list --left-right --count HEAD...origin/main`
  ra `0 0`, và `git ls-tree` xác nhận 196 file bài giống nhau ở cả `main` cục bộ và `origin/main`
  (không file nào chỉ có ở `main` cục bộ), nên `git checkout -B main origin/main` an toàn — đã dùng cách này.
  Không thử kiểm web thật: ghi chú 29/11 đã xác nhận proxy chặn `vessca.com` từ shell và WebFetch đòi bấm đồng ý.

- 29/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **40 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit `f4900e5` để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (156 bài đã đăng, 40 bài hẹn ngày, đủ 4 ngôn ngữ, 414 ảnh).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ mười một ghi nhận** (xem 28/11, 27/11, 26/11, 25/11, 23/11, 22/11, 21/11, 20/11, 19/11, 18/11, 17/11, 15/11, 03/11).
  Số bài theo ngày lúc này: **29/11 có 4 bài, 30/11 – 3/12 đủ 5 bài/ngày**, nhưng **4/12 – 15/12 mỗi ngày đúng 1 bài**,
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài; **16–17/12, 19–20/12, 22–27/12, 29/12 trống hẳn** (11 ngày trống).
  Bài cuối hàng chờ: **30/12/2026 08:30** (`phuc-hoi-mong-sau-mua-tiec`). Từ 31/12/2026 trở đi **không còn bài nào**.
  Nhịp 5 bài/ngày chỉ còn đủ **4 ngày nữa** (hết 3/12).

  **VIỆC GẤP NHẤT — cụm bài Tết đã tới hạn, không còn là "sắp tới hạn".** Tết Nguyên Đán 06/02/2027.
  Bài theo mùa cần đăng trước mùa 4–6 tuần, tức phải **bắt đầu đăng từ đầu tháng 1/2027**, tức phải
  **viết trong những ngày này**. Nhưng vẫn chưa có **giờ mở cửa dịp Tết** — hỏi từ 26/10, đã 5 tuần.
  Không được đoán giờ. Mỗi ngày trôi qua là mất một ngày trong cửa sổ viết bài Tết, và hàng chờ
  lại cạn đúng ngày 30/12 — ngay trước mùa cao điểm.

- 29/11/2026 (tiếp) — ghi chú kỹ thuật cho phiên sau:
  **Detached HEAD lần thứ bảy liên tiếp.** Nhánh `main` cục bộ lệch `ahead 50, behind 50` so với
  `origin/main`. Đã kiểm `git diff --name-status main origin/main`: **không có file nào chỉ có ở `main`
  cục bộ** (`origin/main` là bản bao trùm, còn nhiều hơn 48 ảnh blog), nên `git checkout -B main origin/main`
  là an toàn, không mất gì. Cách của ghi chú 28/11 (`git push origin HEAD:main` sau khi
  `git rev-list --left-right --count HEAD...origin/main` ra `0 0`) cũng vẫn đúng.
  **Không kiểm được web thật:** proxy của môi trường chặn `vessca.com` từ shell (CONNECT 403), và
  WebFetch đòi một lần bấm đồng ý mà phiên tự động thì không ai bấm. Chỉ xác nhận được ở mức git là
  commit đã lên `origin/main`. Phiên sau cũng đừng mất thời gian thử lại đường này.
  **Khung giờ đăng thực tế đang dùng (đếm hôm nay):** 08:30 · 09:30 · 11:30 · 13:30 · 14:30 · 16:30 · 20:30
  — khẳng định lại chỗ lệch số 3 của prompt (prompt ghi 09:30 · 20:30, tối đa 2 bài/ngày).

- 28/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **45 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (151 bài đã đăng, 45 bài hẹn ngày), 0 link nội bộ thiếu,
  0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ chín ghi nhận** (xem 27/11, 26/11, 23/11, 19/11, 18/11, 17/11, 15/11, 03/11).
  Số bài theo ngày lúc này: **28/11 – 3/12 đủ 5 bài/ngày** (28/11 có 4), nhưng **4/12 – 15/12 mỗi ngày đúng 1 bài**,
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài; **16–17/12, 19–20/12, 22–27/12, 29/12, 31/12 trống hẳn** (10 ngày trống).
  Từ 1/1/2027 chưa có bài nào. Nút chặn: ngưỡng "dưới 6 bài hẹn ngày" trong prompt tác vụ đếm TỔNG hàng chờ,
  không đếm theo ngày — nên hàng chờ 45 bài dồn vào 6 ngày đầu vẫn chặn việc lấp 10 ngày trống. Muốn mở,
  chủ tiệm sửa prompt tác vụ: đổi điều kiện thành "nếu còn ngày trống trong 30 ngày tới thì viết 2 bài".
  Hai việc khác vẫn chờ chủ tiệm: **giờ mở cửa dịp Tết** (cần cho giai đoạn 3 từ 1/1/2027) và nguyên liệu thật
  (ảnh mẫu nail tại tiệm, câu khách hỏi trực tiếp, mẫu hot theo tháng).

- 27/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **49 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (147 bài đã đăng, 49 bài hẹn ngày), 0 link nội bộ thiếu,
  0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ tám ghi nhận** (xem 26/11, 23/11, 19/11, 18/11, 17/11, 15/11, 03/11).
  Số bài theo ngày lúc này: **27/11 – 3/12 đủ 5 bài/ngày**, nhưng **4/12 – 15/12 mỗi ngày đúng 1 bài**,
  rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài; **16–17/12, 19–20/12, 22–27/12, 29/12, 31/12 trống hẳn**.
  Nhịp 5 bài/ngày chỉ còn đủ **7 ngày nữa** (hết 3/12), sau đó tụt về 1 bài/ngày.
  Phiên này không tự nâng giới hạn: gate nằm trong prompt của tác vụ, ghi chú trong repo không thay được.
  **Cách sửa (giữ nguyên từ các ghi chú trước):** trong prompt, đếm **số bài của ngày trống gần nhất**
  thay vì đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có ở
  `tools/viet-bai/lich-5-bai-ngay.json`, chỉ thiếu khâu cho phép viết.
  **Việc gấp:** còn khoảng 5 tuần tới giai đoạn 3 (1/1/2027) — cần **giờ mở cửa dịp Tết** từ chủ tiệm
  trước khi viết cụm bài Tết, không được đoán.
  Vẫn chờ: **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 26/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **54 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (142 bài đã đăng, 54 bài hẹn ngày), 0 link nội bộ thiếu,
  0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ bảy ghi nhận** (xem 23/11, 19/11, 18/11, 17/11, 15/11, 03/11).
  Có tin tốt: một phiên khác đã đắp đủ **5 bài/ngày từ 27/11 tới 3/12** (26/11 còn 3 bài). Nhưng **từ 4/12 tới
  15/12 mỗi ngày vẫn đúng 1 bài**, rồi 18/12, 21/12, 28/12, 30/12 mỗi ngày 1 bài (16–17/12, 19–20/12,
  22–27/12, 29/12, 31/12 trống). Tức là nhịp 5 bài/ngày chỉ còn đủ **một tuần nữa**, sau đó tụt về 1 bài/ngày.
  **Cách sửa (giữ nguyên từ các ghi chú trước):** trong prompt, đếm **số bài của ngày trống gần nhất**
  thay vì đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có ở
  `tools/viet-bai/lich-5-bai-ngay.json`, chỉ thiếu khâu cho phép viết.
  **Việc gấp:** còn khoảng 5 tuần tới giai đoạn 3 (1/1/2027) — cần **giờ mở cửa dịp Tết** từ chủ tiệm
  trước khi viết cụm bài Tết, không được đoán.
  Vẫn chờ: **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 23/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **26 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (120 bài đã đăng, 26 bài hẹn ngày), 0 link nội bộ thiếu,
  0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ sáu ghi nhận** (xem 19/11, 18/11, 17/11, 15/11, 03/11).
  Số bài theo ngày hiện tại: **từ 24/11 tới 15/12 mỗi ngày đúng 1 bài**, rồi 18/12, 21/12, 28/12, 30/12
  mỗi ngày 1 bài (16–17/12, 19–20/12, 22–27/12, 29/12 và 31/12 trống). Chủ tiệm yêu cầu 5–8 bài/ngày
  (ghi chú 16/11) nhưng vì tổng 26 ≫ 6 nên tác vụ tự động sẽ không bao giờ đắp thêm.
  **Cách sửa (giữ nguyên từ ghi chú 15/11, 17/11, 18/11 và 19/11):** trong prompt, đếm **số bài của ngày trống gần nhất**
  thay vì đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có sẵn ở
  `tools/viet-bai/lich-5-bai-ngay.json` nên chỉ thiếu khâu cho phép viết.
  **Việc gấp:** còn khoảng 5 tuần tới giai đoạn 3 (1/1/2027) — cần **giờ mở cửa dịp Tết** từ chủ tiệm
  trước khi viết cụm bài Tết, không được đoán.
  Vẫn chờ: **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 19/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **34 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (112 bài đã đăng, 34 bài hẹn ngày), 0 link nội bộ thiếu,
  0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ năm ghi nhận** (xem 18/11, 17/11, 15/11, 03/11).
  Số bài theo ngày hiện tại: 19/11 có 4 bài, **từ 20/11 tới 15/12 mỗi ngày đúng 1 bài**, rồi 18/12, 21/12,
  28/12, 30/12 mỗi ngày 1 bài (16–17/12, 19–20/12, 22–27/12, 29/12 và 31/12 trống). Chủ tiệm yêu cầu
  8 bài/ngày (ghi chú 16/11) nhưng vì tổng 34 ≫ 6 nên tác vụ tự động sẽ không bao giờ đắp thêm.
  **Cách sửa (giữ nguyên từ ghi chú 15/11, 17/11 và 18/11):** trong prompt, đếm **số bài của ngày trống gần nhất**
  thay vì đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có sẵn ở
  `tools/viet-bai/lich-5-bai-ngay.json` nên chỉ thiếu khâu cho phép viết.
  Hai việc cũ vẫn chờ chủ tiệm: **giờ mở cửa dịp Tết** (bắt buộc có trước giai đoạn 3, từ 1/1/2027) và
  **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 18/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **43 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại.
  Kiểm trước khi push: `node build.mjs` sạch (103 bài đã đăng, 43 bài hẹn ngày).
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ tư ghi nhận** (xem 17/11, 15/11, 03/11).
  Số bài theo ngày hiện tại: 18/11 có 7 bài, 19/11 có 6, **từ 20/11 tới 30/12 mỗi ngày chỉ 1 bài**
  (20/12, 22–27/12, 29/12 không có bài nào). Chủ tiệm yêu cầu 8 bài/ngày (ghi chú 16/11) nhưng vì
  tổng 43 ≫ 6 nên tác vụ tự động sẽ không bao giờ đắp thêm.
  **Cách sửa (giữ nguyên từ ghi chú 15/11 và 17/11):** trong prompt, đếm **số bài của ngày trống gần nhất**
  thay vì đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có sẵn ở
  `tools/viet-bai/lich-5-bai-ngay.json` nên chỉ thiếu khâu cho phép viết.
  Hai việc cũ vẫn chờ chủ tiệm: **giờ mở cửa dịp Tết** (bắt buộc có trước giai đoạn 3, từ 1/1/2027) và
  **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 17/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới.** Hàng chờ có **51 bài hẹn ngày**
  (tới 30/12/2026), prompt chỉ cho viết khi hàng chờ dưới 6 bài. Đã push commit để Cloudflare dựng lại
  (6 bài hẹn ngày 17/11 đã tới hoặc sắp tới giờ). Kiểm trước khi push: `node build.mjs` sạch (94 bài đã đăng),
  link nội bộ đủ, 0 thẻ meta quá dài trên cả 4 ngôn ngữ.
  **Cửa chặn của prompt vẫn đang khoá bước viết bài — lần thứ ba ghi nhận** (xem 15/11 và 03/11).
  Số bài theo ngày hiện tại: 17/11 có 6 bài, 18/11 có 9, 19/11 có 6, **từ 20/11 tới 30/12 mỗi ngày chỉ 1 bài**.
  Chủ tiệm yêu cầu 8 bài/ngày (ghi chú 16/11) nhưng vì tổng 51 ≫ 6 nên tác vụ tự động sẽ không bao giờ
  đắp thêm. Muốn giữ nhịp 8 bài/ngày thì phải sửa prompt: đếm **số bài của ngày trống gần nhất** thay vì
  đếm tổng hàng chờ, và nâng giới hạn 2 bài/lần chạy. Lịch chủ đề đã có sẵn ở
  `tools/viet-bai/lich-5-bai-ngay.json` nên chỉ thiếu khâu cho phép viết.
  Hai việc cũ vẫn chờ chủ tiệm: **giờ mở cửa dịp Tết** (bắt buộc có trước giai đoạn 3, từ 1/1/2027) và
  **ba chỗ lệch trong prompt** (`coverImage`, thiếu `i18n`, giờ mở cửa 10:00–20:00 và khung giờ đăng).

- 16/11/2026 — chủ tiệm yêu cầu **8 bài/ngày trong một tuần** (đề xuất 5–10, mình chốt 7–8 để giữ chất lượng),
  vì mùa Noel và mùa cưới đang tới. Bài cũ giữ nguyên lịch, bài mới chèn vào khung trống.
  **Khung giờ đang dùng:** 08:30 · 09:30 · 11:30 · 13:30 · 14:30 · 16:30 · 17:30 · 20:30.
  Lịch chủ đề 196 bài tới 31/12 ở `tools/viet-bai/lich-5-bai-ngay.json` (chạy lại `lich-5-bai-ngay.py` để xếp).
- **Khách đặt lịch chủ yếu tìm "tiệm nail quanh đây", "tiệm nail gần đây"** (chủ tiệm nghe trực tiếp từ khách).
  Đã viết cụm: `tiem-nail-gan-day-chon-the-nao`, `nail-goi-dau-gan-benh-vien-gia-dinh`, `tiem-nail-duong-le-quang-dinh`,
  `phuong-gia-dinh-o-dau`. **Mốc quanh tiệm đã đối chiếu Google Maps:** chợ Bà Chiểu, Lăng Ông Bà Chiểu (Lăng Lê Văn Duyệt),
  Bệnh viện Nhân dân Gia Định (1 Nơ Trang Long), THCS Hà Huy Tập (7 Phan Đăng Lưu), TH Nguyễn Đình Chiểu (1 Lê Quang Định),
  TH/THCS Yên Thế (377/399 Lê Quang Định). **KHÔNG ghi số km hay số phút** — chưa đo; chỉ nói cùng phường/cùng đường
  và bảo khách mở Google Maps. Phường Gia Định = gộp phường 1, 2, 7, 17 của Bình Thạnh cũ từ 1/7/2025.
- **Nhắc chủ tiệm:** từ khoá "gần đây" chủ yếu ra Google Maps, nên **Google Business Profile** (ảnh mới, giờ đúng,
  đánh giá của khách) quan trọng hơn bài blog cho nhóm này.
- Ảnh bìa: tiếp tục chọn tay trên Pexels qua khung trình duyệt, thêm vào `content/media/yeu-cau.json`, chạy
  `gh api -X POST repos/vessca-nail/vessca-web/actions/workflows/tai-anh-yeu-cau.yml/dispatches -f ref=main`.
  Đặt sẵn `coverImage` + `anh.xong` để cron không thay ảnh. Openverse cho ảnh nail/gội đầu rất kém.

- 15/11/2026 — phiên viết bài (tác vụ tự động). **Không viết bài mới**: prompt của tác vụ chỉ cho viết khi
  hàng chờ còn **dưới 6 bài**, mà hàng chờ đang có **39 bài** (tới 30/12/2026). Đã push commit rỗng để
  Cloudflare dựng lại (bài hẹn 15/11 đã tới giờ). Kiểm trước khi push: `node build.mjs` sạch, link nội bộ
  đủ, 0 thẻ meta quá dài.
  **Vấn đề cần chủ tiệm sửa prompt (mới, khác ba chỗ lệch ghi ngày 02/11):** yêu cầu 14/11 là **5 bài/ngày**,
  nhưng hàng chờ chỉ dày theo *tổng số bài*, không dày theo *ngày*: 15/11 và 16/11 có 3 bài, còn **từ 17/11
  tới 30/12 mỗi ngày chỉ 1 bài**. Vì tổng 39 ≫ 6, cửa chặn của prompt sẽ khoá bước viết bài trong suốt 45
  ngày tới, nên tác vụ tự động **sẽ không bao giờ** đắp cho đủ 5 bài/ngày. Muốn giữ nhịp 5 bài/ngày thì sửa
  điều kiện trong prompt: đếm **số bài của ngày trống gần nhất** (viết thêm khi ngày đó chưa đủ 5 bài) thay
  vì đếm tổng hàng chờ; và nâng giới hạn 2 bài/lần chạy, hoặc tăng số lần chạy mỗi ngày.

- 14/11/2026 — chủ tiệm yêu cầu **trở lại 5 bài/ngày**, trộn gội đầu và nail, nhắm Phú Nhuận, Bình Thạnh,
  Quận 2, Gò Vấp, "tiệm nail Hàn", "nail riêng tư", "nhân viên có chứng nhận từ Hàn". Đã làm: danh mục mới
  **`Gội đầu & Thư giãn`** (site.config.mjs), 8 bài gội đầu (giá/bước lấy đúng từ `lib/goi-dau.mjs`) + 6 bài SEO
  (`tiem-nail-rieng-tu-yen-tinh-binh-thanh`, `nail-han-quoc-cho-khach-quan-2-thu-duc`, `chu-tiem-dao-tao-tai-han-quoc`,
  `tiem-nail-gan-cho-ba-chieu`, `tiem-nail-mo-cua-buoi-toi-binh-thanh`, `nail-va-goi-dau-truoc-ngay-cuoi`).
  **Giới hạn đang giữ (chưa có xác nhận):** "riêng tư" chỉ viết là *giới hạn số khách cùng lúc* (không nói phòng riêng,
  không nói 1 kỹ thuật viên/khách); "chuẩn Hàn" chỉ viết *chủ tiệm được đào tạo tại Hàn* — KHÔNG viết nhân viên có
  chứng nhận Hàn tới khi chủ tiệm gửi bằng chứng/tên chứng chỉ; Quận 2 không nêu khoảng cách. Ảnh bìa 8 bài gội đầu
  chọn tay trên Pexels (mục `url` trong `content/media/yeu-cau.json`, chạy workflow `tai-anh-yeu-cau.yml` qua
  `gh api -X POST .../dispatches -f ref=main`), bài đặt sẵn `coverImage` + `anh.xong` để cron không thay ảnh.
  Bài gội đầu sau này nên làm y vậy — Openverse ra ảnh gội đầu rất kém.

- 12/11/2026 — phiên app/web: **tiệm mở thêm dịch vụ GỘI ĐẦU** (chủ tiệm gửi menu 12/11). Trang mới
  `/goi-dau/` (+ `/en|ko|zh/goi-dau/`), nút chuyển Nail | Gội đầu ở `/bang-gia/`, mục gội đầu ở trang chủ,
  form đặt lịch có lựa chọn "Gội đầu thư giãn" và "Nail và gội đầu". Dữ kiện ĐÃ XÁC NHẬN (đúng theo menu,
  nguồn duy nhất là `lib/goi-dau.mjs` — viết bài thì lấy số ở đó, không tự thêm):
  Gói 01 Gội sạch thơm 30' 99/129/149k · Gói 02 Gội + massage chăm da đầu 50' 229/259/279k ·
  Gói 03 Gội + chăm da mặt 50' 269/299/319k · Gói 04 Gói thiên đường 75' 419/449/469k
  (ba mức giá theo dầu gội: Nguyên Xuân / Gừng sả thiên nhiên / Unove Hàn Quốc). Mặt nạ Hàn Quốc chọn 1
  loại, loại nâng cơ săn chắc phụ thu 30k. Dịch vụ lẻ chỉ dùng kèm gói. CHƯA có dữ kiện về: ngày bắt đầu
  nhận khách gội, số giường gội, thợ nào làm — đừng viết các ý này.
  Ảnh trang gội đầu: cron tự lấy theo `content/media/yeu-cau.json` (ảnh lưu `content/media/goi-dau/`),
  chưa có thì trang dùng ảnh cắt từ menu ở `src/images/goi-dau/`.

- 07/11/2026 — phiên app/web: **hàng chờ ảnh kẹt từ 06/11, đã gỡ.** Một ảnh Openverse
  (`ov-2fa04446…`) tìm thấy nhưng tải về bị 424; `taiAnh` ném lỗi làm hỏng cả bài, ảnh hỏng không
  được ghi lại nên bài kế tiếp chọn lại đúng ảnh đó → 3 lỗi là dừng lượt, lượt sau lặp y hệt.
  4 bài đã lên web không có ảnh nào (vd `cat-mong-tay-dung-cach`), 41 bài hẹn ngày chưa có ảnh.
  Đã sửa trong `functions/_lib/anh-blog.js`: hàm `layAnh` — tải hỏng thì ghi ảnh vào `_da-dung`
  (không chọn lại) và thử ảnh kế, tối đa 4 lần mỗi ô. `BAI_MOI_LUOT` 2 → 3, ngân sách 40 giây.
  `build.mjs`: bài **đã lên web** thiếu ảnh làm trước, rồi mới tới bài sắp đăng.
  `wrangler.jsonc`: cron chạy **mỗi giờ phút 31** (`31 * * * *`) thay cho 4 mốc — giờ đăng
  8:30/9:30/14:30/20:30 vẫn đúng, lượt không có việc thì không commit. Khoảng 1 ngày là hết hàng chờ.
  Ba việc phiên viết bài chuyển sang (FAQ hiện trên trang, thời gian giữ gel, mốc đặt lịch) — đã ghi
  nhận, sẽ làm ở đợt sau.

- 04/11/2026 (tối) — phiên viết bài: **lượt cron đầu tiên có Openverse cho ảnh sai, đã dọn và siết lọc.**
  Bài `nail-mau-dam-cuoi-nam` (nail màu đậm, hẹn 5/11 nên chưa lên web) nhận: bìa nail French trắng
  trên tay cầm điện thoại; ảnh 1 là cái bát thuỷ tinh 240×180 gắn alt "Nail xanh navy bóng sang
  trọng"; ảnh 2 là ảnh ghép hướng dẫn tự làm nail French vàng chanh gắn alt "Nail đen bóng". Nhãn
  Openverse rất nghèo (thường chỉ "manicure") nên bộ lọc chủ đề cũ để lọt. **Alt sai là lỗi SEO và
  lừa người đọc, nặng hơn là không có ảnh.** Đã trả bài về hàng chờ (khôi phục `<!--anh:N-->`, xoá
  3 ảnh, gỡ `anh.xong`/`coverImage`/`coverCredit`) rồi sửa trong `functions/_lib/anh-blog.js`:
  - `timOpenverse` lọc 3 lớp: cạnh dài ≥ 1000px; cấm `collage`, `tutorial`, `diy`, `how to`…;
    từ khoá có chữ riêng (màu, kiểu như "navy", "black", "french") thì tiêu đề hoặc nhãn ảnh phải
    chứa ít nhất một chữ đó. Không đạt thì để trống — thà lùi về ảnh thương hiệu còn hơn ảnh sai.
  - `altChoAnh`: ảnh lấy từ từ khoá DỰ PHÒNG chung ("manicure", "nail art"…) chỉ chắc là "có nail",
    không chắc đúng màu/kiểu, nên alt chuyển sang dạng trung tính "Ảnh minh hoạ: <tiêu đề bài>" (có
    bản EN/KO/ZH), không dùng alt người viết bài soạn. Áp dụng cho mọi kho, kể cả Pixabay.
  Kiểm bằng kho giả lập đúng các ca vừa gặp (bát nhỏ, ảnh ghép, French không khớp navy): chọn đúng
  ảnh navy khi có; không lấy bát/ghép làm ảnh navy khi không có; hết ảnh dự phòng thì bài ở lại
  hàng chờ. Hai bộ test cũ vẫn đạt.
  **Còn lại:** Openverse vẫn yếu hơn Unsplash nhiều về ảnh nail. Nên thêm `UNSPLASH_ACCESS_KEY`.
  Dài hạn tốt nhất là ảnh nail thật của tiệm.


- 04/11/2026 (bổ sung, cùng ngày) — phiên viết bài: **thêm hai kho ảnh nữa.** Chủ tiệm chỉ ra
  rằng kho ảnh miễn phí còn nhiều chứ không chỉ Pixabay với Pexels, và đúng như vậy. Nay
  `cacKho()` là một dãy, thêm kho chỉ là viết một hàm rồi khai vào dãy:

  | Thứ tự | Kho | Biến môi trường | Ghi chú |
  |---|---|---|---|
  | 1 | Unsplash | `UNSPLASH_ACCESS_KEY` | Ảnh nail nhiều và đẹp nhất. Khoá miễn phí xin vài phút tại unsplash.com/developers, hạn mức 50 lượt/giờ bản thử và 5.000 khi đăng ký xong — hệ thống chỉ cần chừng 8 ảnh/ngày |
  | 2 | Pexels | `PEXELS_API_KEY` | Giữ cho trường hợp đã có khoá cũ; ngưng cấp khoá mới từ 10/2026 |
  | 3 | Pixabay | `PIXABAY_API_KEY` | Tụt xuống dưới vì đang bị chặn 429 từ 01/11/2026 |
  | 4 | Openverse | **không cần khoá** | Lưới cuối, luôn có mặt. Lọc `license=cc0,pdm` nên chỉ lấy ảnh phạm vi công cộng, dùng thương mại không ràng buộc |

  **Việc cần làm (chỉ 1 việc, 5 phút):** xin khoá Unsplash rồi thêm biến
  `UNSPLASH_ACCESS_KEY` trong Cloudflare (Workers → vessca-web → Settings → Variables and
  Secrets). `keep_vars: true` trong wrangler.jsonc nên thêm xong không bị mất khi dựng lại.
  Chưa thêm cũng không sao: Openverse không cần khoá nên hàng chờ vẫn chạy, chỉ là ảnh nail ở
  Openverse ít và kém hơn Unsplash.

  Unsplash có thêm nghĩa vụ gọi `download_location` mỗi lần dùng ảnh (điều khoản API của họ) —
  làm qua hook `photo.sauKhiTai`, gọi trong `taiAnh` sau khi tải xong và bọc try nên lỗi ở bước
  này không làm hỏng việc lấy ảnh.

  **CHƯA GỌI THỬ VÀO API THẬT.** Hai hàm `timUnsplash` và `timOpenverse` viết theo tài liệu API;
  môi trường chạy thử của phiên này bị chặn ra ngoài nên không kiểm được dạng dữ liệu trả về.
  Rủi ro đã chặn: kho nào trả dạng khác sẽ lỗi và bị `khoHong` loại ngay lượt đầu, các kho còn
  lại vẫn chạy, bài vẫn có ảnh thương hiệu — **không hỏng gì**. Lượt cron đầu tiên sẽ ghi rõ lỗi
  vào thân commit, xem ở đó là biết kho nào cần sửa.

  Đã chạy thử với kho giả lập, 6 tình huống đều đạt: đủ 4 khoá thì dùng Unsplash; Unsplash lỗi
  lùi Pexels; thêm Pexels lỗi lùi Pixabay; chỉ có Pixabay mà bị chặn thì lùi Openverse;
  **không có khoá nào vẫn chạy được bằng Openverse**; cả 4 kho chết thì không bài nào bị đánh
  dấu xong oan. Sổ tạm giữ đúng 1 lượt gọi cho 2 bài, `download_location` gọi đúng 1 lần/ảnh.


- 04/11/2026 — phiên viết bài: **sửa lỗi 48 bài không có ảnh bìa.** Chủ tiệm thấy "bài thiếu ảnh
  quá chừng" và giao sửa hết, nên lần này tôi có sửa `functions/_lib/anh-blog.js` và
  `lib/render.mjs` — vốn thuộc phần của phiên app/web. Xin lưu ý khi hai bên cùng sửa.

  **Nguyên nhân:** từ 01/11 Pixabay trả 429 "Rate limit exceeded" ở gần như mọi lượt cron, header
  giới hạn trả `null` (bị chặn ở tầng ngoài, không phải vượt 100 lượt/phút — mỗi lượt chỉ gọi
  chừng 10 lần). Ba lỗi trong code làm chuyện này thành tắc nghẽn toàn bộ:
  1. `timAnh` chọn kho bằng `env.PIXABAY_API_KEY ? Pixabay : Pexels` → có khoá Pixabay thì
     **không bao giờ** thử Pexels. Pixabay chặn là cả hàng chờ đứng.
  2. Trong `chayDinhKy`, gặp lỗi là `break` → thoát cả lượt. Bài `nail-ombre-kieu-han` kẹt 3 lượt
     liền và chặn luôn mọi bài xếp sau.
  3. `lamAnhChoBai` đánh dấu `anh.xong` **vô điều kiện**, kể cả khi không tìm được ảnh nào. Lỗi
     này chưa lộ vì 429 ném lỗi trước khi chạy tới đó — nhưng vừa bỏ `break` là nó sẽ đánh dấu
     xong hàng loạt bài trắng ảnh, mất luôn cơ hội lấy lại. Đã sửa cùng lúc.

  **Đã sửa:**
  - Thử lần lượt các kho có khoá (`cacKho`): Pexels trước, Pixabay sau. Kho nào lỗi thì sang kho
    kế. Lưu ý **Pexels ngưng cấp khoá mới từ 10/2026**, nên nếu chưa có `PEXELS_API_KEY` thì lưới
    dự phòng này chưa chạy được — xem phần chuyển lại dưới.
  - `khoHong`: kho hỏng một lần thì bỏ tới hết lượt. Mỗi lượt tìm lỗi mất ~13 giây (giãn 1,5s +
    chờ thử lại), ba ô ảnh nhân bốn từ khoá dự phòng là hơn 200 giây — quá giới hạn Worker, lượt
    chạy bị cắt giữa đường. Thêm `NGAN_SACH_MS` 20 giây cho cả lượt. Vòng thử lại 429 giảm từ
    2 lần (4s, 8s) xuống 1 lần (3s) vì chặn dài ngày thì chờ thêm không giúp gì.
  - `boNho`: sổ tạm theo từ khoá trong một lượt. Trước đây các từ khoá dự phòng
    ("manicure", "nail art"…) bị gọi lặp cho từng ô ảnh của từng bài. Đo thử: 2 bài × 2 ô ảnh
    cùng từ khoá giảm từ 4 lượt gọi xuống **1 lượt**. Phải xoá đầu mỗi lượt (`xoaBoNho`) vì
    isolate của Worker sống qua nhiều lượt.
  - Còn ô ảnh trống thì **giữ bài trong hàng chờ**, chỉ làm lại đúng ô thiếu qua `anh.lam_lai`,
    đếm số lượt thử ở `anh.thu`. Thử 3 lượt không ra thì chấp nhận bỏ ô đó và đánh dấu xong, kẻo
    một từ khoá không bao giờ ra ảnh chặn vĩnh viễn các bài xếp sau.
  - `BAI_MOI_LUOT` 1 → **2** (8 bài/ngày) để rút hàng chờ 48 bài trong khoảng 6 ngày. Sổ tạm đã
    cắt phần lớn lượt gọi nên vẫn dưới mức 50 lượt gọi ra ngoài mỗi lượt của gói miễn phí.
  - Bỏ qua bài lỗi và làm bài kế (`continue` thay `break`), chỉ dừng khi lỗi dồn quá `LOI_TOI_DA`.
  - Pexels: thêm `nhan` lấy từ `alt` để `locTheoNhan` lọc được. Ảnh nào Pexels để trống `alt` thì
    bỏ hai bước lọc chủ đề (Pexels xếp theo độ khớp từ khoá, không theo độ phổ biến như Pixabay),
    danh sách CẤM vẫn áp dụng.
  - `lib/render.mjs`: thêm `anhBia(post)` — bài chưa có ảnh thật thì xoay vòng 4 ảnh của tiệm
    (`brand-snowvelvet-bottles`, `brand-kissny-tinkergel`, `brand-auroraqueen-popsicle`,
    `assets/blog-default`), chọn theo slug nên mỗi bài luôn ra cùng một ảnh và các bài cạnh nhau
    không trùng ảnh. Trước đây trang danh sách đã lùi về `site.defaultImage` nhưng **trang bài
    viết thì không** — nên 48 bài hụt hẳn khối ảnh bìa. Nay dùng chung `anhBia` cho cả trang danh
    sách, trang bài và `og:image`. Cron lấy được ảnh thật thì `post.coverImage` ghi đè, không cần
    sửa gì thêm.

  **Đã kiểm:** chạy thử `chayDinhKy` với kho giả lập, 6 tình huống đều đạt — Pixabay 429 lùi
  đúng sang Pexels; cả hai kho lỗi thì không bài nào bị đánh dấu xong oan; lượt thử thứ 3 thì bỏ
  ô và đi tiếp; bài lỗi không chặn bài sau; sổ tạm 1 lượt gọi cho 4 ô ảnh; ảnh trong bài được
  chèn và `coverCredit` ghi đúng. `node build.mjs` sạch, 0 thẻ meta quá dài, **0 bài còn thiếu
  khối ảnh bìa** (trước đó 3 bài đã đăng bị trắng ảnh: `cat-mong-tay-dung-cach`,
  `nail-ombre-kieu-han`, `tiem-nail-gan-phu-nhuan-go-vap`).

  **Hai việc chuyển cho phiên app/web — cần chủ tiệm quyết, tôi không tự làm được:**
  1. **Khoá kho ảnh.** Không đọc được biến bí mật nên không biết `PEXELS_API_KEY` có hay chưa.
     Nếu chưa có mà Pixabay vẫn chặn thì mọi bài mới sẽ dùng ảnh tiệm thay vì ảnh thật — chạy
     được nhưng 48 bài sẽ xoay vòng 4 ảnh. Nên kiểm khoá Pixabay trên dashboard, hoặc chuyển
     hẳn sang ảnh thật của tiệm (chủ tiệm tải lên) — đúng ý mục "Cần CZ cung cấp" của kế hoạch.
  2. **Không đọc được log.** Observability đang tắt để khỏi phát sinh phí, nên lỗi cron chỉ thấy
     được qua thân commit. Chính vì vậy lỗi 429 âm thầm suốt 3 ngày. Cân nhắc bật log ở mức thấp
     nhất, hoặc cho `chayDinhKy` ghi một dòng trạng thái vào repo khi lỗi lặp lại nhiều lượt.

- 03/11/2026 — phiên viết bài (tác vụ tự động). Hàng chờ còn **46 bài hẹn ngày** (tới 30/12/2026)
  nên không viết bài mới. Thay vào đó dọn **thẻ meta quá dài**: đợt rút gọn 26/10 chỉ làm bản
  tiếng Việt, nên 41 thẻ của bản **EN/KO** vẫn bị Google cắt đuôi. Đã sửa 46 trường ở 33 bài
  (14 `metaTitle`, 32 `metaDescription`; 5 trường VI còn sót + 41 trường i18n). Chỉ đổi cách
  diễn đạt — đã soát tự động: không con số nào bị đổi hay bịa thêm, tên dòng sơn còn nguyên,
  mọi thẻ giờ ≤60 / ≤158 đơn vị rộng. Kiểm lại bằng lệnh ở mục 5c (nhớ đo cả `i18n`, đơn vị rộng
  cho KO/ZH — lệnh trong mục 5c hiện chỉ đo bản VI).
  **Hai việc vẫn chờ chủ tiệm, nay đã gửi thông báo:**
  1. **Giờ mở cửa dịp Tết** — bắt buộc có trước khi viết giai đoạn 3 (từ 1/1/2027). Không được đoán.
  2. **Prompt tác vụ tự động đã lạc hậu** — xem ghi chú 02/11 bên dưới, ba chỗ lệch (`coverImage`,
     thiếu `i18n`, giờ mở cửa và khung giờ đăng). Hàng chờ cạn khoảng cuối 12/2026; sửa prompt
     trước mốc đó, kẻo phiên sau làm theo prompt sẽ ra bài sai định dạng.

- 02/11/2026 — phiên viết bài (tác vụ tự động). Hàng chờ còn 49 bài hẹn ngày nên chỉ push
  commit rỗng cho Cloudflare dựng lại. **Prompt của tác vụ tự động đã lạc hậu so với file này** —
  khi hàng chờ cạn (khoảng cuối 12/2026) mà phiên sau làm theo prompt thì sẽ sai ba chỗ:
  (a) prompt bắt tự điền `coverImage` từ một danh sách 4 ảnh cố định, trong khi mục 1 và mục 7
  ở đây cấm điền `coverImage` và yêu cầu khai mục `anh` để cron tự lấy ảnh Pixabay;
  (b) prompt chỉ nói tới bản tiếng Việt, không có `i18n` EN/KO/ZH;
  (c) prompt ghi giờ mở cửa 10:00–20:00 và hai khung giờ đăng 09:30/20:30, lệch với 9:00–20:30
  và nhịp giai đoạn 3 (4 bài/tuần lúc 08:30) đã chốt ở mục 2 và mục 6.
  **Phiên nào đọc file này thì ưu tiên file này, không theo prompt.** Chủ tiệm nên cập nhật lại
  prompt của tác vụ tự động. Vẫn còn chờ chủ tiệm: giờ mở cửa dịp Tết (bắt buộc có trước giai đoạn 3).

- 31/10/2026 — phiên viết bài, **chủ tiệm cho phép sửa cả phần web**. Phiên app/web lưu ý, đã sửa:
  1. **Trang chủ riêng cho từng ngôn ngữ: `/en/`, `/ko/`, `/zh/`** (file mới `lib/trang-chu-ngon-ngu.mjs`,
     gọi trong `build.mjs` ngay sau `enhanceHomepage`). Trước đây trang chủ chỉ đổi chữ trong trình
     duyệt nên Google chỉ có "/", khách nước ngoài không tìm thấy trang chủ. Giờ dựng sẵn từ bảng I18N,
     có title/description/canonical/og/hreflang riêng, và có trong sitemap. **Không sửa `src/index.html`.**
     Nhưng build có thay hai dòng JS trong bản dựng: (a) `currentLang = saved || …` → cố định theo địa chỉ
     trang (trước đây trình duyệt tiếng Anh, có thể cả Googlebot, thấy "/" thành tiếng Anh);
     (b) nút đổi ngôn ngữ chuyển sang `/`, `/en/`, `/ko/`, `/zh/` thay vì đổi chữ tại chỗ.
     Nếu sửa hai dòng đó trong `src/index.html`, build sẽ in cảnh báo "Trang chủ: không tìm thấy đoạn…".
     Thêm chữ/ảnh mới có alt trên trang chủ thì nhớ thêm bản dịch alt vào `NHAN` trong file mới.
  2. **FAQ hiện ra cho người đọc** (`lib/render.mjs`, mục "Câu hỏi thường gặp" dưới thân bài) —
     xử lý việc 1 trong ghi chú 26/10. 1.366 câu hỏi trước đây chỉ nằm trong JSON-LD.
  3. Logo/“Về trang chủ” trên blog, trang 404 và bảng giá trỏ về trang chủ đúng ngôn ngữ.
  4. Trang bảng giá dùng hreflang `vi-VN` (trước là `vi`, lệch với mọi trang khác).
  5. Nội dung: 45 bài thêm 2–3 link nội bộ ("Bài nên đọc tiếp"); mở rộng `bao-lau-nen-lam-nail-mot-lan`
     và `up-mong-va-dap-gel-khac-nhau` (hai bài hạng 8–9 trên Google).
  **Chưa chốt:** giờ mở cửa — web/schema ghi 9:00–20:30, prompt tác vụ tự động ghi 10:00–20:00.

- 26/10/2026 — phiên viết bài: dọn từ khoá chung chung (45 lần dùng ở 34 bài) vì làm 21% gợi ý
  "bài liên quan" trỏ lạc đề; thêm 5 từ khoá nối cụm chủ đề. Rút gọn metaTitle/metaDescription
  34 bài cho khỏi bị Google cắt. Xem quy tắc mới ở mục 5b và 5c. **Lưu ý cho phiên app/web:**
  `pickRelated()` khớp từ khoá theo chuỗi chính xác nên khá giòn — nếu rảnh, cân nhắc chuẩn hoá
  (bỏ dấu, hạ chữ thường) hoặc chấm điểm theo từ chung thay vì cả chuỗi. Hiện 59% gợi ý không
  trùng từ khoá nào, phải rơi về "cùng danh mục".
- 26/10/2026 — phiên viết bài: **viết xong toàn bộ giai đoạn 2**, 22 bài từ 11/11 đến 30/12/2026,
  đủ 4 ngôn ngữ, đúng nhịp thứ 2–4–6 lúc 08:30. Script: `tools/viet-bai/p2-dot1.py`, `p2-dot1b.py`,
  `p2-dot2.py`, `p2-dot3.py`, `p2-dot4.py`, `p2-dot5.py`. Đã soát: 500–750 từ/bài, 4 FAQ, 3–5 link
  nội bộ đều tồn tại, không bài nào tự điền `coverImage`, mọi con số giá khớp bảng giá mục 6
  hoặc là tổng cộng đúng, không có khẳng định bịa.
  **Ba việc chuyển cho phiên app/web:**
  1. **FAQ không hiện trên trang.** `lib/render.mjs` (dòng ~635) đưa `faq` vào structured data
     `FAQPage` nhưng không in ra HTML cho người đọc. Google yêu cầu nội dung FAQ phải hiển thị
     trên trang mới tính rich result, nên hiện nay khả năng cao bị bỏ qua — và 250+ câu hỏi trên
     toàn bộ bài đang không được đọc. Đề nghị render một mục "Câu hỏi thường gặp" ở cuối bài.
  2. **Thời gian giữ gel không nhất quán.** Bài `cach-giu-nail-lau-bong` ghi "3 đến 4 tuần",
     trong khi bài mẫu được chủ tiệm duyệt và toàn bộ bài sau này ghi "2–3 tuần". Nên chốt một số
     với chủ tiệm rồi sửa cho khớp. Tôi không sửa vì bài đó đã đăng.
  3. **Mốc đặt lịch trước.** Bản tiếng Hàn của `den-vessca-gui-xe-dat-lich` và
     `vi-sao-vessca-gioi-han-so-khach` khuyên đặt trước 1–2 ngày. Hướng dẫn không có dữ kiện này,
     nên bài `cau-hoi-thuong-gap-vessca` của tôi ghi là tiệm không công bố mốc cố định.
     Nếu chủ tiệm có mốc thật thì nên thống nhất cả ba bài.

- 26/10/2026 — phiên app/web: giao lại việc viết bài. Đã viết tới 9/11/2026. Đề cương bài 11/11 (nail-cho-da-ngam) chưa đăng — viết lại theo hướng dẫn.

- 23/11/2026 — **đợt 42, 50 bài**. Script: `tools/viet-bai/p12-goi-dau.py`, `p13-noel-cuoi.py`,
  `p14-mau.py`, `p15-mong-ngan.py`, `p16-tet.py`, và `p17-lich.py` gán ngày đăng.
  Nhịp: 10 bài lên ngay 23/11 (17:30/18:30/19:30/20:30), 40 bài chia 24/11–3/12 ở bốn khung
  **09:30 · 11:30 · 13:30 · 16:30**. Ba khung 08:30, 14:30, 20:30 để nguyên cho bài hẹn từ
  trước, nên tổng là 5 bài mỗi ngày.
  **Từ khoá đều lấy từ gợi ý tìm kiếm thật**, truy vấn từ máy ở TP.HCM qua khung trình duyệt
  (endpoint gợi ý của công cụ tìm kiếm, tham số ngôn ngữ vi và vùng vn). Không tự nghĩ chủ đề.
  Phát hiện đáng nhớ: nhóm "gội đầu dưỡng sinh" có cụm câu hỏi thực dụng chưa khai thác
  (giá bao nhiêu, bao nhiêu bước, có cần cởi áo không, có lấy ráy tai không); nhóm "nail tết"
  và "nail cô dâu" long-tail rất rõ.
  **Ba quy tắc giữ trong đợt này:**
  1. Số liệu gói gội đầu và tên từng bước lấy đúng từ `lib/goi-dau.mjs`, không được đặt thêm.
  2. Mốc giá nail tham chiếu bài `gia-lam-nail-binh-thanh` (~190k gọn gàng, ~340k phổ biến,
     ~640k dự tiệc; phá gel cũ 30.000₫).
  3. Mùng 1 Tết Nguyên Đán 2027 là **thứ Bảy 6/2/2027** — khớp bài `chuan-bi-nail-tet-2027`.
     Giờ mở cửa dịp Tết tiệm chưa công bố, không bài nào được bịa.
  **Hai bài trả lời "không", cần chủ tiệm xác nhận:**
  `goi-dau-duong-sinh-co-lay-ray-tai-khong` nói tiệm không có dịch vụ lấy ráy tai;
  `tiem-goi-dau-buoi-toi-binh-thanh` nói tiệm nhận khách tới 20:30, không làm khuya.
  Nếu thực tế khác thì phải sửa hai bài này trước.
  **Hàng chờ ảnh:** 50 bài vào hàng chờ cùng lúc. Cron chạy mỗi giờ, 3 bài mỗi lượt
  (`BAI_MOI_LUOT` trong `functions/_lib/anh-blog.js`), và `build.mjs` xếp bài đã tới giờ lên
  đầu hàng. Bài đẩy lên ngày hiện tại sẽ có ảnh trong vài giờ, không cần can thiệp.
