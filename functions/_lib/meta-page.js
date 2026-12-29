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
