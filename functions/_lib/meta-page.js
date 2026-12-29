/** Chi quảng cáo Google | Meta + doanh thu (hiện trong /admin/quang-cao). */
const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const so = (n) => Number(n || 0).toLocaleString('vi-VN');
const d = (n) => `${so(n)}đ`;
const pt = (a, b) => (b ? `${(a / b * 100).toFixed(1).replace('.', ',')}%` : '—');
const big = (v, sub = '') => `<div style="font-size:28px;font-weight:700;margin:4px 0">${v}</div>${sub ? `<div class="muted" style="font-size:12.5px">${sub}</div>` : ''}`;
const hieuSuat = (a) => (a ? `${so(a.bam)} bấm · ${a.bam ? d(Math.round(a.chi / a.bam)) : '—'}/bấm${a.hienRa ? ` · ${pt(a.bam, a.hienRa)} tỉ lệ bấm` : ''}` : '');

/** Một cột cho một nguồn: tổng kỳ + từng tháng. tong = {chi,bam,hienRa} hoặc null nếu không đọc được */
function cot(ten, mau, tong, theoThang, thangs, loi) {
  const hang = thangs.map((t) => {
    const a = theoThang?.[t];
    return `<tr><td style="padding:7px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${a ? d(a.chi) : '—'}</b>${a && (a.bam || a.hienRa) ? `<div class="muted" style="font-size:12px">${hieuSuat(a)}</div>` : ''}</td></tr>`;
  }).join('');
  return `<div class="card" style="border-top:4px solid ${mau}"><h2 style="margin:0 0 4px">${ten}</h2>
${tong ? big(d(tong.chi), hieuSuat(tong)) : big('—')}${loi ? `<div class="muted" style="color:#a33">${esc(loi)}</div>` : ''}
${thangs.length > 1 ? `<table style="width:100%;border-collapse:collapse;margin-top:10px"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Chi</th></tr>${hang}</table>` : ''}</div>`;
}

/**
 * Trang tổng hợp: ở trên cùng là tổng chi + doanh thu, bên dưới chia hai cột Google | Meta.
 * g, m = { tong:{chi,bam,hienRa}|null, theoThang, loi }
 */
export function tongHopQuangCao({ nhan, ky, luaChon = [], thangs, g, m, doanhThu = null, dtThang = {}, capNhatDT = '' }) {
  const chi = (g.tong?.chi || 0) + (m.tong?.chi || 0);
  const thieu = !g.tong || !m.tong;
  const chon = luaChon.length ? `<form method="get" action="/admin/quang-cao" style="margin:0"><label class="muted" for="ky">Xem </label><select id="ky" name="ky" onchange="this.form.submit()" style="width:auto;display:inline-block">${luaChon.map((o) => `<option value="${o.v}"${o.v === ky ? ' selected' : ''}>${esc(o.nhan)}</option>`).join('')}</select></form>` : '';
  const bam = (g.tong?.bam || 0) + (m.tong?.bam || 0);
  const dt = doanhThu
    ? big(d(doanhThu.tong), `${so(doanhThu.don)} đơn${doanhThu.tip ? ` · tip ${d(doanhThu.tip)}` : ''}`)
    : big('—', `Chưa có số liệu kỳ này${capNhatDT ? '' : ' (app tiệm chưa gửi lên)'}`);
  const hangDt = thangs.length > 1 ? `<table style="width:100%;border-collapse:collapse;margin-top:12px"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Tổng chi QC</th><th style="text-align:right;padding:4px">Doanh thu</th><th style="text-align:right;padding:4px">QC / doanh thu</th></tr>${thangs.map((t) => {
    const c = (g.theoThang?.[t]?.chi || 0) + (m.theoThang?.[t]?.chi || 0), r = dtThang[t];
    return `<tr><td style="padding:7px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${d(c)}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${r ? d(r.tong) : '—'}</td><td style="padding:7px 4px;border-bottom:1px solid var(--line);text-align:right">${r && r.tong ? pt(c, r.tong) : '—'}</td></tr>`;
  }).join('')}</table>` : '';
  return `<div class="card"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><h2 style="margin:0">Tổng quan · ${esc(nhan)}</h2>${chon}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;margin-top:10px">
<div><div class="muted">Tổng chi quảng cáo</div>${big(d(chi), `${thieu ? 'Chưa gồm phần không đọc được · ' : ''}${bam ? `${so(bam)} lượt bấm · ${d(Math.round(chi / bam))}/bấm` : ''}`)}</div>
<div><div class="muted">Doanh thu (từ app tiệm)</div>${dt}</div>
<div><div class="muted">Quảng cáo chiếm</div>${big(doanhThu && doanhThu.tong ? pt(chi, doanhThu.tong) : '—', 'trên doanh thu')}</div></div>${hangDt}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px;align-items:start">${cot('Google Ads', '#4285f4', g.tong, g.theoThang, thangs, g.loi)}${cot('Meta (Facebook / Instagram)', '#1877f2', m.tong, m.theoThang, thangs, m.loi)}</div>`;
}

/** Thẻ lãi/lỗ ở trên cùng: tiền thợ, quảng cáo, phụ phí khác → tổng chi → thu nhập → lợi nhuận, mỗi số kèm % trên thu nhập */
export function theLaiLo({ nhan, ky, chiTho, chiAds, chiKhac, dsKhac = [], thu, homNay, loiMsg = '', msg = '' }) {
  const coThu = thu != null && thu > 0;
  const p = (v) => (coThu && v != null ? `<span class="muted" style="font-size:14px;margin-left:6px">${pt(v, thu)}</span>` : '');
  const o = (ten, v, ghiChu = '') => `<div><div class="muted">${ten}</div><div style="font-size:24px;font-weight:700;margin:4px 0">${v == null ? '—' : d(v)}${p(v)}</div>${ghiChu ? `<div class="muted" style="font-size:12.5px">${ghiChu}</div>` : ''}</div>`;
  const tong = (chiTho || 0) + (chiAds || 0) + (chiKhac || 0);
  const loi = thu == null ? null : thu - tong;
  const thieuTho = chiTho == null;
  const ds = dsKhac.map((r) => `<tr><td style="padding:5px 4px;border-bottom:1px solid var(--line)">${r.ngay.split('-').reverse().join('/')}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line)">${esc(r.ghi_chu || '')}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line);text-align:right">${d(r.so_tien)}</td><td style="padding:5px 4px;border-bottom:1px solid var(--line);text-align:right"><form method="post" action="/admin/quang-cao/chi-khac/xoa" style="margin:0"><input type="hidden" name="id" value="${r.id}"><input type="hidden" name="ky" value="${esc(ky)}"><button class="btn small" style="padding:2px 8px">Xoá</button></form></td></tr>`).join('');
  return `<div class="card" style="border-top:4px solid #0a7d4b"><h2 style="margin:0 0 6px">Lãi / lỗ · ${esc(nhan)}</h2>
${msg ? `<p style="color:#0a7d4b">${esc(msg)}</p>` : ''}${loiMsg ? `<p style="color:#a33">${esc(loiMsg)}</p>` : ''}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px">
${o('Thu nhập (doanh thu)', thu, coThu ? '' : 'Chưa có số liệu từ app tiệm')}
${o('Tiền thợ', chiTho, thieuTho ? 'App tiệm chưa gửi tiền thợ' : '')}
${o('Tiền quảng cáo', chiAds)}
${o('Phụ phí khác', chiKhac, 'nhập tay ở dưới')}
${o('Tổng chi', tong, thieuTho ? 'Chưa gồm tiền thợ' : '')}
<div><div class="muted">Lợi nhuận</div><div style="font-size:24px;font-weight:700;margin:4px 0;color:${loi != null && loi < 0 ? '#a33' : '#0a7d4b'}">${loi == null ? '—' : d(loi)}${loi == null ? '' : p(loi)}</div></div></div>
<details style="margin-top:12px"><summary style="cursor:pointer">Phụ phí khác (mặt bằng, điện nước, vật liệu…)</summary>
<form method="post" action="/admin/quang-cao/chi-khac" style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0"><input type="hidden" name="ky" value="${esc(ky)}"><input type="date" name="ngay" value="${homNay}" max="${homNay}" required><input name="soTien" inputmode="numeric" placeholder="Số tiền (đ)" required style="width:140px"><input name="ghiChu" placeholder="Ghi chú (vd: tiền điện)" style="flex:1;min-width:160px"><button class="btn">Thêm</button></form>
${ds ? `<table style="width:100%;border-collapse:collapse">${ds}</table>` : '<p class="muted">Chưa có khoản nào trong kỳ này.</p>'}</details></div>`;
}
