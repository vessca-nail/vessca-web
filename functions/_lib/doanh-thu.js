/**
 * Doanh thu từ phần mềm ở tiệm (vessca-instore).
 * App gửi tổng từng ngày lên POST /api/booking/revenue (có chìa khoá),
 * lưu trong D1 bảng doanh_thu_ngay. Chỉ lưu tổng hợp, không có tên khách.
 */
async function taoBang(db) {
  await db.prepare(`CREATE TABLE IF NOT EXISTS doanh_thu_ngay (
    ngay TEXT PRIMARY KEY, don INTEGER NOT NULL DEFAULT 0, tong INTEGER NOT NULL DEFAULT 0,
    tip INTEGER NOT NULL DEFAULT 0, tien_mat INTEGER NOT NULL DEFAULT 0, chuyen_khoan INTEGER NOT NULL DEFAULT 0,
    theo_dv TEXT NOT NULL DEFAULT '[]', cap_nhat TEXT NOT NULL)`).run();
}
const nguyen = (v, max = 1e10) => { const n = Math.round(Number(v)); return Number.isFinite(n) && n >= 0 && n <= max ? n : 0; };

/** Nhận { days: [{date, orders, total, tip, cash, transfer, by_service:[{name,qty,amount}]}] } — ghi đè từng ngày */
export async function ghiDoanhThu(request, env) {
  let body;
  try { body = await request.json(); } catch { return { status: 400, loi: 'Dữ liệu không đọc được.' }; }
  const ngayRe = /^\d{4}-\d{2}-\d{2}$/;
  const homNay = new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10);
  const days = (Array.isArray(body?.days) ? body.days : []).slice(0, 400).filter((x) => ngayRe.test(String(x?.date)) && x.date <= homNay);
  await taoBang(env.BOOKINGS);
  const now = new Date().toISOString();
  const stmts = days.map((x) => {
    const dv = (Array.isArray(x.by_service) ? x.by_service : []).slice(0, 60)
      .map((s) => ({ name: String(s?.name || '').slice(0, 80), qty: nguyen(s?.qty, 1e5), amount: nguyen(s?.amount) }));
    return env.BOOKINGS.prepare(
      `INSERT INTO doanh_thu_ngay (ngay, don, tong, tip, tien_mat, chuyen_khoan, theo_dv, cap_nhat) VALUES (?1,?2,?3,?4,?5,?6,?7,?8)
       ON CONFLICT(ngay) DO UPDATE SET don=?2, tong=?3, tip=?4, tien_mat=?5, chuyen_khoan=?6, theo_dv=?7, cap_nhat=?8`
    ).bind(x.date, nguyen(x.orders, 1e5), nguyen(x.total), nguyen(x.tip), nguyen(x.cash), nguyen(x.transfer), JSON.stringify(dv), now);
  });
  if (stmts.length) await env.BOOKINGS.batch(stmts);
  return { ok: true, count: days.length };
}

/** Tổng doanh thu từng tháng từ ngày `tu`: { 'YYYY-MM': {don, tong, tip} } + capNhat */
export async function docDoanhThuThang(env, tu) {
  if (!env.BOOKINGS) return { m: {}, capNhat: '' };
  await taoBang(env.BOOKINGS);
  const { results } = await env.BOOKINGS.prepare(
    `SELECT substr(ngay,1,7) AS t, SUM(don) AS don, SUM(tong) AS tong, SUM(tip) AS tip, MAX(cap_nhat) AS cn
     FROM doanh_thu_ngay WHERE ngay >= ? GROUP BY t`).bind(tu).all();
  const m = {}; let capNhat = '';
  for (const r of results || []) { m[r.t] = { don: r.don, tong: r.tong, tip: r.tip }; if (r.cn > capNhat) capNhat = r.cn; }
  return { m, capNhat };
}
