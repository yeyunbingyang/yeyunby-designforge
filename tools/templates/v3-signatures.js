// 构建时只嵌入当前风格的绘图脚本。所有动作从与封面一致的关键帧出发。
const sceneName='@@NAME@@'
function face(){
 const R=(x,y,w,h,c,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${c}"/>`
 const C=(x,y,r,c,s='none',w=0)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${s}" stroke-width="${w}"/>`
 const P=(path,c='none',s='none',w=0)=>`<path d="${path}" fill="${c}" stroke="${s}" stroke-width="${w}"/>`
 const T=(x,y,t,size,c=W,font='Arial',weight=700)=>`<text x="${x}" y="${y}" font-family="${font},Microsoft YaHei,sans-serif" font-size="${size}" font-weight="${weight}" fill="${c}">${t}</text>`
 const many=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
 const G=(body,x,y,a=0,scale=1)=>`<g transform="translate(${x} ${y}) rotate(${a}) scale(${scale} 1)">${body}</g>`
 const A=(body,motion,i=0,origin='center')=>`<g style="transform-box:fill-box;transform-origin:${origin}" data-phase="${i}" data-pose="${motion}">${body}</g>`
 const X=x=>'translateX('+x+'px)',Y=y=>'translateY('+y+'px)',turn=a=>'rotate('+a+'deg)',zoom=s=>'scale('+s+')',sx=s=>'scaleX('+s+')',sy=s=>'scaleY('+s+')'
 const W='#fff',K='#11131b',B='#2563ff',M='Consolas',paper='#fffdf6'
 const ink=(()=>{@@SCENE@@})()
 const photo=pictures?`<img alt="" class="photo" src="${L.photo}">`:''
 return `<div class="signature" aria-hidden="true" style="background:@@BG@@">${photo}<svg viewBox="0 0 640 420" preserveAspectRatio="xMidYMid meet">${ink}</svg></div>`
}
function animateScene(root,duration,easing,rest=0){
 const effects=Array.from(root.querySelectorAll('[data-pose]'),g=>{
  const shift=Number(g.dataset.phase)*.027
  return g.animate([{transform:'none'},{transform:'none',offset:.06+shift,easing},{transform:g.dataset.pose,offset:.51+shift,easing},{transform:'none',offset:.98}],{duration,delay:rest,iterations:Infinity})
 })
 return {play:()=>effects.forEach(a=>a.play()),pause:()=>effects.forEach(a=>a.pause()),cancel:()=>effects.forEach(a=>a.cancel())}
}
let releaseHero
function startHero(){
 const el=$('.exhibit'),btn=$('#sceneSwitch')
 let motion,inView=false,held=false
 function sync(){
  btn.hidden=reduce.matches
  if(reduce.matches){motion?.cancel();motion=null;return}
  if(!motion)motion=animateScene(el,4200,'cubic-bezier(.4,0,.16,1)',650)
  if(!inView||held||document.hidden)motion.pause()
  else motion.play()
 }
 btn.onclick=()=>{held=!held;btn.textContent=(held?'继续 · ':'暂停 · ')+sceneName;sync()}
 const io=new IntersectionObserver(([e])=>{inView=e.isIntersecting;sync()})
 io.observe(el)
 document.addEventListener('visibilitychange',sync)
 reduce.addEventListener('change',sync)
 sync()
 releaseHero=()=>{io.disconnect();motion?.cancel();reduce.removeEventListener('change',sync);document.removeEventListener('visibilitychange',sync);releaseHero=null}
}
