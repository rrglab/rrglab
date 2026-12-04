import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';
const html=fs.readFileSync(new URL('./index.html',import.meta.url),'utf8');
const script=id=>html.match(new RegExp('<script id="'+id+'">([\\s\\S]*?)</script>'))[1];
const box=vm.createContext({});vm.runInContext(script('demo-model'),box);
const {fixtures,check}=box.GovernanceDemo;
test('proposal does not grant permission',()=>assert.equal(check(fixtures.proposal).code,'HOLD'));
test('current exact approval matches only the toy rule',()=>assert.equal(check(fixtures.match).code,'MATCH'));
test('a different recipient requires fresh approval',()=>assert.equal(check(fixtures.changed).code,'HOLD'));
test('revocation takes precedence over a matching action',()=>assert.equal(check(fixtures.revoked).code,'HOLD'));
test('an incomplete action or non-current state fails closed',()=>{
 assert.equal(check({current:{action:'Test'},approval:{current:true,action:{action:'Test'}}}).code,'HOLD');
 assert.equal(check({...fixtures.match,approval:{...fixtures.match.approval,current:'true'}}).code,'HOLD');
});
test('CSP blocks connections and UI has no external inputs',()=>{
 assert.match(html,/connect-src 'none'/);
 assert.doesNotMatch(html,/<(?:script|link|img)\b[^>]*(?:src|href)=|https?:\/\//i);
});
test('actual handlers render each state and mark the pressed button',()=>{
 class E {constructor(){this.dataset={};this.attr={};}setAttribute(k,v){this.attr[k]=v;}addEventListener(k,v){this[k]=v;}}
 const ids=Object.fromEntries(['action','recipient','approval','approved-recipient','decision','reason'].map(k=>[k,new E()]));
 const buttons=Object.keys(fixtures).map(k=>{const e=new E();e.dataset.case=k;return e;});
 box.document={getElementById:k=>ids[k],querySelectorAll:()=>buttons};
 vm.runInContext(script('demo-ui'),box);
 assert.equal(ids.decision.textContent,'Hold');
 buttons[1].click();assert.equal(ids.decision.dataset.code,'MATCH');
 buttons[2].click();assert.equal(ids.recipient.textContent,'External Review');assert.equal(ids.decision.dataset.code,'HOLD');
 buttons[3].click();assert.equal(ids.approval.textContent,'Revoked in the fixture');assert.equal(buttons[3].attr['aria-pressed'],'true');
});
