// Exercise the actual inline panel code with a fragmented Web Serial stream.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';

const html=readFileSync(new URL('../RigSwitch.html',import.meta.url),'utf8');
const element=()=>({children:[],value:'',checked:false,
    classList:{toggle(){}},append(child){this.lastChild=child;this.children.push(child)}});
const fields=Object.fromEntries([...html.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],element()]));
const events={}, commands=[];
const document={getElementById:id=>fields[id],createElement:element,
    addEventListener:(name,handler)=>{events[name]=handler}};
let deliver,poll;
const reader={read:()=>new Promise(resolve=>{deliver=resolve}),cancel:async()=>deliver({done:true}),releaseLock(){}};
const writer={write:async data=>commands.push(new TextDecoder().decode(data).trim()),releaseLock(){}};
const port={open:async()=>{},readable:{getReader:()=>reader},writable:{getWriter:()=>writer},close:async()=>{}};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{
    document,navigator:{serial:{requestPort:async()=>port}},TextDecoder,TextEncoder,performance,
    setInterval:fn=>{poll=fn},clearInterval:()=>{}
});
const ready=()=>new Promise(resolve=>setImmediate(resolve));
assert(fields.arm.disabled && fields.stop.disabled);
const run=fields.link.onclick();
await ready();
poll();
assert.deepEqual(commands,['status']);
const data={device:'RigSwitch',v:1,result:'ok',state:'idle',fault:'none',addr:6,
    angle:8192,position:'?',permit:0,storage:1,calibrated:0,marked:0,points:[0,0,0,0,0]};
async function feed(change) {
    Object.assign(data,change);
    const text=JSON.stringify(data)+'\n';
    for(const chunk of ['boot\n'+text.slice(0,10),text.slice(10)]) {
        deliver({value:new TextEncoder().encode(chunk)});
        await ready();
    }
}
await feed({});
assert.equal(fields.sensor.textContent,'MT6701');
assert.equal(fields.angle.textContent,'180.0°');
assert(!fields.teach.disabled && fields.arm.disabled);
fields.teach.onclick();
for(let i=0;i<5;++i){await feed({state:'teach',marked:i});fields.record.onclick()}
await feed({marked:5});
assert(fields.record.disabled && !fields.save.disabled);
fields.save.onclick();
assert.deepEqual(commands.slice(1),['teach','mark 1','mark 2','mark G','mark 3','mark 4','save']);
await feed({state:'idle',position:'2',permit:1,calibrated:1});
assert(fields.arm.disabled);
fields.safe.checked=true;fields.sign.value='-';fields.sign.onchange();
assert(!fields.arm.disabled);
fields.arm.onclick();assert.equal(commands.at(-1),'arm -');
await feed({state:'armed'});
assert(fields.ports.children[1].disabled && !fields.ports.children[2].disabled);
fields.ports.children[2].onclick();assert.equal(commands.at(-1),'go G');
await feed({state:'moving',position:'?'});
document.hidden=true;events.visibilitychange();
assert.equal(commands.at(-1),'stop');
await feed({state:'fault',fault:'no_progress',permit:0});
assert(!fields.reset.disabled && fields.arm.disabled);
await fields.link.onclick();await run;
assert(fields.stop.disabled && fields.arm.disabled);
console.log('USB panel passed: partial reads, teach, permission, move, tab hide, fault, disconnect');
