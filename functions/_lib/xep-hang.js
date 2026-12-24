/**
 * ============================================================
 *  XẾP HẠNG GOOGLE MAPS THEO KHU VỰC — /admin/xep-hang
 * ============================================================
 *  Với mỗi điểm trên một lưới quanh tiệm, hỏi Google Maps "nail" (hoặc từ khoá khác)
 *  như thể khách đang đứng ở điểm đó, rồi xem tiệm đứng thứ mấy trong kết quả.
 *
 *  Biến cấu hình trên Cloudflare (Variables and Secrets):
 *    PLACES_API_KEY   khoá Google Maps Platform, đã bật "Places API (New)"
 *    PLACES_PLACE_ID  (tuỳ chọn) mã địa điểm của tiệm; không điền thì tự tìm theo tên + toạ độ
 *
 *  CHI PHÍ: chỉ xin trường `places.id` nên Google tính vào SKU
 *  "Text Search Essentials (IDs Only)" — không giới hạn, không tính tiền.
 *  (Vẫn cần tài khoản thanh toán gắn với Cloud project, nhưng không phát sinh phí.)
 */
import { site } from '../../site.config.mjs';

export const thieuBien = (env) => (env.PLACES_API_KEY ? [] : ['PLACES_API_KEY']);

const URL_TIM = 'https://places.googleapis.com/v1/places:searchText';

async function timKiem(env, body) {
  const r = await fetch(URL_TIM, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-Goog-Api-Key': env.PLACES_API_KEY,
      'X-Goog-FieldMask': 'places.id', // chỉ lấy mã => miễn phí
    },
    body: JSON.stringify({ languageCode: 'vi', regionCode: 'VN', ...body }),
  });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`Google Places ${r.status}: ${d.error?.message || 'lỗi không rõ'}`);
  return (d.places || []).map((p) => p.id);
}

/** Mã địa điểm của tiệm trên Google Maps */
export async function layPlaceId(env) {
  if (env.PLACES_PLACE_ID) return env.PLACES_PLACE_ID;
  const { latitude: lat, longitude: lng } = site.address;
  const ids = await timKiem(env, {
    textQuery: `${site.legalName} ${site.address.street} ${site.address.district}`,
    pageSize: 1,
    locationBias: { circle: { center: { latitude: lat, longitude: lng }, radius: 300 } },
  });
  if (!ids.length) throw new Error('Không tìm thấy tiệm trên Google Maps. Điền PLACES_PLACE_ID trên Cloudflare.');
  return ids[0];
}

/** Đứng ở (lat,lng) gõ `q` thì tiệm đứng thứ mấy (1–20), hoặc null nếu ngoài top 20 */
export async function hangTaiDiem(env, { q, lat, lng, banKinh, placeId }) {
  const ids = await timKiem(env, {
    textQuery: q,
    pageSize: 20,
    locationBias: { circle: { center: { latitude: lat, longitude: lng }, radius: banKinh } },
  });
  const i = ids.indexOf(placeId);
  return { hang: i < 0 ? null : i + 1, tong: ids.length };
}

export const TU_KHOA_GOI_Y = ['nail', 'nail gần đây', 'tiệm nail', 'tiệm nail Bình Thạnh', 'làm nail', 'nối mi nail'];
