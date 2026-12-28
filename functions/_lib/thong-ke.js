/**
 * ============================================================
 *  THỐNG KÊ TRUY CẬP — tự làm, không dùng dịch vụ ngoài
 * ============================================================
 *  • /tk.js trên mỗi trang gửi về POST /api/tk: một lượt "xem" khi mở trang,
 *    một lượt "bam" khi khách bấm nút quan trọng (gọi điện, chỉ đường, đặt lịch…).
 *  • Không cookie. "Khách" = mã băm từ IP + trình duyệt + ngày, chỉ để đếm
 *    số người khác nhau trong một ngày — không lưu IP, không lần ngược được.
 *  • Lưu vào D1 (cùng kho với đơn đặt lịch), bảng tk_luot, giữ 400 ngày.
 */

import * as gh from './github.js';

const BOT = /bot|crawl|spider|slurp|facebookexternalhit|preview|monitor|headless|lighthouse|pingdom|curl|wget|python|axios|httpclient|java\//i;

let daTaoBang = false;
async function taoBang(db) {
  if (daTaoBang) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS tk_luot (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      ts TEXT NOT NULL, ngay TEXT NOT NULL, gio INTEGER,
      loai TEXT NOT NULL, trang TEXT, nguon TEXT, nhan TEXT,
      thiet_bi TEXT, hdh TEXT, trinh_duyet TEXT,
      quoc_gia TEXT, thanh_pho TEXT, ngon_ngu TEXT, khach TEXT)`),
    db.prepare(`CREATE INDEX IF NOT EXISTS tk_ngay ON tk_luot(ngay)`),
  ]);
  // Đợt sau: mã ẩn danh của trình duyệt (vid) và phiên (phien);
  // từ 28/12/2026 thêm độ sâu cuộn (sau, 0–100%) và số giây ở lại (giay)
  for (const c of ['vid TEXT', 'phien TEXT', 'sau INTEGER', 'giay INTEGER']) {
    try { await db.prepare(`ALTER TABLE tk_luot ADD COLUMN ${c}`).run(); } catch {}
  }
  try { await db.prepare(`CREATE INDEX IF NOT EXISTS tk_vid ON tk_luot(vid)`).run(); } catch {}
  daTaoBang = true;
}

const json = (d, s = 200) =>
  new Response(JSON.stringify(d), { status: s, headers: { 'Content-Type': 'application/json' } });

function gioVN(d = new Date()) {
  const p = new Intl.DateTimeFormat('en-CA', {
    timeZone: 'Asia/Ho_Chi_Minh', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', hour12: false,
  }).formatToParts(d);
  const g = (t) => p.find((x) => x.type === t)?.value;
  return { ngay: `${g('year')}-${g('month')}-${g('day')}`, gio: Number(g('hour')) % 24 };
}

function thietBi(ua, cham) {
  if (/iPad|Tablet|PlayBook|Silk|(Android(?!.*Mobile))/i.test(ua)) return 'Máy tính bảng';
  if (/Mobi|iPhone|iPod|Android.*Mobile|Windows Phone/i.test(ua)) return 'Điện thoại';
  // iPad đời mới tự xưng là "Macintosh" — nhận ra nhờ có màn hình cảm ứng
  if (/Macintosh/i.test(ua) && cham > 1) return 'Máy tính bảng';
  return 'Máy tính';
}
function hdh(ua) {
  if (/iPhone|iPad|iPod/i.test(ua)) return 'iOS';
  if (/Android/i.test(ua)) return 'Android';
  if (/Windows/i.test(ua)) return 'Windows';
  if (/Mac OS X|Macintosh/i.test(ua)) return 'macOS';
  if (/Linux/i.test(ua)) return 'Linux';
  return 'Khác';
}
function trinhDuyet(ua) {
  if (/Zalo/i.test(ua)) return 'Zalo';
  if (/FBAN|FBAV|FB_IAB|Instagram/i.test(ua)) return 'Facebook/Instagram';
  if (/CocCoc|coc_coc/i.test(ua)) return 'Cốc Cốc';
  if (/Edg\//i.test(ua)) return 'Edge';
  if (/SamsungBrowser/i.test(ua)) return 'Samsung';
  if (/CriOS|Chrome\//i.test(ua)) return 'Chrome';
  if (/Firefox|FxiOS/i.test(ua)) return 'Firefox';
  if (/Safari/i.test(ua)) return 'Safari';
  return 'Khác';
}
// Thẻ nguồn cho phép cả dấu gạch ngang (ban-do), nên rửa riêng với hàm `sach`
const sachThe = (x) => (String(x || '').toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 24) || '');

/* Nguồn khách.
   Đợt 30/11/2026: tách "Google" thành "Google Tìm kiếm" và "Google Maps".
   Lý do: số liệu Search Console cho thấy web đứng hạng 1-3 cho "tiệm nail
   gần đây" mà 0 nhấp — khối bản đồ trả lời thay. Nghĩa là kênh ra khách
   thật (nếu có) là bản đồ, chứ không phải tìm kiếm. Nhưng cột nguon cũ gộp
   cả hai vào một chữ "Google", nên suốt 5 tuần không ai biết được bản đồ
   đưa sang bao nhiêu người. Tách ra mới đo được.
   LƯU Ý quan trọng: Google Maps trên điện thoại phần lớn KHÔNG gửi referrer,
   nên những lượt đó vẫn rơi vào "Vào thẳng". Chỉ có thẻ ?nguon=ban-do do chủ
   tiệm gắn vào link website ở hồ sơ Google Business mới đếm chắc chắn được. */
function nguon(ref, ua, the) {
  // Thẻ trong địa chỉ thắng mọi suy đoán từ referrer. Rửa lại ngay ở đây để
  // chắc chắn không có chữ lạ nào của khách lọt vào bảng thống kê.
  const t = sachThe(the);
  if (t) {
    if (/^(ban-do|bando|gbp|gmb|maps)$/.test(t)) return 'Google Maps (hồ sơ tiệm)';
    return `Thẻ: ${t}`;
  }
  if (/Zalo/i.test(ua)) return 'Zalo';
  if (/FBAN|FBAV|FB_IAB/i.test(ua)) return 'Facebook';
  if (/Instagram/i.test(ua)) return 'Instagram';
  if (!ref) return 'Vào thẳng';
  // Ứng dụng điện thoại mở link sang trình duyệt: android-app://<tên gói>
  const app = /^android-app:\/\/([a-z0-9._]+)/i.exec(ref);
  if (app) {
    const g = app[1].toLowerCase();
    if (g.includes('apps.maps')) return 'Google Maps';
    if (g.includes('googlequicksearchbox') || g.includes('android.google')) return 'Google Tìm kiếm';
    if (g.includes('facebook')) return 'Facebook';
    if (g.includes('instagram')) return 'Instagram';
    if (g.includes('zalo')) return 'Zalo';
    return `Ứng dụng: ${g.slice(0, 40)}`;
  }
  let h = '', duong = '';
  try { const u = new URL(ref); h = u.hostname.replace(/^www\./, ''); duong = u.pathname || ''; }
  catch { return 'Khác'; }
  if (h.endsWith('vessca.com')) return 'Trong web';
  if (/^maps\.google\./.test(h) || (/google\./.test(h) && /^\/maps/.test(duong))) return 'Google Maps';
  if (/google\./.test(h)) return 'Google Tìm kiếm';
  if (/bing\.|duckduckgo|yahoo|coccoc|naver|baidu/.test(h)) return 'Công cụ tìm kiếm khác';
  if (/facebook|fb\.|messenger/.test(h)) return 'Facebook';
  if (/instagram/.test(h)) return 'Instagram';
  if (/zalo/.test(h)) return 'Zalo';
  if (/tiktok/.test(h)) return 'TikTok';
  if (/chatgpt|openai|claude|perplexity|gemini/.test(h)) return 'Trợ lý AI';
  return h.slice(0, 60);
}

async function maKhach(request, ngay, env) {
  const ip = request.headers.get('CF-Connecting-IP') || '';
  const ua = request.headers.get('User-Agent') || '';
  const muoi = env.SESSION_SECRET || 'vessca';
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${muoi}|${ngay}|${ip}|${ua}`));
  return [...new Uint8Array(buf)].slice(0, 8).map((b) => b.toString(16).padStart(2, '0')).join('');
}

const sach = (x) => (String(x || '').replace(/[^a-z0-9]/gi, '').slice(0, 32) || null);

// ------------------------------------------------------------
//  POST /api/tk
// ------------------------------------------------------------
export async function ghiLuot(request, env) {
  if (request.method !== 'POST' || !env.BOOKINGS) return new Response(null, { status: 204 });
  const ua = request.headers.get('User-Agent') || '';
  if (!ua || BOT.test(ua)) return new Response(null, { status: 204 });
  let d;
  try { d = JSON.parse((await request.text()).slice(0, 2000)); } catch { return new Response(null, { status: 204 }); }
  /* 'roi' = khách rời trang: mang theo độ sâu cuộn và số giây ở lại.
     Thêm 28/12/2026 — xem chú thích trong src/tk.js. */
  const loai = d.t === 'bam' ? 'bam' : d.t === 'roi' ? 'roi' : 'xem';
  const trang = String(d.p || '/').slice(0, 200);
  if (trang.startsWith('/admin')) return new Response(null, { status: 204 });

  const { ngay, gio } = gioVN();
  const cf = request.cf || {};
  const db = env.BOOKINGS;
  await taoBang(db);
  const so = (x, tran) => {
    const n = Math.round(Number(x));
    return Number.isFinite(n) && n >= 0 ? Math.min(n, tran) : null;
  };
  await db.prepare(
    `INSERT INTO tk_luot (ts, ngay, gio, loai, trang, nguon, nhan, thiet_bi, hdh, trinh_duyet, quoc_gia, thanh_pho, ngon_ngu, khach, vid, phien, sau, giay)
     VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)`
  ).bind(
    new Date().toISOString(), ngay, gio, loai, trang,
    // 'roi' cũng ghi nguồn: câu hỏi chính là khách từ Facebook có đọc không
    loai === 'bam' ? null : nguon(String(d.r || ''), ua, sachThe(d.g)),
    loai === 'bam' ? String(d.n || '').slice(0, 60) : null,
    thietBi(ua, Number(d.m) || 0), hdh(ua), trinhDuyet(ua),
    String(cf.country || '').slice(0, 4), String(cf.city || '').slice(0, 60),
    String(d.l || '').slice(0, 8),
    await maKhach(request, ngay, env),
    sach(d.v), sach(d.s),
    loai === 'roi' ? so(d.d, 100) : null,
    loai === 'roi' ? so(d.gi, 1800) : null
  ).run();
  return new Response(null, { status: 204 });
}

/** Xoá dữ liệu cũ hơn 400 ngày — gọi từ lượt chạy định kỳ. */
export async function donDep(env) {
  if (!env.BOOKINGS) return;
  await taoBang(env.BOOKINGS);
  const moc = gioVN(new Date(Date.now() - 400 * 86400000)).ngay;
  await env.BOOKINGS.prepare(`DELETE FROM tk_luot WHERE ngay < ?`).bind(moc).run();
  // Lượt thử nghiệm khi cài đặt (26/10/2026)
  await env.BOOKINGS.prepare(`DELETE FROM tk_luot WHERE vid LIKE 'testclaude%'`).run();
}

// ------------------------------------------------------------
//  Số liệu cho trang /admin/thong-ke
// ------------------------------------------------------------
export async function layThongKe(env, soNgay) {
  const db = env.BOOKINGS;
  await taoBang(db);
  const tu = gioVN(new Date(Date.now() - (soNgay - 1) * 86400000)).ngay;
  const q = (sql, ...b) => db.prepare(sql).bind(tu, ...b).all().then((r) => r.results || []);
  const nhom = (cot, loai = 'xem', lim = 12) =>
    q(`SELECT ${cot} AS k, COUNT(*) AS n, COUNT(DISTINCT COALESCE(vid, khach)) AS kh
         FROM tk_luot WHERE ngay >= ? AND loai = ? AND ${cot} IS NOT NULL AND ${cot} != ''${cot === 'nguon' ? ` AND nguon != 'Trong web'` : ''}
        GROUP BY ${cot} ORDER BY n DESC LIMIT ${lim}`, loai);

  /* Khách đọc hay bỏ đi, xếp theo nguồn — xem chú thích ở tongHopLuot(). */
  const docHay = () => q(
    `SELECT nguon AS k, COUNT(*) AS n, ROUND(AVG(sau)) AS sauTB, ROUND(AVG(giay)) AS giayTB,
            SUM(sau < 25) AS nong, SUM(sau >= 60) AS sauThat, SUM(giay < 10) AS duoi10giay
       FROM tk_luot WHERE ngay >= ? AND loai = 'roi' AND sau IS NOT NULL
             AND nguon IS NOT NULL AND nguon != '' AND nguon != 'Trong web'
      GROUP BY nguon ORDER BY n DESC LIMIT 12`);

  const [tong, theoNgay, thietBi, nguon, trang, nut, quocGia, thanhPho, ngonNgu, trinhDuyet, theoGio, don, docTheoNguon] =
    await Promise.all([
      q(`SELECT SUM(loai='xem') AS xem, COUNT(DISTINCT CASE WHEN loai='xem' THEN COALESCE(vid, khach) END) AS khach,
                SUM(loai='bam') AS bam FROM tk_luot WHERE ngay >= ?`),
      q(`SELECT ngay, SUM(loai='xem') AS xem, COUNT(DISTINCT CASE WHEN loai='xem' THEN COALESCE(vid, khach) END) AS khach
           FROM tk_luot WHERE ngay >= ? GROUP BY ngay ORDER BY ngay`),
      nhom('thiet_bi'), nhom('nguon'), nhom('trang', 'xem', 15), nhom('nhan', 'bam', 15),
      nhom('quoc_gia'), nhom('thanh_pho', 'xem', 10), nhom('ngon_ngu'), nhom('trinh_duyet'),
      q(`SELECT gio AS k, COUNT(*) AS n FROM tk_luot WHERE ngay >= ? AND loai='xem' GROUP BY gio ORDER BY gio`),
      demDon(db, tu),
      docHay(),
    ]);
  // ---- Khách mới / quay lại (theo mã ẩn danh của trình duyệt) ----
  const [mq] = await q(
    `SELECT COUNT(*) AS tong, SUM(dau >= ?1) AS moi, SUM(so_ngay >= 2) AS quay_lai FROM (
       SELECT vid, MIN(ngay) AS dau, COUNT(DISTINCT COALESCE(phien, ngay)) AS so_ngay FROM tk_luot
        WHERE vid IN (SELECT DISTINCT vid FROM tk_luot WHERE ngay >= ?1 AND vid IS NOT NULL)
        GROUP BY vid)`);

  // ---- Hành trình 40 khách gần nhất ----
  const gan = await q(
    `SELECT vid, MAX(ts) AS cuoi, MIN(ts) AS dau_ky, COUNT(DISTINCT phien) AS so_lan
       FROM tk_luot WHERE ngay >= ? AND vid IS NOT NULL GROUP BY vid ORDER BY cuoi DESC LIMIT 40`);
  let khachGan = [];
  if (gan.length) {
    const ds = gan.map((g) => g.vid);
    const dau = ds.map(() => '?').join(',');
    const ev = (await db.prepare(
      `SELECT vid, ts, loai, trang, nhan, nguon, thiet_bi, thanh_pho, quoc_gia, phien, sau, giay FROM tk_luot
        WHERE ngay >= ? AND vid IN (${dau}) ORDER BY ts`).bind(tu, ...ds).all()).results || [];
    let don = [];
    try {
      don = (await db.prepare(`SELECT vid, name, created_at FROM bookings WHERE vid IN (${dau})`).bind(...ds).all()).results || [];
    } catch {}
    const [lanTruoc] = await Promise.all([
      db.prepare(`SELECT vid, COUNT(DISTINCT ngay) AS n FROM tk_luot WHERE ngay < ? AND vid IN (${dau}) GROUP BY vid`).bind(tu, ...ds).all().then((r) => r.results || []).catch(() => []),
    ]);
    const truoc = Object.fromEntries(lanTruoc.map((r) => [r.vid, r.n]));
    khachGan = gan.map((g) => {
      const e = ev.filter((x) => x.vid === g.vid);
      const xem1 = e.find((x) => x.loai === 'xem') || e[0] || {};
      return {
        vid: g.vid, cuoi: g.cuoi, soLan: g.so_lan, ngayTruoc: truoc[g.vid] || 0,
        nguon: xem1.nguon, thietBi: xem1.thiet_bi, thanhPho: xem1.thanh_pho, quocGia: xem1.quoc_gia,
        don: don.filter((d) => d.vid === g.vid),
        buoc: e.slice(-40).map((x) => ({ ts: x.ts, loai: x.loai, trang: x.trang, nhan: x.nhan, nguon: x.nguon, phien: x.phien, sau: x.sau, giay: x.giay })),
      };
    });
  }

  return { soNgay, tu, tong: tong[0] || {}, theoNgay, thietBi, nguon, trang, nut, quocGia, thanhPho, ngonNgu, trinhDuyet, theoGio,
    docTheoNguon,
    donDatLich: don?.trongKy, don,
    khachMoi: mq?.moi || 0, khachQuayLai: mq?.quay_lai || 0, khachGan };
}

// ============================================================
//  TỔNG HỢP GỌN ĐẨY VÀO REPO — data/luot/latest.json
// ============================================================
//  Vì sao có phần này (30/11/2026):
//  Phiên xem SEO hằng tuần chỉ đọc được data/gsc/ (Search Console), tức là
//  chỉ thấy phía Google Tìm kiếm. Mà chính số liệu Search Console 5 tuần qua
//  đã cho thấy tìm kiếm KHÔNG ra khách: web đứng hạng 1-3 cho "tiệm nail gần
//  đây" mà 0 nhấp, vì khối bản đồ trả lời thay. Kênh có thể ra khách là bản
//  đồ → website, và số đó nằm trong D1 ở đây, sau mật khẩu admin, nên mỗi
//  tuần không ai đọc tới. Kết quả: 5 tuần phân tích đúng cái kênh đã biết là
//  không ăn thua, và không đọc cái kênh đáng đọc.
//  Cách chữa: mỗi sáng tự ghi một bản tóm gọn vào repo, cạnh data/gsc/.
//  Dùng GITHUB_TOKEN đã có sẵn (trang admin vẫn dùng để lưu bài) — KHÔNG tạo
//  khoá mới, KHÔNG cần chủ tiệm làm gì.
//  File này chỉ có số đã cộng dồn: không có IP, không có mã khách, không có
//  tên hay số điện thoại người đặt lịch. Để công khai trên GitHub được.

const SAI_GON = `quoc_gia = 'VN' AND (thanh_pho LIKE '%Ho Chi Minh%' OR thanh_pho LIKE '%Thu Duc%' OR thanh_pho LIKE '%Binh Thanh%')`;

/**
 * Đếm đơn đặt lịch, tách theo việc có dấu vết khách thật hay không.
 *
 * Vì sao phải tách. Cột `source` của bảng bookings luôn ghi 'web' — chỗ duy
 * nhất trong mã nguồn ghi đơn là biểu mẫu trên web (functions/_lib/booking.js).
 * Nên con số tổng KHÔNG cho biết đơn là của khách tự vào web đặt, hay của
 * khách gọi điện rồi tiệm tự nhập giúp qua chính biểu mẫu đó. Số liệu 28 ngày
 * tới 07/12 cho thấy khoảng cách này rất lớn: 10 đơn trong kho, mà chỉ 2 lượt
 * bấm "Gửi đặt lịch" được đếm. Máy của tiệm đã đặt cờ vsNoTk nên không gửi
 * lượt nào — đơn tiệm tự nhập vì vậy không có dấu vết.
 *
 * Cách tách dựa vào cột `vid`: mã ẩn danh của trình duyệt đã gửi đơn.
 *  • vid có mặt trong bảng lượt truy cập → chắc chắn một khách thật đã vào web
 *    rồi đặt. Đây mới là con số trả lời "web có ra khách không".
 *  • không có vid, hoặc vid chưa từng được đếm lượt → gần như chắc là đơn tiệm
 *    tự nhập giúp. Không phải công của web.
 *
 * Cột vid chỉ được thêm khi có đơn web đầu tiên; chưa có thì trả về null chứ
 * không làm hỏng cả trang thống kê.
 */
async function demDon(db, tu) {
  const kq = { trongKy: null, tatCa: null, coDauVet: null, saiGon: null, khongDauVet: null };
  try {
    const [a, b] = await Promise.all([
      db.prepare(`SELECT COUNT(*) AS n FROM bookings WHERE created_at >= ?`).bind(tu).first(),
      db.prepare(`SELECT COUNT(*) AS n FROM bookings`).first(),
    ]);
    kq.trongKy = a?.n ?? null;
    kq.tatCa = b?.n ?? null;
  } catch { return kq; }
  try {
    const coVet = (dieuKien) => db.prepare(
      `SELECT COUNT(*) AS n FROM bookings b
        WHERE b.created_at >= ? AND b.vid IS NOT NULL AND b.vid != ''
              AND EXISTS (SELECT 1 FROM tk_luot t
                           WHERE t.vid = b.vid${dieuKien ? ` AND ${dieuKien}` : ''})`
    ).bind(tu).first();
    const [cv, sg] = await Promise.all([
      coVet(''),
      coVet(`t.quoc_gia = 'VN' AND (t.thanh_pho LIKE '%Ho Chi Minh%'
             OR t.thanh_pho LIKE '%Thu Duc%' OR t.thanh_pho LIKE '%Binh Thanh%')`),
    ]);
    kq.coDauVet = cv?.n ?? null;
    kq.saiGon = sg?.n ?? null;
    if (kq.trongKy != null && kq.coDauVet != null) kq.khongDauVet = kq.trongKy - kq.coDauVet;
  } catch {}
  return kq;
}

export async function tongHopLuot(env, soNgay = 28) {
  const db = env.BOOKINGS;
  await taoBang(db);
  const tu = gioVN(new Date(Date.now() - (soNgay - 1) * 86400000)).ngay;
  const tu90 = gioVN(new Date(Date.now() - 89 * 86400000)).ngay;
  const q = (sql, ...b) => db.prepare(sql).bind(...b).all().then((r) => r.results || []);

  const dem = (dieuKien) => `SELECT SUM(loai='xem') AS xem,
      COUNT(DISTINCT CASE WHEN loai='xem' THEN COALESCE(vid, khach) END) AS khach,
      SUM(loai='bam') AS bam FROM tk_luot WHERE ngay >= ?${dieuKien ? ` AND ${dieuKien}` : ''}`;
  const nhom = (cot, loai, lim, dieuKien) => q(
    `SELECT ${cot} AS k, COUNT(*) AS n,
            COUNT(DISTINCT COALESCE(vid, khach)) AS kh
       FROM tk_luot
      WHERE ngay >= ? AND loai = ? AND ${cot} IS NOT NULL AND ${cot} != ''
            ${cot === 'nguon' ? `AND nguon != 'Trong web'` : ''}${dieuKien ? ` AND ${dieuKien}` : ''}
      GROUP BY ${cot} ORDER BY n DESC LIMIT ${lim}`, tu, loai);

  /* Khách đọc hay bỏ đi — xếp theo nguồn (thêm 28/12/2026).
     `sau` = cuộn được bao nhiêu phần trăm chiều cao trang, `giay` = ở lại bao
     lâu. Chia thành nhóm thay vì chỉ lấy trung bình, vì trung bình bị một vài
     tab mở quên đóng kéo lệch. Nhóm đáng nhìn nhất là `duoi10giay` và `nong`:
     đó là người bấm vào rồi thoát ngay. */
  const docHay = (cot, dieuKien) => q(
    `SELECT ${cot} AS k, COUNT(*) AS n,
            ROUND(AVG(sau)) AS sauTB, ROUND(AVG(giay)) AS giayTB,
            SUM(sau < 25) AS nong, SUM(sau >= 25 AND sau < 60) AS vua,
            SUM(sau >= 60) AS sauThat,
            SUM(giay < 10) AS duoi10giay, SUM(giay >= 30) AS tren30giay
       FROM tk_luot
      WHERE ngay >= ? AND loai = 'roi' AND sau IS NOT NULL
            AND ${cot} IS NOT NULL AND ${cot} != ''
            ${cot === 'nguon' ? `AND nguon != 'Trong web'` : ''}${dieuKien ? ` AND ${dieuKien}` : ''}
      GROUP BY ${cot} ORDER BY n DESC LIMIT 15`, tu);

  const [tong, tongSG, theoNgay, nguonCot, trang, nut, nutSG, thanhPho, quocGia, thietBi,
         docTheoNguon, docTheoTrang, trinhDuyet] =
    await Promise.all([
      q(dem(''), tu),
      q(dem(SAI_GON), tu),
      q(`SELECT ngay, SUM(loai='xem') AS xem,
                COUNT(DISTINCT CASE WHEN loai='xem' THEN COALESCE(vid, khach) END) AS khach,
                SUM(loai='bam') AS bam
           FROM tk_luot WHERE ngay >= ? GROUP BY ngay ORDER BY ngay`, tu90),
      nhom('nguon', 'xem', 20),
      nhom('trang', 'xem', 25),
      nhom('nhan', 'bam', 20),
      nhom('nhan', 'bam', 20, SAI_GON),
      nhom('thanh_pho', 'xem', 15),
      nhom('quoc_gia', 'xem', 15),
      nhom('thiet_bi', 'xem', 5),
      docHay('nguon'),
      docHay('trang'),
      /* Trình duyệt: cần để biết 950 "người" từ Facebook là 950 người thật hay
         ít người hơn nhưng trình duyệt trong ứng dụng Facebook xoá localStorage
         mỗi lần mở, làm mỗi lượt vào thành một "khách mới". */
      nhom('trinh_duyet', 'xem', 8),
    ]);

  // Đơn đặt lịch: chỉ đếm, không lấy tên hay số điện thoại. Xem demDon().
  const don = await demDon(db, tu);

  return {
    dungLuc: new Date().toISOString(),
    cuaSo: { soNgay, tu, den: gioVN().ngay },
    tong: tong[0] || {},
    saiGon: tongSG[0] || {},   // khách Cloudflare thấy là ở TP.HCM
    don,
    nguon: nguonCot, trang, nut, nutSaiGon: nutSG,
    thanhPho, quocGia, thietBi, trinhDuyet,
    docTheoNguon, docTheoTrang,   // khách đọc hay bỏ đi (từ 28/12/2026)
    theoNgay,                  // 90 ngày, để tuần sau so được
  };
}

/** Ghi bản tóm gọn vào repo. Gọi mỗi sáng từ lượt chạy định kỳ. */
export async function xuatLuot(env) {
  if (!env.BOOKINGS || !env.GITHUB_TOKEN || !env.GITHUB_REPO) return { ghi: false, vi: 'chưa đủ cấu hình' };
  const so = await tongHopLuot(env, 28);
  const noi = JSON.stringify(so, null, 1);
  const cu = await gh.getFile(env, 'data/luot/latest.json').catch(() => null);
  // Chỉ commit khi số thật sự đổi — bỏ qua mốc thời gian, để khỏi tạo
  // commit rỗng mỗi ngày (mỗi commit là một lần Cloudflare dựng lại web).
  const boThoiGian = (t) => String(t || '').replace(/"dungLuc":[^,]+,/, '');
  if (cu && boThoiGian(cu.text) === boThoiGian(noi)) return { ghi: false, vi: 'số không đổi' };
  await gh.putFile(env, 'data/luot/latest.json', gh.toBase64(noi),
    `chore(so-lieu): lượt truy cập thật ${so.cuaSo.den}`);
  return { ghi: true, xem: so.tong?.xem ?? 0, bam: so.tong?.bam ?? 0 };
}
