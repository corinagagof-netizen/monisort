#!/bin/sh
# Regenera los 300 niveles en 4 procesos, los mete en index.html y los verifica.
cd "$(dirname "$0")" && T=$(mktemp -d) && for i in 0 1 2 3; do node niveles.js $i 4 > $T/$i.json & done; wait
node -e '
const fs=require("fs"),a=[0,1,2,3].flatMap(i=>JSON.parse(fs.readFileSync(process.argv[1]+"/"+i+".json"))).sort((x,y)=>x[0]-y[0]).map(([n,c])=>{const{w,ice,h,lock,...o}=c;o.lock=lock.some(Boolean)?lock:[];if(h)o.h=h;if(ice)o.ice=ice;return o});
if(a.length!==300)throw Error("faltan niveles");fs.writeFileSync("niveles.json","[\n"+a.map(o=>JSON.stringify(o)).join(",\n")+"\n]\n");
const P=a.map(c=>c.p);console.log("p min",Math.min(...P),"max",Math.max(...P),"media",P.reduce((x,y)=>x+y)/300)' $T && node construir.js && node probar.js
