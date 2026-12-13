export function fixture(){return {voltage:12,resistance:100,enabled:false,closed:true,wires:[["supply.+","switch.1"],["switch.2","load.1"],["load.2","supply.-"]]}}

export function evaluate(s){
 if(!s||!Number.isFinite(s.voltage)||s.voltage<0||s.voltage>12||![100,220].includes(s.resistance)||typeof s.enabled!=="boolean"||typeof s.closed!=="boolean"||!Array.isArray(s.wires))return {status:"invalid"};
 const expected=[["supply.+","switch.1"],["switch.2","load.1"],["load.2","supply.-"]];
 const key=p=>[...p].sort().join("|"),allowed=new Set(expected.map(key)),seen=new Set();
 for(const w of s.wires){if(!Array.isArray(w)||w.length!==2||!w.every(p=>typeof p==="string")||!allowed.has(key(w))||seen.has(key(w)))return {status:"unsupported-topology"};seen.add(key(w))}
 const complete=seen.size===3,current=s.enabled&&s.closed&&complete?s.voltage/s.resistance:0;
 return {status:"ok",complete,current,power:current*current*s.resistance,loadVoltage:complete?current*s.resistance:null};
}

export function measure(s,mode,a,b){const r=evaluate(s);if(r.status!=="ok")return r;if(mode==="resistance"&&s.enabled)return {status:"unsafe-energised"};if(mode==="current")return {status:"unsupported-series-meter"};if(mode==="voltage"&&r.complete&&((a==="load.1"&&b==="load.2")||(a==="load.2"&&b==="load.1")))return {status:"ok",value:a==="load.1"?r.loadVoltage:-r.loadVoltage,unit:"V"};return {status:"unsupported-measurement"}}