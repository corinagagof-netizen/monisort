// Mete las reglas (core.js) y los niveles (niveles.json) dentro de index.html, que es el único archivo del juego.
const fs=require('fs'),d=__dirname,f=d+'/../index.html';let h=fs.readFileSync(f,'utf8');
const put=(id,s)=>{const a=`<script id="${id}">\n`,i=h.indexOf(a)+a.length,j=h.indexOf('</script>',i);if(i<a.length)throw Error(id);h=h.slice(0,i)+s+h.slice(j)};
put('core',fs.readFileSync(d+'/core.js','utf8'));put('levels','const LV='+fs.readFileSync(d+'/niveles.json','utf8').trim()+';\n');fs.writeFileSync(f,h);
