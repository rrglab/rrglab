import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';
const html = fs.readFileSync(new URL('./index.html', import.meta.url), 'utf8');
const script = id => html.match(new RegExp('<script id="'+id+'">([\\s\\S]*?)</script>'))[1];
const box = vm.createContext({});vm.runInContext(script('demo-model'),box);
const {sample,scenarios,evaluate} = box.SovereigntyDemo;
const result = key=>JSON.parse(JSON.stringify(evaluate(sample,scenarios[key])));
const service = (key,name)=>result(key).rows.find(x=>x.name===name);
test('baseline includes unassessed rather than treating unknown as safe',()=>assert.deepEqual(result('normal').totals,{available:3,fallback:0,blocked:0,unknown:1}));
test('outage affects shared provider and uses only verified fallback',()=>assert.deepEqual(result('outage').totals,{available:1,fallback:1,blocked:1,unknown:1}));
test('unverified alternative does not mask outage',()=>assert.equal(service('outage','Document intake').requirements[1].status,'blocked'));
test('a confirmed partial fix cannot mask a different required dependency',()=>{
 const row=service('rehearsal','Document intake');assert.equal(row.status,'blocked');
 assert.equal(row.requirements[1].used,'Provider B');
});
test('provider count deduplicates services with multiple dependencies',()=>assert.deepEqual(result('normal').concentration[0],{provider:'Provider A',count:2}));
test('a failed alternative is not used',()=>{
 const x=evaluate(sample,{unavailable:['Provider A','In-house'],verified:[]});
 assert.equal(x.rows[1].status,'blocked');
});
test('no remote entry points and connections are blocked',()=>{
 assert.match(html,/connect-src 'none'/);
 assert.doesNotMatch(html,/<(?:script|link|img)\b[^>]*(?:src|href)=|https?:\/\//i);
});
test('all controls produce their outcomes in the actual UI handlers',()=>{
 class El {
   constructor(){this.children=[];this.attributes={};this.dataset={};this.textContent='';}
   append(x){this.children.push(x);}
   replaceChildren(){this.children=[];}
   setAttribute(k,v){this.attributes[k]=v;}
   addEventListener(k,v){this[k]=v;}
 }
 const ids=Object.fromEntries(['explanation','result-status','metrics','concentration','service-rows'].map(k=>[k,new El()]));
 const keys=Object.keys(scenarios);
 const buttons=keys.map(k=>{const e=new El();e.dataset.case=k;return e;});
 box.document={getElementById:k=>ids[k],querySelectorAll:()=>buttons,createElement:()=>new El()};
 vm.runInContext(script('demo-ui'),box);
 assert.match(ids['result-status'].textContent,/0 blocked, 1 unassessed/);
 assert.equal(ids['service-rows'].children.length,4);
 buttons[1].click();assert.match(ids['result-status'].textContent,/1 blocked, 1 unassessed/);
 assert.equal(buttons[1].attributes['aria-pressed'],'true');
 buttons[2].click();assert.match(ids.explanation.textContent,/Identity is still an unresolved dependency/);
 assert.equal(buttons[1].attributes['aria-pressed'],'false');
});
