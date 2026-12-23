// Comprueba, con los niveles que van dentro de index.html, que todos se ganan sin ayudas y en los repartos que piden 3 estrellas.
const{play}=require('./niveles.js'),fs=require('fs');const h=fs.readFileSync(__dirname+'/../index.html','utf8');
const body=id=>{const a=`<script id="${id}">`,i=h.indexOf(a)+a.length;return h.slice(i,h.indexOf('</script>',i))};
if(body('core').trim()!==fs.readFileSync(__dirname+'/core.js','utf8').trim())throw Error('index.html no lleva las reglas actuales: node tools/construir.js');
const LV=Function(body('levels')+';return LV')();let bad=0;LV.forEach((c,i)=>{const r=play({...c,lock:Array.from({length:c.t},(_,q)=>c.lock[q]||0)},2,0);if(!r.win||r.deals>c.p){bad++;console.log('nivel',i+1,r,c.p)}});
console.log(LV.length+' niveles, '+bad+' sin resolver');process.exit(bad?1:0);
