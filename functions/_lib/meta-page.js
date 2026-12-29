/** Chi quảng cáo Google | Meta + doanh thu (hiện trong /admin/quang-cao). */
const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const so = (n) => Number(n || 0).toLocaleString('vi-VN');
const d = (n) => `${so(n)}đ`;
const pt = (a, b) => (b ? `${(a / b * 100).toFixed(1).replace('.', ',')}%` : '—');
const big = (v, sub = '') => `<div style="font-size:28px;font-weight:700;margin:4px 0">${v}</div>${sub ? `<div class="muted" style="font-size:12.5px">${sub}</div>` : ''}`;
const hieuSuat = (a) => (a ? `${so(a.bam)} bấm · ${a.bam ? d(Math.round(a.chi / a.bam)) : '—'}/bấm${a.hienRa ? ` · ${pt(a.bam, a.hienRa)} tỉ lệ bấm` : ''}` : '');

/** Thẻ bấm chọn nguồn (tab): cùng cấu trúc, cùng chiều cao cho Google và Meta */
function the(ten, nut, mau, tong, loi, on) {
  return `<button type="button" class="qc-tab${on ? ' on' : ''}" data-tab="${nut}" style="--c:${mau}"><div class="muted">${ten}</div>
<div style="font-size:28px;font-weight:700;margin:4px 0">${tong ? d(tong.chi) : '—'}</div>
<div class="muted" style="font-size:12.5px;min-height:34px">${loi ? `<span style="color:#a33">${esc(loi)}</span>` : (tong ? hieuSuat(tong) : '')}</div>
<div class="muted" style="font-size:12.5px;margin-top:6px">Bấm để xem chi tiết ${nut === 'google' ? 'Google Ads' : 'Meta'} ↓</div></button>`;
}

/** Bảng chi từng tháng của một nguồn */
export function bangThangNguon(theoThang, thangs) {
  if (thangs.length < 2) return '';
  const hang = thangs.map((t) => { const a = theoThang?.[t]; return `<tr><td style="padding:7px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${a ? d(a.chi) : '—'}</b></td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right" class="muted">${a && (a.bam || a.hienRa) ? hieuSuat(a) : ''}</td></tr>`; }).join('');
  return `<div class="card"><h2>Chi từng tháng</h2><table style="width:100%;border-collapse:collapse"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Chi</th><th style="text-align:right;padding:4px">Hiệu suất</th></tr>${hang}</table></div>`;
}

/** Chi tiết Meta (hiện khi bấm thẻ Meta): từng tháng + từng chiến dịch trong kỳ */
export function chiTietMeta({ thangs, cacThang, m, dong = [], loi = '' }) {
  const trong = new Set(cacThang);
  const cd = {};
  for (const r of dong) {
    if (!trong.has(String(r.ngay).slice(0, 7))) continue;
    const a = cd[r.chienDich] || (cd[r.chienDich] = { chi: 0, bam: 0, hienRa: 0, tu: r.ngay, den: r.ngay });
    a.chi += r.chi; a.bam += r.bam; a.hienRa += r.hienRa; if (r.ngay < a.tu) a.tu = r.ngay; if (r.ngay > a.den) a.den = r.ngay;
  }
  const ds = Object.entries(cd).sort((x, y) => y[1].chi - x[1].chi);
  const hang = ds.map(([ten, a]) => `<tr><td class="tk-k">${esc(ten || '(không tên)')}<div class="muted" style="font-size:12px">${a.tu.split('-').reverse().join('/')} – ${a.den.split('-').reverse().join('/')}</div></td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${d(a.chi)}</b></td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${so(a.bam)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${so(a.hienRa)}</td></tr>`).join('');
  return `${loi ? `<div class="card"><p style="color:#a33">Meta không đọc được: ${esc(loi)}</p></div>` : ''}${bangThangNguon(m, thangs)}
<div class="card"><h2>Chiến dịch Meta (Facebook / Instagram)</h2>${hang ? `<table style="width:100%;border-collapse:collapse"><tr><th style="text-align:left;padding:4px">Chiến dịch</th><th style="text-align:right;padding:4px">Đã chi</th><th style="text-align:right;padding:4px">Lượt bấm</th><th style="text-align:right;padding:4px">Hiện ra</th></tr>${hang}</table><p class="muted" style="margin-top:8px">Tài khoản tính bằng US$ đã quy ra đồng theo tỉ giá ước tính.</p>` : '<p class="muted">Chưa có chiến dịch Meta nào trong kỳ này.</p>'}</div>`;
}

/** Trang tổng hợp: tổng chi + doanh thu, rồi hai thẻ bấm chọn nguồn Google | Meta */
export function tongHopQuangCao({ nhan, ky, thangs, g, m }) {
  const chi = (g.tong?.chi || 0) + (m.tong?.chi || 0);
  const thieu = !g.tong || !m.tong;
  const bam = (g.tong?.bam || 0) + (m.tong?.bam || 0);
  const hangDt = thangs.length > 1 ? `<table style="width:100%;border-collapse:collapse;margin-top:12px"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Google Ads</th><th style="text-align:right;padding:4px">Meta</th><th style="text-align:right;padding:4px">Tổng chi quảng cáo</th></tr>${thangs.map((t) => {
    const gc = g.theoThang?.[t]?.chi || 0, mc = m.theoThang?.[t]?.chi || 0;
    return `<tr><td style="padding:7px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${d(gc)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${d(mc)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${d(gc + mc)}</b></td></tr>`;
  }).join('')}</table>` : '';
  return `<style>.qc-tabs{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin:16px 0;align-items:stretch}
.qc-tab{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;background:#fff;border:2px solid var(--line);border-top:4px solid var(--c);border-radius:14px;padding:16px 18px}
.muc{margin:26px 0 10px;font-size:20px}.qc-tab:hover{border-color:var(--c)}.qc-tab.on{border-color:var(--c);box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 18%,transparent)}</style>
<h2 class="muc">② Quảng cáo · ${esc(nhan)}</h2>
<div class="card"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px">
<div><div class="muted">Tổng chi quảng cáo (Google + Meta)</div>${big(d(chi), thieu ? 'Chưa gồm phần không đọc được' : '')}</div>
<div><div class="muted">Lượt bấm</div>${big(so(bam), bam ? `${d(Math.round(chi / bam))} mỗi lượt` : '')}</div></div>${hangDt}</div>
<p class="muted" style="margin:12px 0 0">Bấm vào Google Ads hoặc Meta để xem chi tiết từng nguồn:</p>
<div class="qc-tabs">${the('Google Ads', 'google', '#4285f4', g.tong, g.loi, true)}${the('Meta (Facebook / Instagram)', 'meta', '#1877f2', m.tong, m.loi, false)}</div>
<script>(function(){var t=document.querySelectorAll('.qc-tab'),k='qcTab';function go(n){t.forEach(function(b){b.classList.toggle('on',b.dataset.tab===n)});var g=document.getElementById('pane-google'),m=document.getElementById('pane-meta');if(g)g.hidden=n!=='google';if(m)m.hidden=n!=='meta';try{localStorage.setItem(k,n)}catch(e){}}t.forEach(function(b){b.addEventListener('click',function(){go(b.dataset.tab)})});var s='google';try{s=localStorage.getItem(k)||'google'}catch(e){}go(s==='meta'?'meta':'google')})();</script>`;
}

/** Thẻ lãi/lỗ ở trên cùng: tiền thợ, quảng cáo, phụ phí khác → tổng chi → thu nhập → lợi nhuận, mỗi số kèm % trên thu nhập */
export function theLaiLo({ nhan, ky, chiTho, chiAds, chiKhac, dsKhac = [], thu, homNay, loiMsg = '', msg = '', thangs = [], dtThang = {}, adsThang = {} }) {
  const coThu = thu != null && thu > 0;
  const p = (v) => (coThu && v != null ? `<div class="muted" style="font-size:14px;font-weight:500">${pt(v, thu)} thu nhập</div>` : '');
  const o = (ten, v, ghiChu = '') => `<div><div class="muted">${ten}</div><div style="font-size:24px;font-weight:700;margin:4px 0;white-space:nowrap">${v == null ? '—' : d(v)}</div>${p(v)}${ghiChu ? `<div class="muted" style="font-size:12.5px">${ghiChu}</div>` : ''}</div>`;
  const tong = (chiTho || 0) + (chiAds || 0) + (chiKhac || 0);
  const loi = thu == null ? null : thu - tong;
  const thieuTho = chiTho == null;
  const khacThang = {};
  for (const r of dsKhac) { const t = r.ngay.slice(0, 7); khacThang[t] = (khacThang[t] || 0) + r.so_tien; }
  const bangT = thangs.length > 1 ? `<table style="width:100%;border-collapse:collapse;margin-top:14px"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Thu nhập</th><th style="text-align:right;padding:4px">Tiền thợ</th><th style="text-align:right;padding:4px">Quảng cáo</th><th style="text-align:right;padding:4px">Phụ phí</th><th style="text-align:right;padding:4px">Lợi nhuận</th></tr>${thangs.map((t) => {
    const r = dtThang[t], th = r?.tho, ad = adsThang[t] || 0, kh = khacThang[t] || 0;
    const ln = r ? r.tong - (th || 0) - ad - kh : null;
    const c = 'padding:7px 4px;border-bottom:1px solid var(--line);text-align:right';
    return `<tr><td style="padding:7px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="${c}">${r ? d(r.tong) : '—'}</td><td style="${c}">${th != null ? d(th) : '—'}${r && th != null && r.tong ? `<div class="muted" style="font-size:12px">${pt(th, r.tong)}</div>` : ''}</td><td style="${c}">${d(ad)}${r && r.tong ? `<div class="muted" style="font-size:12px">${pt(ad, r.tong)}</div>` : ''}</td><td style="${c}">${d(kh)}</td><td style="${c};color:${ln != null && ln < 0 ? '#a33' : '#0a7d4b'}"><b>${ln == null ? '—' : d(ln)}</b>${ln != null && r.tong ? `<div class="muted" style="font-size:12px">${pt(ln, r.tong)}</div>` : ''}</td></tr>`;
  }).join('')}</table><p class="muted" style="margin-top:6px">Số % là phần trăm trên thu nhập của tháng đó. Lợi nhuận tháng chưa có tiền thợ là chưa trừ tiền thợ.</p>` : '';
  const ds = dsKhac.map((r) => `<tr><td style="padding:5px 4px;border-bottom:1px solid var(--line)">${r.ngay.split('-').reverse().join('/')}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line)">${esc(r.ghi_chu || '')}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line);text-align:right">${d(r.so_tien)}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line);text-align:right"><form method="post" action="/admin/quang-cao/chi-khac/xoa" style="margin:0"><input type="hidden" name="id" value="${r.id}"><input type="hidden" name="ky" value="${esc(ky)}"><button class="btn small" style="padding:2px 8px">Xoá</button></form></td></tr>`).join('');
  return `<h2 class="muc" style="margin-top:6px">① Lãi / lỗ · ${esc(nhan)}</h2><div class="card" style="border-top:4px solid #0a7d4b">
${msg ? `<p style="color:#0a7d4b">${esc(msg)}</p>` : ''}${loiMsg ? `<p style="color:#a33">${esc(loiMsg)}</p>` : ''}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px">
${o('Thu nhập (doanh thu)', thu, coThu ? '' : 'Chưa có số liệu từ app tiệm')}
${o('Tiền thợ', chiTho, thieuTho ? 'App tiệm chưa gửi tiền thợ' : '')}
${o('Tiền quảng cáo', chiAds)}
${o('Phụ phí khác', chiKhac, 'nhập tay ở dưới')}
${o('Tổng chi', tong, thieuTho ? 'Chưa gồm tiền thợ' : '')}
<div><div class="muted">Lợi nhuận</div><div style="font-size:24px;font-weight:700;margin:4px 0;color:${loi != null && loi < 0 ? '#a33' : '#0a7d4b'}">${loi == null ? '—' : d(loi)}</div>${loi == null ? '' : p(loi)}</div></div>
${bangT}<details style="margin-top:12px"><summary style="cursor:pointer">Phụ phí khác (mặt bằng, điện nước, vật liệu…)</summary>
<form method="post" action="/admin/quang-cao/chi-khac" style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0"><input type="hidden" name="ky" value="${esc(ky)}"><input type="date" name="ngay" value="${homNay}" max="${homNay}" required><input name="soTien" inputmode="numeric" placeholder="Số tiền (đ)" required style="width:140px"><input name="ghiChu" placeholder="Ghi chú (vd: tiền điện)" style="flex:1;min-width:160px"><button class="btn">Thêm</button></form>
${ds ? `<table style="width:100%;border-collapse:collapse">${ds}</table>` : '<p class="muted">Chưa có khoản nào trong kỳ này.</p>'}</details></div>`;
}

/** Thanh chọn kỳ ở trên cùng: các nút tháng gần đây, 3 tháng, cả năm + ô chọn tháng cũ hơn. Chọn là cả trang đổi theo. */
export function thanhChonKy({ ky, luaChon = [] }) {
  const thang = luaChon.filter((o) => /^\d{4}-\d{2}$/.test(o.v));
  const gan = thang.slice(0, 3), cu = thang.slice(3);
  const nut = (o) => `<a href="/admin/quang-cao?ky=${o.v}" class="kyn${o.v === ky ? ' on' : ''}">${esc(o.nhan)}</a>`;
  const khac = luaChon.filter((o) => o.v === '3t' || o.v === 'nam');
  const cuOn = cu.some((o) => o.v === ky);
  return `<style>.ky{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 14px;padding:12px 14px;background:#fff;border:1px solid var(--line);border-radius:14px}
.kyn{padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--ink);text-decoration:none;font-weight:600;font-size:14px}
.kyn.on{background:#111;color:#fff;border-color:#111}.ky select{width:auto;padding:7px 10px;border-radius:999px}</style>
<div class="ky"><b style="margin-right:4px">Xem theo:</b>${gan.map(nut).join('')}${khac.map(nut).join('')}
${cu.length ? `<form method="get" action="/admin/quang-cao" style="margin:0"><select name="ky" onchange="this.form.submit()" class="${cuOn ? 'on' : ''}"><option value="">Tháng khác…</option>${cu.map((o) => `<option value="${o.v}"${o.v === ky ? ' selected' : ''}>${esc(o.nhan)}</option>`).join('')}</select></form>` : ''}</div>`;
}
