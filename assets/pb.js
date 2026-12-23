(function(){
var t=document.getElementById('pbt'),tm;
function toast(m){t.textContent=m;t.hidden=false;clearTimeout(tm);tm=setTimeout(function(){t.hidden=true},3800)}
document.addEventListener('click',function(e){var a=e.target.closest('a[data-demo]');if(a){e.preventDefault();toast(a.dataset.demo)}});
document.addEventListener('submit',function(e){var f=e.target;if(f.dataset.demo){e.preventDefault();toast(f.dataset.demo)}});
var g=document.getElementById('pbg');if(!g)return;
var cards=[].slice.call(g.children),chips=document.getElementById('pbc'),note=document.getElementById('pbn'),inp=document.querySelector('.pb-search input');
var q=(new URLSearchParams(location.search).get('q')||'').trim(),city='',ty='';
function run(){var s=q.toLowerCase(),zip=/^\d{5}$/.test(s),n=0;cards.forEach(function(c){var ok=(!city||c.dataset.city===city)&&(!ty||c.dataset.t===ty)&&(!s||zip||c.dataset.q.indexOf(s)>-1);c.hidden=!ok;if(ok)n++});
note.hidden=!(zip||n===0);note.textContent=zip?'Demo: zip search shows every sample court. A real site would show the courts closest to you.':'No sample courts match that. Try one of the city buttons.'}
if(q){inp.value=q;[].forEach.call(chips.querySelectorAll('[data-c]'),function(b){if(b.dataset.c.toLowerCase()===q.toLowerCase()){city=b.dataset.c;q='';chips.querySelector('.on').classList.remove('on');b.classList.add('on')}})}
chips.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;if('c' in b.dataset){city=b.dataset.c;q='';inp.value='';[].forEach.call(chips.querySelectorAll('[data-c]'),function(x){x.classList.toggle('on',x===b)})}else{ty=ty===b.dataset.ty?'':b.dataset.ty;[].forEach.call(chips.querySelectorAll('[data-ty]'),function(x){x.classList.toggle('on',x.dataset.ty===ty)})}run()});
document.querySelector('.pb-search').addEventListener('submit',function(e){e.preventDefault();q=inp.value.trim();run()});
run()})();
