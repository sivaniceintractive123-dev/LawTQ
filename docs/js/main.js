(()=>{const root=document.documentElement,reduce=matchMedia('(prefers-reduced-motion: reduce)'),header=document.querySelector('.site-header'),bar=document.querySelector('.progress span'),hero=document.querySelector('.hero-media'),topbutton=document.querySelector('.backtop');let busy=false;function draw(){const y=scrollY;header?.classList.toggle('scrolled',y>30);if(bar)bar.style.width=(Math.min(1,y/Math.max(1,root.scrollHeight-innerHeight))*100)+'%';topbutton?.classList.toggle('show',y>500);if(hero&&!reduce.matches&&y<innerHeight)hero.style.transform='translateY('+Math.min(85,y*.12)+'px) scale(1.015)';busy=false}addEventListener('scroll',()=>{if(!busy){busy=true;requestAnimationFrame(draw)}},{passive:true});draw();topbutton?.addEventListener('click',()=>window.scrollTo({top:0,behavior:reduce.matches?'auto':'smooth'}));const menu=document.querySelector('.menu-button'),nav=document.querySelector('.nav'),drop=document.querySelector('.nav-control'),dropmenu=document.querySelector('.drop-menu');const dropRoot=drop?.closest('.drop'),hoverDrop=matchMedia('(min-width:1025px) and (hover:hover) and (pointer:fine)');let dropTimer;function setDrop(open){clearTimeout(dropTimer);dropmenu?.classList.toggle('open',open);drop?.setAttribute('aria-expanded',String(open))}function closeDrop(){setDrop(false)}function closeNav(){nav?.classList.remove('open');menu?.setAttribute('aria-expanded','false');if(menu)menu.textContent='Menu';closeDrop()}menu?.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));menu.textContent=open?'Close':'Menu';if(!open)closeDrop()});dropRoot?.addEventListener('pointerenter',e=>{if(hoverDrop.matches&&e.pointerType!=='touch')setDrop(true)});dropRoot?.addEventListener('pointerleave',e=>{if(hoverDrop.matches&&e.pointerType!=='touch'&&!dropmenu?.contains(document.activeElement))dropTimer=setTimeout(closeDrop,180)});dropRoot?.addEventListener('focusout',e=>{if(!dropRoot.contains(e.relatedTarget))closeDrop()});drop?.addEventListener('click',e=>{const open=dropmenu.classList.contains('open');setDrop(hoverDrop.matches&&e.detail>0?true:!open)});drop?.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();setDrop(true);dropmenu.querySelector('a')?.focus()}});hoverDrop.addEventListener?.('change',closeDrop);document.addEventListener('click',e=>{if(!e.target.closest('.drop'))closeDrop()});document.addEventListener('keydown',e=>{if(e.key==='Escape'){if(dropmenu?.classList.contains('open')){closeDrop();drop.focus()}else closeNav()}});nav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',closeNav));if('IntersectionObserver'in window&&!reduce.matches){root.classList.add('has-js');const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('visible');o.unobserve(e.target)}}),{threshold:.08,rootMargin:'0px 0px -14px 0px'});document.querySelectorAll('.reveal').forEach(e=>o.observe(e));const counts=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const n=+e.target.dataset.count,t=performance.now();function anim(now){const x=Math.min(1,(now-t)/800);e.target.textContent=Math.round(n*(1-Math.pow(1-x,3)));if(x<1)requestAnimationFrame(anim)}requestAnimationFrame(anim);counts.unobserve(e.target)}}));document.querySelectorAll('[data-count]').forEach(e=>counts.observe(e))}document.querySelectorAll('.faq-list').forEach(list=>{const buttons=[...list.querySelectorAll('.faq-item button')];function setFaq(button,open){const panel=document.getElementById(button.getAttribute('aria-controls'));button.setAttribute('aria-expanded',String(open));if(panel){panel.classList.toggle('open',open);panel.inert=!open}}buttons.forEach(button=>button.addEventListener('click',()=>{const wasOpen=button.getAttribute('aria-expanded')==='true';buttons.forEach(other=>{if(other!==button&&other.getAttribute('aria-expanded')==='true')setFaq(other,false)});setFaq(button,!wasOpen)}))});document.querySelectorAll('[data-filter-group]').forEach(g=>{const target=document.getElementById(g.dataset.filterGroup);g.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{const f=b.dataset.filter;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));target.querySelectorAll('[data-category]').forEach(x=>x.hidden=f!=='all'&&x.dataset.category!==f)}))});const form=document.getElementById('contactForm');const formError=document.getElementById('formError');form?.addEventListener('invalid',event=>{event.target.setAttribute('aria-invalid','true');if(formError)formError.hidden=false},true);form?.addEventListener('input',event=>{if(event.target.validity?.valid)event.target.removeAttribute('aria-invalid');if(formError&&[...form.elements].every(field=>!field.validity||field.validity.valid))formError.hidden=true});form?.addEventListener('submit',e=>{e.preventDefault();if(!form.reportValidity())return;const response=document.getElementById('formReceipt'),button=form.querySelector('button[type=submit]'),original=button.textContent;button.disabled=true;button.textContent='Checking form…';form.setAttribute('aria-busy','true');if(formError)formError.hidden=true;requestAnimationFrame(()=>{response.hidden=false;response.textContent='Demo complete. No information was transmitted or stored. Connect an approved form service before launch.';form.reset();form.querySelectorAll('[aria-invalid]').forEach(x=>x.removeAttribute('aria-invalid'));form.removeAttribute('aria-busy');button.disabled=false;button.textContent=original;response.focus()})});const role=new URLSearchParams(location.search).get('role'),profiles=[...document.querySelectorAll('[data-technician-profile]')];if(profiles.length){const selected=profiles.find(p=>p.dataset.technicianProfile===role)||profiles[0];profiles.forEach(p=>p.hidden=p!==selected);}const interest=new URLSearchParams(location.search).get('area');if(interest&&form){const sel=form.querySelector('select[name="area"]');if([...sel.options].some(o=>o.value===interest))sel.value=interest}})();

// Accessible, user-controlled carousel; never misrepresent illustrative content as reviews.
document.querySelectorAll('[data-carousel]').forEach(carousel=>{
 const slides=[...carousel.querySelectorAll('[data-slide]')], status=carousel.querySelector('[data-position]');
 let current=0;
 function show(i){current=(i+slides.length)%slides.length;slides.forEach((slide,n)=>slide.hidden=n!==current);status.textContent=(current+1)+' / '+slides.length}
 carousel.querySelector('[data-prev]').addEventListener('click',()=>show(current-1));
 carousel.querySelector('[data-next]').addEventListener('click',()=>show(current+1));
 carousel.addEventListener('keydown',event=>{if(event.key==='ArrowLeft'){event.preventDefault();show(current-1)}else if(event.key==='ArrowRight'){event.preventDefault();show(current+1)}});
});

// Modern showcase interactions. No third-party animation package required.
(()=>{
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 const pad=n=>String(n).padStart(2,'0');
 document.querySelectorAll('[data-hero-showcase]').forEach(hero=>{
  const panels=[...hero.querySelectorAll('[data-hero-panel]')], visuals=[...hero.querySelectorAll('[data-hero-visual]')], tabs=[...hero.querySelectorAll('[data-hero-go]')], pause=hero.querySelector('[data-hero-pause]'), status=hero.querySelector('[data-hero-status]');
  let index=0,paused=reduced.matches,focusHold=false,hoverHold=false,visible=true,timer;
  function schedule(){clearTimeout(timer);if(!paused&&!focusHold&&!hoverHold&&visible&&!document.hidden&&!reduced.matches)timer=setTimeout(()=>show(index+1),7600)}
  function show(next){index=(next+panels.length)%panels.length;panels.forEach((p,i)=>{p.hidden=i!==index;p.classList.toggle('is-active',i===index)});visuals.forEach((v,i)=>v.classList.toggle('is-active',i===index));tabs.forEach((t,i)=>t.setAttribute('aria-pressed',String(i===index)));status.textContent=pad(index+1)+' / '+pad(panels.length);schedule()}
  function drawPause(){pause.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');pause.querySelector('span').textContent=paused?'▶':'Ⅱ'}
  hero.querySelector('[data-hero-prev]').addEventListener('click',()=>show(index-1));hero.querySelector('[data-hero-next]').addEventListener('click',()=>show(index+1));tabs.forEach((t,i)=>t.addEventListener('click',()=>show(i)));
  pause.addEventListener('click',()=>{paused=!paused;drawPause();schedule()});
  hero.addEventListener('mouseenter',()=>{hoverHold=true;schedule()});hero.addEventListener('mouseleave',()=>{hoverHold=false;schedule()});
  hero.addEventListener('focusin',()=>{focusHold=true;schedule()});hero.addEventListener('focusout',e=>{if(!hero.contains(e.relatedTarget)){focusHold=false;schedule()}});
  hero.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show(index+(e.key==='ArrowRight'?1:-1))}});
  const observer='IntersectionObserver'in window?new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;schedule()},{threshold:.2}):null;observer?.observe(hero);
  document.addEventListener('visibilitychange',schedule);reduced.addEventListener?.('change',()=>{if(reduced.matches)paused=true;drawPause();schedule()});drawPause();show(0);
 });
 // Data-driven tabsets: keyboard, click, accessible panel state, optional step controls.
 document.querySelectorAll('[data-tabset]').forEach(group=>{
  const tabs=[...group.querySelectorAll('[role=tab]')], panels=tabs.map(t=>document.getElementById(t.getAttribute('aria-controls'))),status=group.querySelector('[data-tab-status]');
  let active=Math.max(0,tabs.findIndex(t=>t.getAttribute('aria-selected')==='true'));
  function select(i,focus=false){active=(i+tabs.length)%tabs.length;tabs.forEach((t,n)=>{t.setAttribute('aria-selected',String(n===active));t.tabIndex=n===active?0:-1;panels[n].hidden=n!==active});if(status)status.textContent=pad(active+1)+' / '+pad(tabs.length);if(focus)tabs[active].focus()}
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>select(i));if(group.classList.contains('hvac-team-display')&&matchMedia('(hover:hover) and (pointer:fine)').matches)t.addEventListener('mouseenter',()=>select(i));t.addEventListener('keydown',e=>{let n;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=active+1;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=active-1;else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;else return;e.preventDefault();select(n,true)})});
  group.querySelector('[data-tab-prev]')?.addEventListener('click',()=>select(active-1));group.querySelector('[data-tab-next]')?.addEventListener('click',()=>select(active+1));select(active);
 });
 document.querySelectorAll('[data-scroll-slider]').forEach(group=>{
  const track=group.querySelector('.insight-track'),cards=[...track.children],prev=group.querySelector('[data-scroll-prev]'),next=group.querySelector('[data-scroll-next]'),position=group.querySelector('[data-scroll-position]'),bar=group.querySelector('[data-slider-progress]');
  function update(){const max=Math.max(0,track.scrollWidth-track.clientWidth),first=cards[0]?.offsetLeft||0,offset=track.scrollLeft;let idx=0;cards.forEach((c,i)=>{if(c.offsetLeft-first<=offset+10)idx=i});prev.disabled=offset<2;next.disabled=max-offset<2;position.textContent=(idx+1)+' / '+cards.length;bar.style.width=(max?offset/max*100:100)+'%'}
  function step(direction){const size=cards[1]?cards[1].offsetLeft-cards[0].offsetLeft:track.clientWidth;track.scrollBy({left:direction*size,behavior:reduced.matches?'auto':'smooth'})}
  prev.addEventListener('click',()=>step(-1));next.addEventListener('click',()=>step(1));track.addEventListener('scroll',update,{passive:true});track.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();step(e.key==='ArrowRight'?1:-1)}});window.addEventListener('resize',update);update();
 });
})();

// Geometric carousel and centered principle deck. Same original vanilla-JS design system.
(()=>{
 const format=n=>String(n).padStart(2,'0');
 document.querySelectorAll('[data-service-carousel]').forEach(group=>{
  const cards=[...group.querySelectorAll('[data-service-card]')],dots=[...group.querySelectorAll('[data-service-dot]')],status=group.querySelector('[data-service-count]'),track=group.querySelector('[data-service-track]');
  if(!cards.length)return;let active=0,start=null;
  const compact=matchMedia('(max-width: 940px)');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  function show(n,direction=1,initial=false){
   active=(n+cards.length)%cards.length;
   cards.forEach((card,i)=>{
    const offset=(i-active+cards.length)%cards.length, selected=offset===0;
    card.dataset.serviceSlot=offset;card.hidden=offset>2;
    card.querySelector('.service-carousel-detail').hidden=!selected;
    const select=card.querySelector('[data-service-select]');select.hidden=selected;
    select.tabIndex=selected||offset>2||(compact.matches&&offset>0)?-1:0;
    card.setAttribute('aria-hidden',String(offset>2||(compact.matches&&offset>0)));
    dots[i].setAttribute('aria-pressed',String(selected));
   });
   status.textContent=format(active+1)+' / '+format(cards.length);
   if(!initial&&!reduced.matches&&track.animate){
    track.getAnimations().forEach(animation=>animation.cancel());
    track.animate([{opacity:.72,transform:'translateX('+direction*18+'px)'},{opacity:1,transform:'translateX(0)'}],{duration:520,easing:'cubic-bezier(.22,.7,.2,1)'});
   }
  }
  group.querySelector('[data-service-prev]').addEventListener('click',()=>show(active-1,-1));
  group.querySelector('[data-service-next]').addEventListener('click',()=>show(active+1));
  dots.forEach((dot,i)=>dot.addEventListener('click',()=>show(i,i<active?-1:1)));
  cards.forEach((card,i)=>card.querySelector('[data-service-select]').addEventListener('click',()=>{show(i);group.querySelector('[data-service-next]').focus({preventScroll:true})}));
  group.addEventListener('keydown',event=>{if(event.key==='ArrowLeft'||event.key==='ArrowRight'){event.preventDefault();const d=event.key==='ArrowRight'?1:-1;show(active+d,d)}});
  track.addEventListener('touchstart',e=>{start={x:e.touches[0].clientX,y:e.touches[0].clientY}},{passive:true});
  track.addEventListener('touchend',e=>{if(!start)return;const dx=e.changedTouches[0].clientX-start.x,dy=e.changedTouches[0].clientY-start.y;start=null;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.4){const d=dx<0?1:-1;show(active+d,d)}},{passive:true});
  track.addEventListener('touchcancel',()=>{start=null},{passive:true});
  compact.addEventListener?.('change',()=>show(active,1,true));show(0,1,true);
 });
 document.querySelectorAll('[data-quote-deck]').forEach(deck=>{
  const cards=[...deck.querySelectorAll('[data-quote-card]')],status=deck.querySelector('[data-quote-position]');let active=0;
  function show(n){active=(n+cards.length)%cards.length;cards.forEach((card,i)=>{let offset=(i-active+cards.length)%cards.length;if(offset>1)offset-=cards.length;card.dataset.position=offset;card.setAttribute('aria-hidden',String(i!==active))});status.textContent=format(active+1)+' / '+format(cards.length)}
  deck.querySelector('[data-quote-prev]').addEventListener('click',()=>show(active-1));deck.querySelector('[data-quote-next]').addEventListener('click',()=>show(active+1));deck.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show(active+(e.key==='ArrowRight'?1:-1))}});cards.forEach((c,i)=>c.addEventListener('click',()=>show(i)));show(0);
 });
 const intake=document.querySelector('[data-hero-intake]'),email=document.querySelector('#hero-email');
 intake?.addEventListener('click',()=>{if(email.value&&!email.reportValidity())return;const form=document.querySelector('#contactForm');if(!form)return;const field=form.querySelector('[name=email]');if(email.value)field.value=email.value;form.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});form.querySelector('[name=name]')?.focus({preventScroll:true})});
 email?.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();intake?.click()}});
})();

// Compact sidebar carousel: manual paging, no artificial client reviews.
(()=>{document.querySelectorAll('[data-sidebar-testimonials]').forEach(box=>{const cards=[...box.querySelectorAll('[data-sidebar-slide]')],status=box.querySelector('[data-sidebar-status]');let active=0;function show(i){active=(i+cards.length)%cards.length;cards.forEach((c,n)=>{c.hidden=n!==active});status.textContent=String(active+1).padStart(2,'0')+' / '+String(cards.length).padStart(2,'0')}box.querySelector('[data-sidebar-prev]').addEventListener('click',()=>show(active-1));box.querySelector('[data-sidebar-next]').addEventListener('click',()=>show(active+1));show(0)})})();

// Paginated journal index. All articles remain in the HTML for progressive
// enhancement; JavaScript exposes six per page and reflects the chosen page.
(()=>{document.querySelectorAll('[data-blog-index]').forEach(section=>{
 const cards=[...section.querySelectorAll('[data-blog-item]')],pages=[...section.querySelectorAll('[data-blog-page]')],prev=section.querySelector('[data-blog-prev]'),next=section.querySelector('[data-blog-next]'),status=section.querySelector('[data-blog-status]'),nav=section.querySelector('[data-blog-pagination]'),heading=section.querySelector('[data-blog-heading]'),perPage=6;let current=0;
 if(!cards.length||!pages.length)return;nav.hidden=pages.length<2;
 function show(index,move=false){current=Math.max(0,Math.min(index,pages.length-1));cards.forEach((card,i)=>card.hidden=i<current*perPage||i>=(current+1)*perPage);pages.forEach((button,i)=>{if(i===current)button.setAttribute('aria-current','page');else button.removeAttribute('aria-current')});prev.disabled=current===0;next.disabled=current===pages.length-1;status.textContent='Showing '+(current*perPage+1)+'–'+Math.min((current+1)*perPage,cards.length)+' of '+cards.length+' articles';if(move){const url=new URL(location.href);url.searchParams.set('page',String(current+1));url.hash=section.id;history.replaceState(null,'',url);heading.focus({preventScroll:true});heading.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})}}
 pages.forEach((button,i)=>button.addEventListener('click',()=>show(i,true)));prev.addEventListener('click',()=>show(current-1,true));next.addEventListener('click',()=>show(current+1,true));const requested=Number(new URLSearchParams(location.search).get('page'));show(Number.isInteger(requested)&&requested>0?requested-1:0)
})})();

// Homepage team selection swaps full portraits without losing profile links.
(()=>{
 document.querySelectorAll('[data-team-showcase]').forEach(section=>{
  const cards=[...section.querySelectorAll('[data-team-role]')], featured=section.querySelector('.team-feature-slot'),stack=section.querySelector('.team-editorial-stack'),status=section.querySelector('[data-team-status]');
  if(!cards.length||!featured||!stack)return;
  let active=cards[0];
  function show(card,keyboard=false,initial=false){
   if(!initial&&active===card)return;
   active=card;cards.forEach(item=>{
    const selected=item===card;
    item.classList.toggle('team-editorial-featured',selected);
    item.classList.remove('team-selection-enter','glass-spotlight-active');
    item.querySelector('.team-editorial-label').textContent=selected?'Featured profile':'HVAC team profile';
    item.querySelector('[data-team-select]').hidden=selected;
   });
   featured.append(card);stack.append(...cards.filter(item=>item!==card));
   if(status)status.textContent='Featured profile: '+card.dataset.teamRole;
   if(!initial){
    card.classList.add('visible','team-selection-enter');
    if(keyboard)card.querySelector('h3').focus({preventScroll:true});
    if(matchMedia('(max-width: 1024px)').matches)featured.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
   }
  }
  cards.forEach(card=>card.querySelector('[data-team-select]').addEventListener('click',event=>show(card,event.detail===0)));
  show(active,false,true);
 });
})();

// Desktop glass cursor: instant tiny dot, softly trailing halo. Positions use
// fixed left/top independently of CSS scaling, so hover enlargement cannot shift the center.
(()=>{
 const enabled=matchMedia('(min-width: 1025px) and (hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
 const selectors='.hvac-stat-card,.hvac-collage-stat,.hvac-collage-caption,.about-editorial-note,.audience-editorial-card,.hvac-focus-card,.hvac-case-card,.hvac-review-card,.hvac-blog-feature,.blog-index-card,.service-card,.directory-profile,.team-editorial-profile,.sidebar-panel,.hvac-warm .advisory-option,.review-contact-form,.contact-card,.service-carousel-card';
 let ring=null,dot=null,activeCard=null,raf=0,visible=false,x=0,y=0,tx=0,ty=0,last=0;
 const clearCard=()=>{if(activeCard){activeCard.classList.remove('glass-spotlight-active');activeCard=null}};
 function position(el,a,b){el.style.left=a+'px';el.style.top=b+'px'}
 function hide(){visible=false;ring?.classList.remove('is-visible','is-interactive');dot?.classList.remove('is-visible');clearCard();if(raf){cancelAnimationFrame(raf);raf=0}}
 function render(now){
  raf=0;if(!visible||!enabled.matches)return;
  const dt=last?Math.min(48,now-last):16.7;last=now;
  const weight=1-Math.exp(-dt/115);x+=(tx-x)*weight;y+=(ty-y)*weight;
  // Bounded trailing distance prevents the old far-away hover displacement.
  const d=Math.hypot(tx-x,ty-y);if(d>14){x=tx+(x-tx)*14/d;y=ty+(y-ty)*14/d}
  if(Math.hypot(tx-x,ty-y)<.25){x=tx;y=ty}
  position(ring,x,y);if(x!==tx||y!==ty)raf=requestAnimationFrame(render);else last=0;
 }
 function move(e){
  if(!enabled.matches||e.pointerType!=='mouse'||!(e.target instanceof Element))return hide();
  if(e.target.closest('input,textarea,select,[contenteditable],iframe'))return hide();
  if(!ring){ring=document.createElement('span');ring.className='glass-cursor-ring';ring.setAttribute('aria-hidden','true');dot=document.createElement('span');dot.className='glass-cursor-dot';dot.setAttribute('aria-hidden','true');document.body.append(ring,dot)}
  tx=e.clientX;ty=e.clientY;position(dot,tx,ty);dot.classList.add('is-visible');
  if(!visible||e.type==='pointerdown'){x=tx;y=ty;position(ring,x,y);last=0;visible=true;ring.classList.add('is-visible')}
  // Clamp immediate lag on long pointer jumps rather than jumping across the page.
  const d=Math.hypot(tx-x,ty-y);if(d>14){x=tx+(x-tx)*14/d;y=ty+(y-ty)*14/d;position(ring,x,y)}
  ring.classList.toggle('is-interactive',!!e.target.closest('a[href],button,[role=button],summary,label'));
  if(!raf)raf=requestAnimationFrame(render);
  const card=e.target.closest(selectors);
  if(card!==activeCard){clearCard();activeCard=card;if(card){if(getComputedStyle(card).position==='static')card.classList.add('glass-spotlight-static');card.classList.add('glass-spotlight-active')}}
  if(card){const rect=card.getBoundingClientRect();card.style.setProperty('--spot-x',(e.clientX-rect.left)+'px');card.style.setProperty('--spot-y',(e.clientY-rect.top)+'px')}
 }
 document.addEventListener('pointermove',move,{passive:true});
 document.addEventListener('pointerdown',move,{passive:true});
 document.documentElement.addEventListener('pointerleave',hide,{passive:true});
 document.addEventListener('pointerout',e=>{if(!e.relatedTarget||e.relatedTarget instanceof HTMLIFrameElement)hide()},{passive:true});
 window.addEventListener('blur',hide);window.addEventListener('scroll',hide,{passive:true});
 document.addEventListener('keydown',hide);document.addEventListener('visibilitychange',()=>{if(document.hidden)hide()});
 enabled.addEventListener?.('change',()=>{hide();if(!enabled.matches){ring?.remove();dot?.remove();ring=dot=null}});
})();

// Open the requested service category directly from the navigation.
(()=>{const requested=new URLSearchParams(location.search).get('category');if(!requested)return;const group=document.querySelector('[data-filter-group="serviceGrid"]');if(!group)return;const button=[...group.querySelectorAll('[data-filter]')].find(b=>b.dataset.filter===requested);button?.click()})();
