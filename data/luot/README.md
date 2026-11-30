# Số lượt truy cập thật (data/luot/)

`latest.json` do chính website tự ghi vào đây mỗi sáng 7 giờ (giờ Việt Nam),
từ kho D1 `vessca-bookings`, bảng `tk_luot`. Mã nguồn: hàm `xuatLuot()` trong
`functions/_lib/thong-ke.js`, gọi từ `worker.js`.

**Vì sao cần file này.** `data/gsc/` chỉ có số của Google Tìm kiếm. Mà 5 tuần
số liệu Search Console đã cho thấy tìm kiếm không ra khách: web đứng hạng 1-3
cho "tiệm nail gần đây" mà 0 nhấp, vì khối bản đồ trả lời thay. Đường có thể
ra khách là Google Maps → website, và số đó chỉ nằm trong D1, sau mật khẩu
trang quản trị. Mỗi phiên xem SEO hằng tuần là một phiên mới, không đăng nhập
được, nên suốt 5 tuần chỉ đọc được đúng cái kênh đã biết là không ăn thua.
File này để tuần sau đọc được kênh còn lại.

**Trong file chỉ có số đã cộng dồn.** Không có IP, không có mã khách, không có
tên hay số điện thoại người đặt lịch — chỉ đếm số đơn. Để công khai được.

Các mục chính:

| Mục | Nghĩa |
|---|---|
| `tong` | 28 ngày gần nhất: lượt xem, số người, số lần bấm nút |
| `saiGon` | phần của khách Cloudflare thấy là ở TP.HCM — khách có thể tới tiệm thật |
| `nut` / `nutSaiGon` | nút nào được bấm: Gọi điện, Chỉ đường, Nút đặt lịch… |
| `nguon` | khách đến từ đâu (từ 30/11/2026 tách Google Tìm kiếm / Google Maps) |
| `don` | số đơn đặt lịch gửi từ web, trong kỳ và từ trước tới nay |
| `theoNgay` | 90 ngày, để tuần sau so được chứ không chỉ thấy một con số |

**Lưu ý khi đọc `nguon`:** Google Maps trên điện thoại phần lớn không gửi
referrer, nên khách từ bản đồ hiện rơi vào dòng "Vào thẳng". Chỉ khi chủ tiệm
sửa link website trong hồ sơ Google Business thành `https://vessca.com/?nguon=ban-do`
thì mới có dòng "Google Maps (hồ sơ tiệm)" đếm chắc chắn.
