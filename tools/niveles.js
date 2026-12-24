// Genera los niveles. Para cada uno prueba candidatos con un jugador simulado que se equivoca y se queda con el que
// más se acerca a la dificultad buscada, y exige que un jugador bueno lo gane SIN ayudas.
// Uso: node tools/niveles.js <parte> <partes>  -> JSON por la salida
const fs=require('fs'),core=fs.readFileSync(__dirname+'/core.js','utf8').replace(/\bconst /g,'var ');
(0,eval)(core);
const TOTAL=300,[part,parts]=[+process.argv[2]||0,+process.argv[3]||1];
let rs=1;const rnd=()=>{const o={seed:rs};const v=next(o);rs=o.seed;return v},ri=(a,b)=>a+Math.floor(rnd()*(b-a+1));
function mv(s,i,j){shift(s,i,j);reveal(s)}
function settle(s){for(let a=true;a;){a=false;for(let i=0;i<count(s);i++)if(isOpen(s,i)&&full(s.t[i])){fuse(s,i);a=true}reveal(s)}}
// El jugador no ve las monedas tapadas: para él cada una es distinta de sus vecinas
function score(s){let r=0;for(let i=0;i<count(s);i++){if(!isOpen(s,i))continue;const a=s.t[i];if(!a.length){r+=6;continue}for(let q=1;q<a.length;q++)if(hid(a[q-1])||val(a[q])!==val(a[q-1]))r-=4;const g=group(a);r+=g*g*.05}return r}
const clone=s=>({c:s.c,cat:s.cat,fus:s.fus,op:s.op,l:s.l,od:s.od,t:s.t.map(a=>a.slice())});
function best(s,dep,noise){const s0=score(s);let b=[s0,null];if(!dep)return b;const o=count(s);for(let i=0;i<o;i++){let e=false;for(let j=0;j<o;j++){const n=canMove(s,i,j);if(!n)continue;if(!s.t[j].length){if(e||n===s.t[i].length)continue;e=true}
  const c=clone(s);shift(c,i,j);let bonus=0;if(full(c.t[j])){const v=val(c.t[j][0]);c.t[j]=[v+1,v+1];bonus=s.od?.includes(v)?35:25}
  const r=best(c,dep-1,0)[0]+bonus;if(noise&&rnd()<noise)continue;if(r>b[0]+1e-9)b=[r,[i,j]]}}return b}
function play(c,dep,noise,cap=45){const s=freshLevel(c);settle(s);let moves=0;while(true){let m,k=0;while(k++<50&&!won(s)&&(m=best(s,dep,noise)[1])){mv(s,...m);settle(s);moves++}if(won(s))return{win:true,deals:s.deals,moves};if(!room(s)||s.deals>=cap)return{win:false,deals:s.deals,moves};s.deals++;lay(s,deal(s));reveal(s);settle(s);if(!room(s)&&!won(s))return{win:false,deals:s.deals,moves}}}
function cand(n){const p=Math.min(1,(n-1)/160),c={};c.k=n<3?2:n<6?3:Math.min(9,3+Math.round(p*3)+ri(0,2));c.t=n===1?4:Math.min(12,c.k+ri(1,3)+(n<10||n>90&&rnd()<.6?1:0));
  const it=[];if(n>=6)it.push('lock');if(n>=26)it.push('ice');const kind=n<4?'fuse':n===4?'coin':n<11?['fuse','coin'][n%2]:['star','fuse','ord','coin','fuse','star','ord','coin'][(n-11)%8];
  c.g=kind==='ord'?['ord',Array.from({length:Math.min(6,ri(2,3)+Math.round(p*3))},()=>ri(1,c.k))]:kind==='fuse'?['fuse',n===1?1:n===2?3:Math.min(12,ri(3,5)+Math.round(p*5))]:kind==='coin'?(c.k<5&&n>8&&rnd()<.5?['coin',c.k+2,1]:['coin',c.k+1,n<9?1:Math.min(4,1+ri(0,1)+Math.round(p*2))]):['star',ri(3,5)+Math.round(p*4)];
  c.lock=new Array(c.t).fill(0);const blk=n===6?'lock':n===26?'ice':n<6||rnd()<.35?null:it[ri(0,it.length-1)];
  if(blk){const m=Math.min(c.t-c.k>1?3:1,ri(1,1+Math.round(p*2)));for(let q=0;q<m;q++)c.lock[c.t-1-q]=ri(1,2)+q*ri(1,2);if(blk==='ice')c.ice=Array.from({length:m},(_,q)=>c.t-1-q)}
  c.h=n===16?35:n>16&&rnd()<.4?ri(20,35+Math.round(p*30)):0;c.z=Math.max(5,Math.round((c.t-(blk?1:0))*(.9+rnd()*.6)));if(n===31||n>31&&rnd()<.35)c.r=ri(2,4);c.f=n<3?1:Math.max(1,Math.round(c.t*CAP*(.2+p*.14+rnd()*.08)/c.z));c.s=Math.floor(rnd()*2**31);return c}
// Porcentaje de victorias que buscamos: baja poco a poco, con un nivel difícil cada 10 y un respiro después
const target=n=>n<6?1:n%10===0?Math.max(.35,.75-n/500):n%10===1?.95:Math.max(.6,.92-n/600);
if(require.main!==module)module.exports={best,play,settle,mv};else{const out=[];for(let n=part+1;n<=TOTAL;n+=parts){rs=n*7717+13;let pick=null,low=9;const R=16;
  for(let q=0;q<150;q++){const c=cand(n),a=play(c,1,.12);if(a.deals<(n<4?0:n<12?2:n<40?3:4)||a.deals>14||n<8&&a.deals>6)continue;let w=+a.win;for(let i=1;i<R;i++){w+=play(c,1,.12).win;if(Math.abs(target(n)-(w+R-1-i)/R)>low&&w+R-1-i<target(n)*R)break}
    const e=Math.abs(w/R-target(n));if(e>=low)continue;const best=play(c,2,0);if(!best.win||best.deals<(n<4?1:n<12?2:n<40?3:4))continue;low=e;pick={...c,p:Math.max(1,best.deals+1),w:w/R};if(e<.04)break}
  if(!pick)throw Error('sin nivel '+n);out.push([n,pick])}
console.log(JSON.stringify(out))}
