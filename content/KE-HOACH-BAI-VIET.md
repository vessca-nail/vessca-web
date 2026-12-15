# Kế hoạch bài viết — VESSCA

> **Cập nhật 26/10/2026.** File này chỉ còn dùng để lấy ý chủ đề. Kế hoạch đăng và
> danh sách chủ đề đang làm nằm ở `content/HUONG-DAN-VIET-BAI.md` (mục 2 và 3) — đọc file đó trước.
> Giai đoạn 2 (9/11–31/12/2026) đã viết xong. Repo hiện có 105 bài; trước khi viết bất kỳ
> chủ đề nào ở dưới, kiểm tra `ls content/posts/` để khỏi viết trùng.

File này là danh sách chủ đề để viết dần. Mỗi chủ đề nhắm một câu khách
thật sự gõ lên Google. Viết xong bài nào thì đánh dấu `[x]` và ghi slug.

## Nguyên tắc bắt buộc

1. **Mỗi bài phải dạy được một điều cụ thể.** Không viết bài chung chung
   kiểu "nail đẹp là nail như thế nào" — loại đó Google không xếp hạng.
2. **Ưu tiên dữ liệu riêng của tiệm**: bảng giá thật, tên dòng sơn thật,
   quy trình thật. Đây là thứ các trang tổng hợp không có.
3. **Độ dài 700–1.200 từ.** Ngắn hơn thì mỏng, dài hơn thì loãng.
4. **Luôn có phần Câu hỏi thường gặp** (3–4 câu) — Google hay lấy phần này
   hiện thẳng lên kết quả tìm kiếm.
5. **Không hứa hẹn quá lời, không bịa số liệu.** Nếu không chắc, viết
   chung chung còn hơn viết sai.
6. **Tối đa 4 bài một ngày** (08:30, 09:30, 14:30, 20:30 — khớp 4 lượt cron; Thiện Dương chọn 22/10). Mỗi bài một ý riêng, không xào lại bài cũ, kẻo bị Google coi là
   nội dung sản xuất hàng loạt.
7. **Mỗi bài phải có mục `anh`** để hệ thống tự lấy ảnh Pixabay (miễn phí,
   dùng thương mại được) và lưu ngay trên vessca.com. KHÔNG tự điền
   `coverImage` — hệ thống tự điền sau khi tải ảnh về. Cách ghi:

   ```json
   "anh": {
     "bia": { "tim": "bride wedding nails white",
              "alt": "Bộ nail trắng ngọc trai cho cô dâu" },
     "trong_bai": [
       { "tim": "wedding ring hands bride",
         "alt": "Bàn tay cô dâu đeo nhẫn cưới" }
     ]
   }
   ```

   - `tim`: 2–5 từ **tiếng Anh**, tả đúng thứ cần thấy trong ảnh (kho ảnh
     tìm bằng tiếng Anh). Cụ thể: "red glitter nails party" chứ không phải
     "nails". **Luôn có một chữ về nail** (nails, manicure, nail polish, gel…) —
     hệ thống chỉ nhận ảnh có nhãn chứa chữ đó, để khỏi lấy nhầm ảnh lạc đề.
   - `alt`: **tiếng Việt**, tả ảnh và chứa từ khoá chính của bài — đây là
     phần giúp SEO. Không nhồi từ khoá, đọc lên phải tự nhiên.
   - `trong_bai`: 1–2 ảnh. Đặt chỗ hiện ảnh trong `content` bằng
     `<!--anh:1-->`, `<!--anh:2-->` (ngay trước một `<h2>`). Không đặt thì
     hệ thống tự chèn trước tiêu đề mục thứ 2 và thứ 4.
   - Ảnh được lấy 4 lần/ngày (08:31, 09:31, 14:31, 20:31), mỗi lần 1 bài —
     bài hẹn đăng sớm nhất được lấy ảnh trước.
8. **Giọng văn: chuyên nghiệp, thân thiện vừa đủ** (Thiện Dương góp ý 22/10).
   - Xưng **VESSCA** hoặc **tiệm**, gọi khách là **bạn**. Không dùng "chị/em",
     "nàng", "tụi mình", "nhà mình", không viết câu thoại giả kiểu
     "chị ơi… em…", không dùng "ạ", "nha", "nhé", không dấu chấm than.
   - Không dùng tiếng lóng hay câu cảm thán: "xịn", "đỉnh", "chill", "siêu…",
     "thật lòng", "thử… mà xem", "cứ…", "đừng ngại".
   - Câu ngắn, đúng thuật ngữ nghề (form móng, viền da, base/top coat, đèn LED/UV),
     giải thích thuật ngữ một lần khi dùng lần đầu.
   - Thân thiện nhờ dặn dò cụ thể ("Bạn có thể đề nghị…", "VESSCA gợi ý…"), không nhờ tiếng lóng.
   - Dữ kiện đã xác nhận được dùng: bảo hành 5 ngày; chủ tiệm được đào tạo
     tại Hàn Quốc (chưa có tên khoá/chứng chỉ — không viết thêm chi tiết); có máy tiệt trùng dụng cụ; sơn do tiệm chọn và mang về từ
     Hàn Quốc (dòng Kissny Tinker Gel, 눈서림 Snow Velvet / Snow Velvet Candy,
     Aurora Queen); phục vụ giới hạn số khách cùng lúc.

---

## Đã viết

- [x] Sơn gel có hại cho móng không — `son-gel-co-hai-cho-mong-khong`
- [x] Nail Hàn Quốc khác gì nail thường — `nail-han-quoc-khac-gi-nail-thuong`
- [x] Chọn tiệm nail uy tín ở Bình Thạnh — `chon-tiem-nail-uy-tin-binh-thanh`
- [x] Giá làm nail ở Bình Thạnh — `gia-lam-nail-binh-thanh`
- [x] Bao lâu nên làm nail một lần — `bao-lau-nen-lam-nail-mot-lan`
- [x] Cách giữ nail lâu bong — `cach-giu-nail-lau-bong`
- [x] Bộ sưu tập sơn Hàn tại VESSCA — `bo-suu-tap-son-han-quoc-tai-vessca`
- [x] Nail Noel 2026 — `nail-noel-2026`
- [x] Móng yếu, dễ gãy có làm gel được không — `mong-yeu-co-lam-gel-duoc-khong`
- [x] Nail màu gì hợp tông da — `nail-mau-gi-hop-tong-da`
- [x] Nail đi tiệc cuối năm — `nail-di-tiec-cuoi-nam`
- [x] Úp móng và đắp gel khác nhau thế nào — `up-mong-va-dap-gel-khac-nhau`
- [x] Lần đầu làm nail cần biết gì — `lan-dau-lam-nail-can-biet-gi`
- [x] Tự tháo gel ở nhà có được không — `tu-thao-gel-o-nha-co-duoc-khong`
- [x] Nail cô dâu — `nail-co-dau`
- [x] Bà bầu làm nail được không — `ba-bau-lam-nail-duoc-khong`

---

## Theo mùa — viết TRƯỚC mùa 4–6 tuần

Google cần vài tuần để xếp hạng. Đăng đúng mùa là đã trễ.

- [ ] **Nail Tết 2027** — nail Tết, nail đỏ Tết, mẫu nail Tết đơn giản
- [x] **Nail cô dâu** — `nail-co-dau`
- [x] **Nail mùa thu tông đất** — `nail-mua-thu-tong-dat`
- [x] **Nail Valentine** — `nail-valentine-2027`
- [x] **Nail 8/3** — `nail-8-3`
- [ ] **Nail 20/10** — viết trước 5 tuần
- [ ] **Nail mùa hè tông trong, pastel** — viết tháng 3
- [x] **Nail đi biển, đi du lịch** — `nail-di-bien-du-lich`
- [x] **Nail mùa mưa Sài Gòn** — `nail-mua-mua-sai-gon`
- [ ] **Màu nail của năm** — bám theo bảng màu xu hướng đầu năm

## Câu hỏi khách hay hỏi — nhóm giá trị cao nhất

- [x] **Lần đầu làm nail cần biết gì** — `lan-dau-lam-nail-can-biet-gi`
- [x] **Nấm móng: dấu hiệu và khi nào phải ngừng làm nail** — `nam-mong-dau-hieu`
- [x] **Bà bầu làm nail được không** — `ba-bau-lam-nail-duoc-khong`
- [x] **Tự tháo gel ở nhà có được không** — `tu-thao-gel-o-nha-co-duoc-khong`
- [x] **Móng có sọc dọc, đốm trắng là bị gì** — `mong-soc-doc-dom-trang`
- [x] **Dị ứng sơn gel: dấu hiệu và cách xử lý** — `di-ung-son-gel`
- [x] **Hay cắn móng tay thì làm nail được không** — `hay-can-mong-tay-lam-nail-duoc-khong`
- [x] **Nail cho người đi làm văn phòng** — `nail-van-phong-kieu-han`
- [x] **Nam giới chăm sóc móng** — `nam-gioi-cham-soc-mong`
- [x] **Sau khi tháo gel nên làm gì cho móng hồi** — `duong-mong-sau-khi-thao-gel`
- [x] **Làm nail xong bao lâu thì rửa tay, tắm được** — `lam-nail-xong-bao-lau-rua-tay`
- [x] **Móng tay yếu do thiếu chất gì** — `an-gi-cho-mong-tay-chac-khoe`

## Kỹ thuật & nghề

- [x] **Quy trình một buổi làm nail tại VESSCA, từng bước** — `quy-trinh-lam-nail-tai-vessca`
- [x] **Vì sao tháo gel đúng cách mất 20 phút** — `vi-sao-thao-gel-mat-20-phut`
- [x] **Dáng form móng: oval, vuông, almond — dáng nào hợp tay nào** — `form-mong-oval-vuong-almond`
- [x] **Khử trùng dụng cụ ở tiệm nail: chuẩn nào là đủ** — `may-tiet-trung-dung-cu-nail`
- [x] **Gel X, dual form, đắp bột — phân biệt ba kiểu nối móng** — `gel-x-dual-form-dap-bot`
- [x] **Đèn UV và đèn LED khác nhau ra sao, có hại da không** — `den-uv-led-lam-nail-co-hai-khong`
- [x] **Base coat và top coat làm nhiệm vụ gì** — `base-coat-top-coat-la-gi`
- [x] **Vẽ tay và sticker: khác nhau thế nào về giá và độ bền** — `ve-nail-tay-hay-sticker`
- [ ] **Vì sao lớp gel phải mỏng và nhiều lớp**
- [x] **Kỹ thuật viên chọn màu cho khách dựa trên gì** — `ky-thuat-vien-chon-mau-nail`

## Chăm sóc tại nhà

- [x] **Lịch dưỡng móng 4 tuần giữa hai lần làm nail** — `lich-duong-mong-giua-hai-lan-lam-nail`
- [x] **Dầu dưỡng cuticle: chọn và dùng sao cho đúng** — `dau-duong-vien-mong-cuticle-oil`
- [x] **Móng khô, xước măng rô — xử lý thế nào** — `xuoc-mang-ro-quanh-mong`
- [x] **Chăm móng chân: khác gì móng tay** — `lam-mong-chan-kieu-han`
- [x] **Ăn gì, uống gì cho móng chắc khoẻ** — `an-gi-cho-mong-tay-chac-khoe`
- [x] **Cắt móng đúng cách để không bị móng mọc ngược** — `cat-mong-tay-dung-cach`
- [x] **Bảo vệ bộ nail khi làm việc nhà** — `bao-ve-nail-khi-lam-viec-nha`
- [ ] **Dưỡng tay: bộ đôi kem tay và dầu móng**

## Địa phương — nhắm khách quanh tiệm

- [x] **Đường đi tới VESSCA: gửi xe, lối vào hẻm 251 Lê Quang Định** — `den-vessca-gui-xe-dat-lich`
- [ ] **Giờ nào tiệm vắng, giờ nào nên đặt trước**
- [x] **Làm nail ở Gia Định: khu này có gì quanh tiệm** — `tiem-nail-phuong-gia-dinh`
- [ ] **Đặt lịch thế nào cho nhanh** — qua web, Zalo, điện thoại

## Hậu trường tiệm — xây lòng tin

- [x] **Vì sao VESSCA chỉ nhận một khách cho một kỹ thuật viên** — `vi-sao-vessca-gioi-han-so-khach`
- [ ] **Tiệm chọn sơn nhập khẩu theo tiêu chí nào**
- [ ] **Một ngày ở VESSCA: tiệm chuẩn bị gì trước khi mở cửa**
- [x] **Tiêu chuẩn vệ sinh tại tiệm, làm thật chứ không nói suông** — `may-tiet-trung-dung-cu-nail`
- [ ] **Kỹ thuật viên được đào tạo những gì**

---

## Vì sao dừng ở khoảng 55 bài, không phải 100

Quá con số này, các chủ đề bắt đầu trùng nhau. Khi nhiều bài cùng
nhắm một từ khoá, Google chia nhỏ sức mạnh cho cả đám thay vì đẩy
một bài lên — gọi là **tự ăn thịt từ khoá**. Kết quả: nhiều bài hơn
nhưng thứ hạng thấp hơn.

50 bài chắc tay thắng 100 bài loãng. Luôn luôn.

## Cần CZ cung cấp để viết tiếp sau khi hết danh sách

Đây mới là thứ mở khoá nội dung không ai copy được:

- **Ảnh mẫu nail thật tại tiệm** — tải lên qua mục **Ảnh** trong trang admin
- **Câu hỏi khách hay hỏi trực tiếp** — mỗi câu là một bài ăn top
- **Mẫu nail đang hot tại tiệm theo từng tháng**
- **Câu chuyện khách cụ thể** (nhớ xin phép khách trước)
- **Ảnh không gian tiệm, ảnh quy trình làm việc**

## 9. Bản đa ngôn ngữ (EN / KO / ZH)

- Mỗi bài có thể có `i18n.en`, `i18n.ko`, `i18n.zh` với đủ: `title`, `excerpt`, `metaTitle`, `metaDescription`, `keywords`, `coverAlt`, `faq`, `content`. Thiếu `title` hoặc `content` thì bản đó không được sinh trang.
- Viết lại cho người đọc ngôn ngữ đó, không dịch từng chữ. Từ khoá theo cách người nước ngoài tìm:
  - EN: "nail salon Binh Thanh", "Korean nails Saigon", "gel manicure Ho Chi Minh City".
  - KO: "호치민 네일샵", "빈탄 네일", "한국 젤네일 호치민".
  - ZH: "胡志明 美甲", "平盛郡 美甲店", "韩式美甲 胡志明".
- Giữ giọng chuyên nghiệp như quy tắc 8. KO dùng đuôi -습니다/-세요; ZH dùng 简体, xưng 您.
- Địa chỉ viết: 251/30 Lê Quang Định, phường Gia Định (Bình Thạnh); giờ 9:00–20:30; bảo hành 5 ngày.
- Ảnh trong bài dùng lại file của bản tiếng Việt, chỉ dịch `alt` và chú thích.
- Ưu tiên dịch bài có ý định tìm của khách nước ngoài: giá, nail Hàn, chọn tiệm uy tín, lần đầu làm nail, bộ sưu tập sơn Hàn.
