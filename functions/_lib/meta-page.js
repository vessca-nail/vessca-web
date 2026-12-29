/** Thẻ + bảng chi quảng cáo Google | Meta | Tổng, kèm doanh thu (hiện trong /admin/quang-cao). */
const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const so = (n) => Number(n || 0).toLocaleString('vi-VN');
const d = (n) => `${so(n)}đ`;
const dmy = (s) => String(s).split('-').reverse().join('/');

/** Thẻ tháng đang chọn: Google Ads | Meta | Tổng chi | Doanh thu. google, meta = số đồng hoặc null nếu không đọc được */
export function theChiThang({ thang, dsThang = [], google, meta, loiGoogle = '', loiMeta = '', doanhThu = null, capNhatDT = '' }) {
  const [y, mo] = thang.split('-');
  const o = 'padding:0';
  const cot = (ten, v, loi) => `<div><div class="muted">${ten}</div><div style="font-size:26px;font-weight:700;margin:4px 0">${v == null ? '—' : d(v)}</div>${loi ? `<div class="muted" style="color:#a33">${esc(loi)}</div>` : ''}</div>`;
  const tong = (google || 0) + (meta || 0);
  const chon = dsThang.length ? `<form method="get" action="/admin/quang-cao" style="margin:0"><label class="muted" for="thang">Tháng </label><select id="thang" name="thang" onchange="this.form.submit()" style="width:auto;display:inline-block">${dsThang.map((t) => `<option value="${t}"${t === thang ? ' selected' : ''}>${Number(t.slice(5))}/${t.slice(0, 4)}</option>`).join('')}</select></form>` : '';
  const dtCot = doanhThu
    ? `<div><div class="muted">Doanh thu (từ app tiệm)</div><div style="font-size:26px;font-weight:700;margin:4px 0">${d(doanhThu.tong)}</div><div class="muted" style="font-size:12.5px">${so(doanhThu.don)} đơn${doanhThu.tip ? ` · tip ${d(doanhThu.tip)}` : ''}${tong && doanhThu.tong ? ` · quảng cáo = ${(tong / doanhThu.tong * 100).toFixed(1).replace('.', ',')}% doanh thu` : ''}</div></div>`
    : `<div><div class="muted">Doanh thu (từ app tiệm)</div><div style="font-size:26px;font-weight:700;margin:4px 0">—</div><div class="muted" style="font-size:12.5px">Chưa có số liệu tháng này${capNhatDT ? '' : ' (app chưa gửi lên)'}</div></div>`;
  return `<div class="card"><div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><h2 style="margin:0">Chi quảng cáo tháng ${Number(mo)}/${y}</h2>${chon}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:10px">${cot('Google Ads', google, loiGoogle)}${cot('Meta (Facebook/Instagram)', meta, loiMeta)}<div><div class="muted">Tổng chi quảng cáo</div><div style="font-size:26px;font-weight:700;margin:4px 0">${d(tong)}</div>${google == null || meta == null ? '<div class="muted">Chưa gồm phần không đọc được</div>' : ''}</div>${dtCot}</div></div>`;
}

/** Bảng từng tháng: tổng chi + hiệu suất (bấm, giá/bấm, tỉ lệ bấm) theo nguồn */
export function bangTheoThang({ thangs, google, meta, doanhThu = {}, loiGoogle = '', loiMeta = '' }) {
  const ct = (a) => (a ? `${d(a.chi)}<div class="muted" style="font-size:12.5px">${so(a.bam)} bấm · ${a.bam ? d(Math.round(a.chi / a.bam)) : '—'}/bấm${a.hienRa ? ` · ${(a.bam / a.hienRa * 100).toFixed(1).replace('.', ',')}%` : ''}</div>` : '—');
  const hang = thangs.map((t) => {
    const g = google?.[t], m = meta?.[t];
    const tong = (g?.chi || 0) + (m?.chi || 0), bam = (g?.bam || 0) + (m?.bam || 0);
    return `<tr><td style="padding:8px 4px;border-bottom:1px solid var(--line)">${Number(t.slice(5))}/${t.slice(0, 4)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right">${ct(g)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right">${ct(m)}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right"><b>${d(tong)}</b>${bam ? `<div class="muted" style="font-size:12.5px">${d(Math.round(tong / bam))}/bấm</div>` : ''}</td><td style="padding:8px 4px;border-bottom:1px solid var(--line);text-align:right">${doanhThu[t] ? `${d(doanhThu[t].tong)}<div class="muted" style="font-size:12.5px">${so(doanhThu[t].don)} đơn${tong && doanhThu[t].tong ? ` · QC ${(tong / doanhThu[t].tong * 100).toFixed(1).replace('.', ',')}%` : ''}</div>` : '—'}</td></tr>`;
  }).join('');
  return `<div class="card"><h2>Chi phí và hiệu suất theo tháng</h2>
<table style="width:100%;border-collapse:collapse"><tr><th style="text-align:left;padding:4px">Tháng</th><th style="text-align:right;padding:4px">Google Ads</th><th style="text-align:right;padding:4px">Meta</th><th style="text-align:right;padding:4px">Tổng chi</th><th style="text-align:right;padding:4px">Doanh thu</th></tr>${hang}</table>
<p class="muted" style="margin-top:8px">Dòng nhỏ: lượt bấm · giá mỗi bấm · tỉ lệ bấm (bấm/hiện ra); doanh thu: số đơn · quảng cáo chiếm bao nhiêu % doanh thu. Meta gồm cả khoản nhập tay cũ.${loiGoogle ? ` Google không đọc được: ${esc(loiGoogle)}.` : ''}${loiMeta ? ` Meta không đọc được: ${esc(loiMeta)}.` : ''}</p></div>`;
}

