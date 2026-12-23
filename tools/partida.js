// Mide la partida continua: cuántos repartos dura cada nivel y cada cuánto se llena el tablero. Uso: node partida.js <semilla> <profundidad> <despistes> [nivel final]
const{best,mv,settle}=require('./niveles.js'),[seed,dep,noise,end]=[+process.argv[2],+process.argv[3],+process.argv[4],+process.argv[5]||40];
const D={},F={};for(let g=0;g<4;g++){let s=freshRun(seed*1000+g),cp=JSON.stringify(s),n=0,tries=0;
  while(s.l<end&&tries<12){let m,k=0;settle(s);while(cleared(s)){(D[s.l]??=[]).push(n);n=0;tries=0;advance(s);reveal(s);settle(s);cp=JSON.stringify(s)}
    while(k++<60&&!cleared(s)&&(m=best(s,dep,noise)[1])){mv(s,...m);settle(s)}if(cleared(s))continue;
    if(room(s)){n++;s.deals++;lay(s,deal(s));reveal(s);settle(s)}if(!room(s)&&!cleared(s)){F[s.l]=(F[s.l]||0)+1;tries++;n=0;s=JSON.parse(cp);s.seed+=tries*977}}
  if(tries>=12)console.error('atascado en',s.l)}
console.log(JSON.stringify({D,F}));
