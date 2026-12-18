'use strict';
const names=['consistency','nothingness','measurement','creation'];
const $=s=>document.querySelector(s);
const $$=s=>Array.from(document.querySelectorAll(s));
const selected=n=>$(`input[name="${n}"]:checked`)?.value||'';
function update(){
 const answers=names.map(selected), complete=answers.filter(Boolean).length;
 $('#progress').value=complete;$('#progress-label').textContent=`${complete} of 4 steps complete`;
 let title='Awaiting agreement', detail='Complete the agreements to determine the debate status.';
 if(answers[0]==='no'){title='Definitional disagreement';detail='If the rules were previously accepted, refusal to comply is a procedural loss. Otherwise the original claim remains unestablished.'}
 else if(answers[1]==='no'||answers[2]==='no'){title='Foundational disagreement';detail='Resolve the disagreement before proceeding.'}
 else if(complete===4&&answers[3]==='local'){title='Local meaning selected';detail='The claim concerns transformation. If the original fundamental claim was defended by switching meanings, it is conceded under the agreed rules.'}
 else if(complete===4&&answers[3]==='fundamental'){title='Ready to debate';detail='The burden of proof remains with the participant asserting the claim.'}
 $('#status').textContent=title;$('#status-detail').textContent=detail;
}
names.forEach(n=>$$(`input[name="${n}"]`).forEach(input=>input.addEventListener('change',()=>{
 if(n==='creation'){$('#local-result').open=input.value==='local';$('#fundamental-result').open=input.value==='fundamental'}
 else $(`#${n}-explain`).open=input.value==='no';
 update();
})));
$('#reset').addEventListener('click',()=>{$$('.rule input[type=radio]').forEach(i=>i.checked=false);$$('.explanation').forEach(d=>d.open=false);update()});
let category='all';
function filter(){
 const query=$('#search').value.trim().toLowerCase();let n=0;
 $$('.case').forEach(c=>{c.hidden=!(category==='all'||c.dataset.category===category)||!c.textContent.toLowerCase().includes(query);if(!c.hidden)n++});
 $$('.example-group').forEach(g=>g.hidden=!g.querySelector('.case:not([hidden])'));
 $('#match-count').textContent=`${n} example${n===1?'':'s'}`;
 $('#expand').textContent=$$('.case:not([hidden])').every(c=>c.open)&&n?'Collapse all':'Expand all';
}
$$('.filter').forEach(b=>b.addEventListener('click',()=>{category=b.dataset.filter;$$('.filter').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',String(x===b))});filter()}));
$('#search').addEventListener('input',filter);
$('#expand').addEventListener('click',()=>{const visible=$$('.case:not([hidden])');const open=!visible.every(c=>c.open);visible.forEach(c=>c.open=open);filter()});
$$('.case').forEach(c=>c.addEventListener('toggle',()=>{const visible=$$('.case:not([hidden])');$('#expand').textContent=visible.length&&visible.every(x=>x.open)?'Collapse all':'Expand all'}));
update();filter();
