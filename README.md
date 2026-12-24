# VESSCA — website & blog

Website chính thức của **VESSCA Korean Nail Lounge** — chạy trên Cloudflare Pages.

---

## Dùng hằng ngày

Mọi thứ làm ở một chỗ: **https://vessca.com/admin**

| Bạn muốn | Vào mục |
|---|---|
| Viết bài blog mới | **Viết bài** |
| Sửa / xoá bài cũ | **Bài viết** |
| Đổi giao diện trang chủ (thả file HTML mới) | **Giao diện** |
| Quay lui giao diện cũ khi lỡ tay | **Giao diện** → Lịch sử thay đổi |
| Tải ảnh lên dùng cho bài viết | **Ảnh** |
| Xem đơn khách đặt lịch từ website | **Đặt lịch** |
| Kiểm tra web có đang chạy đúng không | **Hệ thống** |

> **Lưu ý:** sau khi bấm Lưu, chờ khoảng **1 phút** rồi tải lại trang web.
> Cloudflare cần chừng đó thời gian để dựng lại trang.

---

## Viết bài sao cho Google tìm thấy

Khi viết bài, cột bên phải có ô **Điểm SEO** chấm điểm theo thời gian thực.
Cứ làm cho các dòng chuyển sang dấu ✓ màu xanh là ổn. Quan trọng nhất:

1. **Chọn từ khoá chính trước khi viết.** Bấm vào các từ khoá gợi ý ở ô
   *Từ khoá*. Từ đầu tiên (có dấu ★) là từ khoá chính.
2. **Đặt từ khoá chính vào tiêu đề** và nhắc lại trong đoạn mở đầu.
3. **Viết ít nhất 300 từ**, chia bằng các tiêu đề phụ (nút **H2**).
4. **Điền Mô tả SEO** khoảng 110–160 ký tự — đây là dòng khách đọc thấy
   trên Google trước khi bấm vào.
5. **Thêm câu hỏi thường gặp** ở cuối trang soạn bài. Google thường hiện
   thẳng câu trả lời này trên kết quả tìm kiếm — rất đáng làm.

Muốn thêm từ khoá mới vào danh sách gợi ý: sửa file `site.config.mjs`,
phần `keywordLibrary`.

---

## Cấu trúc thư mục

```
src/                 Trang chủ và file tĩnh (ảnh, video, logo, favicon)
  index.html         ← trang chủ, đổi được từ trang admin
content/posts/       Bài viết, mỗi bài một file .json
content/media/       Ảnh tải lên từ trang admin
lib/                 Mã sinh giao diện blog
functions/admin/     Trang quản trị
site.config.mjs      Thông tin tiệm + danh sách từ khoá SEO
build.mjs            Script dựng web (Cloudflare tự chạy)
```

---

## Cấu hình trên Cloudflare

Trong Cloudflare → **Workers & Pages** → dự án này → **Settings**:

**Build:**
- Build command: `npm run build`
- Build output directory: `dist`

**Variables and Secrets** (bắt buộc có đủ 5 biến):

| Tên biến | Là gì |
|---|---|
| `ADMIN_PASSWORD` | Mật khẩu đăng nhập trang admin |
| `SESSION_SECRET` | Chuỗi ngẫu nhiên dài, để bảo vệ phiên đăng nhập |
| `GITHUB_TOKEN` | Token GitHub có quyền ghi vào kho này |
| `GITHUB_REPO` | `vessca-nail/vessca-web` |
| `GITHUB_BRANCH` | `main` |

Thiếu biến nào, trang admin sẽ báo rõ tên biến đó khi bạn mở lên.

---

## Quảng cáo Google (/admin/quang-cao)

Xem chi tiêu, từ khoá, giá thầu ước tính và thao tác (đổi ngân sách, bật/tạm dừng,
đổi giá thầu, tạo chiến dịch Tìm kiếm). Mọi thao tác ghi đều qua màn hình xác nhận
ghi rõ số tiền; chiến dịch mới tạo ở trạng thái tạm dừng; có trần ngân sách
(200.000đ/ngày) và giá thầu (30.000đ/lượt) trong `functions/_lib/ads.js`.

Biến trên Cloudflare: `ADS_CLIENT_ID`, `ADS_CLIENT_SECRET`, `ADS_CUSTOMER_ID`, và `ADS_LOGIN_CUSTOMER_ID` (mã MCC, chỉ khi tài khoản Ads nằm dưới MCC đó, không thì gây lỗi 403); `ADS_DEVELOPER_TOKEN` không bắt buộc (từ 9/2026 Google tính quyền theo Cloud project). Redirect URI của OAuth
client phải là `https://vessca.com/admin/`. Vào trang rồi bấm **Kết nối Google Ads**;
refresh token được lưu trong D1 (bảng `ads_cfg`), không nằm trong kho mã.

---

## Đặt lịch từ website

Khách điền form ở cuối trang chủ → đơn chạy về `/api/booking` của chính
website này. Không qua dịch vụ bên ngoài nào.

```
Khách bấm Gửi
        ↓
Đơn lưu vào D1 (vessca-bookings)   ← không bao giờ mất, kể cả khi mail hỏng
        ↓
Email báo về hộp thư của tiệm
        ↓
Phần mềm ở tiệm hỏi /api/booking/new vài chục giây một lần
```

Xem toàn bộ đơn ở **https://vessca.com/admin/bookings**.

### Nối phần mềm ở tiệm vào

Trang **Đặt lịch** trong admin có sẵn một chuỗi *chìa khoá*. Phần mềm ở tiệm
gửi kèm chuỗi đó trong header `X-Vessca-Key` là lấy được đơn:

```
GET  https://vessca.com/api/booking/new?since=<mã đơn cuối đã lấy>
POST https://vessca.com/api/booking/seen      { "ids": [12,13], "status": "da_xac_nhan" }
```

`/api/booking/new` trả về `bookings` (các đơn mới hơn `since`) và `lastId` —
lần hỏi sau cứ truyền `lastId` vào `since` là không sót, không trùng.

Chìa khoá được tính ra từ `SESSION_SECRET`, nên **không nằm trong mã nguồn**.
Đổi `SESSION_SECRET` trên Cloudflare là chìa khoá cũ hết hiệu lực ngay.

### Bindings bắt buộc trên Cloudflare

| Binding | Loại | Trỏ tới |
|---|---|---|
| `BOOKINGS` | D1 | cơ sở dữ liệu `vessca-bookings` |
| `NOTIFY_EMAIL` | Send email | `lamiesnail@gmail.com` (đã xác minh trong Email Routing) |

Hai cái này khai sẵn trong `wrangler.jsonc`, Cloudflare tự gắn khi build.

---

## Cách hệ thống hoạt động

```
Bạn bấm Lưu ở /admin
        ↓
File được ghi vào kho GitHub
        ↓
Cloudflare thấy có thay đổi, tự chạy build.mjs
        ↓
Bài viết thành trang HTML tĩnh + sitemap + RSS
        ↓
vessca.com cập nhật (~1 phút)
```

Vì mọi thay đổi đều đi qua GitHub nên **luôn có lịch sử và quay lui được** —
kể cả khi bạn thả nhầm một file HTML hỏng.

---

## Chạy thử trên máy

```bash
npm install
npm run build        # dựng vào thư mục dist/
npx wrangler pages dev dist   # mở http://localhost:8788
```

Muốn thử cả trang admin ở máy: tạo file `.dev.vars` với 5 biến ở bảng trên.
File này đã được loại khỏi git nên không bị lộ.

## Xếp hạng Google Maps theo khu vực (/admin/xep-hang)

Bản đồ lưới: đứng ở từng điểm quanh tiệm (bán kính 1–10 km) gõ một từ khoá thì tiệm đứng thứ mấy
(top 20). Dùng Places API (New) Text Search chỉ xin `places.id` nên thuộc SKU "Essentials (IDs Only)",
không giới hạn và không tính tiền. Biến trên Cloudflare: `PLACES_API_KEY` (bắt buộc, dạng Secret),
`PLACES_PLACE_ID` (tuỳ chọn; không điền thì tự tìm tiệm theo tên + toạ độ). Mã: `functions/_lib/xep-hang*.js`.
