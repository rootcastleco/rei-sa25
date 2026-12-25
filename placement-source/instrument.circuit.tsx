import React from "react"
import routed from "./src/routed-release.json"
// Precomputed actual copper paths, generated locally by KRT, not idealized airwires.
async function retainedRouter(input:any){
 const handlers:Record<string,Function[]>={};
 const routes=(routed as any[]).map(({bbox,...t})=>({...t}));
 return {on(event:string,cb:Function){(handlers[event]??=[]).push(cb)},start(){queueMicrotask(()=>{for(const cb of handlers.complete??[])cb({type:"complete",traces:routes})})},stop(){}}
}
import design from "./src/design.json"
type Part=typeof design.components[number]
const stored=design.footprints as Record<string,any[]>
const parts=design.components as Part[]
const netNames=Array.from(new Set(parts.flatMap(p=>Object.values(p.nets))))
function padIndex(p:Part) {
 const names=Object.keys(p.labels).sort((a,b)=>Number(a)-Number(b)||a.localeCompare(b))
 return Object.fromEntries(names.map((n,i)=>[n,i+1]))
}
function Package({p}:{p:Part}){
 const idx=padIndex(p)
 return <footprint insertionDirection={p.model==="bnc"?"from_y_pos":p.model==="banana"?"from_x_neg":p.model==="idc"?"from_x_pos":p.model==="usb"?"from_y_neg":p.name.startsWith("J")?"from_above":undefined}>{stored[p.foot].map((a,i)=>{
 const hint=a.pin?[String(idx[a.pin]),"pin"+idx[a.pin]]:undefined
 const common={pcbX:a.x,pcbY:a.y}
 if(a.type==="paste")return <solderpaste key={i} {...common} shape="rect" width={a.w} height={a.h} />
 if(a.type==="np_thru_hole")return <hole key={i} {...common} diameter={a.drill[0]} />
 if(a.type==="thru_hole"){
  if(a.drill.length>1)return <platedhole key={i} {...common} shape="pill" holeWidth={a.drill[0]} holeHeight={a.drill[1]} outerWidth={a.w} outerHeight={a.h} portHints={hint}/>
  if(a.shape==="rect"||a.shape==="oval")return <platedhole key={i} {...common} shape="circular_hole_with_rect_pad" holeDiameter={a.drill[0]} rectPadWidth={a.w} rectPadHeight={a.h} portHints={hint}/>
  return <platedhole key={i} {...common} shape="circle" holeDiameter={a.drill[0]} outerDiameter={a.w} portHints={hint}/>
 }
 if(a.shape==="circle")return <smtpad key={i} {...common} shape="circle" radius={a.w/2} portHints={hint} noSolderPaste={a.has_paste===false}/>
 if(Math.abs(a.angle)>0.1)return <smtpad key={i} {...common} shape="rotated_rect" ccwRotation={a.angle} width={a.w} height={a.h} portHints={hint} noSolderPaste={a.has_paste===false}/>
 return <smtpad key={i} {...common} shape="rect" width={a.w} height={a.h} cornerRadius={a.cornerRadius} portHints={hint} noSolderPaste={a.has_paste===false}/>
 })}</footprint>
}
function Item({p,i}:{p:Part,i:number}){
 const idx=padIndex(p)
 const pinLabels=Object.fromEntries(Object.entries(p.labels).map(([k,v])=>["pin"+idx[k],p.kind==="IC"?k+"_"+String(v).replace(/[^a-zA-Z0-9_]/g,"_"):"pin"+idx[k]]))
 const connections=Object.fromEntries(Object.entries(p.nets).map(([k,v])=>["pin"+idx[k],"net."+v]))
 const noConnect=Object.keys(p.labels).filter(k=>!(k in p.nets)).map(k=>"pin"+idx[k])
 const props:any={name:p.name,pcbX:p.x,pcbY:p.y,pcbRotation:p.rotation,footprint:<Package p={p}/>,manufacturerPartNumber:p.mpn,connections}
 const x=p.name==="UFPGA"?-26: -32+(i%8)*9
 const y=p.name==="UFPGA"?7: (p.section==="Capture"?-10:18)-Math.floor(i/8)*5
 if(p.kind==="R"){return <resistor {...props} schX={x} schY={y} resistance={p.notes.split(" ")[0]}/>}
 if(p.kind==="C"){return <capacitor {...props} schX={x} schY={y} capacitance={p.notes.split(/[ /]/)[0]}/>}
 if(p.kind==="L"){return <inductor {...props} schX={x} schY={y} inductance={p.notes}/>}
 // Pin map holds the manufacturer designations, including intentionally unconnected pads.
 return <chip {...props} schX={x} schY={y} pinLabels={pinLabels} noConnect={noConnect} />
}
function sel(ref:string,pin:string){const p=parts.find(x=>x.name===ref)!; return "."+ref+" > .pin"+padIndex(p)[pin]}
function phase(n:string){
 if(["USB_DP","USB_DM","CLK_P","CLK_N","XO_P","XO_N"].includes(n))return 0
 if(n.startsWith("ADC_A")||n.startsWith("ADC_B")||n==="SAMPLE_CLK"||n==="SAMPLE_CLK_SRC")return 1
 if(/^[AB]_/.test(n)||/^K[AB]/.test(n)||n==="ADC_VCM")return 2
 if(/^FIFO_|^FT|^EE_|^LOG|^FLASH_|^FPGA_|^CFG|^COMP_|^LED_|^INIT_|^DONE|^PROGRAM_/.test(n))return 3
 if(/^DMM_|^KDMM/.test(n))return 4
 if(n==="GND")return 6
 return 5
}
export default function Instrument(){
 return <board name="REI_SA25" title="Rootcastle SA-25 / Engineering Prototype" width="184mm" height="104mm" thickness="1.6mm" layers={6} routeRemaining={true} solderMaskColor="black" silkscreenColor="white" autorouter={{local:true,algorithmFn:retainedRouter}} minViaPadDiameter="0.4mm" minViaHoleDiameter="0.2mm" minTraceWidth="0.15mm" minTraceToPadEdgeClearance="0.13mm">
  {netNames.map(n=><net key={n} name={n} isGroundNet={n==="GND"} isPowerNet={["VBUS","VBUS_SW","P3V3","P2V5","ADC_1V8","D1V8","CORE1V1","NEG4","N2V5","AON3V3"].includes(n)} />)}
  <trace name="USB_P_MAIN" from={sel("JUSB","A6")} to={sel("UUSB","7")} />
  <trace name="USB_N_MAIN" from={sel("JUSB","A7")} to={sel("UUSB","6")} />
  <differentialpair name="USB_HS" positiveConnection="USB_P_MAIN" negativeConnection="USB_N_MAIN" maxLengthSkew="0.5mm" targetDifferentialImpedance="90±9ohm" pcbTraceGap="0.18mm"/>
  <trace name="CLK_P_MAIN" from={sel(parts.find(p=>Object.values(p.nets).includes("XO_P")&&Object.values(p.nets).includes("CLK_P"))!.name,"2")} to={sel("UADC","25")} />
  <trace name="CLK_N_MAIN" from={sel(parts.find(p=>Object.values(p.nets).includes("XO_N")&&Object.values(p.nets).includes("CLK_N"))!.name,"2")} to={sel("UADC","26")} />
  <differentialpair name="SAMPLE_XO" positiveConnection="CLK_P_MAIN" negativeConnection="CLK_N_MAIN" maxLengthSkew="0.5mm" targetDifferentialImpedance="100±10ohm" pcbTraceGap="0.18mm"/>
  <copperpour name="GND_L2" layer="inner1" connectsTo="net.GND" unbroken boardEdgeMargin="0.5mm"/>
  <copperpour name="GND_L5" layer="inner4" connectsTo="net.GND" unbroken boardEdgeMargin="0.5mm"/>
  {[-85,85].flatMap(x=>[-45,45].map(y=><hole key={x+","+y} pcbX={x} pcbY={y} diameter="3.2mm"/>))}
  {Array.from(new Set(parts.map(p=>p.section))).map((s,i)=><schematicsheet key={s} name={s.replace(/ /g,"_")} displayName={s} sheetIndex={i+1} sheetWidth="800mm" sheetHeight="600mm">
     {parts.filter(p=>p.section===s).map((p,j)=><Item key={p.name} p={p} i={j}/>)}
  </schematicsheet>)}
  <silkscreentext text="ROOTCASTLE  SA-25  |  REV B1  |  ENGINEERING ONLY" pcbX={20} pcbY={48} fontSize="1mm"/>
  <silkscreentext text="COMMON USB GND  •  NO MAINS / NO CAT" pcbX={42} pcbY={45} fontSize="0.85mm"/>
 </board>
}
