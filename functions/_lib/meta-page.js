/** Trang /admin/meta — chi phí quảng cáo Meta đã chạy. */
import { shell } from './pages.js';

const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const so = (n) => Number(n || 0).toLocaleString('vi-VN');
const d = (n) => `${so(n)}đ`;
const dmy = (s) => String(s).split('-').reverse().join('/');

/** Thẻ so sánh chi tháng này: Google Ads | Meta | Tổng. g, m = số đồng hoặc null nếu không đọc được */
export function theChiThang({ thang, google, meta, loiGoogle = '', loiMeta = '' }) {
  const [y, mo] = thang.split('-');
  const cot = (ten, v, loi, link) => `<div><div class="muted">${ten}</div><div style="font-size:26px;font-weight:700;margin:4px 0">${v == null ? '—' : d(v)}</div>${loi ? `<div class="muted" style="color:#a33">${esc(loi)}</div>` : `<a class="muted" href="${link}">Xem chi tiết</a>`}</div>`;
  const tong = (google || 0) + (meta || 0);
  return `<div class="card"><h2>Chi quảng cáo tháng ${Number(mo)}/${y}</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px">${cot('Google Ads', google, loiGoogle, '/admin/quang-cao')}${cot('Meta', meta, loiMeta, '/admin/meta')}<div><div class="muted">Tổng cộng</div><div style="font-size:26px;font-weight:700;margin:4px 0">${d(tong)}</div>${google == null || meta == null ? '<div class="muted">Chưa gồm phần không đọc được</div>' : ''}</div></div></div>`;
}

/** Bảng từng tháng: tổng chi + hiệu suất (bấm, giá/bấm, tỉ lệ bấm) theo nguồn */
export function bangTheoThang({ thangs, google, meta, loiGoogle = '', loiMeta = '' }) {
  const ct = (a) => (a ? `${d(a.chi)}<div class="muted" style="font-size:12.5px">${so(a.bam)} bấm · ${a.bam ? d(Math.round(a.chi / a.bam)) : '—'}/bấm${a.hienRa ? ` · ${(a.bam / a.hienRa * 100).toFixed(1).replace('.', ',')}%` : ''}</div>` : '—');
  const hang = thangs.map((t) => {
    const g = google?.[t], m = meta?.[t];
    const tong = (g?.chi || 0) + (m?.chi || 0), bam = (g?.bam || 0) + (m?.bam || 0);
    return `<tr><td style="padding:8px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right">${ct(g)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right">${ct(m)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${d(tong)}</b>${bam ? `<div class="muted" style="font-size:12.5px">${d(Math.round(tong / bam))}/bấm</div>` : ''}</td></tr>`;
  }).join('');
  return `<div class="card"><h2>Chi phí và hiệu suất theo tháng</h2>
<table style="width:100%;border-collapse:collapse"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Google Ads</th><th style="text-align:right;padding:4px">Meta</th><th style="text-align:right;padding:4px">Tổng</th></tr>${hang}</table>
<p class="muted" style="margin-top:8px">Dòng nhỏ: lượt bấm · giá mỗi bấm · tỉ lệ bấm (bấm/hiện ra). Meta gồm cả khoản nhập tay (không có số bấm).${loiGoogle ? ` Google không đọc được: ${esc(loiGoogle)}.` : ''}${loiMeta ? ` Meta không đọc được: ${esc(loiMeta)}.` : ''}</p></div>`;
}

export function trangMeta({ coApi, api, loiApi, nguon = [], tay, msg, loiMsg, homNay, the = '' }) {
  const tongApi = (api || []).reduce((a, r) => a + r.chi, 0);
  const tongTay = tay.reduce((a, r) => a + r.so_tien, 0);
  const bam = (api || []).reduce((a, r) => a + r.bam, 0);
  const hien = (api || []).reduce((a, r) => a + r.hienRa, 0);

  const theoCD = new Map();
  for (const r of api || []) {
    const a = theoCD.get(r.chienDich) || { ten: r.chienDich, chi: 0, bam: 0, hienRa: 0 };
    a.chi += r.chi; a.bam += r.bam; a.hienRa += r.hienRa; theoCD.set(r.chienDich, a);
  }
  const bangCD = [...theoCD.values()].sort((a, b) => b.chi - a.chi);
  const o = (n, g, p = '') => `<div class="card" style="padding:16px 18px;margin:0"><div class="muted">${n}</div><div style="font-size:28px;font-weight:700;margin:4px 0">${g}</div>${p ? `<div class="muted">${p}</div>` : ''}</div>`;
  const tb = 'width:100%;border-collapse:collapse';
  const td = 'padding:6px 4px;border-bottom:1px solid var(--line);font-size:14px';
  const tr = `${td};text-align:right;white-space:nowrap;padding-left:12px`;

  const khoiApi = !coApi
    ? `<div class="card"><h2>Tự lấy từ Meta (chưa bật)</h2><p class="muted">Muốn trang tự cập nhật, thêm 2 biến trên Cloudflare (Settings → Variables and Secrets): <code>META_ACCESS_TOKEN</code> (token System User có quyền <code>ads_read</code>) và <code>META_AD_ACCOUNT_ID</code> (mã tài khoản quảng cáo). Trong lúc đó, nhập tay số đã chạy ở bên dưới.</p></div>`
    : loiApi
      ? `<div class="qc-box" style="border:1px solid #e3c4c4;background:#f6eaea;border-radius:10px;padding:14px 16px;margin:12px 0">Không đọc được từ Meta: ${esc(loiApi)}</div>`
      : `<div class="card"><h2>Từ Meta (90 ngày gần nhất)</h2>
<p class="muted" style="margin-bottom:8px">Đã đọc ${nguon.length} tài khoản quảng cáo: ${nguon.map((n) => `${esc(n.tk.replace('act_', ''))} (${n.soDong} dòng)`).join(', ') || '—'}</p>
${bangCD.length ? `<table style="${tb}"><tr><th style="${td};text-align:left">Chiến dịch</th><th style="${tr}">Đã chi</th><th style="${tr}">Bấm</th><th style="${tr}">Hiện ra</th></tr>${bangCD.map((r) => `<tr><td style="${td}">${esc(r.ten)}</td><td style="${tr}">${d(r.chi)}</td><td style="${tr}">${so(r.bam)}</td><td style="${tr}">${so(r.hienRa)}</td></tr>`).join('')}</table>` : '<p class="muted">Meta chưa ghi nhận chi phí nào trong 90 ngày qua.</p>'}
<details style="margin-top:10px"><summary style="cursor:pointer">Chi từng ngày</summary><table style="${tb};margin-top:8px">${[...api].sort((a, b) => b.ngay.localeCompare(a.ngay)).map((r) => `<tr><td style="${td}">${dmy(r.ngay)} · ${esc(r.chienDich)}</td><td style="${tr}">${d(r.chi)}</td></tr>`).join('')}</table></details></div>`;

  return shell({
    title: 'Quảng cáo Meta', active: 'meta', wide: true,
    body: `<h1 style="margin-bottom:6px">Quảng cáo Meta (Facebook / Instagram)</h1>
<p class="muted" style="margin-bottom:12px"><a href="/admin/quang-cao">← Quảng cáo Google</a></p>
${msg ? `<div class="card" style="background:#e7f5ec">${esc(msg)}</div>` : ''}${loiMsg ? `<div class="card" style="background:#f6eaea">${esc(loiMsg)}</div>` : ''}
${the}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:16px">
${o('Tổng đã chi', d(tongApi + tongTay), 'tự động + nhập tay')}${coApi && !loiApi ? o('Từ Meta (90 ngày)', d(tongApi), bam ? `${so(bam)} bấm · ${so(hien)} hiện ra` : '') : ''}${o('Nhập tay', d(tongTay), `${tay.length} khoản`)}</div>
${khoiApi}
<div class="card"><h2>Nhập tay chi phí đã chạy</h2>
<form method="post" action="/admin/meta/them" style="display:flex;flex-wrap:wrap;gap:10px;align-items:end">
<label>Ngày<br><input type="date" name="ngay" value="${esc(homNay)}" max="${esc(homNay)}" required style="padding:8px;border:1px solid var(--line);border-radius:8px"></label>
<label>Số tiền (đồng)<br><input type="text" name="soTien" inputmode="numeric" placeholder="150000" required style="padding:8px;border:1px solid var(--line);border-radius:8px"></label>
<label>Ghi chú<br><input type="text" name="ghiChu" maxlength="120" placeholder="Bài tăng tương tác 12/12" style="padding:8px;border:1px solid var(--line);border-radius:8px;width:240px"></label>
<button class="btn">Lưu</button></form>
${tay.length ? `<table style="${tb};margin-top:14px">${tay.map((r) => `<tr><td style="${td}">${dmy(r.ngay)}${r.ghi_chu ? ` · ${esc(r.ghi_chu)}` : ''}</td><td style="${tr}">${d(r.so_tien)}</td><td style="${tr}"><form method="post" action="/admin/meta/xoa" style="margin:0"><input type="hidden" name="id" value="${r.id}"><button class="btn ghost sm">Xoá</button></form></td></tr>`).join('')}</table>` : '<p class="muted" style="margin-top:10px">Chưa có khoản nhập tay nào.</p>'}
<p class="muted" style="margin-top:8px">Nếu đã bật tự lấy từ Meta, đừng nhập tay trùng những ngày Meta đã có, kẻo bị cộng hai lần.</p></div>`,
  });
}
