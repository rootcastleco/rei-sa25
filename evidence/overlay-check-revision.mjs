import fs from 'node:fs';
import {runAllChecks} from '@tscircuit/checks';
const J=JSON.parse(fs.readFileSync(process.argv[4]??'logs/a0-circuit-for-routing.json'));
const traces=JSON.parse(fs.readFileSync(process.argv[2]));
const out=process.argv[3]??'review/overlay-circuit.json';
const c=J.filter(q=>!q.type.endsWith('_error')&&!q.type.endsWith('_warning')&&!['pcb_trace','pcb_via'].includes(q.type));
const source=new Map(c.filter(q=>q.type==='source_trace').map(q=>[q.source_trace_id,q]));
const seen=new Set();
for(const t of traces){
 const {bbox,...r}=t;r.subcircuit_id='subcircuit_source_group_0';c.push(r);
 for(const p of t.route)if(p.route_type==='via'){
  const key=[p.x.toFixed(5),p.y.toFixed(5),t.connection_name].join('_');
  if(seen.has(key))continue;seen.add(key);
  c.push({type:'pcb_via',pcb_via_id:'overlay_via_'+seen.size,pcb_trace_id:t.pcb_trace_id,x:p.x,y:p.y,hole_diameter:p.via_hole_diameter??.2,outer_diameter:p.via_diameter??.4,layers:['top','inner1','inner2','inner3','inner4','bottom'],from_layer:p.from_layer,to_layer:p.to_layer,subcircuit_id:r.subcircuit_id,subcircuit_connectivity_map_key:source.get(t.source_trace_id)?.subcircuit_connectivity_map_key})
 }
}
const board=c.find(q=>q.type==='pcb_board');board.min_via_pad_diameter=.4;
fs.writeFileSync(out,JSON.stringify(c));
console.log('Geometry saved before analysis:',traces.length,'traces;',seen.size,'vias. All checks pending.');
const errors=await runAllChecks(c);
fs.writeFileSync(out.replace('.json','-checks.json'),JSON.stringify(errors,null,2));
fs.writeFileSync(out,JSON.stringify([...c,...errors]));
console.log('All checks finished:',errors.length,errors.reduce((a,x)=>(a[x.type]=(a[x.type]??0)+1,a),{}));
