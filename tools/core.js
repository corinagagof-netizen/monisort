// Reglas puras, sin dibujo. t = bandejas (la última moneda de cada lista es la de encima).
// Una moneda es su valor, +1000 si está tapada (?) y +2000 si lleva estrella. 900 = arcoíris: se vuelve igual que la moneda con la que se junte.
const CAP=10,N=15,HID=1000,STAR=2000,RAIN=900;
const val=x=>x%1000,hid=x=>(x/1000|0)%2===1,star=x=>x>=2000;
// Partida (sin s.c): un solo tablero que continúa de nivel en nivel. s.op = bandejas abiertas, s.gl = metas [valor, cuántas, hechas].
// Puzles (s.c = {t bandejas, k valores, z reparto, g meta, lock, h % tapadas}): tableros sueltos.
// Cada 15 niveles, mesa nueva: el tablero se vacía y se sigue con fichas más altas (y al principio con menos clases, para respirar).
const ERA=15,era=l=>Math.floor(l/ERA);
const hiAt=l=>2+Math.ceil(l/2)+3*era(l),kindsAt=l=>Math.min(8,l<ERA?3+Math.floor((l-1)*.25):3+Math.min(2,era(l))+(Math.ceil(l/2)-Math.ceil(era(l)*ERA/2)>>1)),lowAt=l=>Math.max(1,hiAt(l)-kindsAt(l)+1),openAt=l=>Math.min(N,8+Math.floor((l-1)*.5));
const goalsAt=l=>{const h=hiAt(l);return(l<3?[[h+1,2]]:l<10?l%2?[[h+1,2]]:[[h+1,2],[h,4]]:l%2?[[h+1,2],[h,4]]:[[h+1,4],[h,2]]).map(g=>[...g,0])};
const count=s=>s.c?s.c.t:N;
const isOpen=(s,i)=>s.c?i<s.c.t&&(s.c.lock[i]||0)<=s.fus:i<s.op;
const dealSize=s=>s.c?s.c.z:Math.round(16+(s.op-8)*.3);
function next(s){s.seed=s.seed+0x6D2B79F5|0;let t=Math.imul(s.seed^s.seed>>>15,1|s.seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const group=a=>{let n=0;while(n<a.length&&val(a[a.length-1-n])===val(a[a.length-1]))n++;return n};
const room=s=>{let n=0;for(let i=0;i<count(s);i++)if(isOpen(s,i))n+=CAP-s.t[i].length;return n};
// Cuántas monedas pasarían de i a j
function canMove(s,i,j){const a=s.t[i],b=s.t[j];if(i===j||!isOpen(s,i)||!isOpen(s,j)||!a.length)return 0;const x=val(a[a.length-1]),y=b.length?val(b[b.length-1]):x;return x===y||x===RAIN||y===RAIN?Math.min(group(a),CAP-b.length):0}
function shift(s,i,j){const n=canMove(s,i,j);if(!n)return 0;const a=s.t[i],b=s.t[j],x=val(a[a.length-1]),y=b.length?val(b[b.length-1]):x;
  if(y===RAIN&&x!==RAIN)for(let q=b.length-1;q>=0&&val(b[q])===RAIN;q--)b[q]=x;
  for(let q=0;q<n;q++){const c=a.pop();b.push(x===RAIN&&y!==RAIN?y:c)}return n}
const full=a=>a.length===CAP&&group(a)===CAP&&val(a[0])<RAIN;
// ¿Queda algún movimiento que junte monedas iguales o que destape otras?
function useful(s){const o=count(s);let alt=null;for(let i=0;i<o;i++)for(let j=0;j<o;j++){const n=canMove(s,i,j);if(!n)continue;const a=s.t[i];if(s.t[j].length){if(n===group(a))return[i,j]}else if(n<a.length)alt??=[i,j]}return alt}
// Lo que trae el próximo reparto: tandas [valor, cuántas]. No mira el tablero, así que se puede enseñar antes.
function runs(s){const lo=s.c?1:lowAt(s.l),k=s.c?s.c.k:kindsAt(s.l),out=[];let left=dealSize(s);while(left>0){const n=Math.min(left,(s.c?1:2)+Math.floor(next(s)*3));out.push([lo+Math.floor(next(s)*k),n]);left-=n}return out}
const peek=s=>runs({...s});
// Arcoíris del reparto número k: los regalados por combo y, en algunos niveles, uno cada c.r repartos
const rains=(s,k)=>(s.gift||0)+(s.c&&s.c.r&&k>0&&k%s.c.r===0?1:0);
// Reparto: solo depende de la semilla, nunca de cómo te va.
function deal(s){const out=[],sz=s.t.map(a=>a.length),R=runs(s);let left=room(s);
  for(let[v,n]of R){const h=(s.c||s.l>7)&&next(s)*100<(s.c?s.c.h||0:12)?HID:0;let st=s.sl>0&&next(s)<.4?STAR:0;
    while(n>0&&left>0){const c=[];for(let i=0;i<count(s);i++)if(isOpen(s,i)&&sz[i]<CAP)c.push(i);const i=c[Math.floor(next(s)*c.length)],m=Math.min(n,left,CAP-sz[i]);for(let q=0;q<m;q++){out.push([i,v+h+st]);if(st){st=0;s.sl--}}sz[i]+=m;n-=m;left-=m}}
  for(let q=rains(s,s.deals);q>0&&left>0;q--,left--){const c=[];for(let i=0;i<count(s);i++)if(isOpen(s,i)&&sz[i]<CAP)c.push(i);const i=c[Math.floor(next(s)*c.length)];out.push([i,RAIN]);sz[i]++}
  s.gift=0;s.cb=0;return out}
// La moneda de encima (y las iguales que tenga pegadas) siempre se ve
function reveal(s){for(let i=0;i<count(s);i++)if(isOpen(s,i)){const a=s.t[i];for(let n=group(a),q=a.length-n;q<a.length;q++)if(hid(a[q]))a[q]-=HID}}
// Tres fusiones sin repartir = combo: regala un arcoíris para el próximo reparto
function fuse(s,i){const v=val(s.t[i][0]);s.cb=(s.cb||0)+1;if(s.cb%3===0)s.gift=(s.gift||0)+1;if(s.gl)for(const g of s.gl)if(g[0]===v+1)g[2]+=2;if(s.od){const q=s.od.indexOf(v);if(q>=0)s.od.splice(q,1)}s.got+=s.t[i].filter(star).length;s.fus++;if(s.c&&s.c.g[0]==='coin'&&v+1===s.c.g[1])s.made++;s.t[i]=[v+1,v+1];return v}
// Metas: ['fuse',cuántas] ['star',cuántas] ['coin',valor,cuántas veces] ['ord',[valores que piden]]
const progress=s=>s.c.g[0]==='ord'?[s.c.g[1].length-s.od.length,s.c.g[1].length]:s.c.g[0]==='fuse'?[s.fus,s.c.g[1]]:s.c.g[0]==='star'?[s.got,s.c.g[1]]:[s.made,s.c.g[2]];
const won=s=>!!s.c&&progress(s)[0]>=progress(s)[1];
function tidy(s){const o=[];for(let i=0;i<count(s);i++)if(isOpen(s,i))o.push(i);const all=o.flatMap(i=>s.t[i])  .map(x=>hid(x)?x-HID:x);
  // Los arcoíris se vuelven del valor que esté más cerca de completar
  {const n={};for(const x of all)if(val(x)<RAIN)n[val(x)]=(n[val(x)]||0)+1;all.forEach((x,q)=>{const k=Object.keys(n);if(val(x)!==RAIN||!k.length)return;const v=+k.sort((a,b)=>n[b]%CAP-n[a]%CAP)[0];all[q]=v;n[v]++})}
  all.sort((a,b)=>val(a)-val(b));const by=new Map();for(const x of all)by.has(val(x))?by.get(val(x)).push(x):by.set(val(x),[x]);
  const t=s.t.map((a,i)=>isOpen(s,i)?[]:a.slice());let need=0,q=0;for(const a of by.values())need+=Math.ceil(a.length/CAP);
  if(need<=o.length)for(const a of by.values())for(let z=0;z<a.length;z+=CAP)t[o[q++]]=a.slice(z,z+CAP);else all.forEach((x,z)=>t[o[Math.floor(z/CAP)]].push(x));return t}
const blank=(seed,x)=>({v:2,seed,l:1,fus:0,got:0,made:0,sl:0,deals:0,n:0,undo:5,tidy:1,more:1,over:false,t:Array.from({length:N},()=>[]),...x});
const lay=(s,l)=>l.forEach(([i,x])=>s.t[i].push(x));
function freshRun(seed){const s=blank(seed,{v:3,op:openAt(1),gl:goalsAt(1),ham:1});lay(s,deal(s));lay(s,deal(s));s.t.forEach(a=>full(a)&&a.pop());return s}
const cleared=s=>!s.c&&s.gl.every(g=>g[2]>=g[1]);
// Nivel superado: el tablero se queda como está. Cambian las metas, se abren bandejas, llegan ayudas y se retiran las monedas que ya no se reparten.
function advance(s){s.l++;s.op=Math.max(s.op,openAt(s.l));s.gl=goalsAt(s.l);s.more=1;s.undo=Math.min(5,s.undo+2);if(s.l%2)s.tidy=Math.min(3,s.tidy+1);if(s.l%3===0)s.ham=Math.min(3,s.ham+1);const lo=lowAt(s.l);if(s.l%ERA===0){s.t=s.t.map(()=>[]);s.cb=0;lay(s,deal(s));lay(s,deal(s));s.t.forEach(a=>full(a)&&a.pop())}else s.t=s.t.map(a=>a.filter(x=>val(x)>=lo))}
function freshLevel(c){const s=blank(c.s,{c});s.sl=c.g[0]==='star'?c.g[1]+2:0;if(c.g[0]==='ord')s.od=c.g[1].slice();
  // Bandejas heladas: ya traen monedas dentro
  for(const i of c.ice||[])while(s.t[i].length<7){const v=1+Math.floor(next(s)*c.k);for(let q=1+Math.floor(next(s)*3);q>0;q--)s.t[i].push(v)}
  for(let i=0;i<(c.f||1);i++)lay(s,deal(s));
  // Nunca se empieza con una bandeja ya hecha
  s.t.forEach(a=>full(a)&&a.pop());reveal(s);return s}
