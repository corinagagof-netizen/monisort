// Reglas puras, sin dibujo. t = bandejas (la última moneda de cada lista es la de encima).
// Una moneda es su valor más sus marcas: +1000 tapada (?), +2000 de oro (o con estrella en los puzles), +4000 helada, +8000 encadenada,
// +16000 bomba y +32000 hielo ya rajado. 900 = arcoíris: se vuelve igual que la moneda con la que se junte.
const CAP=10,N=15,HID=1000,STAR=2000,RAIN=900,ICE=4000,LNK=8000,BMB=16000,CRK=32000;
const val=x=>x%1000,hid=x=>(x/1000|0)%2===1,star=x=>(x/2000|0)%2===1,ice=x=>(x/4000|0)%2===1,lnk=x=>(x/8000|0)%2===1,bmb=x=>(x/16000|0)%2===1,crk=x=>x>=32000,stuck=x=>ice(x)||lnk(x);
// Quita hielo, cadena y tapa, y deja lo demás
const loosen=x=>x-(hid(x)?HID:0)-(ice(x)?ICE:0)-(lnk(x)?LNK:0)-(crk(x)?CRK:0);
// Partida (sin s.c): un solo tablero que continúa de nivel en nivel. s.op = bandejas abiertas, s.gl = metas [valor, cuántas, hechas].
// Puzles (s.c = {t bandejas, k valores, z reparto, g meta, lock, h % tapadas}): tableros sueltos.
// Cada 15 niveles, mesa nueva: el tablero se vacía y se sigue con fichas más altas (y al principio con menos clases, para respirar).
const ERA=15,era=l=>Math.floor(l/ERA);
// Se empieza con 5 bandejas y se abren despacio: siempre hay casi tantos números como huecos, así que el tablero aprieta.
const T0=[5,5,6,6,6,7,7,7,8,8,8,9,9,9],K0=[3,3,4,4,4,5,5,5,6,6,6,7,7,7];
const openAt=l=>l<ERA?T0[l-1]:Math.min(N,9+Math.floor((l-ERA)/15)),hardAt=l=>l>4&&l%5===0&&l%ERA!==0;
const hiAt=l=>3+Math.floor(l/2)+3*era(l),kindsAt=l=>l<ERA?K0[l-1]:Math.min(openAt(l)-1,5+Math.min(3,era(l))+Math.min(3,Math.floor((l%ERA)/4))),lowAt=l=>Math.max(1,hiAt(l)-kindsAt(l)+1);
// Fichas especiales de la partida: desde qué nivel salen y con qué frecuencia (por tanda; arcoíris y cadena, por reparto).
// Cada clase se estrena sola: la primera vez sale seguro (s.sp apunta las ya estrenadas) y hasta entonces no sale ninguna.
const SPEC={gold:[2,.10],ice:[3,.13],rain:[4,.20],h:[6,.14],bomb:[8,.06],link:[10,.30]};
const debut=s=>s.c?null:Object.keys(SPEC).find(k=>s.l>=SPEC[k][0]&&!s.sp?.[k]);
const odds=(s,k)=>s.c||!s.sp?.[k]?0:SPEC[k][1]*(k==='ice'&&hardAt(s.l)?1.8:1);
const goalsAt=l=>{const h=hiAt(l);return(l<2?[[h+1,2]]:hardAt(l)?[[h+1,4],[h,2]]:l%2?[[h+1,2],[h,2]]:[[h+1,2],[h,4]]).map(g=>[...g,0])};
const count=s=>s.c?s.c.t:N;
const isOpen=(s,i)=>s.c?i<s.c.t&&(s.c.lock[i]||0)<=s.fus:i<s.op;
const dealSize=s=>s.c?s.c.z:Math.round(5+s.op*1.2);
function next(s){s.seed=s.seed+0x6D2B79F5|0;let t=Math.imul(s.seed^s.seed>>>15,1|s.seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const group=a=>{let n=0;while(n<a.length&&val(a[a.length-1-n])===val(a[a.length-1]))n++;return n};
const room=s=>{let n=0;for(let i=0;i<count(s);i++)if(isOpen(s,i))n+=CAP-s.t[i].length;return n};
// Cuántas monedas pasarían de i a j
// Las que se pueden coger de encima: iguales y sin hielo ni cadena
const grab=a=>{let n=0;while(n<a.length&&!stuck(a[a.length-1-n])&&val(a[a.length-1-n])===val(a[a.length-1]))n++;return n};
function canMove(s,i,j){const a=s.t[i],b=s.t[j];if(i===j||!isOpen(s,i)||!isOpen(s,j)||!a.length)return 0;const x=val(a[a.length-1]),y=b.length?val(b[b.length-1]):x;return x===y||x===RAIN||y===RAIN?Math.min(grab(a),CAP-b.length):0}
function shift(s,i,j){const n=canMove(s,i,j);if(!n)return 0;const a=s.t[i],b=s.t[j],x=val(a[a.length-1]),y=b.length?val(b[b.length-1]):x;
  if(y===RAIN&&x!==RAIN)for(let q=b.length-1;q>=0&&val(b[q])===RAIN;q--)b[q]=x;
  for(let q=0;q<n;q++){const c=a.pop();b.push(x===RAIN&&y!==RAIN?y:c)}return n}
const full=a=>a.length===CAP&&group(a)===CAP&&val(a[0])<RAIN;
// ¿Queda algún movimiento que junte monedas iguales o que destape otras?
function useful(s){const o=count(s);let alt=null;for(let i=0;i<o;i++)for(let j=0;j<o;j++){const n=canMove(s,i,j);if(!n)continue;const a=s.t[i];if(s.t[j].length){if(n===grab(a))return[i,j]}else if(n<a.length)alt??=[i,j]}return alt}
// Lo que trae el próximo reparto: tandas [valor, cuántas]. No mira el tablero, así que se puede enseñar antes.
function runs(s){const lo=s.c?1:lowAt(s.l),k=s.c?s.c.k:kindsAt(s.l),out=[];let left=dealSize(s);while(left>0){const n=Math.min(left,(s.c?1:2)+Math.floor(next(s)*3));out.push([lo+Math.floor(next(s)*k),n]);left-=n}return out}
const peek=s=>runs({...s});
// Arcoíris del reparto número k: los regalados por combo y los que tocan. No gasta la semilla, así que se puede preguntar antes
const rains=(s,k)=>(s.gift||0)+(s.c?s.c.r&&k>0&&k%s.c.r===0?1:0:debut(s)==='rain'||next({seed:s.seed^0x5bd1e995})<odds(s,'rain')?1:0);
// Reparto: solo depende de la semilla, nunca de cómo te va.
function deal(s){const out=[],sz=s.t.map(a=>a.length),nr=rains(s,s.deals),R=runs(s),run=!s.c;let left=room(s),froz=s.t.flat().filter(ice).length,d=debut(s);
  const roll=k=>{const y=next(s)<odds(s,k)||d===k;if(d===k){s.sp={...s.sp,[k]:1};d=null}return y},spot=()=>{const c=[];for(let i=0;i<count(s);i++)if(isOpen(s,i)&&sz[i]<CAP)c.push(i);return c[Math.floor(next(s)*c.length)]};
  for(let[v,n]of R){let h=0,st=0,fr=0;if(run){h=roll('h')?HID:0;st=roll('bomb')?BMB:roll('gold')?STAR:0;fr=!h&&froz<Math.ceil(s.op/4)&&roll('ice')?ICE:0}else{h=next(s)*100<(s.c.h||0)?HID:0;st=s.sl>0&&next(s)<.4?STAR:0}
    while(n>0&&left>0){const i=spot(),m=Math.min(n,left,CAP-sz[i]);for(let q=0;q<m;q++){const top=fr&&q===m-1;out.push([i,v+h+st+(top?ICE:0)]);if(top){froz++;fr=0}if(st){if(!run)s.sl--;st=0}}sz[i]+=m;n-=m;left-=m}}
  for(let q=nr;q>0&&left>0;q--,left--){const i=spot();out.push([i,RAIN]);sz[i]++}if(d==='rain'&&nr)s.sp={...s.sp,rain:1};
  // Pareja encadenada: dos fichas de bandejas distintas, y nunca más de una pareja a la vez
  if(run&&roll('link')&&!s.t.flat().some(lnk)){const c=out.filter(o=>val(o[1])<RAIN&&!ice(o[1])&&!hid(o[1])),a=c[Math.floor(next(s)*c.length)],r=a&&c.filter(o=>o[0]!==a[0]),b=r?.[Math.floor(next(s)*r.length)];if(b){a[1]+=LNK;b[1]+=LNK}}
  s.gift=0;s.cb=0;return out}
// La moneda de encima (y las iguales que tenga pegadas) siempre se ve
function reveal(s){for(let i=0;i<count(s);i++)if(isOpen(s,i)){const a=s.t[i];for(let n=group(a),q=a.length-n;q<a.length;q++)if(hid(a[q]))a[q]-=HID}unlink(s)}
// La cadena se suelta cuando sus dos fichas quedan arriba del todo
function unlink(s){const c=[];s.t.forEach((a,i)=>a.forEach((x,q)=>lnk(x)&&c.push([i,q,q>=a.length-group(a)])));if(c.length&&(c.length<2||c.every(o=>o[2])))for(const[i,q]of c)s.t[i][q]-=LNK}
// Cada fusión raja el hielo; la segunda lo rompe
const thaw=s=>{for(const a of s.t)for(let q=0;q<a.length;q++)if(ice(a[q]))a[q]+=crk(a[q])?-CRK-ICE:CRK};
// Bomba: hasta 8 fichas sueltas de encima, empezando por los montones más pequeños. Devuelve [bandeja, cuántas]
function blast(s,i){let left=8;const out=[];while(left>0){const o=[];for(let j=0;j<count(s);j++){const a=s.t[j];if(j!==i&&isOpen(s,j)&&a.length&&val(a[a.length-1])<RAIN)o.push([group(a),val(a[a.length-1]),j])}o.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);if(!o.length||o[0][0]>Math.min(left,4))break;const[n,,j]=o[0];s.t[j].length-=n;left-=n;out.push([j,n])}return out}
// Tres fusiones sin repartir = combo: regala un arcoíris para el próximo reparto
function fuse(s,i){const v=val(s.t[i][0]);s.cb=(s.cb||0)+1;if(s.cb%3===0)s.gift=(s.gift||0)+1;if(s.gl)for(const g of s.gl)if(g[0]===v+1)g[2]+=2;if(s.od){const q=s.od.indexOf(v);if(q>=0)s.od.splice(q,1)}s.got+=s.t[i].filter(star).length;s.fus++;const boom=s.t[i].some(bmb);s.t[i]=[];thaw(s);s.boom=boom?blast(s,i):null;if(s.c&&s.c.g[0]==='coin'&&v+1===s.c.g[1])s.made++;s.t[i]=[v+1,v+1];return v}
// Metas: ['fuse',cuántas] ['star',cuántas] ['coin',valor,cuántas veces] ['ord',[valores que piden]]
const progress=s=>s.c.g[0]==='ord'?[s.c.g[1].length-s.od.length,s.c.g[1].length]:s.c.g[0]==='fuse'?[s.fus,s.c.g[1]]:s.c.g[0]==='star'?[s.got,s.c.g[1]]:[s.made,s.c.g[2]];
const won=s=>!!s.c&&progress(s)[0]>=progress(s)[1];
function tidy(s){const o=[];for(let i=0;i<count(s);i++)if(isOpen(s,i))o.push(i);const all=o.flatMap(i=>s.t[i]).map(loosen);
  // Los arcoíris se vuelven del valor que esté más cerca de completar
  {const n={};for(const x of all)if(val(x)<RAIN)n[val(x)]=(n[val(x)]||0)+1;all.forEach((x,q)=>{const k=Object.keys(n);if(val(x)!==RAIN||!k.length)return;const v=+k.sort((a,b)=>n[b]%CAP-n[a]%CAP)[0];all[q]=v;n[v]++})}
  all.sort((a,b)=>val(a)-val(b));const by=new Map();for(const x of all)by.has(val(x))?by.get(val(x)).push(x):by.set(val(x),[x]);
  const t=s.t.map((a,i)=>isOpen(s,i)?[]:a.slice());let need=0,q=0;for(const a of by.values())need+=Math.ceil(a.length/CAP);
  if(need<=o.length)for(const a of by.values())for(let z=0;z<a.length;z+=CAP)t[o[q++]]=a.slice(z,z+CAP);else all.forEach((x,z)=>t[o[Math.floor(z/CAP)]].push(x));return t}
const blank=(seed,x)=>({v:2,seed,l:1,fus:0,got:0,made:0,sl:0,deals:0,n:0,undo:5,tidy:1,more:1,over:false,t:Array.from({length:N},()=>[]),...x});
const lay=(s,l)=>l.forEach(([i,x])=>s.t[i].push(x));
function freshRun(seed,l=1){const s=blank(seed,{v:4,l,op:openAt(l),gl:goalsAt(l),ham:1});first(s);return s}
// Mesa vacía: se llena a medias antes de empezar
function first(s){lay(s,deal(s));lay(s,deal(s));s.t.forEach(a=>full(a)&&a.pop())}
// Abrir con fichas la siguiente bandeja, antes de que toque por nivel. Cada una que se adelanta cuesta más
const rent=s=>200*(1+Math.max(0,s.op-openAt(s.l)));
const cleared=s=>!s.c&&s.gl.every(g=>g[2]>=g[1]);
// Nivel superado: el tablero se queda como está. Cambian las metas, se abren bandejas, llegan ayudas y se retiran las monedas que ya no se reparten.
function advance(s){s.l++;s.op=Math.max(s.op,openAt(s.l));s.gl=goalsAt(s.l);s.more=1;s.undo=Math.min(5,s.undo+2);if(s.l%2)s.tidy=Math.min(3,s.tidy+1);if(s.l%3===0)s.ham=Math.min(3,s.ham+1);const lo=lowAt(s.l);if(s.l%ERA===0){s.t=s.t.map(()=>[]);s.cb=0;first(s)}else s.t=s.t.map(a=>a.filter(x=>val(x)>=lo))}
function freshLevel(c){const s=blank(c.s,{c});s.sl=c.g[0]==='star'?c.g[1]+2:0;if(c.g[0]==='ord')s.od=c.g[1].slice();
  // Bandejas heladas: ya traen monedas dentro
  for(const i of c.ice||[])while(s.t[i].length<7){const v=1+Math.floor(next(s)*c.k);for(let q=1+Math.floor(next(s)*3);q>0;q--)s.t[i].push(v)}
  for(let i=0;i<(c.f||1);i++)lay(s,deal(s));
  // Nunca se empieza con una bandeja ya hecha
  s.t.forEach(a=>full(a)&&a.pop());reveal(s);return s}
