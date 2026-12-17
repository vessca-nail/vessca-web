/**
 * ============================================================
 *  TRANG BẢNG GIÁ RIÊNG — /bang-gia/ (+ /en/, /ko/, /zh/)
 * ============================================================
 *  Để gửi link cho khách hỏi giá. Lấy giá THẲNG từ phần "Dịch vụ & bảng giá"
 *  trên trang chủ (src/index.html) và chữ từ bảng I18N của trang chủ — nên
 *  chỉ cần sửa giá MỘT chỗ (trang chủ), trang này tự cập nhật khi build.
 *  Không có accordion, không co giãn: mọi nhóm hiện sẵn, có thanh chọn nhóm
 *  để nhảy tới — xem trên điện thoại không bị nhảy trang.
 */

import { LOGO_SVG } from './render.mjs';

const LANGS = ['vi', 'en', 'ko', 'zh'];
const BASE = { vi: '', en: '/en', ko: '/ko', zh: '/zh' };
const HREFLANG = { vi: 'vi-VN', en: 'en', ko: 'ko', zh: 'zh-Hant' };
const LABEL = { vi: 'VI', en: 'EN', ko: '한국어', zh: '中文' };

// Nút chuyển giữa hai bảng giá (đợt 38): Nail | Gội đầu
const TAB = { vi: ['Nail', 'Gội đầu'], en: ['Nail', 'Head spa'], ko: ['네일', '헤드 스파'], zh: ['美甲', '洗髮'] };
const UI = {
  vi: {
    title: 'Bảng giá dịch vụ',
    metaTitle: 'Bảng giá nail VESSCA — tiệm nail Hàn Quốc Bình Thạnh (Gia Định)',
    metaDesc: 'Bảng giá đầy đủ tại VESSCA: chăm sóc móng từ 60.000₫, sơn gel từ 130.000₫, sơn Hàn cao cấp từ 220.000₫, úp móng, đắp gel, nail art. 251/30 Lê Quang Định, Gia Định, TP.HCM.',
    intro: 'Mức giá có thể thay đổi tùy theo mẫu thiết kế và tình trạng móng thực tế. Bạn vui lòng liên hệ trực tiếp với tiệm hoặc kỹ thuật viên để được tư vấn và báo giá chi tiết trước khi thực hiện.',
    hours: 'Mở cửa 9:00–20:30 mỗi ngày',
    address: '251/30 Lê Quang Định, phường Gia Định, TP.HCM',
    book: 'Đặt lịch', call: 'Gọi', map: 'Chỉ đường', share: 'Chia sẻ', copied: 'Đã chép link',
    home: 'Trang chủ', updated: 'Cập nhật', blog: 'Blog',
    warranty: 'Bảo hành 5 ngày · Dụng cụ tiệt trùng bằng máy sau mỗi khách',
    pre: { from: (p) => `từ ${p}`, each: 'viên', color: 'màu', set: 'bộ' },
  },
  en: {
    title: 'Price list',
    metaTitle: 'VESSCA Price List — Korean Nail Salon, Binh Thanh, Saigon',
    metaDesc: 'Full VESSCA price list: nail care from 60,000₫, gel from 130,000₫, premium Korean gel from 220,000₫, extensions, builder gel, nail art. 251/30 Le Quang Dinh, Gia Dinh ward, Ho Chi Minh City.',
    intro: 'Prices may vary with your design and the actual condition of your nails. Please contact the salon or your technician directly for advice and a detailed quote before we begin.',
    hours: 'Open 9:00–20:30 daily',
    address: '251/30 Le Quang Dinh, Gia Dinh ward, Ho Chi Minh City',
    book: 'Book', call: 'Call', map: 'Directions', share: 'Share', copied: 'Link copied',
    home: 'Home', updated: 'Updated', blog: 'Blog',
    warranty: '5-day warranty · Tools machine-sterilised after every guest',
    pre: { from: (p) => `from ${p}`, each: 'piece', color: 'colour', set: 'set' },
  },
  ko: {
    title: '가격표',
    metaTitle: 'VESSCA 가격표 — 호치민 빈탄 한국식 네일샵',
    metaDesc: 'VESSCA 전체 가격표: 케어 60,000₫부터, 젤 130,000₫부터, 한국 프리미엄 젤 220,000₫부터, 연장, 젤 연장, 네일 아트. 251/30 Lê Quang Định, 자딘동, 호치민.',
    intro: '가격은 디자인과 실제 손톱 상태에 따라 달라질 수 있습니다. 시술 전 매장이나 담당 아티스트에게 직접 문의하시면 상담과 자세한 견적을 안내해 드립니다.',
    hours: '매일 9:00–20:30 영업',
    address: '251/30 Lê Quang Định, 자딘(Gia Định)동, 호치민시',
    book: '예약', call: '전화', map: '길찾기', share: '공유', copied: '링크 복사됨',
    home: '홈', updated: '업데이트', blog: '블로그',
    warranty: '5일 보증 · 매 손님 후 도구 기계 멸균',
    pre: { from: (p) => `${p}부터`, each: '개', color: '컬러', set: '세트' },
  },
  zh: {
    title: '價目表',
    // Truy vấn 越南美甲價格 đứng vị trí 6,5 nhưng tiêu đề cũ không có chữ 越南
    // lẫn 價格 nên khách Đài Loan / Hong Kong nhìn không ra. Ghi đúng chữ họ gõ.
    metaTitle: '越南美甲價格 — VESSCA 胡志明韓式美甲價目表',
    metaDesc: '越南胡志明美甲價格:護理 60,000₫ 起,甲油膠 130,000₫ 起,韓國高端甲油膠 220,000₫ 起,延長甲、加固膠、美甲設計。VESSCA 平盛郡嘉定坊,251/30 Lê Quang Định。',
    intro: '價格會依款式設計與實際指甲狀況而有所不同。施作前請直接聯繫本店或美甲師，為您諮詢並提供詳細報價。',
    hours: '每天 9:00–20:30 營業',
    address: '251/30 Lê Quang Định,嘉定(Gia Định)坊,胡志明市',
    book: '預約', call: '致電', map: '導航', share: '分享', copied: '連結已複製',
    home: '首頁', updated: '更新', blog: '部落格',
    warranty: '5 天保修 · 每位客人後工具機器消毒',
    pre: { from: (p) => `${p} 起`, each: '顆', color: '色', set: '套' },
  },
};

/* ---- Theo menu in của tiệm (15/12/2026): "Chuẩn mực Vessca" + ô "Điểm khác biệt" từng nhóm ----
 * Ảnh nằm ở src/images/bang-gia/ (ảnh thật từ menu chủ tiệm gửi).
 * MEDIA: nhóm nào menu có ảnh riêng thì dùng ảnh đó thay video; nhóm khác giữ như cũ. */
const L4 = (vi, en, ko, zh) => ({ vi, en, ko, zh });
const DIFF_LABEL = L4('Điểm khác biệt', 'The difference', '차별점', '與眾不同之處');
const STANDARD = {
  title: L4('Chuẩn mực Vessca', 'The Vessca standard', 'Vessca 스탠다드', 'Vessca 標準'),
  sub: L4('Ba điều tạo nên sự khác biệt ở Vessca.', 'Three things that set Vessca apart.', 'Vessca를 특별하게 만드는 세 가지.', '讓 Vessca 與眾不同的三件事。'),
  items: [
    { anh: '/images/bang-gia/chung-chi-han.jpg', vua: true,
      t: L4('Đào tạo & chứng chỉ tại Hàn Quốc', 'Trained and certified in Korea', '한국에서 교육·자격 취득', '韓國培訓與認證'),
      p: L4('Chủ tiệm được đào tạo trực tiếp và cấp chứng chỉ nghề tại Hàn Quốc, không qua trung gian. Mỗi bộ móng đi đúng quy trình dry care, chỉnh form, design và các kỹ thuật chuẩn của salon Hàn.',
        'The owner trained and was certified directly in Korea, not through a middleman. Every set follows the Korean salon process: dry care, shaping, design and technique.',
        '원장이 한국에서 직접 교육을 받고 자격증을 취득했습니다. 모든 시술은 드라이 케어, 쉐입, 디자인까지 한국 살롱 기준 그대로 진행합니다.',
        '店主親赴韓國接受培訓並取得證書，不經中間機構。每一組指甲都依照韓式沙龍流程：乾式護理、修形、設計與標準技法。') },
    { anh: '/images/bang-gia/son-cao-cap.jpg',
      t: L4('Sơn cao cấp, chính hãng', 'Authentic premium gel polish', '정품 프리미엄 젤', '正品高端甲油膠'),
      p: L4('Mọi dòng sơn tại Vessca đều là hàng cao cấp, nhập chính hãng. Khách nhận xét sơn lên chuẩn màu, thạch trong suốt, nhũ và mắt mèo sáng lấp lánh. Bên cạnh đó còn có các dòng sơn Hàn Quốc cao cấp hơn nữa để bạn chọn.',
        'Every polish at Vessca is premium and genuine. Guests say the colours come out true, jelly shades stay clear, and glitter and cat-eye shine bright. There are also higher-end Korean lines to choose from.',
        'Vessca의 모든 젤은 정품 프리미엄 제품입니다. 발색이 정확하고 시럽 컬러는 투명하며 글리터와 자석젤이 반짝인다는 후기가 많습니다. 더 고급스러운 한국 젤 라인도 준비되어 있습니다.',
        'Vessca 所有甲油膠皆為正品高端產品。客人評價顯色準確、果凍色清透、亮片與貓眼閃耀。另有更高階的韓國品牌可供選擇。') },
    { anh: '/images/bang-gia/da-cao-cap.jpg',
      t: L4('Nguyên liệu cao cấp, chất lượng', 'Premium materials, yours to choose', '프리미엄 재료', '高端優質材料'),
      p: L4('Toàn bộ nguyên liệu tại Vessca đều ở mức cao cấp. Bạn còn có thể chọn thêm đá, charm nhập trực tiếp từ Hàn Quốc và đá Swarovski chính hãng từ Áo.',
        'All materials at Vessca are premium. You can also add crystals and charms imported directly from Korea, or genuine Swarovski crystals from Austria.',
        'Vessca의 모든 재료는 프리미엄 등급입니다. 한국에서 직수입한 스톤·파츠와 오스트리아 정품 스와로브스키도 선택하실 수 있습니다.',
        'Vessca 所有材料皆為高端等級。您還可加選韓國直接進口的水鑽、飾品，以及奧地利正品施華洛世奇水晶。') },
  ],
};
const MEDIA = { cs: '/images/bang-gia/dry-care.jpg', sg: '/images/bang-gia/son-gel-tinkergel.jpg', um: '/images/bang-gia/noi-mong-1.jpg' };
const EXTRA_IMG = { um: '/images/bang-gia/noi-mong-2.jpg' };
const DIFF = {
  cs: {
    p: L4('Vessca làm cuticle theo kỹ thuật dry care Hàn Quốc: làm sạch viền móng bằng máy mài chuyên dụng, hạn chế cắt sâu nên da không xơ, không rát và lâu mọc lại. Kỹ thuật được đào tạo và cấp chứng chỉ trực tiếp tại Hàn Quốc.',
      'Vessca does cuticle work with the Korean dry-care technique: the nail edge is cleaned with a professional e-file instead of deep cutting, so skin stays smooth, does not sting and grows back more slowly. Trained and certified directly in Korea.',
      'Vessca는 한국식 드라이 케어로 큐티클을 정리합니다. 전용 드릴로 손톱 주변을 정리하고 깊게 자르지 않아 거스러미와 따가움이 적고 천천히 자랍니다. 한국에서 직접 교육·자격을 받은 기술입니다.',
      'Vessca 採用韓式乾式護理處理甘皮：以專業磨甲機清潔甲緣，不深剪，皮膚不易起刺、不刺痛，也長得較慢。此技術在韓國直接培訓並取得證書。') },
  sh: { anh: '/images/bang-gia/son-han-showme.jpg',
    p: L4('Bên cạnh các dòng sơn cơ bản, đây là những dòng sơn Hàn Quốc cao cấp hơn nữa, được tiệm mua trực tiếp từ các hãng sơn tại Hàn: Show Me, Sweet Candy, Aurora Queen, Kiss New York. Hạt nhũ mịn, màu lên trong và sáng ngay lớp đầu, an toàn cho cả mẹ bầu và trẻ em.',
      'Beyond our classic polish, these are higher-end Korean lines the salon buys directly from the brands in Korea: Show Me, Sweet Candy, Aurora Queen and Kiss New York. Fine glitter, clear colour from the first coat, and safe for expecting mothers and children.',
      '기본 젤 외에 한국 브랜드에서 직접 구매한 프리미엄 라인입니다: Show Me, Sweet Candy, Aurora Queen, Kiss New York. 입자가 고운 글리터, 첫 코트부터 맑고 선명한 발색, 임산부와 어린이도 안심하고 사용할 수 있습니다.',
      '除了基礎系列，這些是本店直接向韓國品牌採購的高階甲油膠：Show Me、Sweet Candy、Aurora Queen、Kiss New York。亮片細緻，第一層即清透顯色，孕婦與兒童也可安心使用。') },
  dg: { label: L4('Dòng đá cao cấp chuẩn Hàn', 'Premium Korean-standard crystals', '한국 프리미엄 스톤', '韓系高端水鑽'),
    p: L4('Bạn có thể chọn thêm đá nhập trực tiếp từ Hàn Quốc hoặc đá Swarovski chính hãng từ Áo: mặt cắt bằng máy chính xác, bắt sáng ở mọi góc và ánh lên sắc cầu vồng đặc trưng.',
      'Choose crystals imported directly from Korea or genuine Swarovski from Austria: precision machine-cut facets that catch the light from every angle with a signature rainbow sparkle.',
      '한국 직수입 스톤 또는 오스트리아 정품 스와로브스키를 선택하실 수 있습니다. 정밀 기계 커팅으로 어느 각도에서나 빛을 받아 특유의 무지갯빛을 냅니다.',
      '可加選韓國直接進口水鑽或奧地利正品施華洛世奇：精密機器切割，各角度都能折射光線，閃耀獨特的彩虹光澤。') },
};

const esc = (s = '') => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const strip = (s = '') => String(s).replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').trim();

/** Đọc bảng I18N (object literal) trong script của trang chủ */
function docI18N(html) {
  const i = html.indexOf('const I18N = ');
  if (i < 0) return {};
  let j = html.indexOf('{', i), sau = 0;
  for (let k = j; k < html.length; k++) {
    if (html[k] === '{') sau++;
    else if (html[k] === '}') { sau--; if (!sau) { j = [j, k + 1]; break; } }
  }
  try { return Function(`"use strict";return (${html.slice(j[0], j[1])});`)(); } catch { return {}; }
}

/** Đọc các nhóm dịch vụ + từng dòng giá từ accordion trên trang chủ */
function docBangGia(html) {
  const s = html.slice(html.indexOf('id="categoryAccordion"'), html.indexOf('<!-- ---------- COLLECTION'));
  const nhom = [];
  const reItem = /<div class="acc-item[^"]*" data-cat="(\w+)">/g;
  const vt = [];
  let m;
  while ((m = reItem.exec(s))) vt.push({ cat: m[1], at: m.index });
  vt.forEach((v, i) => {
    const doan = s.slice(v.at, i + 1 < vt.length ? vt[i + 1].at : s.length);
    const t = /data-i18n="(svc\.\w+\.title)">([^<]*)</.exec(doan);
    const poster = /poster="([^"]+)"/.exec(doan);
    const still = /<img class="avp-still" src="([^"]+)"/.exec(doan);
    const vid = /<source src="([^"]+)"/.exec(doan);
    const anh = poster || still || /<img[^>]+src="([^"]+)"/.exec(doan);
    const pane = doan.slice(doan.indexOf('acc-price-pane'));
    const dong = [];
    const re = /<div class="app-eyebrow app-group" data-i18n="([^"]+)">([^<]*)<\/div>|<div class="app-row"><div class="app-name" data-i18n="([^"]+)">([\s\S]*?)<\/div><div class="app-price">([^<]*)<\/div><\/div>|<p class="app-note" data-i18n="([^"]+)">([^<]*)<\/p>/g;
    let r;
    while ((r = re.exec(pane))) {
      if (r[1]) dong.push({ loai: 'nhom', key: r[1], vi: strip(r[2]) });
      else if (r[3]) {
        const d = /<span class="app-desc" data-i18n="([^"]+)">([^<]*)<\/span>/.exec(r[4]);
        dong.push({ loai: 'gia', key: r[3], vi: strip(r[4].replace(/<span[\s\S]*$/, '')),
          descKey: d && d[1], descVi: d && strip(d[2]), gia: strip(r[5]) });
      } else dong.push({ loai: 'ghichu', key: r[6], vi: strip(r[7]) });
    }
    nhom.push({ cat: v.cat, key: t && t[1], vi: t && strip(t[2]), anh: anh && anh[1], video: vid && vid[1], vua: !!still && !poster, dong });
  });
  return nhom;
}

function dichGia(g, lang) {
  const P = UI[lang].pre;
  let s = g.trim();
  if (lang !== 'vi') {
    const unit = (u) => u.replace('viên', P.each).replace('màu', P.color).replace('bộ', P.set);
    let duoi = '';
    const md = /\s*\/\s*(viên|màu|bộ)\s*$/.exec(s);
    if (md) { duoi = ' / ' + unit(md[1]); s = s.slice(0, md.index); }
    if (/^từ\s+/.test(s)) s = P.from(s.replace(/^từ\s+/, ''));
    if (lang === 'en') s = s.replace(/(\d)\.(\d{3})/g, '$1,$2').replace(/(\d)\.(\d{3})/g, '$1,$2');
    if (lang === 'ko' || lang === 'zh') s = s.replace(/(\d)\.(\d{3})/g, '$1,$2').replace(/(\d)\.(\d{3})/g, '$1,$2');
    s += duoi;
  }
  return s;
}

const url = (site, lang) => `${site.url}${BASE[lang]}/bang-gia/`;

function trang(site, lang, nhom, I18N) {
  const U = UI[lang];
  const T = (key, vi) => strip((I18N[lang] && I18N[lang][key]) || vi || '');
  const thang = new Intl.DateTimeFormat('vi-VN', { month: '2-digit', year: 'numeric', timeZone: 'Asia/Ho_Chi_Minh' }).format(new Date());
  const tel = '+84933528501';
  const maps = site.mapsUrl || 'https://maps.app.goo.gl/ic8B2eEiF8PWipZg7';
  const alts = LANGS.map((l) => `<link rel="alternate" hreflang="${HREFLANG[l]}" href="${url(site, l)}">`).join('\n');
  const chips = nhom.map((n, i) => `<a href="#${n.cat}" data-cat="${n.cat}"${i ? '' : ' class="on"'}>${esc(T(n.key, n.vi))}</a>`).join('');
  const src = (a) => (a.startsWith('http') ? a : '/' + a.replace(/^\//, ''));
  const pager = (i) => {
    const p = nhom[i - 1], q = nhom[i + 1];
    const a = (n, cls, txt) => `<a class="${cls}" href="#${n.cat}" data-go="${n.cat}">${txt}</a>`;
    return `<nav class="pager">${p ? a(p, 'prev', '← ' + esc(T(p.key, p.vi))) : '<span></span>'}${q ? a(q, 'next', esc(T(q.key, q.vi)) + ' →') : ''}</nav>`;
  };
  const muc = nhom.map((n, i) => {
    const rows = n.dong.map((d) => {
      if (d.loai === 'nhom') return `<div class="grp">${esc(T(d.key, d.vi))}</div>`;
      if (d.loai === 'ghichu') return `<p class="note">${esc(T(d.key, d.vi))}</p>`;
      const desc = d.descKey ? `<small>${esc(T(d.descKey, d.descVi))}</small>` : '';
      return `<div class="row"><span class="nm">${esc(T(d.key, d.vi))}${desc}</span><span class="pr">${esc(dichGia(d.gia, lang))}</span></div>`;
    }).join('');
    const ten = esc(T(n.key, n.vi));
    const df = DIFF[n.cat];
    const diff = df ? `<aside class="diff${df.anh ? '' : ' no-img'}">${df.anh ? `<img src="${df.anh}" alt="" loading="lazy">` : ''}<div><div class="diff-l">${esc((df.label || DIFF_LABEL)[lang])}</div><p>${esc(df.p[lang])}</p></div></aside>` : '';
    const extra = EXTRA_IMG[n.cat] ? `<img class="extra" src="${EXTRA_IMG[n.cat]}" alt="${ten}" loading="lazy">` : '';
    const anhRieng = MEDIA[n.cat];
    return `<section class="cat" id="${n.cat}">
  <div class="media${!anhRieng && n.vua ? ' contain' : ''}">${anhRieng ? `<img src="${anhRieng}" alt="${ten}" loading="${i ? 'lazy' : 'eager'}">` : n.video ? `<video muted loop playsinline${i ? '' : ' autoplay'} preload="${i ? 'none' : 'metadata'}" poster="${esc(src(n.anh))}" aria-label="${ten}"><source src="${esc(src(n.video))}" type="video/mp4"></video>` : n.anh ? `<img src="${esc(src(n.anh))}" alt="${ten}" loading="${i ? 'lazy' : 'eager'}">` : ''}
    <div class="cap"><span>${String(i + 1).padStart(2, '0')}</span><h2>${ten}</h2></div></div>
  <div class="pane"><div class="eyebrow">${esc(T('svc.pricelabel', 'Bảng giá'))}</div>${rows}${extra}${diff}${pager(i)}</div>
</section>`;
  }).join('\n');
  const langLinks = LANGS.map((l) => `<a href="${BASE[l]}/bang-gia/${l === 'vi' ? '?lang=vi' : ''}" data-l="${l}"${l === lang ? ' class="on" aria-current="true"' : ''} lang="${HREFLANG[l]}">${LABEL[l]}</a>`).join('');
  const ld = {
    '@context': 'https://schema.org', '@type': 'WebPage', name: U.metaTitle, url: url(site, lang), inLanguage: HREFLANG[lang],
    about: { '@id': 'https://vessca.com/#business' },
  };
  const ic = {
    cal: '<svg viewBox="0 0 24 24"><path d="M7 3v3M17 3v3M4 9h16M5 5h14a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/></svg>',
    tel: '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/></svg>',
    map: '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    share: '<svg viewBox="0 0 24 24"><path d="M12 15V3M8 7l4-4 4 4M5 12v7a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-7"/></svg>',
  };
  return `<!DOCTYPE html>
<html lang="${HREFLANG[lang]}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>${esc(U.metaTitle)}</title>
<meta name="description" content="${esc(U.metaDesc)}">
<link rel="canonical" href="${url(site, lang)}">
${alts}
<link rel="alternate" hreflang="x-default" href="${url(site, 'vi')}">
<meta property="og:type" content="website">
<meta property="og:title" content="${esc(U.metaTitle)}">
<meta property="og:description" content="${esc(U.metaDesc)}">
<meta property="og:url" content="${url(site, lang)}">
<meta property="og:image" content="${site.url}/assets/blog-default.jpg">
<meta property="og:site_name" content="VESSCA">
<meta name="theme-color" content="#111111">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
${lang === 'vi' ? `<script>
/* Chỉ cần gửi MỘT link vessca.com/bang-gia: máy của khách đặt tiếng Anh/Hàn/Trung
   (hoặc khách từng chọn ngôn ngữ đó trên web) thì tự chuyển sang bản tương ứng. */
(function(){try{
  if(/[?&]lang=vi/.test(location.search)){ localStorage.setItem('vessca-lang','vi'); return; }
  var l=localStorage.getItem('vessca-lang');
  if(!l){ l=((navigator.languages&&navigator.languages[0])||navigator.language||'').slice(0,2).toLowerCase(); }
  if(l==='en'||l==='ko'||l==='zh') location.replace('/'+l+'/bang-gia/'+location.hash);
}catch(e){}})();
</script>` : ''}
<script type="application/ld+json">${JSON.stringify(ld).replace(/</g, '\\u003c')}</script>
<style>
:root{--ink:#111;--soft:#6E6E6E;--line:rgba(17,17,17,.1);--dark:#161616;--dline:rgba(255,255,255,.14);
  --gold:#C7C7C7;--serif:'Noto Serif KR',Georgia,serif;--sans:'Inter',-apple-system,sans-serif;}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:var(--sans);font-weight:300;color:var(--ink);background:#0D0D0D;line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
img,video{display:block;width:100%;height:100%;object-fit:cover}
/* ---- thanh trên ---- */
.top{position:sticky;top:0;z-index:30;background:#fff;box-shadow:0 1px 0 var(--line)}
.top-in{max-width:1180px;margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 18px}
.brand{display:flex;align-items:center;gap:10px}
.brand svg{width:26px;height:28px;color:var(--ink)}
.brand b{display:block;font-weight:600;font-size:16px;letter-spacing:.24em}
.brand small{display:block;font-size:8.5px;letter-spacing:.16em;color:var(--soft);margin-top:1px}
.mang{display:flex;border:1px solid var(--ink);border-radius:999px;overflow:hidden;flex:none}
.mang a{font-size:12.5px;padding:7px 14px;min-height:34px;display:flex;align-items:center;white-space:nowrap}
.mang a.on{background:var(--ink);color:#fff}
@media(max-width:330px){.brand span{display:none}}
.langs{display:flex;gap:4px}.langs a{font-size:10.5px;border:1px solid var(--line);padding:4px 7px;color:var(--soft)}
.langs a.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.langs{flex:none}.langs a{white-space:nowrap}
@media(max-width:350px){.top-in{padding-left:12px;padding-right:12px;gap:8px}.mang a{padding:7px 9px;font-size:12px}.langs{gap:3px}.langs a{padding:4px 5px}}
.chips{max-width:1180px;margin:0 auto;display:flex;gap:8px;overflow-x:auto;padding:2px 18px 12px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.chips::-webkit-scrollbar{display:none}
.chips a{flex:none;font-size:13px;border:1px solid var(--line);border-radius:999px;padding:8px 15px;white-space:nowrap;background:#fff;transition:background .2s,color .2s}
.chips a.on{background:var(--ink);color:#fff;border-color:var(--ink)}
/* ---- phần mở đầu ---- */
.hero{position:relative;background:#111;color:#fff;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background:url(/images/hero-poster.jpg) center/cover;opacity:.32;filter:saturate(.7)}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,17,17,.35),rgba(17,17,17,.92))}
.hero-in{position:relative;z-index:1;max-width:1180px;margin:0 auto;padding:44px 18px 30px}
.eyebrow{font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.hero h1{font-family:var(--serif);font-weight:400;font-size:clamp(32px,7vw,52px);line-height:1.15;margin:10px 0 12px}
.hero p{color:#CFCFCF;font-size:14.5px;max-width:620px}
.ex{margin-top:16px;display:inline-block;font-size:13.5px;color:#EDEDED;border:1px solid var(--dline);background:rgba(255,255,255,.05);padding:11px 14px}
.ex b{font-weight:500;color:#fff}
.info{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:16px;font-size:12.5px;color:#A9A9A9}
.acts{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:20px;max-width:560px}
.acts a,.acts button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px;min-height:62px;border:1px solid var(--dline);font:inherit;font-size:12px;font-weight:400;letter-spacing:.02em;background:transparent;color:#fff;cursor:pointer}
.acts svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.acts .main{background:#fff;color:var(--ink);border-color:#fff}
/* ---- từng nhóm: ảnh + bảng giá tối, giống bảng giá trang chủ ---- */
.list{max-width:1180px;margin:0 auto;padding:0 0 10px}
.cat{display:flex;flex-direction:column;background:var(--dark);border-top:1px solid #000}
.media{position:relative;aspect-ratio:16/10;background:#000;overflow:hidden}
.media img,.media video{filter:saturate(.85) brightness(.82)}
.media.contain{background:#0D0D0D}.media.contain img{object-fit:contain;padding:14px;filter:none}
.media::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.78))}
.media.contain::after{background:linear-gradient(180deg,rgba(0,0,0,0) 70%,rgba(0,0,0,.7))}
.cap{position:absolute;left:20px;right:20px;bottom:16px;z-index:1;color:#fff}
.cap span{font-size:11.5px;letter-spacing:.12em;color:var(--gold)}
.cap h2{font-family:var(--serif);font-weight:400;font-size:24px;line-height:1.2;margin-top:2px}
.pane{color:#F0F0F0;padding:22px 20px 26px}
.pane .eyebrow{margin-bottom:6px}
.grp{font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);margin-top:22px;padding-top:16px;border-top:1px solid rgba(255,255,255,.18)}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:13px 0;border-bottom:1px dotted rgba(255,255,255,.16)}
.row .nm{font-size:14.5px;min-width:0;overflow-wrap:anywhere}
.row .nm small{display:block;font-size:11.5px;color:#9A9A9A;margin-top:3px}
.row .pr{font-size:14px;color:#D8D8D8;white-space:nowrap}
.note{font-size:12px;line-height:1.6;color:#9A9A9A;margin-top:16px}
/* ảnh phụ + ô "Điểm khác biệt" (theo menu in của tiệm) */
.pane .extra{height:auto;aspect-ratio:4/3;margin-top:20px}
.diff{display:flex;gap:14px;align-items:flex-start;margin-top:22px;padding:14px;background:rgba(255,255,255,.06);border:1px solid var(--dline)}
.diff img{flex:none;width:92px;height:92px;object-fit:cover}
.diff-l{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin-bottom:6px}
.diff p{font-size:13px;line-height:1.6;color:#DADADA}
/* Chuẩn mực Vessca */
.std{max-width:1180px;margin:0 auto;background:var(--dark);color:#F0F0F0;padding:34px 20px 10px;border-top:1px solid #000}
.std-head h2{font-family:var(--serif);font-weight:400;font-size:26px;margin:6px 0 4px}
.std-head p{color:#A9A9A9;font-size:14px}
.std-grid{display:grid;gap:0;margin-top:18px}
.std article{display:flex;gap:14px;padding:18px 0;border-top:1px solid var(--dline)}
.std article img{flex:none;width:96px;height:96px;object-fit:cover}
.std article span{font-size:11.5px;letter-spacing:.12em;color:var(--gold)}
.std article h3{font-family:var(--serif);font-weight:400;font-size:17px;margin:2px 0 6px}
.std article p{font-size:13.5px;line-height:1.6;color:#CFCFCF}
/* chứng chỉ: hiện trọn tờ, không cắt */
.std article img.vua{object-fit:contain;background:#F6F1EC;height:136px}
/* chỉ hiện đúng nhóm đang chọn (khi có JS); in ra thì hiện hết */
.js .cat{display:none}.js .cat.show{display:flex;animation:hien .25s ease}
@keyframes hien{from{opacity:0}to{opacity:1}}
.pane .eyebrow+.grp{border-top:none;margin-top:10px;padding-top:0}
.pager{display:flex;justify-content:space-between;gap:10px;margin-top:26px}
.pager a{font-size:13px;color:#EDEDED;border:1px solid var(--dline);padding:11px 14px;min-height:44px;display:flex;align-items:center;max-width:48%}
.pager a.next{margin-left:auto;background:#fff;color:var(--ink);border-color:#fff}
.foot{max-width:1180px;margin:0 auto;padding:28px 18px 120px;color:#8A8A8A;font-size:12.5px}
.foot p{margin-bottom:6px}.foot a{color:#CFCFCF;text-decoration:underline}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:40;background:rgba(17,17,17,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);
  border-top:1px solid var(--dline);padding:10px 16px calc(10px + env(safe-area-inset-bottom));display:flex;gap:8px;justify-content:center}
.bar a{flex:1;max-width:280px;display:flex;align-items:center;justify-content:center;min-height:46px;font-size:14px;font-weight:400;letter-spacing:.02em;border:1px solid var(--dline);color:#fff}
.bar a.main{background:#fff;color:var(--ink);border-color:#fff}
.toast{position:fixed;left:50%;bottom:86px;transform:translateX(-50%);background:#fff;color:var(--ink);font-size:13px;padding:8px 14px;border-radius:999px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:50}
.toast.show{opacity:1}
/* máy tính bảng, máy tính: ảnh bên trái, bảng giá bên phải */
@media(min-width:700px){
  .hero-in{padding:64px 28px 40px}
  .chips{padding-left:28px;padding-right:28px}.top-in{padding-left:28px;padding-right:28px}
  .cat{flex-direction:row;align-items:stretch}
  .media{flex:1 1 0;aspect-ratio:auto;min-height:440px}
  .media img,.media video{position:absolute;inset:0}
  .pane{flex:1 1 0;padding:34px 30px 34px;border-left:1px solid var(--dline)}
  .cap{left:28px;bottom:24px}.cap h2{font-size:28px}
  .media{position:sticky;top:var(--top-h,120px);align-self:flex-start;height:calc(100vh - var(--top-h,120px) - 66px);min-height:380px;max-height:640px}
}
@media(min-width:1024px){.media{flex:1.15 1 0}}
@media(min-width:700px){.std{padding:48px 28px 20px}.std-grid{grid-template-columns:repeat(3,1fr);gap:28px}
  .std article{flex-direction:column}.std article img{width:100%;height:auto;aspect-ratio:4/3}.std article img.vua{height:auto}.diff img{width:110px;height:110px}}
@media print{.top,.bar,.acts,.chips,.pager,.hero::before{display:none}.foot{padding-bottom:0}.js .cat{display:flex}}
/* (15/12) Nail | Gội đầu + thanh chọn nhóm: nằm dưới hàng nút Đặt lịch, dính dưới thanh trên khi cuộn */
.nav2{position:sticky;top:var(--hdr-h,60px);z-index:25;background:#111;border-top:1px solid var(--dline);border-bottom:1px solid #000}
.nav2-in{max-width:1180px;margin:0 auto;display:flex;align-items:center;gap:10px;padding:10px 18px}
.nav2 .mang{flex:none;border-color:rgba(255,255,255,.7)}
.nav2 .mang a{color:#fff;min-height:32px;padding:6px 12px}
.nav2 .mang a.on{background:#fff;color:var(--ink)}
.nav2 .chips{flex:1;min-width:0;max-width:none;margin:0;padding:0}
.nav2 .chips a{background:transparent;color:#EDEDED;border-color:var(--dline);padding:7px 13px}
.nav2 .chips a.on{background:#fff;color:var(--ink);border-color:#fff}
@media(max-width:699px){.nav2-in{flex-direction:column;align-items:stretch;gap:8px;padding:10px 0 10px 18px}.nav2 .mang{align-self:flex-start}.nav2 .chips{padding-right:18px}}
@media(min-width:700px){.nav2-in{padding-left:28px;padding-right:28px}}
</style>
</head>
<body>
<script>document.body.className='js'</script>
<header class="top">
  <div class="top-in">
    <a class="brand" href="${BASE[lang]}/" aria-label="VESSCA">${LOGO_SVG}<span><b>VESSCA</b><small>KOREAN NAIL LOUNGE</small></span></a>
    <nav class="langs" aria-label="Language">${langLinks}</nav>
  </div>
</header>
<div class="hero"><div class="hero-in">
  <div class="eyebrow">VESSCA · Korean Nail Lounge</div>
  <h1>${esc(U.title)}</h1>
  <p>${esc(U.intro)}</p>
  <div class="info"><span>${esc(U.address)}</span><span>${esc(U.hours)}</span><span>0933.528.501</span></div>
  <div class="acts">
    <a class="main" href="/#booking" data-tk="Bảng giá: Đặt lịch">${ic.cal}${esc(U.book)}</a>
    <a href="tel:${tel}">${ic.tel}${esc(U.call)}</a>
    <a href="${maps}" target="_blank" rel="noopener">${ic.map}${esc(U.map)}</a>
    <button type="button" id="shareBtn" data-tk="Bảng giá: Chia sẻ">${ic.share}${esc(U.share)}</button>
  </div>
</div></div>
<div class="nav2" id="nav2"><div class="nav2-in"><nav class="mang"><a class="on" aria-current="page" href="${BASE[lang]}/bang-gia/${lang === 'vi' ? '?lang=vi' : ''}">${TAB[lang][0]}</a><a href="${BASE[lang]}/goi-dau/${lang === 'vi' ? '?lang=vi' : ''}">${TAB[lang][1]}</a></nav><nav class="chips" id="chips">${chips}</nav></div></div>
<main class="list">
${muc}
</main>
<section class="std" aria-labelledby="stdTitle">
  <div class="std-head"><div class="eyebrow">VESSCA</div><h2 id="stdTitle">${esc(STANDARD.title[lang])}</h2><p>${esc(STANDARD.sub[lang])}</p></div>
  <div class="std-grid">${STANDARD.items.map((it, k) => `<article><img src="${it.anh}"${it.vua ? ' class="vua"' : ''} alt="" loading="lazy"><div><span>${String(k + 1).padStart(2, '0')}</span><h3>${esc(it.t[lang])}</h3><p>${esc(it.p[lang])}</p></div></article>`).join('')}</div>
</section>
<div class="foot">
  <p>${esc(U.warranty)}</p>
  <p>${esc(U.updated)}: ${esc(thang)} · <a href="${BASE[lang]}/">${esc(U.home)}</a> · <a href="${BASE[lang]}/blog/">${esc(U.blog)}</a></p>
</div>
<div class="bar"><a href="tel:${tel}">${esc(U.call)} 0933.528.501</a><a class="main" href="/#booking" data-tk="Bảng giá: Đặt lịch">${esc(U.book)}</a></div>
<div class="toast" id="toast">${esc(U.copied)}</div>
<script>
(function(){
  // Lưu ngôn ngữ khi khách tự bấm chọn (trang chủ cũng dùng chung lựa chọn này)
  [].forEach.call(document.querySelectorAll('.langs a'),function(a){
    a.addEventListener('click',function(){ try{ localStorage.setItem('vessca-lang',a.getAttribute('data-l')); }catch(e){} });
  });
  var b=document.getElementById('shareBtn'), t=document.getElementById('toast');
  b.addEventListener('click',function(){
    var u=location.href.split('#')[0];
    if(navigator.share){ navigator.share({title:document.title,url:u}).catch(function(){}); return; }
    (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){
      t.classList.add('show'); setTimeout(function(){t.classList.remove('show');},1600);
    }).catch(function(){ prompt('Link:',u); });
  });
  var chips=[].slice.call(document.querySelectorAll('#chips a'));
  var hdr=document.querySelector('.top'), list=document.querySelector('.list');
  var nav2=document.getElementById('nav2');
  function setTop(){ var r=document.documentElement.style; r.setProperty('--hdr-h',hdr.offsetHeight+'px'); r.setProperty('--top-h',(hdr.offsetHeight+nav2.offsetHeight)+'px'); }
  setTop(); window.addEventListener('resize',setTop);
  function chon(cat,cuon){
    var s=document.getElementById(cat); if(!s) return;
    [].forEach.call(document.querySelectorAll('.cat'),function(c){
      c.classList.toggle('show',c===s);
      var v=c.querySelector('video'); if(!v) return;
      if(c===s){ v.muted=true; if(v.preload==='none') v.preload='auto'; var pr=v.play(); if(pr&&pr.catch) pr.catch(function(){}); }
      else v.pause();
    });
    chips.forEach(function(a){
      var on=a.dataset.cat===cat; a.classList.toggle('on',on);
      if(on){ var bar=a.parentNode; bar.scrollTo({left:a.offsetLeft-(bar.clientWidth-a.offsetWidth)/2,behavior:'smooth'}); }
    });
    if(cuon){ var y=list.getBoundingClientRect().top+window.scrollY-hdr.offsetHeight-nav2.offsetHeight; if(window.scrollY>y+1||cuon==='luon') window.scrollTo({top:Math.max(0,y),behavior:'instant'}); }
    history.replaceState(null,'','#'+cat);
  }
  chips.forEach(function(a){ a.addEventListener('click',function(e){ e.preventDefault(); chon(a.dataset.cat,true); }); });
  [].forEach.call(document.querySelectorAll('[data-go]'),function(a){ a.addEventListener('click',function(e){ e.preventDefault(); chon(a.dataset.go,'luon'); }); });
  var h=location.hash.slice(1), dau=chips[0]&&chips[0].dataset.cat;
  chon(document.getElementById(h)&&document.getElementById(h).classList.contains('cat')?h:dau,false);
  if(!h) history.replaceState(null,'',location.pathname+location.search);
})();
</script>
<script src="/gia.js" defer></script>
<script src="/tk.js" defer></script>
</body>
</html>`;
}

/** Trả về danh sách trang cần ghi: [{dir, html, loc}] */
export function trangBangGia(site, homepageHtml) {
  const I18N = docI18N(homepageHtml);
  const nhom = docBangGia(homepageHtml);
  if (!nhom.length) return [];
  return LANGS.map((l) => ({
    dir: (BASE[l] + '/bang-gia').replace(/^\//, ''),
    html: trang(site, l, nhom, I18N),
    loc: url(site, l),
    lang: l,
  }));
}

export const BANG_GIA_HREFLANG = HREFLANG;

export const UI_BANG_GIA = UI;
