/**
 * ============================================================
 *  GOOGLE ADS — xem số liệu và thao tác ngay trong admin
 * ============================================================
 *  Biến cấu hình trên Cloudflare (Variables and Secrets):
 *    ADS_DEVELOPER_TOKEN    (tuỳ chọn) mã nhà phát triển. Từ 9/2026 Google tính quyền theo
 *                           Cloud project của OAuth client và bỏ qua mã này.
 *    ADS_CLIENT_ID          OAuth client id
 *    ADS_CLIENT_SECRET      OAuth client secret
 *    ADS_CUSTOMER_ID        mã tài khoản Ads chạy quảng cáo (10 số)
 *    ADS_LOGIN_CUSTOMER_ID  mã tài khoản quản lý (MCC), nếu truy cập qua MCC
 *    ADS_REDIRECT_URI       (tuỳ chọn) mặc định https://vessca.com/admin/
 *    ADS_API_VERSION        (tuỳ chọn) mặc định v25
 *
 *  Refresh token KHÔNG nằm trong biến: lưu trong D1 (bảng ads_cfg) sau khi
 *  bấm "Kết nối Google Ads" ở /admin/quang-cao.
 *
 *  AN TOÀN TIỀN:
 *   • Mọi thao tác ghi đều phải qua màn hình xác nhận ghi rõ số tiền.
 *   • Chiến dịch tạo mới luôn ở trạng thái TẠM DỪNG; bật là bước riêng.
 *   • Có trần: ngân sách tối đa mỗi ngày và giá thầu tối đa mỗi lượt bấm.
 */

import { deriveKey } from './auth.js';

export const TRAN_NGAN_SACH = 200000; // đ/ngày
export const TRAN_GIA_THAU = 30000; // đ/lượt bấm
const SCOPE = 'https://www.googleapis.com/auth/adwords';

export const BIEN_BAT_BUOC = ['ADS_CLIENT_ID', 'ADS_CLIENT_SECRET', 'ADS_CUSTOMER_ID'];
export const thieuBien = (env) => BIEN_BAT_BUOC.filter((k) => !env[k]);
const api = (env) => `https://googleads.googleapis.com/${env.ADS_API_VERSION || 'v25'}`;
const khId = (env) => String(env.ADS_CUSTOMER_ID).replace(/\D/g, '');
export const redirectUri = (env) => env.ADS_REDIRECT_URI || 'https://vessca.com/admin/';

/* ---------- Kho refresh token (D1) ---------- */
async function taoBang(db) {
  await db.prepare('CREATE TABLE IF NOT EXISTS ads_cfg (k TEXT PRIMARY KEY, v TEXT)').run();
}
export async function layRefreshToken(env) {
  if (!env.BOOKINGS) return null;
  await taoBang(env.BOOKINGS);
  const r = await env.BOOKINGS.prepare("SELECT v FROM ads_cfg WHERE k='refresh_token'").first();
  return r?.v || null;
}
async function luuRefreshToken(env, v) {
  await taoBang(env.BOOKINGS);
  await env.BOOKINGS.prepare("INSERT INTO ads_cfg (k,v) VALUES ('refresh_token',?) ON CONFLICT(k) DO UPDATE SET v=excluded.v").bind(v).run();
}

/* ---------- Kết nối OAuth ---------- */
export async function urlKetNoi(env) {
  const nonce = `${Date.now().toString(36)}${crypto.randomUUID().replace(/-/g, '').slice(0, 12)}`;
  const state = `${nonce}.${await deriveKey(`ads-oauth-${nonce}`, env)}`;
  const q = new URLSearchParams({
    client_id: env.ADS_CLIENT_ID, redirect_uri: redirectUri(env), response_type: 'code',
    scope: SCOPE, access_type: 'offline', prompt: 'consent', state,
  });
  return `https://accounts.google.com/o/oauth2/v2/auth?${q}`;
}

export async function kiemTraState(state, env) {
  const [nonce, sig] = String(state || '').split('.');
  if (!nonce || !sig) return false;
  const tao = parseInt(nonce.slice(0, nonce.length - 12), 36);
  if (!tao || Date.now() - tao > 10 * 60 * 1000) return false;
  return sig === (await deriveKey(`ads-oauth-${nonce}`, env));
}

export async function doiMaLayToken(env, code) {
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      code, client_id: env.ADS_CLIENT_ID, client_secret: env.ADS_CLIENT_SECRET,
      redirect_uri: redirectUri(env), grant_type: 'authorization_code',
    }),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`Google từ chối mã: ${d.error_description || d.error || r.status}`);
  if (!d.refresh_token) throw new Error('Google không trả refresh token. Thử bấm Kết nối lại.');
  await luuRefreshToken(env, d.refresh_token);
}

async function accessToken(env) {
  const rt = await layRefreshToken(env);
  if (!rt) throw Object.assign(new Error('Chưa kết nối Google Ads.'), { chuaKetNoi: true });
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ client_id: env.ADS_CLIENT_ID, client_secret: env.ADS_CLIENT_SECRET, refresh_token: rt, grant_type: 'refresh_token' }),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(`Đăng nhập Google Ads hết hạn hoặc bị thu hồi (${d.error || r.status}). Bấm Kết nối lại.`), { chuaKetNoi: true });
  return d.access_token;
}

async function goi(env, path, body) {
  const at = await accessToken(env);
  const r = await fetch(`${api(env)}/customers/${khId(env)}${path}`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${at}`, 'Content-Type': 'application/json',
      ...(env.ADS_DEVELOPER_TOKEN ? { 'developer-token': env.ADS_DEVELOPER_TOKEN } : {}),
      ...(env.ADS_LOGIN_CUSTOMER_ID ? { 'login-customer-id': String(env.ADS_LOGIN_CUSTOMER_ID).replace(/\D/g, '') } : {}),
    },
    body: JSON.stringify(body),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) {
    const chiTiet = d.error?.details?.flatMap((x) => (x.errors || []).map((e) => e.message)).filter(Boolean).join(' · ');
    throw new Error(`Google Ads ${r.status}: ${chiTiet || d.error?.message || 'lỗi không rõ'}`);
  }
  return d;
}
const gaql = async (env, query) => (await goi(env, '/googleAds:search', { query })).results || [];
const vnd = (micros) => Math.round(Number(micros || 0) / 1e6);
const micros = (d) => String(Math.round(Number(d)) * 1000000);

async function thu(ten, fn) {
  try { return await fn(); } catch (e) { if (e.chuaKetNoi) throw e; return { loi: String(e.message).slice(0, 400) }; }
}

/* ---------- Từ khoá đang mua (nhẹ, dùng cho trang Thống kê) ---------- */
export async function docTuKhoaDangMua(env) {
  await accessToken(env);
  const rows = await gaql(env, `SELECT ad_group_criterion.keyword.text, ad_group_criterion.cpc_bid_micros,
      metrics.cost_micros, metrics.clicks, metrics.average_cpc
      FROM keyword_view WHERE segments.date DURING LAST_30_DAYS AND ad_group_criterion.status = 'ENABLED'
      ORDER BY metrics.cost_micros DESC LIMIT 40`);
  const m = new Map();
  for (const r of rows) {
    const tu = r.adGroupCriterion.keyword.text;
    const a = m.get(tu) || { tu, giaThau: vnd(r.adGroupCriterion.cpcBidMicros), chi: 0, bam: 0 };
    a.chi += vnd(r.metrics.costMicros); a.bam += Number(r.metrics.clicks || 0);
    m.set(tu, a);
  }
  return [...m.values()].slice(0, 20).map((a) => ({ ...a, cpc: a.bam ? Math.round(a.chi / a.bam) : 0 }));
}

/* ---------- Chi tháng này (cho thẻ tổng hợp Google + Meta) ---------- */
export async function docChiThangNay(env) {
  const rows = await gaql(env, `SELECT metrics.cost_micros FROM customer WHERE segments.date DURING THIS_MONTH`);
  return rows.reduce((a, r) => a + vnd(r.metrics.costMicros), 0);
}

/** Chi + bấm + hiện ra theo tháng, từ ngày `tu` (YYYY-MM-DD) tới hôm nay. Trả { 'YYYY-MM': {chi,bam,hienRa} } */
export async function docTheoThang(env, tu) {
  const rows = await gaql(env, `SELECT segments.month, metrics.cost_micros, metrics.clicks, metrics.impressions
      FROM customer WHERE segments.date >= '${tu}' AND segments.date <= '${new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10)}'`);
  const m = {};
  for (const r of rows) {
    const k = String(r.segments.month).slice(0, 7);
    const a = m[k] || (m[k] = { chi: 0, bam: 0, hienRa: 0 });
    a.chi += vnd(r.metrics.costMicros); a.bam += Number(r.metrics.clicks || 0); a.hienRa += Number(r.metrics.impressions || 0);
  }
  return m;
}

/* ---------- Đọc số liệu (30 ngày) ---------- */
const TU_KHOA_GOI_Y = ['tiệm nail gần đây', 'tiệm nail bình thạnh', 'làm nail bình thạnh', 'nail hàn quốc', 'gội đầu dưỡng sinh bình thạnh'];

export async function docSoLieu(env, tuKhoaHoi = TU_KHOA_GOI_Y) {
  await accessToken(env); // báo "chưa kết nối" sớm
  const [theoNgay, dsChienDich, soLieuCD, tuKhoa, cumTu, giaThau] = await Promise.all([
    thu('ngay', async () => [...(await gaql(env, `SELECT segments.date, metrics.cost_micros, metrics.clicks, metrics.impressions
        FROM campaign WHERE segments.date DURING LAST_30_DAYS ORDER BY segments.date`)).reduce((m, r) => {
      const d = r.segments.date; const a = m.get(d) || { ngay: d, chi: 0, bam: 0, hienRa: 0 };
      a.chi += vnd(r.metrics.costMicros); a.bam += Number(r.metrics.clicks || 0); a.hienRa += Number(r.metrics.impressions || 0);
      return m.set(d, a);
    }, new Map()).values()]),
    thu('cd', async () => (await gaql(env, `SELECT campaign.resource_name, campaign.name, campaign.status, campaign.advertising_channel_type,
        campaign.campaign_budget, campaign_budget.amount_micros FROM campaign WHERE campaign.status != 'REMOVED'`)).map((r) => ({
      id: r.campaign.resourceName, ten: r.campaign.name, trangThai: r.campaign.status, loai: r.campaign.advertisingChannelType,
      nganSachId: r.campaign.campaignBudget, nganSachNgay: vnd(r.campaignBudget?.amountMicros), chi: 0, bam: 0, hienRa: 0, cpcTb: 0,
    }))),
    thu('cdso', async () => (await gaql(env, `SELECT campaign.resource_name, metrics.cost_micros, metrics.clicks, metrics.impressions
        FROM campaign WHERE segments.date DURING LAST_30_DAYS AND campaign.status != 'REMOVED'`))),
    thu('tk', async () => (await gaql(env, `SELECT ad_group_criterion.resource_name, ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
        ad_group_criterion.cpc_bid_micros, metrics.cost_micros, metrics.clicks, metrics.impressions, metrics.average_cpc,
        metrics.search_top_impression_share, metrics.search_absolute_top_impression_share
        FROM keyword_view WHERE segments.date DURING LAST_30_DAYS AND ad_group_criterion.status != 'REMOVED'
        ORDER BY metrics.cost_micros DESC LIMIT 100`)).map((r) => ({
      id: r.adGroupCriterion.resourceName, tu: r.adGroupCriterion.keyword.text, kieu: r.adGroupCriterion.keyword.matchType,
      giaThau: vnd(r.adGroupCriterion.cpcBidMicros), chi: vnd(r.metrics.costMicros), bam: Number(r.metrics.clicks || 0),
      hienRa: Number(r.metrics.impressions || 0), cpcTb: vnd(r.metrics.averageCpc),
      dauTrang: r.metrics.searchTopImpressionShare ?? null, dauTrangTuyetDoi: r.metrics.searchAbsoluteTopImpressionShare ?? null,
    }))),
    thu('ct', async () => (await gaql(env, `SELECT smart_campaign_search_term_view.search_term, metrics.clicks, metrics.impressions
        FROM smart_campaign_search_term_view WHERE segments.date DURING LAST_30_DAYS ORDER BY metrics.clicks DESC LIMIT 100`)).map((r) => ({
      tu: r.smartCampaignSearchTermView.searchTerm, bam: Number(r.metrics.clicks || 0), hienRa: Number(r.metrics.impressions || 0),
    }))),
    thu('gt', async () => {
      let d;
      try { d = await goi(env, ':generateKeywordIdeas', {
        language: 'languageConstants/1040', geoTargetConstants: ['geoTargetConstants/1028581'],
        keywordPlanNetwork: 'GOOGLE_SEARCH', keywordSeed: { keywords: tuKhoaHoi }, pageSize: 50,
      }); } catch (e) {
        if (/ 403:/.test(e.message)) return { loi: 'Mức truy cập Explorer của Google chưa cho xem giá thầu ước tính. Muốn xem, mở Công cụ lập kế hoạch từ khoá trong Google Ads, hoặc nâng mức truy cập API lên Cơ bản.' };
        throw e;
      }
      return (d.results || []).map((x) => ({
        tu: x.text, luotTimThang: Number(x.keywordIdeaMetrics?.avgMonthlySearches || 0), canhTranh: x.keywordIdeaMetrics?.competition || null,
        thauThap: vnd(x.keywordIdeaMetrics?.lowTopOfPageBidMicros), thauCao: vnd(x.keywordIdeaMetrics?.highTopOfPageBidMicros),
      }));
    }),
  ]);

  let chienDich = dsChienDich;
  if (Array.isArray(dsChienDich) && Array.isArray(soLieuCD)) {
    const m = new Map(dsChienDich.map((c) => [c.id, c]));
    for (const r of soLieuCD) {
      const c = m.get(r.campaign.resourceName); if (!c) continue;
      c.chi += vnd(r.metrics.costMicros); c.bam += Number(r.metrics.clicks || 0); c.hienRa += Number(r.metrics.impressions || 0);
    }
    for (const c of dsChienDich) c.cpcTb = c.bam ? Math.round(c.chi / c.bam) : 0;
  }
  return { capNhat: new Date().toISOString(), theoNgay, chienDich, tuKhoa, cumTu, giaThau };
}

/* ============================================================
 *  THAO TÁC GHI — luôn qua xác nhận
 *  chuanHoa(f) kiểm tra dữ liệu form, trả về:
 *    { loi } hoặc { tomTat: [dòng mô tả], tien: 'câu nói về tiền', chay(env) }
 *  Hàm này chạy cả lúc xem trước lẫn lúc thực hiện, nên dữ liệu gửi
 *  lên không bao giờ được tin mà không kiểm lại.
 * ============================================================ */
const so = (n) => Number(n).toLocaleString('vi-VN');
const nguyen = (x) => { const n = Number(String(x || '').replace(/[^\d]/g, '')); return Number.isFinite(n) ? n : 0; };
const MA = /^customers\/\d+\/(campaignBudgets|campaigns|adGroupCriteria)\/[\d~]+$/;

export function chuanHoa(f, env) {
  const kh = `customers/${khId(env)}/`;
  const thuocTaiKhoan = (id, loai) => typeof id === 'string' && id.startsWith(kh + loai + '/') && MA.test(id);
  const hd = f.hanhDong;

  if (hd === 'ngan-sach') {
    const moi = nguyen(f.soTien), cu = nguyen(f.cu);
    if (!thuocTaiKhoan(f.id, 'campaignBudgets')) return { loi: 'Thiếu ngân sách cần đổi.' };
    if (moi < 10000) return { loi: 'Ngân sách mỗi ngày tối thiểu 10.000đ.' };
    if (moi > TRAN_NGAN_SACH) return { loi: `Ngân sách mỗi ngày không được quá ${so(TRAN_NGAN_SACH)}đ (trần an toàn trong code).` };
    return {
      tomTat: [`Chiến dịch: ${f.ten || ''}`, `Ngân sách mỗi ngày: ${so(cu)}đ → ${so(moi)}đ`],
      tien: `Tối đa khoảng ${so(moi * 30)}đ mỗi tháng (trung bình ${so(moi)}đ/ngày, Google có thể chi tới gấp đôi vào một ngày đông khách).`,
      chay: (e) => goi(e, '/campaignBudgets:mutate', { operations: [{ updateMask: 'amount_micros', update: { resourceName: f.id, amountMicros: micros(moi) } }] }),
    };
  }

  if (hd === 'trang-thai') {
    const tt = f.trangThai;
    if (!thuocTaiKhoan(f.id, 'campaigns')) return { loi: 'Thiếu chiến dịch.' };
    if (!['ENABLED', 'PAUSED'].includes(tt)) return { loi: 'Trạng thái không hợp lệ.' };
    const bat = tt === 'ENABLED';
    const ns = nguyen(f.nganSach);
    return {
      tomTat: [`Chiến dịch: ${f.ten || ''}`, bat ? 'BẬT chiến dịch (bắt đầu chạy và tính tiền)' : 'TẠM DỪNG chiến dịch (ngừng tiêu tiền)'],
      tien: bat ? `Chiến dịch sẽ bắt đầu tiêu tiền thật, ngân sách ${ns ? so(ns) + 'đ' : 'đã đặt'} mỗi ngày.` : 'Không tiêu thêm tiền khi tạm dừng.',
      chay: (e) => goi(e, '/campaigns:mutate', { operations: [{ updateMask: 'status', update: { resourceName: f.id, status: tt } }] }),
    };
  }

  if (hd === 'gia-thau') {
    const moi = nguyen(f.soTien), cu = nguyen(f.cu);
    if (!thuocTaiKhoan(f.id, 'adGroupCriteria')) return { loi: 'Thiếu từ khoá.' };
    if (moi < 500) return { loi: 'Giá thầu tối thiểu 500đ.' };
    if (moi > TRAN_GIA_THAU) return { loi: `Giá thầu không được quá ${so(TRAN_GIA_THAU)}đ mỗi lượt bấm (trần an toàn trong code).` };
    return {
      tomTat: [`Từ khoá: ${f.ten || ''}`, `Giá thầu tối đa mỗi lượt bấm: ${so(cu)}đ → ${so(moi)}đ`],
      tien: 'Giá thầu cao hơn thì dễ lên đầu trang hơn nhưng mỗi lượt bấm có thể tốn nhiều hơn. Tổng chi mỗi ngày vẫn bị giới hạn bởi ngân sách.',
      chay: (e) => goi(e, '/adGroupCriteria:mutate', { operations: [{ updateMask: 'cpc_bid_micros', update: { resourceName: f.id, cpcBidMicros: micros(moi) } }] }),
    };
  }

  if (hd === 'tao-chien-dich') return chuanHoaTao(f, kh);
  return { loi: 'Thao tác không hợp lệ.' };
}

const dong = (s) => String(s || '').split(/\r?\n/).map((x) => x.trim()).filter(Boolean);

function chuanHoaTao(f, kh) {
  const ten = String(f.ten || '').trim();
  const ns = nguyen(f.nganSach), thau = nguyen(f.giaThau);
  const tuKhoa = [...new Set(dong(f.tuKhoa).map((x) => x.toLowerCase()))];
  const tieuDe = dong(f.tieuDe), moTa = dong(f.moTa);
  const loaiTru = [...new Set(dong(f.loaiTru).map((x) => x.toLowerCase()))];
  const url = String(f.url || '').trim();
  if (!ten || ten.length > 100) return { loi: 'Cần tên chiến dịch (tối đa 100 ký tự).' };
  if (ns < 10000 || ns > TRAN_NGAN_SACH) return { loi: `Ngân sách mỗi ngày từ 10.000đ đến ${so(TRAN_NGAN_SACH)}đ.` };
  if (thau < 500 || thau > TRAN_GIA_THAU) return { loi: `Giá thầu mỗi lượt bấm từ 500đ đến ${so(TRAN_GIA_THAU)}đ.` };
  if (!tuKhoa.length || tuKhoa.length > 20) return { loi: 'Cần từ 1 đến 20 từ khoá (mỗi dòng một từ).' };
  if (tuKhoa.some((k) => k.length > 80)) return { loi: 'Mỗi từ khoá tối đa 80 ký tự.' };
  if (loaiTru.length > 30 || loaiTru.some((k) => k.length > 80)) return { loi: 'Từ khoá loại trừ tối đa 30 từ, mỗi từ tối đa 80 ký tự.' };
  if (tieuDe.length < 3 || tieuDe.length > 15) return { loi: 'Cần từ 3 đến 15 tiêu đề (mỗi dòng một tiêu đề).' };
  if (tieuDe.some((t) => t.length > 30)) return { loi: `Tiêu đề tối đa 30 ký tự. Dòng quá dài: "${tieuDe.find((t) => t.length > 30)}"` };
  if (moTa.length < 2 || moTa.length > 4) return { loi: 'Cần từ 2 đến 4 mô tả (mỗi dòng một mô tả).' };
  if (moTa.some((t) => t.length > 90)) return { loi: `Mô tả tối đa 90 ký tự. Dòng quá dài: "${moTa.find((t) => t.length > 90)}"` };
  let u; try { u = new URL(url); } catch { return { loi: 'Địa chỉ trang đích không hợp lệ.' }; }
  if (u.protocol !== 'https:' || !/^(www\.)?vessca\.com$/.test(u.hostname)) return { loi: 'Trang đích phải là một trang trên vessca.com (https).' };

  return {
    tomTat: [
      `Tạo chiến dịch Tìm kiếm: ${ten}`, `Ngân sách: ${so(ns)}đ mỗi ngày`, `Giá thầu tối đa: ${so(thau)}đ mỗi lượt bấm`,
      'Khu vực: TP. Hồ Chí Minh · Ngôn ngữ: Tiếng Việt · Chỉ mạng tìm kiếm Google',
      `Từ khoá (khớp cụm từ): ${tuKhoa.join(', ')}`,
      ...(loaiTru.length ? [`Từ khoá loại trừ (không hiện khi khách gõ): ${loaiTru.join(', ')}`] : []), `Tiêu đề: ${tieuDe.join(' | ')}`, `Mô tả: ${moTa.join(' | ')}`, `Trang đích: ${u.href}`,
      'Chiến dịch được tạo ở trạng thái TẠM DỪNG. Chưa tiêu đồng nào cho tới khi chị bấm Bật.',
    ],
    tien: `Tạo xong chưa tốn tiền. Khi bật, tối đa khoảng ${so(ns * 30)}đ mỗi tháng.`,
    chay: (e) => goi(e, '/googleAds:mutate', { mutateOperations: [
      { campaignBudgetOperation: { create: { resourceName: `${kh}campaignBudgets/-1`, name: `${ten} · ngân sách ${Date.now()}`, amountMicros: micros(ns), deliveryMethod: 'STANDARD', explicitlyShared: false } } },
      { campaignOperation: { create: {
        resourceName: `${kh}campaigns/-2`, name: ten, status: 'PAUSED', advertisingChannelType: 'SEARCH', campaignBudget: `${kh}campaignBudgets/-1`,
        manualCpc: { enhancedCpcEnabled: false },
        networkSettings: { targetGoogleSearch: true, targetSearchNetwork: false, targetContentNetwork: false },
        containsEuPoliticalAdvertising: 'DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING',
      } } },
      { campaignCriterionOperation: { create: { campaign: `${kh}campaigns/-2`, location: { geoTargetConstant: 'geoTargetConstants/1028581' } } } },
      { campaignCriterionOperation: { create: { campaign: `${kh}campaigns/-2`, language: { languageConstant: 'languageConstants/1040' } } } },
      ...loaiTru.map((k) => ({ campaignCriterionOperation: { create: { campaign: `${kh}campaigns/-2`, negative: true, keyword: { text: k, matchType: 'PHRASE' } } } })),
      { adGroupOperation: { create: { resourceName: `${kh}adGroups/-3`, name: `${ten} · nhóm 1`, campaign: `${kh}campaigns/-2`, status: 'ENABLED', type: 'SEARCH_STANDARD', cpcBidMicros: micros(thau) } } },
      ...tuKhoa.map((k) => ({ adGroupCriterionOperation: { create: { adGroup: `${kh}adGroups/-3`, status: 'ENABLED', keyword: { text: k, matchType: 'PHRASE' } } } })),
      { adGroupAdOperation: { create: { adGroup: `${kh}adGroups/-3`, status: 'ENABLED', ad: {
        finalUrls: [u.href], responsiveSearchAd: { headlines: tieuDe.map((text) => ({ text })), descriptions: moTa.map((text) => ({ text })) },
      } } } },
    ] }),
  };
}
