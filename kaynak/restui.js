/* ---------- Lokanta penceresi: raflar ve geliştirme. Kurallar restoran.js, bina restsahne.js içinde ---------- */
const rsHiziAd=k=>fmt(Math.max(6e4,Math.round(rsSure(k)/rsVal('hiz')/6e4)*6e4));
/* iki günden uzun süre gün olarak yazılır */
const rsKalan=(b,t)=>b-t>48*SA?`<b>${Math.round((b-t)/SA/24)} gün</b>`:`<b data-e="${Math.round(b)}">${fmt(b-t)}</b>`;
const rafKart=q=>{const t=now(),r=S.ks.rs,k=q.n-rsSatilan(r,q,t),en=rsVal('adet');return`<div class="raf">${ic(q.k,58)}<h3>${IT[q.k][0]}</h3>${k?`<div class="bar"><i style="width:${Math.min(100,k/en*100)}%"></i></div><small>${k} tane kaldı<br>${rsKalan(rsBiter(S,q,t),t)} sonra biter</small><button class="gitl" data-a="rsal" data-v="${q.i}">Geri al</button>`:'<small>Hepsi satıldı</small>'}</div>`};
Object.assign(V,{
kmenu:()=>['Lokanta',()=>{const t=now(),d=rsHesap(S,t),nR=rsVal('raf'),en=rsVal('adet'),R=S.ks.rs.r;let h=sekme(['Raflar','Geliştir']);
 if(arg==1)return h+Object.entries(RSG).map(([k,d])=>{const n=rsKad(k),c=d.c[n];return`<div class="row mnu">${ic(d.ik,72)}<div><h3>${d.n}</h3><small>${d.oz(d.v[n])}${c?` <b>Sonraki: ${d.so(d.v[n+1])}</b>`:''}</small><div class="bar"><i style="width:${n/d.c.length*100}%"></i></div></div>${c?`<button class="go" data-a="rsgel" data-v="${k}">${price(c)}</button>`:'<button class="go" disabled>En iyisi</button>'}</div>`}).join('');
 const K=Object.keys(S.store).filter(k=>have(k)&&rafaGirer(k)).sort((a,b)=>have(b)-have(a)||(a<b?-1:1)),bos=nR-d.dolu;
 h+=`<div class="mutf rskasa"><div><b>${d.altin?`Kasada ${nf(d.altin)} altın`:'Kasa boş'}</b><small>${d.dolu?'Raftakiler sen yokken de satılır.':'Bir rafa yiyecek koy, kendiliğinden satılsın.'}</small></div>${d.altin?'<button class="go" data-a="rstop">Al</button>':''}</div>`;
 h+=`<div class="raflar">${R.map(rafKart).join('')}${'<div class="raf bosr">Boş raf</div>'.repeat(Math.max(0,nR-R.length))}</div>`;
 if(bos>0&&K.length)h+='<div class="act"><button class="go t" data-a="rsdol">Boş rafları doldur</button></div>';
 return h+(K.length?'<h3 class="bas">Ambardan koy</h3>'+K.map(k=>{const mx=Math.min(have(k),rsYer(S,k,t));return`<div class="row mnu">${ic(k,60)}<div><h3>${IT[k][0]}</h3><small>Tanesi ${nf(rsFiyat(S,k))} altın, ${rsHiziAd(k)} içinde bir tane satılır. Ambarda ${have(k)}</small></div>${mx?`<div class="ver">${mx>1?`<button class="go t" data-a="rskoy" data-v="${k}:1">Min 1</button>`:''}<button class="go" data-a="rskoy" data-v="${k}:${mx}">${mx>1?'Max '+mx:'Koy'}</button></div>`:'<button class="go" disabled>Raf dolu</button>'}</div>`}).join(''):'<p>Ambarında satılacak yiyecek yok. Yemek, reçel, süt ürünü, meyve, sebze ve balık konabilir.</p>')}]});
Object.assign(AX,{kmnu(v){openS('kmenu',+v||0)},rstop(){rsTopla()},
rskoy(v){const[k,n]=v.split(':');rsTopla();const r=rsKoyF(S,k,+n,now());if(!r)return bad('Boş raf kalmadı.');snd('tabak');ev('sofra');rsDisH=null;dirty()},
rsdol(){rsTopla();const e=new Set(S.ks.rs.r.map(q=>q.i)),r=rsDoldurF(S,now());if(!r)return bad('Ambarda ayırabileceğin yiyecek kalmadı, siparişlerin istediklerine dokunmadım.');snd('tabak');for(const q of S.ks.rs.r)if(!e.has(q.i))ev('sofra');rsDisH=null;toast(`${r} ürün raflara kondu.`);dirty()},
rsal(i){rsTopla();if(!S.ks.rs.r.some(q=>q.i===i))return dirty();if(!rsAlF(S,i,now()))return bad(DOLU);snd('ek');rsDisH=null;dirty()},
rsgel(k){const c=RSG[k].c[rsKad(k)];if(S.coin<c)return bad(`${nf(c-S.coin)} altın daha lazım.`);if(!rsGelF(S,k,now()))return;snd('cekic');setTimeout(()=>snd('lv'),420);konfeti(18);xp(10+Math.round(c/500));rsDisH=null;toast(`${RSG[k].n}: ${RSG[k].oz(rsVal(k))}`);dirty()}});
