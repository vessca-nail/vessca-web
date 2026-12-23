/**
 * ============================================================
 *  VESSCA — LẤY SỐ LIỆU GOOGLE ADS (CHỈ ĐỌC)
 * ============================================================
 *  Chạy mỗi sáng bằng GitHub Actions, ghi vào data/ads/latest.json.
 *  Chỉ ĐỌC số liệu và giá thầu ước tính. Không tạo, sửa, bật, tắt gì,
 *  không tiêu thêm đồng nào.
 *
 *  Secrets cần có (GitHub → Settings → Secrets and variables → Actions):
 *    ADS_DEVELOPER_TOKEN   mã nhà phát triển của tài khoản quản lý (MCC)
 *    ADS_CLIENT_ID         OAuth client id (Google Cloud)
 *    ADS_CLIENT_SECRET     OAuth client secret
 *    ADS_REFRESH_TOKEN     refresh token của tài khoản Google đang quản lý Ads
 *    ADS_CUSTOMER_ID       mã tài khoản Ads, 10 số, không dấu gạch
 *    ADS_LOGIN_CUSTOMER_ID (tuỳ chọn) mã tài khoản MCC nếu truy cập qua MCC
 *
 *  Chạy tay: node tools/ads-fetch.mjs
 */
import fs from 'node:fs/promises';

const E = process.env;
const API = `https://googleads.googleapis.com/${E.ADS_API_VERSION || 'v21'}`;
const OUT = 'data/ads/latest.json';

// Từ khoá cần hỏi giá thầu ước tính (Công cụ lập kế hoạch từ khoá).
const TU_KHOA = [
  'tiệm nail gần đây', 'tiệm nail bình thạnh', 'làm nail bình thạnh',
  'nail hàn quốc', 'gội đầu dưỡng sinh bình thạnh', 'nối mi bình thạnh',
];

const thieu = ['ADS_DEVELOPER_TOKEN', 'ADS_CLIENT_ID', 'ADS_CLIENT_SECRET', 'ADS_REFRESH_TOKEN', 'ADS_CUSTOMER_ID'].filter((k) => !E[k]);
if (thieu.length) {
  console.log(`Chưa nối Google Ads (thiếu: ${thieu.join(', ')}). Bỏ qua, giữ file cũ.`);
  process.exit(0);
}
const KH = E.ADS_CUSTOMER_ID.replace(/\D/g, '');

async function token() {
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      client_id: E.ADS_CLIENT_ID, client_secret: E.ADS_CLIENT_SECRET,
      refresh_token: E.ADS_REFRESH_TOKEN, grant_type: 'refresh_token',
    }),
  });
  if (!r.ok) throw new Error(`Đổi refresh token lỗi ${r.status}: ${await r.text()}`);
  return (await r.json()).access_token;
}

let AT;
const headers = () => ({
  Authorization: `Bearer ${AT}`,
  'developer-token': E.ADS_DEVELOPER_TOKEN,
  'Content-Type': 'application/json',
  ...(E.ADS_LOGIN_CUSTOMER_ID ? { 'login-customer-id': E.ADS_LOGIN_CUSTOMER_ID.replace(/\D/g, '') } : {}),
});

async function gaql(query) {
  const r = await fetch(`${API}/customers/${KH}/googleAds:search`, {
    method: 'POST', headers: headers(), body: JSON.stringify({ query, pageSize: 1000 }),
  });
  if (!r.ok) throw new Error(`Google Ads lỗi ${r.status}: ${await r.text()}`);
  return (await r.json()).results || [];
}
const vnd = (micros) => Math.round(Number(micros || 0) / 1e6);

async function thu(ten, fn) {
  try { return await fn(); } catch (e) { console.error(`[${ten}]`, e.message); return { loi: String(e.message).slice(0, 300) }; }
}

async function main() {
  AT = await token();

  const theoNgay = await thu('theoNgay', async () =>
    (await gaql(`SELECT segments.date, metrics.cost_micros, metrics.clicks, metrics.impressions
                 FROM campaign WHERE segments.date DURING LAST_30_DAYS ORDER BY segments.date`))
      .reduce((m, r) => {
        const d = r.segments.date; const a = m.get(d) || { ngay: d, chi: 0, bam: 0, hienRa: 0 };
        a.chi += vnd(r.metrics.costMicros); a.bam += Number(r.metrics.clicks || 0); a.hienRa += Number(r.metrics.impressions || 0);
        return m.set(d, a);
      }, new Map()).values());

  const chienDich = await thu('chienDich', async () =>
    (await gaql(`SELECT campaign.name, campaign.status, campaign.advertising_channel_type, campaign_budget.amount_micros,
                        metrics.cost_micros, metrics.clicks, metrics.impressions, metrics.average_cpc
                 FROM campaign WHERE segments.date DURING LAST_30_DAYS`)).map((r) => ({
      ten: r.campaign.name, trangThai: r.campaign.status, loai: r.campaign.advertisingChannelType,
      nganSachNgay: vnd(r.campaignBudget?.amountMicros), chi: vnd(r.metrics.costMicros),
      bam: Number(r.metrics.clicks || 0), hienRa: Number(r.metrics.impressions || 0), cpcTb: vnd(r.metrics.averageCpc),
    })));

  // Chiến dịch thường: số liệu theo từ khoá, kèm tỷ lệ hiện ở đầu trang.
  const tuKhoa = await thu('tuKhoa', async () =>
    (await gaql(`SELECT ad_group_criterion.keyword.text, ad_group_criterion.keyword.match_type,
                        metrics.cost_micros, metrics.clicks, metrics.impressions, metrics.average_cpc,
                        metrics.search_top_impression_share, metrics.search_absolute_top_impression_share,
                        metrics.search_budget_lost_impression_share, metrics.search_rank_lost_impression_share
                 FROM keyword_view WHERE segments.date DURING LAST_30_DAYS ORDER BY metrics.cost_micros DESC LIMIT 100`))
      .map((r) => ({
        tu: r.adGroupCriterion.keyword.text, kieu: r.adGroupCriterion.keyword.matchType,
        chi: vnd(r.metrics.costMicros), bam: Number(r.metrics.clicks || 0), hienRa: Number(r.metrics.impressions || 0),
        cpcTb: vnd(r.metrics.averageCpc),
        dauTrang: r.metrics.searchTopImpressionShare ?? null, dauTrangTuyetDoi: r.metrics.searchAbsoluteTopImpressionShare ?? null,
        matVeNganSach: r.metrics.searchBudgetLostImpressionShare ?? null, matVeXepHang: r.metrics.searchRankLostImpressionShare ?? null,
      })));

  // Chiến dịch Thông minh (Smart): chỉ có cụm từ tìm kiếm của khách, không có từ khoá.
  const cumTu = await thu('cumTu', async () =>
    (await gaql(`SELECT smart_campaign_search_term_view.search_term, metrics.clicks, metrics.impressions
                 FROM smart_campaign_search_term_view WHERE segments.date DURING LAST_30_DAYS
                 ORDER BY metrics.clicks DESC LIMIT 100`)).map((r) => ({
      tu: r.smartCampaignSearchTermView.searchTerm, bam: Number(r.metrics.clicks || 0), hienRa: Number(r.metrics.impressions || 0),
    })));

  // Giá thầu ước tính để lên đầu trang (Công cụ lập kế hoạch từ khoá).
  const giaThau = await thu('giaThau', async () => {
    const r = await fetch(`${API}/customers/${KH}:generateKeywordIdeas`, {
      method: 'POST', headers: headers(),
      body: JSON.stringify({
        language: 'languageConstants/1040', // tiếng Việt
        geoTargetConstants: ['geoTargetConstants/1028581'], // TP. Hồ Chí Minh
        keywordPlanNetwork: 'GOOGLE_SEARCH', keywordSeed: { keywords: TU_KHOA }, pageSize: 50,
      }),
    });
    if (!r.ok) throw new Error(`Kế hoạch từ khoá lỗi ${r.status}: ${await r.text()}`);
    return ((await r.json()).results || []).map((x) => ({
      tu: x.text, luotTimThang: Number(x.keywordIdeaMetrics?.avgMonthlySearches || 0),
      canhTranh: x.keywordIdeaMetrics?.competition || null,
      thauThap: vnd(x.keywordIdeaMetrics?.lowTopOfPageBidMicros), thauCao: vnd(x.keywordIdeaMetrics?.highTopOfPageBidMicros),
    }));
  });

  await fs.writeFile(OUT, JSON.stringify({ ketNoi: true, capNhat: new Date().toISOString(), theoNgay, chienDich, tuKhoa, cumTu, giaThau }, null, 2));
  console.log('Đã ghi', OUT);
}
main().catch((e) => { console.error(e); process.exit(1); });
