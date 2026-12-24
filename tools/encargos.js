// Busca los encargos y el duelo del casino (modo historia): prueba candidatos con un jugador que se despista y se queda con el que
// más se acerca a la dificultad buscada, siempre que un jugador bueno lo gane sin ayudas y sobrándole un reparto.
// Uso: node tools/encargos.js [segundos por encargo] [cuál]   -> JSON por la salida.   node tools/encargos.js probar [cuál] -> comprueba los de index.html
const{best,settle,mv}=require('./niveles.js');
function play(c,dep,noise){const s=freshLevel(c);settle(s);while(true){let m,k=0;while(k++<50&&!won(s)&&(m=best(s,dep,noise)[1])){mv(s,...m);settle(s)}if(won(s))return{win:true,left:leftD(s),deals:s.deals};if(leftD(s)<1||!room(s))return{win:false};
  s.deals++;lay(s,deal(s));reveal(s);gato(s);settle(s);if(won(s))return{win:true,left:leftD(s),deals:s.deals};if(c.n&&leftD(s)<1||!room(s))return{win:false}}}
const ri=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),L=(t,...x)=>{const l=Array(t).fill(0);x.forEach((v,i)=>l[t-1-i]=v);return l};
// [objetivo de victorias del despistado, candidato]
const PED=[
 // Primera parte: seis muebles y un duelo
 [.90,()=>({k:3,t:6,g:['fuse',3],z:ri(5,7),f:2,lock:[]})],
 [.80,()=>({k:4,t:7,g:['coin',5,1],z:ri(6,8),f:3,lock:[]})],
 [.74,()=>({k:4,t:7,g:['star',4],z:ri(6,8),f:2,lock:L(7,2)})],
 [.69,()=>({k:5,t:8,g:['fuse',5],z:ri(7,9),f:3,lock:L(8,2,1)})],
 [.64,()=>({k:5,t:8,g:['ord',[ri(1,2),3,ri(4,5)]],z:ri(7,9),f:3,h:20,lock:[]})],
 [.58,()=>({k:5,t:9,g:['coin',6,2],z:ri(8,10),f:3,lock:L(9,3,1),ice:[8]})],
 [.50,()=>({k:5,t:8,g:['fuse',6],z:ri(8,10),f:3,lock:[],n:1})],
 // Segunda parte: seis más, un duelo a mitad (Duque se sienta) y otro al final (Duque y hielo)
 [.56,()=>({k:5,t:8,g:['star',6],z:ri(8,10),f:3,h:15,lock:L(8,2)})],
 [.53,()=>({k:5,t:8,g:['ord',[1,ri(2,3),4,5]],z:ri(8,10),f:3,h:20,lock:[]})],
 [.50,()=>({k:5,t:9,g:['fuse',7],z:ri(8,10),f:3,lock:L(9,3,1),ice:[8]})],
 [.43,()=>({k:5,t:8,g:['fuse',7],z:ri(8,10),f:3,lock:[],n:1,gt:2})],
 [.47,()=>({k:6,t:9,g:['coin',7,1],z:ri(9,11),f:3,lock:L(9,2)})],
 [.44,()=>({k:6,t:9,g:['ord',[1,2,ri(3,4),5,6]],z:ri(9,11),f:3,h:20,lock:[]})],
 [.41,()=>({k:6,t:10,g:['star',8],z:ri(9,11),f:3,h:25,lock:L(10,4,2),ice:[9]})],
 [.35,()=>({k:6,t:9,g:['fuse',8],z:ri(9,11),f:3,h:15,lock:[],n:1,gt:1,hi:1})]];
function busca(q,seg){const[obj,gen]=PED[q];let pick=null,low=9;for(const T=Date.now();Date.now()-T<seg*1000;){const c={...gen(),s:Math.floor(Math.random()*2**31)},duel=!!c.n;if(duel)delete c.n;
  // Primero, cuántos repartos necesita uno bueno; de ahí sale el límite
  const g=play({...c,m:20},2,0);if(!g.win||g.deals<3||g.deals>14)continue;const m=g.deals+(duel?2:ri(1,3));
  if(duel){const b=c.g[1];c.n=Array.from({length:b},(_,i)=>Math.max(1,Math.round(m*(i+1)/b)))}else c.m=m;const h=play(c,2,0);if(!h.win||h.left<1)continue;
  // Con 60 partidas se descarta; si promete, se confirma con 240 más para que no sea casualidad
  let w=0,R=60;for(let i=0;i<R;i++)w+=play(c,1,.12).win;if(Math.abs(w/R-obj)>.1)continue;w=0;R=240;for(let i=0;i<R;i++)w+=play(c,1,.12).win;const e=Math.abs(w/R-obj);if(e<low){low=e;pick={...c,p:g.deals+1,w:+(w/R).toFixed(2)}}if(e<.012)break}return pick}
if(process.argv[2]==='probar'){const h=require('fs').readFileSync(__dirname+'/../index.html','utf8'),E=JSON.parse(h.match(/const ENC=(\[.*?\]);\/\/ENC/s)[1]);let bad=0;E.forEach((c,i)=>{if(process.argv[3]!==undefined&&+process.argv[3]!==i)return;const r=play(c,2,0);let w=0;for(let k=0;k<200;k++)w+=play(c,1,.12).win;if(!r.win)bad++;console.log(c.n?'duelo  '+(i+1):'encargo '+(i+1),r.win?`se gana sin ayudas en ${r.deals} repartos, sobran ${r.left}`:'NO SE GANA',`· despistado ${w/2}%`)});process.exit(bad?1:0)}
else{const s=+process.argv[2]||6,q=process.argv[3];for(let i=0;i<PED.length;i++)if(q===undefined||+q===i)console.log(JSON.stringify(busca(i,s)))}
