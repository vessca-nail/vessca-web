/** Trang /admin/xep-hang — bản đồ lưới hạng địa phương */
import { shell } from './pages.js';
import { site } from '../../site.config.mjs';
import { TU_KHOA_GOI_Y } from './xep-hang.js';
const BIEN_ENV_PLACES = 'PLACES_API_KEY';

const esc = (s = '') => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const CSS = `<style>
.xh-f{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end}.xh-f label{display:block;font-size:13px;color:var(--soft);margin-bottom:4px}
.xh-f input,.xh-f select{padding:8px 10px;border:1px solid var(--line);border-radius:8px;font:inherit;font-size:14px;background:#fff}
.xh-g{display:grid;gap:4px;margin:14px auto;max-width:640px}
.xh-c{aspect-ratio:1;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:15px;background:#eee;color:#666}
.xh-c.t{background:#1f9d55;color:#fff}.xh-c.v{background:#e8b923;color:#222}.xh-c.c{background:#e8812b;color:#fff}.xh-c.k{background:#d64545;color:#fff}
.xh-c.tiem{outline:3px solid #111;outline-offset:1px}
.xh-s{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:10px}
.xh-s div{border:1px solid var(--line);border-radius:10px;padding:12px 14px}.xh-s b{display:block;font-size:26px}
.xh-n{font-size:13px;color:var(--soft);margin-top:8px;line-height:1.6}.xh-n i{display:inline-block;width:11px;height:11px;border-radius:50%;margin:0 4px 0 10px;vertical-align:-1px}
</style>`;

export function trangXepHang({ thieu = [] }) {
  if (thieu.length) {
    return shell({ title: 'Xếp hạng Maps', active: 'xephang', body: `${CSS}<h1 style="margin-bottom:6px">Xếp hạng trên Google Maps</h1>
<div class="card"><h2>Còn thiếu cấu hình trên Cloudflare</h2>
<ol style="margin-left:20px;line-height:1.9">
<li>Vào <a href="https://console.cloud.google.com/apis/library/places.googleapis.com" target="_blank" rel="noopener">Google Cloud, bật “Places API (New)”</a> (cần gắn tài khoản thanh toán, nhưng cách dùng ở đây không bị tính tiền).</li>
<li>Vào Credentials, tạo API key. Nên giới hạn khoá chỉ dùng cho Places API (New).</li>
<li>Vào Cloudflare → Workers &amp; Pages → vessca-web → Settings → Variables and Secrets, thêm <code>${esc(BIEN_ENV_PLACES)}</code> dạng Secret rồi tải lại trang này.</li></ol>
<p class="muted">Chi phí: trang này chỉ xin mã địa điểm nên thuộc loại “Text Search Essentials (IDs Only)” của Google, không giới hạn và không tính tiền.</p></div>` });
  }
  const { latitude: lat, longitude: lng } = site.address;
  return shell({
    title: 'Xếp hạng Maps', active: 'xephang',
    body: `${CSS}<h1 style="margin-bottom:6px">Xếp hạng trên Google Maps</h1>
<p class="muted" style="margin-bottom:14px">Mỗi vòng tròn là một điểm trên bản đồ: khách đứng ở đó gõ từ khoá thì tiệm đứng thứ mấy. Vòng có viền đen là vị trí tiệm. Miễn phí.</p>
<div class="card"><form class="xh-f" id="f">
<div><label for="q">Từ khoá</label><input id="q" list="gy" value="nail" style="width:220px"><datalist id="gy">${TU_KHOA_GOI_Y.map((t) => `<option value="${esc(t)}">`).join('')}</datalist></div>
<div><label for="r">Bán kính</label><select id="r"><option value="1">1 km</option><option value="2">2 km</option><option value="3" selected>3 km</option><option value="5">5 km</option><option value="10">10 km</option></select></div>
<div><label for="n">Lưới</label><select id="n"><option value="5">5 × 5</option><option value="7" selected>7 × 7</option><option value="9">9 × 9</option></select></div>
<button class="btn" id="go">Quét</button></form>
<div id="st" class="muted" style="margin-top:10px"></div><div class="xh-g" id="g"></div><div id="sum"></div>
<div class="xh-n"><i style="background:#1f9d55"></i>Top 1–3<i style="background:#e8b923"></i>4–10<i style="background:#e8812b"></i>11–20<i style="background:#d64545"></i>Ngoài top 20<i style="background:#eee;border:1px solid #ccc"></i>Chưa quét</div></div>
<script>
(()=>{const LAT=${lat},LNG=${lng},$=(i)=>document.getElementById(i);let tok=0,pid=null;
const M=111320;
function cls(h){return h==null?'k':h<=3?'t':h<=10?'v':'c'}
$('f').addEventListener('submit',async(e)=>{e.preventDefault();const my=++tok;
 const q=$('q').value.trim(),R=+$('r').value,n=+$('n').value;if(!q)return;
 const g=$('g'),st=$('st'),sum=$('sum');sum.innerHTML='';g.style.gridTemplateColumns='repeat(' +n+ ',1fr)';
 const cells=[];g.innerHTML='';
 const step=n>1?2*R/(n-1):0,mid=(n-1)/2;
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const dx=(x-mid)*step,dy=(mid-y)*step;
  const lat=LAT+dy*1000/M,lng=LNG+dx*1000/(M*Math.cos(LAT*Math.PI/180));
  const el=document.createElement('div');el.className='xh-c';el.textContent='·';
  el.title=dy.toFixed(1)+' km Bắc, '+dx.toFixed(1)+' km Đông';
  if(Math.abs(dx)<1e-9&&Math.abs(dy)<1e-9)el.classList.add('tiem');
  g.appendChild(el);cells.push({el,lat,lng});}
 st.textContent='Đang lấy mã tiệm…';
 try{if(!pid){const r=await fetch('/admin/xep-hang/tiem');const d=await r.json();if(!r.ok)throw new Error(d.loi||r.status);pid=d.placeId}}
 catch(err){st.textContent='Lỗi: '+err.message;return}
 const banKinh=Math.max(500,Math.round(step*1000*0.75)||500);let done=0,i=0;const kq=[];
 async function worker(){while(i<cells.length&&my===tok){const c=cells[i++];
  try{const u='/admin/xep-hang/o?'+new URLSearchParams({q,lat:c.lat,lng:c.lng,r:banKinh,pid});
   const r=await fetch(u);const d=await r.json();if(!r.ok)throw new Error(d.loi||r.status);
   c.hang=d.hang;c.el.textContent=d.hang==null?'20+':d.hang;c.el.classList.add(cls(d.hang));kq.push(d.hang);}
  catch(err){c.el.textContent='!';c.el.title=err.message;st.textContent='Lỗi: '+err.message;tok++;return}
  st.textContent='Đã quét '+(++done)+'/'+cells.length+' điểm…';}}
 await Promise.all([worker(),worker(),worker(),worker()]);
 if(my!==tok||done<cells.length)return;
 const co=kq.filter(h=>h!=null),top3=kq.filter(h=>h!=null&&h<=3).length;
 const tb=co.length?(co.reduce((a,b)=>a+b,0)/co.length).toFixed(1).replace('.',','):'—';
 st.textContent='Xong. Từ khoá “'+q+'”, bán kính '+R+' km.';
 sum.innerHTML='<div class="xh-s"><div class="muted">Điểm có tiệm trong top 3<b>'+Math.round(top3/kq.length*100)+'%</b></div><div class="muted">Điểm thấy tiệm (top 20)<b>'+Math.round(co.length/kq.length*100)+'%</b></div><div class="muted">Hạng trung bình (ở điểm thấy)<b>'+tb+'</b></div></div>';
});})();
</script>`,
  });
}
