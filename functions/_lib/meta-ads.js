/**
 * ============================================================
 *  QUẢNG CÁO META (Facebook / Instagram) — chi phí đã chạy
 * ============================================================
 *  Hai nguồn số liệu, cộng lại để xem trong /admin/meta:
 *   1. TỰ ĐỘNG từ Meta (nếu có đủ 2 biến trên Cloudflare):
 *        META_ACCESS_TOKEN    mã truy cập (System User token, quyền ads_read)
 *        META_AD_ACCOUNT_ID   mã tài khoản quảng cáo (chỉ số, có hoặc không có "act_")
 *        META_API_VERSION     (tuỳ chọn) mặc định v21.0
 *   2. GHI TAY: nhập số tiền đã chạy (ví dụ lấy từ Ads Manager) → lưu trong D1,
 *      bảng meta_chi. Dùng cho khoảng thời gian trước khi nối API.
 *  Chỉ ĐỌC từ Meta, không tạo hay sửa quảng cáo nào.
 */

export const coApi = (env) => !!(env.META_ACCESS_TOKEN && env.META_AD_ACCOUNT_ID);
const taiKhoan = (env) => `act_${String(env.META_AD_ACCOUNT_ID).replace(/\D/g, '')}`;

async function taoBang(db) {
  await db.prepare(`CREATE TABLE IF NOT EXISTS meta_chi (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ngay TEXT NOT NULL, so_tien INTEGER NOT NULL,
    ghi_chu TEXT DEFAULT '', tao_luc TEXT NOT NULL)`).run();
}

export async function docGhiTay(env) {
  if (!env.BOOKINGS) return [];
  await taoBang(env.BOOKINGS);
  const { results } = await env.BOOKINGS.prepare('SELECT id, ngay, so_tien, ghi_chu FROM meta_chi ORDER BY ngay DESC, id DESC LIMIT 500').all();
  return results || [];
}

/** Kiểm tra + lưu một dòng chi phí ghi tay. Trả { loi } hoặc { ok:true } */
export async function themGhiTay(env, f) {
  if (!env.BOOKINGS) return { loi: 'Chưa gắn kho dữ liệu (BOOKINGS).' };
  const ngay = String(f.ngay || '').trim();
  const tien = Number(String(f.soTien || '').replace(/[^\d]/g, ''));
  const ghiChu = String(f.ghiChu || '').trim().slice(0, 120);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(ngay) || Number.isNaN(Date.parse(ngay))) return { loi: 'Ngày không hợp lệ.' };
  if (ngay > new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10)) return { loi: 'Ngày chưa tới, chỉ nhập chi phí đã chạy.' };
  if (!tien || tien > 50000000) return { loi: 'Số tiền phải từ 1đ đến 50.000.000đ.' };
  await taoBang(env.BOOKINGS);
  await env.BOOKINGS.prepare('INSERT INTO meta_chi (ngay, so_tien, ghi_chu, tao_luc) VALUES (?,?,?,?)')
    .bind(ngay, tien, ghiChu, new Date().toISOString()).run();
  return { ok: true };
}

export async function xoaGhiTay(env, id) {
  const n = Number(id);
  if (!env.BOOKINGS || !Number.isInteger(n) || n < 1) return;
  await taoBang(env.BOOKINGS);
  await env.BOOKINGS.prepare('DELETE FROM meta_chi WHERE id = ?').bind(n).run();
}

/** Đọc chi phí 90 ngày gần nhất từ Meta, theo ngày × chiến dịch. Chỉ đọc. */
export async function docTuMeta(env, tu = '') {
  const ver = env.META_API_VERSION || 'v21.0';
  const q = new URLSearchParams({
    level: 'campaign', time_increment: '1',
    ...(tu ? { time_range: JSON.stringify({ since: tu, until: new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10) }) } : { date_preset: 'last_90d' }),
    fields: 'campaign_name,spend,clicks,impressions,date_start', limit: '500', access_token: env.META_ACCESS_TOKEN,
  });
  let u = `https://graph.facebook.com/${ver}/${taiKhoan(env)}/insights?${q}`;
  const dong = [];
  for (let i = 0; i < 6 && u; i++) {
    const r = await fetch(u);
    const d = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(`Meta ${r.status}: ${String(d.error?.message || 'lỗi không rõ').slice(0, 300)}`);
    for (const x of d.data || []) {
      dong.push({ ngay: x.date_start, chienDich: x.campaign_name || '', chi: Math.round(Number(x.spend || 0)), bam: Number(x.clicks || 0), hienRa: Number(x.impressions || 0) });
    }
    u = d.paging?.next || null;
  }
  return dong;
}

/** Chi tháng này (giờ VN): Meta tự động + nhập tay. Trả { api, tay, tong, loi } */
export async function docChiThangNay(env, thang) {
  const tay = (await docGhiTay(env)).filter((r) => r.ngay.startsWith(thang)).reduce((a, r) => a + r.so_tien, 0);
  let api = 0, loi = '';
  if (coApi(env)) {
    try { api = (await docTuMeta(env)).filter((r) => r.ngay.startsWith(thang)).reduce((a, r) => a + r.chi, 0); }
    catch (e) { loi = String(e.message); }
  }
  return { api, tay, tong: api + tay, loi };
}

/** Meta + nhập tay gom theo tháng từ ngày `tu`. Trả { 'YYYY-MM': {chi,bam,hienRa} } và loi */
export async function docTheoThang(env, tu) {
  const m = {};
  const them = (ngay, chi, bam = 0, hien = 0) => {
    const a = m[ngay.slice(0, 7)] || (m[ngay.slice(0, 7)] = { chi: 0, bam: 0, hienRa: 0 });
    a.chi += chi; a.bam += bam; a.hienRa += hien;
  };
  for (const r of await docGhiTay(env)) if (r.ngay >= tu) them(r.ngay, r.so_tien);
  let loi = '';
  if (coApi(env)) {
    try { for (const r of await docTuMeta(env, tu)) them(r.ngay, r.chi, r.bam, r.hienRa); }
    catch (e) { loi = String(e.message); }
  }
  return { m, loi };
}
