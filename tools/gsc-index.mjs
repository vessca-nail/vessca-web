/**
 * ============================================================
 *  VESSCA — KIỂM TRẠNG THÁI LẬP CHỈ MỤC + GỬI LẠI SITEMAP
 * ============================================================
 *  1. Gửi lại https://vessca.com/sitemap.xml cho Search Console
 *     (cần service account có quyền "Toàn quyền"/"Chủ sở hữu";
 *      nếu chỉ có quyền xem thì bước này báo lỗi 403 và bỏ qua).
 *  2. Hỏi Google từng bài blog tiếng Việt (URL Inspection API):
 *     đã lập chỉ mục chưa, lý do nếu chưa, lần cuối Google ghé.
 *     Hạn mức Google: 2.000 lượt/ngày, 600 lượt/phút — 1 lượt chạy
 *     dùng khoảng 200 lượt.
 *  Ghi kết quả vào data/gsc/index-status.json.
 *
 *  Lưu ý: Google KHÔNG có API "Yêu cầu lập chỉ mục" cho bài blog.
 *  Nút đó chỉ bấm tay được trong giao diện Search Console.
 *
 *  Cần biến môi trường GSC_SA_KEY (GitHub Secrets).
 */

import crypto from 'node:crypto';
import fs from 'node:fs/promises';

const SITE = 'sc-domain:vessca.com';
const SITEMAP = 'https://vessca.com/sitemap.xml';
const OUT = 'data/gsc/index-status.json';

const b64 = (s) => Buffer.from(s).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');

async function token(sa, scope) {
  const now = Math.floor(Date.now() / 1000);
  const h = b64(JSON.stringify({ alg: 'RS256', typ: 'JWT' }));
  const c = b64(JSON.stringify({ iss: sa.client_email, scope, aud: 'https://oauth2.googleapis.com/token', iat: now, exp: now + 3600 }));
  const sig = b64(crypto.createSign('RSA-SHA256').update(`${h}.${c}`).sign(sa.private_key));
  const r = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: `${h}.${c}.${sig}` }),
  });
  if (!r.ok) throw new Error(`token ${r.status}: ${await r.text()}`);
  return (await r.json()).access_token;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function main() {
  const sa = JSON.parse(process.env.GSC_SA_KEY);
  const ketQua = { chayLuc: new Date().toISOString(), sitemap: null, bai: [] };

  // 1) Gửi lại sitemap
  try {
    const t = await token(sa, 'https://www.googleapis.com/auth/webmasters');
    const r = await fetch(`https://www.googleapis.com/webmasters/v3/sites/${encodeURIComponent(SITE)}/sitemaps/${encodeURIComponent(SITEMAP)}`,
      { method: 'PUT', headers: { Authorization: `Bearer ${t}` } });
    ketQua.sitemap = r.ok ? 'da-gui' : `loi ${r.status}: ${(await r.text()).slice(0, 200)}`;
  } catch (e) { ketQua.sitemap = 'loi ' + e.message; }
  console.log('Sitemap:', ketQua.sitemap);

  // 2) Kiểm từng bài
  const xml = await (await fetch(SITEMAP + '?v=' + Date.now())).text();
  const urls = [...xml.matchAll(/<loc>(https:\/\/vessca\.com\/(?:blog\/[^<]+|[a-z-]+\/)?)<\/loc>/g)]
    .map((m) => m[1]).filter((u) => !/\/(en|ko|zh)\//.test(u));
  const t = await token(sa, 'https://www.googleapis.com/auth/webmasters.readonly');
  for (const url of urls) {
    const r = await fetch('https://searchconsole.googleapis.com/v1/urlInspection/index:inspect', {
      method: 'POST',
      headers: { Authorization: `Bearer ${t}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({ inspectionUrl: url, siteUrl: SITE, languageCode: 'vi' }),
    });
    if (!r.ok) { ketQua.bai.push({ url, loi: r.status }); if (r.status === 429) break; continue; }
    const s = (await r.json()).inspectionResult?.indexStatusResult || {};
    ketQua.bai.push({ url, verdict: s.verdict, trangThai: s.coverageState, ghe: s.lastCrawlTime, canonicalGoogle: s.googleCanonical });
    await sleep(150);
  }
  const dem = {};
  for (const b of ketQua.bai) dem[b.trangThai || 'loi ' + b.loi] = (dem[b.trangThai || 'loi ' + b.loi] || 0) + 1;
  ketQua.tongHop = dem;
  console.log(dem);
  await fs.writeFile(OUT, JSON.stringify(ketQua, null, 2));
}

main().catch((e) => { console.error(e); process.exit(1); });
