/**
 * Trang /admin/quang-cao — xem số liệu Google Ads và thao tác.
 * Mọi nút thao tác gửi tới /admin/quang-cao/lam, nơi luôn hiện màn xác nhận trước.
 */
import { shell } from './pages.js';
import { TRAN_NGAN_SACH, TRAN_GIA_THAU, BIEN_BAT_BUOC } from './ads.js';
import goiY from '../../data/ads/tu-khoa-nghien-cuu.json' with { type: 'json' };
import gsc from '../../data/gsc/latest.json' with { type: 'json' };

const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const so = (n) => Number(n || 0).toLocaleString('vi-VN');
const d = (n) => `${so(n)}đ`;
const pct = (x) => (x == null ? '—' : `${Math.round(x * 100)}%`);
const ok = (x) => Array.isArray(x) && x.length;
const loi = (x) => (x && x.loi ? `<p class="muted" style="color:#a33">Không lấy được phần này: ${esc(x.loi)}</p>` : '');
const TRANG_THAI = { ENABLED: 'đang chạy', PAUSED: 'tạm dừng' };

const CSS = `<style>
.tk-o{padding:16px 18px}.tk-big{font-size:30px;font-weight:700;line-height:1.2;margin:4px 0}
.tk-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.tk-grid .card{margin:0!important}
.tk-t{width:100%;border-collapse:collapse}.tk-t th{font-size:12.5px;color:var(--soft);font-weight:500;text-align:right;padding:4px}.tk-t th.tk-k{text-align:left}
.tk-t td{padding:6px 4px;border-bottom:1px solid var(--line);font-size:14px;vertical-align:middle}
.tk-k{position:relative;word-break:break-word}.tk-b{display:block;height:4px;background:#111;border-radius:2px;margin-top:4px;opacity:.75}
.tk-n{text-align:right;white-space:nowrap;padding-left:12px!important}
.qc-f{display:inline-flex;gap:6px;align-items:center;margin:0}.qc-f input[type=text]{width:96px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;font-size:14px}
.qc-f label,.qc-tao label{display:block;font-size:13.5px;margin:10px 0 4px;color:var(--soft)}
.qc-tao input[type=text],.qc-tao textarea{width:100%;padding:9px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px}
.qc-tao textarea{min-height:90px}.qc-box{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0;background:#fafafa}
.qc-ok{background:#e7f5ec;border-color:#bfe0cb}.qc-bad{background:#f6eaea;border-color:#e3c4c4}
</style>`;

export function trangQuangCao({ tinhTrang, thieu = [], data, tuKhoaHoi, msg, loiMsg, che, tren = '', googlePane = '', metaPane = '' }) {
  const dau = `${CSS}<h1 style="margin-bottom:6px">Quảng cáo Google</h1>
${msg ? `<div class="qc-box qc-ok">${esc(msg)}</div>` : ''}${loiMsg ? `<div class="qc-box qc-bad">${esc(loiMsg)}</div>` : ''}`;

  if (tinhTrang === 'thieuBien') {
    return shell({ title: 'Quảng cáo', active: 'quangcao', body: `${dau}
<div class="card"><h2>Còn thiếu cấu hình trên Cloudflare</h2>
<p>Vào Cloudflare → Workers &amp; Pages → vessca-web → Settings → Variables and Secrets, thêm các biến sau rồi tải lại trang:</p>
<ul style="margin-left:20px;line-height:1.8">${thieu.map((k) => `<li><code>${esc(k)}</code></li>`).join('')}</ul>
<p class="muted">Cần: ${BIEN_BAT_BUOC.join(', ')}. Mã developer token không còn bắt buộc (Google đã chuyển sang tính quyền theo Cloud project). Nếu truy cập qua tài khoản quản lý thì thêm <code>ADS_LOGIN_CUSTOMER_ID</code> (mã MCC, 10 số). Mã nhập không có dấu gạch.</p></div>` });
  }
  if (tinhTrang === 'chuaKetNoi') {
    return shell({ title: 'Quảng cáo', active: 'quangcao', body: `${dau}
<div class="card"><h2>Kết nối với tài khoản Google Ads</h2>
<p>Bấm nút dưới, đăng nhập đúng tài khoản Google đang quản lý Ads của tiệm và chọn Cho phép. Sau đó trang này tự có số liệu.</p>
<a class="btn" href="/admin/quang-cao/ket-noi">Kết nối Google Ads</a></div>` });
  }
  if (tinhTrang === 'loi') {
    return shell({ title: 'Quảng cáo', active: 'quangcao', body: `${dau}<div class="card"><h2>Không đọc được số liệu</h2><p>${esc(loiMsg || '')}</p>
<p class="muted">Nếu lỗi nhắc Cloud project chưa được duyệt, cần xin quyền Explorer cho Cloud project của OAuth client. Lỗi khác thì thử bấm Kết nối lại.</p>
<a class="btn ghost" href="/admin/quang-cao/ket-noi">Kết nối lại</a></div>` });
  }

  const ngay = ok(data.theoNgay) ? data.theoNgay : [];
  const tongChi = ngay.reduce((a, r) => a + r.chi, 0);
  const tongBam = ngay.reduce((a, r) => a + r.bam, 0);
  const tongHien = ngay.reduce((a, r) => a + r.hienRa, 0);
  const maxChi = Math.max(1, ...ngay.map((r) => r.chi));
  const o = (n, g, p = '') => `<div class="card tk-o"><div class="muted">${n}</div><div class="tk-big">${g}</div>${p ? `<div class="muted">${p}</div>` : ''}</div>`;
  const hang = new Map((gsc.queries || []).map((r) => [String(r.query).toLowerCase(), r.position]));
  const hangTN = (t) => { const h = hang.get(String(t).toLowerCase()); return h ? String(h).replace('.', ',') : '—'; };
  const hidden = (o2) => Object.entries(o2).map(([k, v]) => `<input type="hidden" name="${esc(k)}" value="${esc(v)}">`).join('');

  const bangNgay = ngay.length
    ? `<table class="tk-t"><tr><th class="tk-k">Ngày</th><th class="tk-n">Chi</th><th class="tk-n">Bấm</th><th class="tk-n">Hiện ra</th></tr>${[...ngay].reverse().map((r) =>
      `<tr><td class="tk-k">${esc(r.ngay.split('-').reverse().join('/'))}<span class="tk-b" style="width:${Math.round((r.chi / maxChi) * 100)}%"></span></td><td class="tk-n">${d(r.chi)}</td><td class="tk-n">${so(r.bam)}</td><td class="tk-n">${so(r.hienRa)}</td></tr>`).join('')}</table>`
    : loi(data.theoNgay) || '<p class="muted">Chưa có dữ liệu.</p>';

  const bangCD = ok(data.chienDich)
    ? `<table class="tk-t"><tr><th class="tk-k">Chiến dịch</th><th class="tk-n">Ngân sách/ngày</th><th class="tk-n">Chi 30 ngày</th><th class="tk-n">Bấm</th><th class="tk-n">Giá/bấm</th><th class="tk-n">Thao tác</th></tr>${data.chienDich.map((r) => {
      const bat = r.trangThai === 'ENABLED';
      return `<tr><td class="tk-k">${esc(r.ten)} <span class="muted">· ${esc(TRANG_THAI[r.trangThai] || r.trangThai)}${r.loai === 'SMART' ? ' · Thông minh' : ''}</span></td>
<td class="tk-n"><form class="qc-f" method="post" action="/admin/quang-cao/lam">${hidden({ hanhDong: 'ngan-sach', id: r.nganSachId, ten: r.ten, cu: r.nganSachNgay })}<input type="text" name="soTien" value="${r.nganSachNgay}" inputmode="numeric" aria-label="Ngân sách mỗi ngày"><button class="btn ghost sm">Đổi</button></form></td>
<td class="tk-n">${d(r.chi)}</td><td class="tk-n">${so(r.bam)}</td><td class="tk-n">${d(r.cpcTb)}</td>
<td class="tk-n"><form class="qc-f" method="post" action="/admin/quang-cao/lam">${hidden({ hanhDong: 'trang-thai', id: r.id, ten: r.ten, nganSach: r.nganSachNgay, trangThai: bat ? 'PAUSED' : 'ENABLED' })}<button class="btn ${bat ? 'danger' : ''} sm">${bat ? 'Tạm dừng' : 'Bật'}</button></form></td></tr>`;
    }).join('')}</table><p class="muted" style="margin-top:8px">Mọi nút đổi đều hiện màn xác nhận ghi rõ số tiền trước khi chạy. Ngân sách tối đa ${d(TRAN_NGAN_SACH)}/ngày.</p>`
    : loi(data.chienDich) || '<p class="muted">Chưa có chiến dịch.</p>';

  const bangTK = ok(data.tuKhoa)
    ? `<table class="tk-t"><tr><th class="tk-k">Từ khoá</th><th class="tk-n">Giá thầu tối đa</th><th class="tk-n">Chi</th><th class="tk-n">Bấm</th><th class="tk-n">Giá/bấm</th><th class="tk-n">Hiện ở đầu trang</th><th class="tk-n">Hiện ở vị trí 1</th><th class="tk-n">Hạng tự nhiên</th></tr>${data.tuKhoa.map((r) =>
      `<tr><td class="tk-k">${esc(r.tu)}</td><td class="tk-n"><form class="qc-f" method="post" action="/admin/quang-cao/lam">${hidden({ hanhDong: 'gia-thau', id: r.id, ten: r.tu, cu: r.giaThau })}<input type="text" name="soTien" value="${r.giaThau}" inputmode="numeric" aria-label="Giá thầu"><button class="btn ghost sm">Đổi</button></form></td><td class="tk-n">${d(r.chi)}</td><td class="tk-n">${so(r.bam)}</td><td class="tk-n">${d(r.cpcTb)}</td><td class="tk-n">${pct(r.dauTrang)}</td><td class="tk-n">${pct(r.dauTrangTuyetDoi)}</td><td class="tk-n">${hangTN(r.tu)}</td></tr>`).join('')}</table>`
    : ok(data.cumTu)
      ? `<p class="muted" style="margin-bottom:8px">Chiến dịch Thông minh của Google không cho xem hay chỉnh từng từ khoá, chỉ cho xem khách đã gõ gì.</p><table class="tk-t"><tr><th class="tk-k">Khách gõ</th><th class="tk-n">Bấm</th><th class="tk-n">Hiện ra</th><th class="tk-n">Hạng tự nhiên</th></tr>${data.cumTu.map((r) =>
        `<tr><td class="tk-k">${esc(r.tu)}</td><td class="tk-n">${so(r.bam)}</td><td class="tk-n">${so(r.hienRa)}</td><td class="tk-n">${hangTN(r.tu)}</td></tr>`).join('')}</table>`
      : (loi(data.tuKhoa) || loi(data.cumTu) || '<p class="muted">Chưa có dữ liệu từ khoá.</p>');

  const bangGia = ok(data.giaThau)
    ? `<table class="tk-t"><tr><th class="tk-k">Từ khoá</th><th class="tk-n">Lượt tìm/tháng</th><th class="tk-n">Cạnh tranh</th><th class="tk-n">Giá thầu lên đầu trang</th></tr>${data.giaThau.slice(0, 15).map((r) =>
      `<tr><td class="tk-k">${esc(r.tu)}</td><td class="tk-n">${so(r.luotTimThang)}</td><td class="tk-n">${esc(r.canhTranh || '—')}</td><td class="tk-n">${d(r.thauThap)} – ${d(r.thauCao)}</td></tr>`).join('')}</table>
<p class="muted" style="margin-top:8px">Giá thầu là mức Google ước tính cho mỗi lượt bấm (thấp – cao). Giá thật mỗi lượt thường thấp hơn.</p>`
    : `${loi(data.giaThau)}<p class="muted" style="margin:8px 0">Trong lúc Google chưa cho xem trực tiếp, đây là giá đã tra sẵn ngày ${esc(goiY.ngay.split('-').reverse().join('/'))} (mỗi lượt bấm, thấp – cao):</p>
<table class="tk-t"><tr><th class="tk-k">Từ khoá</th><th class="tk-n">Lượt tìm/tháng</th><th class="tk-n">Giá thầu lên đầu trang</th></tr>${goiY.nen.map((r) => `<tr><td class="tk-k">${esc(r.tu)}</td><td class="tk-n">${esc(r.luotTim)}</td><td class="tk-n">${d(r.thau[0])} – ${d(r.thau[1])}</td></tr>`).join('')}</table>`;

  const formHoi = `<form method="get" action="/admin/quang-cao" style="margin-top:12px"><label class="muted" for="tk">Hỏi giá một từ khoá khác (mỗi dòng một từ, tối đa 10):</label>
<textarea id="tk" name="tk" rows="3" style="width:100%;padding:8px;border:1px solid var(--line);border-radius:8px;font:inherit">${esc((tuKhoaHoi || []).join('\n'))}</textarea><button class="btn ghost sm" style="margin-top:6px">Xem giá</button></form>`;

  const gia = (t) => `${d(t[0])} – ${d(t[1])}`;
  const khachGo = (tu) => (ok(data.cumTu) ? data.cumTu.filter((r) => r.tu.toLowerCase().includes(tu)).reduce((a, r) => a + r.bam, 0) : null);
  const nhom = (ten, mau, ds, cot) => `<h3 style="margin:16px 0 6px;font-size:15px">${ten}</h3><table class="tk-t"><tr><th class="tk-k">Từ khoá</th>${cot ? '<th class="tk-n">Lượt tìm/tháng</th>' : ''}<th class="tk-n">Giá/lượt bấm</th><th class="tk-n">Khách đã gõ (30 ngày)</th><th class="tk-k">Vì sao</th></tr>${ds.map((r) => {
    const k = khachGo(r.tu);
    return `<tr><td class="tk-k"><b>${esc(r.tu)}</b></td>${cot ? `<td class="tk-n">${esc(r.luotTim || '')}</td>` : ''}<td class="tk-n">${gia(r.thau)}</td><td class="tk-n">${k == null ? '—' : `${so(k)} bấm`}</td><td class="tk-k muted">${esc(r.lyDo)}</td></tr>`;
  }).join('')}</table>`;
  const bangNC = che === 'nc' || che === 'goiy'
    ? `<div class="qc-box" style="margin-top:14px"><div class="muted">Nghiên cứu ngày ${esc(goiY.ngay.split('-').reverse().join('/'))}. ${esc(goiY.nguon)}. ${esc(goiY.ghiChu)}</div>
${nhom('Nên chạy trước (khách đang tìm tiệm, dễ ra đơn)', '', goiY.nen, true)}${nhom('Chọn lọc', '', goiY.chonLoc, true)}${nhom('Không nên chạy', '', goiY.khongNen, false)}
<p class="muted" style="margin-top:12px">Ngân sách gợi ý: ${d(goiY.chienDichMau.nganSach)}/ngày (khoảng ${d(goiY.chienDichMau.nganSach * 30)}/tháng), giá thầu tối đa ${d(goiY.chienDichMau.giaThau)}/lượt. Giá thật mỗi lượt của tiệm 30 ngày qua khoảng ${tongBam ? d(Math.round(tongChi / tongBam)) : '—'}. Chưa có số liệu khách đặt lịch từ quảng cáo nên chưa tính được giá mỗi đơn.</p></div>
<div class="qc-box"><b>Chiến lược để hơn đối thủ</b>
<h3 style="margin:10px 0 4px;font-size:15px">Điểm mạnh nên nhấn trong quảng cáo</h3><ul style="margin-left:20px;line-height:1.7">${goiY.chienLuoc.diemManh.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>
<h3 style="margin:10px 0 4px;font-size:15px">Nên làm gì</h3><ul style="margin-left:20px;line-height:1.7">${goiY.chienLuoc.viecNenLam.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>
<h3 style="margin:10px 0 4px;font-size:15px">Giờ và ngày chạy</h3><p>${esc(goiY.chienLuoc.gioNgay.goiY)}</p><p class="muted">${esc(goiY.chienLuoc.gioNgay.lyDo)}</p>
<h3 style="margin:10px 0 4px;font-size:15px">Đối thủ</h3><p>${esc(goiY.chienLuoc.doiThu)}</p></div>
`
    : '';
  const cardGoiY = `<div class="card" id="nc"><h2>Từ khoá dễ ra đơn</h2>
<p class="muted">Danh sách đã tra sẵn trong Công cụ lập kế hoạch từ khoá của Google Ads cho tiệm ở Bình Thạnh, kèm giá mỗi lượt bấm. Hai nút dưới chỉ xem và soạn nháp, không đổi gì trong tài khoản Ads, không tốn tiền.</p>
<p style="margin-top:10px"><a class="btn ${che === 'nc' ? '' : 'ghost'}" href="/admin/quang-cao?che=nc#nc">Nghiên cứu từ khoá</a> <a class="btn" href="/admin/quang-cao?che=goiy#tao">Gợi ý chiến dịch</a></p>${bangNC}</div>`;
  const m = che === 'goiy' ? goiY.chienDichMau : {};
  const tkMau = che === 'goiy' ? goiY.nen.map((r) => r.tu).join('\n') : '';
  const ltMau = che === 'goiy' ? goiY.loaiTru.join('\n') : '';
  const formTao = `<details class="card" id="tao" ${che === 'goiy' ? 'open' : ''}><summary style="cursor:pointer;font-weight:600;font-size:17px">Tạo chiến dịch Tìm kiếm mới</summary>
<p class="muted" style="margin-top:8px">Chiến dịch tạo ra ở trạng thái <b>tạm dừng</b>, chưa tốn tiền. Bật là bước riêng ở bảng Chiến dịch. Khu vực TP. Hồ Chí Minh, tiếng Việt, chỉ hiện trên Google Tìm kiếm.</p>
${che === 'goiy' ? '<div class="qc-box qc-ok">Đây là bản nháp gợi ý từ nghiên cứu từ khoá. Chị đọc, sửa tuỳ ý, rồi bấm Xem lại. Chưa có gì được tạo.</div>' : ''}
<form class="qc-tao" method="post" action="/admin/quang-cao/lam"><input type="hidden" name="hanhDong" value="tao-chien-dich">
<label>Tên chiến dịch</label><input type="text" name="ten" placeholder="Nail Bình Thạnh" value="${esc(m.ten)}">
<label>Ngân sách mỗi ngày (đồng, tối đa ${so(TRAN_NGAN_SACH)})</label><input type="text" name="nganSach" inputmode="numeric" placeholder="30000" value="${esc(m.nganSach)}">
<label>Giá thầu tối đa mỗi lượt bấm (đồng, tối đa ${so(TRAN_GIA_THAU)})</label><input type="text" name="giaThau" inputmode="numeric" placeholder="3000" value="${esc(m.giaThau)}">
<label>Từ khoá (mỗi dòng một từ, khớp cụm từ)</label><textarea name="tuKhoa" placeholder="tiệm nail bình thạnh&#10;nail hàn quốc bình thạnh">${esc(tkMau)}</textarea>
<label>Từ khoá loại trừ (không muốn hiện khi khách gõ, mỗi dòng một từ, không bắt buộc)</label><textarea name="loaiTru" placeholder="tại nhà&#10;dụng cụ">${esc(ltMau)}</textarea>
<label>Tiêu đề quảng cáo (mỗi dòng một tiêu đề, 3 đến 15 dòng, mỗi dòng tối đa 30 ký tự)</label><textarea name="tieuDe" placeholder="VESSCA Korean Nail Lounge&#10;Nail Hàn Quốc Bình Thạnh&#10;Đặt lịch nail dễ dàng">${esc((m.tieuDe || []).join("\n"))}</textarea>
<label>Mô tả (mỗi dòng một mô tả, 2 đến 4 dòng, mỗi dòng tối đa 90 ký tự)</label><textarea name="moTa" placeholder="Tiệm nail phong cách Hàn Quốc tại Bình Thạnh. Đặt lịch online nhanh chóng.&#10;Sơn gel, nối móng, gội đầu dưỡng sinh. Xem bảng giá trên website.">${esc((m.moTa || []).join("\n"))}</textarea>
<label>Trang đích (trang trên vessca.com)</label><input type="text" name="url" value="${esc(m.url || 'https://vessca.com/')}" style="width:100%">
<p style="margin-top:12px"><button class="btn">Xem lại trước khi tạo</button></p></form></details>`;

  return shell({
    title: 'Quảng cáo', active: 'quangcao', wide: true,
    body: `${dau}
<p class="muted" style="margin-bottom:14px">Cập nhật ${esc(new Date(data.capNhat).toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' }))} (số liệu 30 ngày gần nhất, Google có thể trễ vài giờ). <a href="/admin/quang-cao/ket-noi">Kết nối lại</a></p>
${tren}
<div id="pane-google">${googlePane}
<div class="tk-grid">${o('Đã chi (30 ngày)', d(tongChi))}${o('Lượt bấm', so(tongBam), tongBam ? `${d(Math.round(tongChi / tongBam))} mỗi lượt` : '')}${o('Hiện ra', so(tongHien))}</div>
<div style="margin-top:18px"></div><div class="card"><h2>Mua từ khoá này cần bao nhiêu tiền</h2>${bangGia}${formHoi}</div>
${cardGoiY}
<div class="card"><h2>Chiến dịch</h2>${bangCD}</div>
<details class="card"><summary style="cursor:pointer;font-weight:600;font-size:17px">Chi từng ngày (bấm để mở)</summary><div style="margin-top:10px">${bangNgay}</div></details>
<p class="muted" style="margin:6px 0 14px">Danh sách đầy đủ từ khoá đang mua, tốn bao nhiêu và đứng hạng mấy trong khu vực: xem ở <a href="/admin/thong-ke">Thống kê</a>.</p>
<details class="card"><summary style="cursor:pointer;font-weight:600;font-size:17px">Chỉnh giá thầu từng từ khoá (bấm để mở)</summary><div style="margin-top:10px">${bangTK}</div></details>
${formTao}</div>
<div id="pane-meta" hidden>${metaPane}</div>`,
  });
}

/** Màn hình xem lại + xác nhận (chưa chạy gì) */
export function trangXacNhan({ f, kq }) {
  const giu = Object.entries(f).filter(([k]) => k !== 'xacNhan').map(([k, v]) => `<input type="hidden" name="${esc(k)}" value="${esc(v)}">`).join('');
  return shell({ title: 'Xác nhận', active: 'quangcao', body: `${CSS}<h1 style="margin-bottom:10px">Xác nhận trước khi chạy</h1>
<div class="card"><ul style="margin-left:20px;line-height:1.8">${kq.tomTat.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>
<div class="qc-box"><b>Về tiền:</b> ${esc(kq.tien)}</div>
<form method="post" action="/admin/quang-cao/lam">${giu}<input type="hidden" name="xacNhan" value="1">
<button class="btn">Xác nhận, làm ngay</button> <a class="btn ghost" href="/admin/quang-cao">Huỷ</a></form></div>` });
}
