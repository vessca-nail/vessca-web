/**
 * Doanh thu từ phần mềm ở tiệm (vessca-instore).
 * App gửi tổng từng ngày lên POST /api/booking/revenue (có chìa khoá),
 * lưu trong D1 bảng doanh_thu_ngay. Chỉ lưu tổng hợp, không có tên khách.
 */
async function taoBang(db) {
  await db.prepare(`CREATE TABLE IF NOT EXISTS doanh_thu_ngay (
    ngay TEXT PRIMARY KEY, don INTEGER NOT NULL DEFAULT 0, tong INTEGER NOT NULL DEFAULT 0,
    tip INTEGER NOT NULL DEFAULT 0, tien_mat INTEGER NOT NULL DEFAULT 0, chuyen_khoan INTEGER NOT NULL DEFAULT 0,
    theo_dv TEXT NOT NULL DEFAULT '[]', cap_nhat TEXT NOT NULL, tien_tho INTEGER)`).run();
  try { await db.prepare('ALTER TABLE doanh_thu_ngay ADD COLUMN tien_tho INTEGER').run(); } catch { /* đã có cột */ }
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
      `INSERT INTO doanh_thu_ngay (ngay, don, tong, tip, tien_mat, chuyen_khoan, theo_dv, cap_nhat, tien_tho) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9)
       ON CONFLICT(ngay) DO UPDATE SET don=?2, tong=?3, tip=?4, tien_mat=?5, chuyen_khoan=?6, theo_dv=?7, cap_nhat=?8, tien_tho=?9`
    ).bind(x.date, nguyen(x.orders, 1e5), nguyen(x.total), nguyen(x.tip), nguyen(x.cash), nguyen(x.transfer), JSON.stringify(dv), now, x.staff_pay == null ? null : nguyen(x.staff_pay));
  });
  // Tiền thợ theo THÁNG (lương cố định + phần cộng thêm): months:[{month:'YYYY-MM', staff_pay}]
  const thangRe = /^\d{4}-(0[1-9]|1[0-2])$/;
  const thang = (Array.isArray(body?.months) ? body.months : []).slice(0, 36).filter((x) => thangRe.test(String(x?.month)) && x.staff_pay != null);
  if (thang.length) {
    await env.BOOKINGS.prepare('CREATE TABLE IF NOT EXISTS tien_tho_thang (thang TEXT PRIMARY KEY, tien INTEGER NOT NULL, cap_nhat TEXT NOT NULL)').run();
    for (const x of thang) {
      stmts.push(env.BOOKINGS.prepare('INSERT INTO tien_tho_thang (thang, tien, cap_nhat) VALUES (?1,?2,?3) ON CONFLICT(thang) DO UPDATE SET tien=?2, cap_nhat=?3').bind(x.month, nguyen(x.staff_pay), now));
    }
  }
  if (stmts.length) await env.BOOKINGS.batch(stmts);
  return { ok: true, count: days.length, months: thang.length };
}

/** Tổng doanh thu từng tháng từ ngày `tu`: { 'YYYY-MM': {don, tong, tip} } + capNhat */
export async function docDoanhThuThang(env, tu) {
  if (!env.BOOKINGS) return { m: {}, capNhat: '' };
  await taoBang(env.BOOKINGS);
  const { results } = await env.BOOKINGS.prepare(
    `SELECT substr(ngay,1,7) AS t, SUM(don) AS don, SUM(tong) AS tong, SUM(tip) AS tip, SUM(tien_tho) AS tho, COUNT(tien_tho) AS co_tho, MAX(cap_nhat) AS cn
     FROM doanh_thu_ngay WHERE ngay >= ? GROUP BY t`).bind(tu).all();
  const tho = {};
  try {
    const { results: th } = await env.BOOKINGS.prepare('SELECT thang, tien FROM tien_tho_thang WHERE thang >= ?').bind(tu.slice(0, 7)).all();
    for (const r of th || []) tho[r.thang] = r.tien;
  } catch { /* chưa có bảng */ }
  const m = {}; let capNhat = '';
  for (const r of results || []) { m[r.t] = { don: r.don, tong: r.tong, tip: r.tip, tho: tho[r.t] ?? (r.co_tho ? r.tho : null) }; if (r.cn > capNhat) capNhat = r.cn; }
  for (const t of Object.keys(tho)) if (!m[t]) m[t] = { don: 0, tong: 0, tip: 0, tho: tho[t] };
  return { m, capNhat };
}

/* ---------- Phụ phí khác (tiền mặt bằng, điện nước, vật liệu…) nhập tay ---------- */
async function taoBangKhac(db) {
  await db.prepare(`CREATE TABLE IF NOT EXISTS chi_khac (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ngay TEXT NOT NULL, so_tien INTEGER NOT NULL, ghi_chu TEXT DEFAULT '', tao_luc TEXT NOT NULL)`).run();
}
export async function themChiKhac(env, f) {
  if (!env.BOOKINGS) return { loi: 'Chưa gắn kho dữ liệu (BOOKINGS).' };
  const ngay = String(f.ngay || '').trim();
  const tien = Number(String(f.soTien || '').replace(/[^\d]/g, ''));
  const ghiChu = String(f.ghiChu || '').trim().slice(0, 120);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(ngay) || Number.isNaN(Date.parse(ngay))) return { loi: 'Ngày không hợp lệ.' };
  if (!tien || tien > 1e9) return { loi: 'Số tiền không hợp lệ.' };
  await taoBangKhac(env.BOOKINGS);
  await env.BOOKINGS.prepare('INSERT INTO chi_khac (ngay, so_tien, ghi_chu, tao_luc) VALUES (?,?,?,?)').bind(ngay, tien, ghiChu, new Date().toISOString()).run();
  return { ok: true };
}
export async function xoaChiKhac(env, id) {
  const n = Number(id);
  if (!env.BOOKINGS || !Number.isInteger(n) || n < 1) return;
  await taoBangKhac(env.BOOKINGS);
  await env.BOOKINGS.prepare('DELETE FROM chi_khac WHERE id = ?').bind(n).run();
}
/** Phụ phí trong các tháng `thangs` (YYYY-MM): { ds: [...], tong } */
export async function docChiKhac(env, thangs) {
  if (!env.BOOKINGS || !thangs.length) return { ds: [], tong: 0 };
  await taoBangKhac(env.BOOKINGS);
  const { results } = await env.BOOKINGS.prepare(
    `SELECT id, ngay, so_tien, ghi_chu FROM chi_khac WHERE substr(ngay,1,7) IN (${thangs.map(() => '?').join(',')}) ORDER BY ngay DESC, id DESC LIMIT 200`).bind(...thangs).all();
  const ds = results || [];
  return { ds, tong: ds.reduce((a, r) => a + r.so_tien, 0) };
}
