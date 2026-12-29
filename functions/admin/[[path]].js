/**
 * ============================================================
 *  TRANG QUẢN TRỊ VESSCA — /admin
 * ============================================================
 *  Đây là "phòng điều khiển" của website. Từ đây bạn có thể:
 *    • Viết / sửa / xoá bài blog
 *    • Thả file HTML mới để đổi giao diện trang chủ
 *    • Tải ảnh lên
 *    • Quay lui về giao diện cũ nếu lỡ tay
 *
 *  Mọi thay đổi được ghi vào kho GitHub, Cloudflare tự dựng lại web.
 */

import { isLoggedIn, createSession, clearSession, checkPassword, missingConfig, deriveKey } from '../_lib/auth.js';
import * as gh from '../_lib/github.js';
import { chayDinhKy } from '../_lib/anh-blog.js';
import { layThongKe } from '../_lib/thong-ke.js';
import { loginPage, listPage, editorPage, designPage, mediaPage, statusPage, bookingsPage, thongKePage } from '../_lib/pages.js';
import * as ads from '../_lib/ads.js';
import * as meta from '../_lib/meta-ads.js';
import { tongHopQuangCao, theLaiLo, thanhChonKy, chiTietMeta, bangThangNguon } from '../_lib/meta-page.js';
import { docDoanhThuThang, docChiKhac, themChiKhac, xoaChiKhac } from '../_lib/doanh-thu.js';
import { trangQuangCao, trangXacNhan } from '../_lib/quang-cao-page.js';
import goiYTuKhoa from '../../data/ads/tu-khoa-nghien-cuu.json' with { type: 'json' };
import * as xh from '../_lib/xep-hang.js';
import { trangXepHang } from '../_lib/xep-hang-page.js';
import { EDITOR_JS } from '../_lib/editor-js.js';
import { slugify, sanitizeHtml } from '../../lib/utils.mjs';

const POSTS = 'content/posts';
const MEDIA = 'content/media';
const HOMEPAGE = 'src/index.html';

const html = (body, status = 200) =>
  new Response(body, { status, headers: { 'Content-Type': 'text/html; charset=utf-8' } });

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json' } });

const text = (msg, status = 400) =>
  new Response(msg, { status, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });

const thangVN = () => new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 7);
async function theChi(env, kyChon, flash = {}) {
  const homNay = thangVN();
  const nam = homNay.slice(0, 4);
  const lui = (n) => new Date(Date.UTC(Number(nam), Number(homNay.slice(5)) - 1 - n, 1)).toISOString().slice(0, 7);
  // Kỳ xem: 1 tháng cụ thể, "3t" = 3 tháng gần nhất, "nam" = cả năm nay
  let ky = String(kyChon || '');
  if (!(ky === '3t' || ky === 'nam' || (/^\d{4}-(0[1-9]|1[0-2])$/.test(ky) && ky <= homNay))) ky = homNay;
  let cacThang, bangThang, nhan;
  if (ky === '3t') { cacThang = [lui(0), lui(1), lui(2)]; bangThang = cacThang; nhan = '3 tháng gần nhất'; }
  else if (ky === 'nam') {
    cacThang = Array.from({ length: Number(homNay.slice(5)) }, (_, i) => `${nam}-${String(i + 1).padStart(2, '0')}`).reverse();
    bangThang = cacThang; nhan = `Năm ${nam}`;
  } else {
    const [y, mo] = ky.split('-').map(Number);
    cacThang = [ky];
    bangThang = [0, 1, 2].map((i) => new Date(Date.UTC(y, mo - 1 - i, 1)).toISOString().slice(0, 7));
    nhan = `Tháng ${mo}/${y}`;
  }
  const tu = `${bangThang[bangThang.length - 1]}-01`;
  let gTheo = null, loiGoogle = '';
  if (ads.thieuBien(env).length) loiGoogle = 'Chưa cấu hình';
  else { try { gTheo = await ads.docTheoThang(env, tu); } catch (e) { loiGoogle = e.chuaKetNoi ? 'Chưa kết nối' : String(e.message).slice(0, 120); } }
  const mTheo = await meta.docTheoThang(env, tu);
  let dt = { m: {}, capNhat: '' };
  try { dt = await docDoanhThuThang(env, tu); } catch { /* chưa có doanh thu */ }
  const cong = (m, k) => cacThang.reduce((a, t) => a + (m?.[t]?.[k] || 0), 0);
  const dtKy = cacThang.some((t) => dt.m[t]) ? { tong: cong(dt.m, 'tong'), don: cong(dt.m, 'don'), tip: cong(dt.m, 'tip') } : null;
  const luaChon = [
    ...Array.from({ length: Math.min(12, Number(homNay.slice(5)) + 11) }, (_, i) => { const t = lui(i); return { v: t, nhan: `Tháng ${Number(t.slice(5))}/${t.slice(0, 4)}` }; }),
    { v: '3t', nhan: '3 tháng gần nhất' }, { v: 'nam', nhan: `Năm ${nam}` },
  ];
  const tongKy = (m) => ({ chi: cong(m, 'chi'), bam: cong(m, 'bam'), hienRa: cong(m, 'hienRa') });
  let khac = { ds: [], tong: 0 };
  try { khac = await docChiKhac(env, cacThang); } catch { /* chưa có phụ phí */ }
  const coTho = cacThang.some((t) => dt.m[t]?.tho != null);
  const laiLo = theLaiLo({
    nhan, ky, chiTho: coTho ? cong(dt.m, 'tho') : null, chiAds: (gTheo ? cong(gTheo, 'chi') : 0) + (mTheo.loi ? 0 : cong(mTheo.m, 'chi')),
    chiKhac: khac.tong, dsKhac: khac.ds, thu: dtKy ? dtKy.tong : null, thangs: bangThang, dtThang: dt.m, adsThang: Object.fromEntries(bangThang.map((t) => [t, (gTheo?.[t]?.chi || 0) + (mTheo.loi ? 0 : (mTheo.m[t]?.chi || 0))])), homNay: new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10), msg: flash.msg || '', loiMsg: flash.loiMsg || '',
  });
  const tren = thanhChonKy({ ky, luaChon }) + laiLo + tongHopQuangCao({
    nhan, ky, thangs: bangThang,
    g: { tong: gTheo ? tongKy(gTheo) : null, theoThang: gTheo || {}, loi: loiGoogle },
    m: { tong: mTheo.loi ? null : tongKy(mTheo.m), theoThang: mTheo.m, loi: mTheo.loi.slice(0, 120) },
  });
  return { tren, metaPane: chiTietMeta({ thangs: bangThang, cacThang, m: mTheo.m, dong: mTheo.dong, loi: mTheo.loi.slice(0, 120) }), googlePane: bangThangNguon(gTheo || {}, bangThang) };
}

const redirect = (to, headers = {}) =>
  new Response(null, { status: 302, headers: { Location: to, ...headers } });

export async function onRequest(context) {
  const { request, env } = context;
  const url = new URL(request.url);
  const path = url.pathname.replace(/^\/admin\/?/, '').replace(/\/$/, '');
  const method = request.method;

  // ---- Chưa cấu hình xong trên Cloudflare ----
  const missing = missingConfig(env);
  if (missing.length) {
    return html(
      loginPage(
        '',
        `Chưa cấu hình xong. Còn thiếu biến môi trường trong Cloudflare: <b>${missing.join(', ')}</b>.<br>
         Vào Cloudflare → Workers &amp; Pages → dự án này → Settings → Variables and Secrets để thêm.`
      )
    );
  }

  // ---- Đăng nhập / đăng xuất ----
  if (path === 'login' && method === 'POST') {
    const form = await request.formData();
    if (!checkPassword(form.get('password'), env)) {
      return html(loginPage('Mật khẩu không đúng. Thử lại nha.'), 401);
    }
    return redirect('/admin/', { 'Set-Cookie': await createSession(env) });
  }

  if (path === 'logout') {
    return redirect('/admin/', { 'Set-Cookie': clearSession() });
  }

  // ---- Chặn mọi thứ còn lại nếu chưa đăng nhập ----
  if (!(await isLoggedIn(request, env))) {
    if (path.startsWith('api/')) return text('Phiên đăng nhập đã hết hạn. Tải lại trang.', 401);
    return html(loginPage());
  }

  try {
    switch (true) {
      // ---------- Mã JavaScript cho trình soạn bài ----------
      case path === 'editor.js':
        return new Response(EDITOR_JS, {
          headers: {
            'Content-Type': 'application/javascript; charset=utf-8',
            'Cache-Control': 'no-store',
          },
        });

      // ---------- Danh sách bài viết ----------
      case path === '' && url.searchParams.has('code') && url.searchParams.has('state'): {
        // Google chuyển khách về đây sau khi bấm "Kết nối Google Ads"
        if (!(await ads.kiemTraState(url.searchParams.get('state'), env))) return redirect(`/admin/quang-cao?loi=${encodeURIComponent('Phiên kết nối đã hết hạn, bấm Kết nối lại.')}`);
        try {
          await ads.doiMaLayToken(env, url.searchParams.get('code'));
          return redirect(`/admin/quang-cao?msg=${encodeURIComponent('Đã kết nối Google Ads.')}`);
        } catch (e) {
          return redirect(`/admin/quang-cao?loi=${encodeURIComponent(String(e.message).slice(0, 300))}`);
        }
      }

      case path === '':
        return html(listPage({ posts: await loadPosts(env), flash: url.searchParams.get('msg') }));

      // ---------- Viết bài mới ----------
      case path === 'new':
        return html(editorPage({ post: null, isNew: true }));

      // ---------- Sửa bài ----------
      case path.startsWith('edit/'): {
        const slug = decodeURIComponent(path.slice(5));
        const file = await gh.getFile(env, `${POSTS}/${slug}.json`);
        if (!file) return html(listPage({ posts: await loadPosts(env), flash: 'Không tìm thấy bài viết đó.' }));
        return html(editorPage({ post: JSON.parse(file.text), isNew: false }));
      }

      // ---------- Giao diện trang chủ ----------
      case path === 'design': {
        const [history, current] = await Promise.all([
          gh.fileHistory(env, HOMEPAGE),
          gh.getFile(env, HOMEPAGE).catch(() => null),
        ]);
        return html(
          designPage({
            history,
            flash: url.searchParams.get('msg'),
            error: url.searchParams.get('err'),
            currentSize: current?.size,
          })
        );
      }

      // ---------- Thư viện ảnh ----------
      case path === 'media': {
        const files = (await gh.listDir(env, MEDIA))
          .filter((f) => f.type === 'file' && !f.name.startsWith('.'))
          .sort((a, b) => b.name.localeCompare(a.name));
        return html(mediaPage({ files, flash: url.searchParams.get('msg') }));
      }

      // ---------- Thống kê truy cập ----------
      case path === 'thong-ke': {
        if (!env.BOOKINGS) return html(thongKePage({ soNgay: 7, tu: '', tong: {} }));
        const n = [1, 7, 30, 90, 365].includes(Number(url.searchParams.get('ngay'))) ? Number(url.searchParams.get('ngay')) : 7;
        return html(thongKePage(await layThongKe(env, n)));
      }

      // ---------- Xếp hạng Google Maps theo khu vực ----------
      case path === 'xep-hang':
        return html(trangXepHang({ thieu: xh.thieuBien(env) }));

      case path === 'xep-hang/tiem': {
        if (xh.thieuBien(env).length) return json({ loi: 'Chưa có PLACES_API_KEY' }, 400);
        try { return json({ placeId: await xh.layPlaceId(env) }); }
        catch (e) { return json({ loi: String(e.message).slice(0, 300) }, 502); }
      }

      case path === 'xep-hang/tu-khoa': {
        // Từ khoá đang mua trên Google Ads; chưa có thì dùng danh sách gợi ý đã nghiên cứu
        let ds = [];
        if (!ads.thieuBien(env).length) { try { ds = await ads.docTuKhoaDangMua(env); } catch { ds = []; } }
        if (ds.length) return json({ nguon: 'ads', coPlaces: !xh.thieuBien(env).length, tuKhoa: ds });
        return json({ nguon: 'goi-y', coPlaces: !xh.thieuBien(env).length, tuKhoa: goiYTuKhoa.nen.map((r) => ({ tu: r.tu, thau: r.thau, luotTim: r.luotTim })) });
      }

      case path === 'xep-hang/o': {
        if (xh.thieuBien(env).length) return json({ loi: 'Chưa có PLACES_API_KEY' }, 400);
        const p = url.searchParams, num = (k) => Number(p.get(k));
        const q = (p.get('q') || '').slice(0, 80).trim(), lat = num('lat'), lng = num('lng'), banKinh = Math.min(50000, Math.max(100, num('r')));
        const placeId = (p.get('pid') || '').slice(0, 200);
        if (!q || !placeId || !Number.isFinite(lat) || !Number.isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) return json({ loi: 'Thiếu thông tin' }, 400);
        try { return json(await xh.hangTaiDiem(env, { q, lat, lng, banKinh, placeId })); }
        catch (e) { return json({ loi: String(e.message).slice(0, 300) }, 502); }
      }

      // ---------- Quảng cáo Google (chỉ xem) ----------
      case path === 'quang-cao': {
        const thieu = ads.thieuBien(env);
        if (thieu.length) return html(trangQuangCao({ tinhTrang: 'thieuBien', thieu }));
        const flash = { msg: url.searchParams.get('msg'), loiMsg: url.searchParams.get('loi') };
        const tkHoi = (url.searchParams.get('tk') || '').split(/\r?\n/).map((x) => x.trim()).filter(Boolean).slice(0, 10);
        try {
          const data = await ads.docSoLieu(env, tkHoi.length ? tkHoi : undefined);
          return html(trangQuangCao({ tinhTrang: 'ok', data, tuKhoaHoi: tkHoi, che: url.searchParams.get('che'), ...(await theChi(env, url.searchParams.get('ky'), flash)), msg: undefined, loiMsg: undefined }));
        } catch (e) {
          if (e.chuaKetNoi) return html(trangQuangCao({ tinhTrang: 'chuaKetNoi', ...flash }));
          return html(trangQuangCao({ tinhTrang: 'loi', loiMsg: String(e.message) }));
        }
      }

      case path === 'quang-cao/chi-khac' && method === 'POST': {
        const f = Object.fromEntries([...(await request.formData()).entries()].map(([k, v]) => [k, String(v)]));
        const kq = await themChiKhac(env, f);
        const ky = encodeURIComponent(f.ky || '');
        return redirect(`/admin/quang-cao?ky=${ky}&${kq.loi ? 'loi=' + encodeURIComponent(kq.loi) : 'msg=' + encodeURIComponent('Đã lưu phụ phí.')}`);
      }

      case path === 'quang-cao/chi-khac/xoa' && method === 'POST': {
        const f = await request.formData();
        await xoaChiKhac(env, f.get('id'));
        return redirect(`/admin/quang-cao?ky=${encodeURIComponent(String(f.get('ky') || ''))}&msg=${encodeURIComponent('Đã xoá khoản này.')}`);
      }

      case path === 'quang-cao/ket-noi': {
        if (ads.thieuBien(env).length) return redirect('/admin/quang-cao');
        return redirect(await ads.urlKetNoi(env));
      }

      case path === 'quang-cao/lam' && method === 'POST': {
        const f = Object.fromEntries([...(await request.formData()).entries()].map(([k, v]) => [k, String(v)]));
        const kq = ads.chuanHoa(f, env);
        if (kq.loi) return redirect(`/admin/quang-cao?loi=${encodeURIComponent(kq.loi)}`);
        if (f.xacNhan !== '1') return html(trangXacNhan({ f, kq }));
        try {
          await kq.chay(env);
          return redirect(`/admin/quang-cao?msg=${encodeURIComponent('Đã thực hiện: ' + kq.tomTat[0])}`);
        } catch (e) {
          return redirect(`/admin/quang-cao?loi=${encodeURIComponent(String(e.message).slice(0, 500))}`);
        }
      }

      // Trang Meta đã gộp vào trang Quảng cáo
      case path === 'meta' || path.startsWith('meta/'):
        return redirect('/admin/quang-cao');

      // ---------- Đơn đặt lịch từ website ----------
      case path === 'bookings': {
        if (!env.BOOKINGS) {
          return html(
            bookingsPage({
              bookings: [],
              pollKey: null,
              error:
                'Chưa gắn kho dữ liệu đặt lịch (BOOKINGS). Vào Cloudflare → Workers & Pages → ' +
                'vessca-web → Settings → Bindings để nối tới D1 "vessca-bookings".',
            })
          );
        }
        const { results } = await env.BOOKINGS
          .prepare(
            `SELECT id, created_at, name, phone, service, preferred, note, status
               FROM bookings ORDER BY id DESC LIMIT 200`
          )
          .all();
        const fmt = new Intl.DateTimeFormat('vi-VN', {
          timeZone: 'Asia/Ho_Chi_Minh',
          day: '2-digit', month: '2-digit', year: 'numeric',
          hour: '2-digit', minute: '2-digit', hour12: false,
        });
        return html(
          bookingsPage({
            bookings: (results || []).map((b) => ({
              ...b,
              created_at_vn: fmt.format(new Date(b.created_at)),
            })),
            pollKey: await deriveKey('instore-poll', env),
            flash: url.searchParams.get('msg'),
          })
        );
      }

      // ---------- Đổi trạng thái một đơn đặt lịch ----------
      // ---------- Chạy tay việc định kỳ (ảnh blog + đăng bài tới giờ) ----------
      case path === 'api/chay-dinh-ky' && method === 'POST': {
        const kq = await chayDinhKy(env);
        return json(kq);
      }

      case path === 'api/booking-status' && method === 'POST': {
        if (!env.BOOKINGS) return text('Chưa gắn kho dữ liệu đặt lịch.', 503);
        const { ids, status } = await request.json();
        const list = (Array.isArray(ids) ? ids : [])
          .map(Number)
          .filter((n) => Number.isInteger(n) && n > 0)
          .slice(0, 200);
        if (!list.length) return text('Thiếu mã đơn.');
        if (!['moi', 'da_xem', 'da_xac_nhan', 'huy'].includes(status)) {
          return text('Trạng thái không hợp lệ.');
        }
        await env.BOOKINGS
          .prepare(
            `UPDATE bookings SET status = ?, seen_at = ?
              WHERE id IN (${list.map(() => '?').join(',')})`
          )
          .bind(status, new Date().toISOString(), ...list)
          .run();
        return json({ ok: true });
      }

      // ---------- Kiểm tra hệ thống ----------
      case path === 'status': {
        const access = await gh.checkAccess(env);
        const posts = access.ok ? await loadPosts(env) : [];
        return html(
          statusPage({
            repo: env.GITHUB_REPO,
            checks: [
              { ok: true, label: 'Trang quản trị chạy bình thường' },
              { ok: !!env.ADMIN_PASSWORD, label: 'Đã đặt mật khẩu quản trị' },
              { ok: !!env.SESSION_SECRET, label: 'Đã đặt khoá bảo mật phiên đăng nhập' },
              {
                ok: access.ok,
                label: 'Kết nối GitHub',
                detail: access.ok ? `Kho ${access.repo}, nhánh ${access.branch}` : access.reason,
              },
              {
                ok: posts.length > 0,
                label: 'Đã có bài viết',
                detail: `${posts.length} bài — ${posts.filter((p) => p.status === 'published').length} bài đã đăng`,
              },
            ],
          })
        );
      }

      // ---------- Lưu bài viết ----------
      case path === 'api/save' && method === 'POST':
        return await savePost(request, env);

      // ---------- Xoá bài viết ----------
      case path === 'api/delete' && method === 'POST': {
        const { slug } = await request.json();
        if (!slug) return text('Thiếu mã bài viết.');
        await gh.deleteFile(env, `${POSTS}/${slug}.json`, `Xoá bài: ${slug}`);
        return json({ ok: true });
      }

      // ---------- Đổi giao diện trang chủ ----------
      case path === 'api/design' && method === 'POST': {
        const { html: pageHtml } = await request.json();
        if (!pageHtml || pageHtml.length < 200) return text('Nội dung file quá ngắn, có vẻ không đúng.');
        if (pageHtml.length > 3_000_000) return text('File nặng quá 3 MB.');
        await gh.putFile(
          env,
          HOMEPAGE,
          gh.toBase64(pageHtml),
          `Đổi giao diện trang chủ (từ trang admin)`
        );
        return json({ ok: true });
      }

      // ---------- Quay lui giao diện cũ ----------
      case path === 'api/restore' && method === 'POST': {
        const { sha } = await request.json();
        if (!sha) return text('Thiếu mã phiên bản.');
        const old = await gh.getFileAt(env, HOMEPAGE, sha);
        await gh.putFile(
          env,
          HOMEPAGE,
          gh.toBase64(old),
          `Quay lui giao diện trang chủ về ${sha.slice(0, 7)}`
        );
        return json({ ok: true });
      }

      // ---------- Tải ảnh lên ----------
      case path === 'api/media' && method === 'POST':
        return await uploadMedia(request, env);

      default:
        return html(listPage({ posts: await loadPosts(env), flash: 'Không tìm thấy trang đó.' }), 404);
    }
  } catch (err) {
    const msg = err?.message || String(err);
    if (path.startsWith('api/')) return text(msg, 500);
    return html(
      listPage({ posts: [], flash: `Có lỗi xảy ra: ${msg}` }),
      500
    );
  }
}

/** Đọc toàn bộ bài viết từ GitHub, mới nhất lên đầu */
async function loadPosts(env) {
  const files = (await gh.listDir(env, POSTS)).filter((f) => f.name.endsWith('.json'));
  const posts = await Promise.all(
    files.map(async (f) => {
      try {
        const file = await gh.getFile(env, `${POSTS}/${f.name}`);
        return JSON.parse(file.text);
      } catch {
        return null;
      }
    })
  );
  return posts
    .filter(Boolean)
    .sort((a, b) => new Date(b.publishedAt || 0) - new Date(a.publishedAt || 0));
}

async function savePost(request, env) {
  const body = await request.json();

  const slug = slugify(body.slug || body.title || '');
  if (!slug) return text('Đường dẫn bài viết không hợp lệ.');
  if (!body.title?.trim()) return text('Bài viết chưa có tiêu đề.');

  const content = sanitizeHtml(body.content || '');
  if (!content) return text('Bài viết chưa có nội dung.');

  const now = new Date().toISOString();
  const post = {
    slug,
    title: body.title.trim(),
    category: body.category || '',
    author: 'VESSCA',
    status: body.status === 'published' ? 'published' : 'draft',
    publishedAt: body.publishedAt || now,
    updatedAt: now,
    excerpt: (body.excerpt || '').trim(),
    metaTitle: (body.metaTitle || '').trim(),
    metaDescription: (body.metaDescription || '').trim(),
    keywords: Array.isArray(body.keywords) ? body.keywords.filter(Boolean).slice(0, 25) : [],
    coverImage: body.coverImage || '',
    coverAlt: (body.coverAlt || '').trim(),
    faq: Array.isArray(body.faq)
      ? body.faq.filter((f) => f?.q && f?.a).map((f) => ({ q: String(f.q), a: String(f.a) })).slice(0, 12)
      : [],
    content,
  };

  await gh.putFile(
    env,
    `${POSTS}/${slug}.json`,
    gh.toBase64(JSON.stringify(post, null, 2)),
    `${body.oldSlug ? 'Sửa' : 'Thêm'} bài: ${post.title}`
  );

  // Nếu đổi đường dẫn thì xoá file cũ đi cho khỏi trùng bài
  if (body.oldSlug && body.oldSlug !== slug) {
    await gh.deleteFile(env, `${POSTS}/${body.oldSlug}.json`, `Đổi đường dẫn: ${body.oldSlug} → ${slug}`)
      .catch(() => {});
  }

  return json({ ok: true, slug });
}

const IMAGE_TYPES = {
  'image/jpeg': 'jpg',
  'image/png': 'png',
  'image/webp': 'webp',
  'image/gif': 'gif',
  'image/avif': 'avif',
};

async function uploadMedia(request, env) {
  const form = await request.formData();
  const file = form.get('file');
  if (!file || typeof file === 'string') return text('Không nhận được file ảnh.');

  const ext = IMAGE_TYPES[file.type];
  if (!ext) return text('Chỉ nhận ảnh JPG, PNG, WebP, GIF hoặc AVIF.');

  const bytes = new Uint8Array(await file.arrayBuffer());
  if (bytes.length > 5 * 1024 * 1024) return text('Ảnh nặng quá 5 MB.');

  const base = slugify((file.name || 'anh').replace(/\.[^.]+$/, '')) || 'anh';
  const stamp = new Date().toISOString().slice(0, 10).replace(/-/g, '');
  const name = `${stamp}-${base}-${Math.random().toString(36).slice(2, 7)}.${ext}`;

  await gh.putFile(env, `${MEDIA}/${name}`, gh.bytesToBase64(bytes), `Tải ảnh lên: ${name}`);
  return json({ ok: true, url: `/media/${name}`, name });
}
