// 仅在展示层展开词元，保留规范内的原始引用与单位。
function sampleStyle(fields){
 return Object.entries(fields).flatMap(([name,value])=>{
  if(value==null)return []
  const literal=String(value).replace(/\{([\w-]+)\.([\w-]+)\}/g,(_,group,key)=>d[group]?.[key]??'')
  return !/[;{}]|url\s*\(/i.test(literal)&&CSS.supports(name,literal)?[name+':'+literal]:[]
 }).join(';')
}
function sampleType(v){
 if(typeof v==='string')v=d.typography[v.slice(1,-1).split('.')[1]]
 if(!v)return ''
 const features=v.fontFeature?.split(',').map(x=>'"'+x.trim().replace(/"/g,'')+'"').join(', ')
 const family=/^\d/.test(v.fontFamily)?'"'+v.fontFamily+'"':v.fontFamily
 return sampleStyle({'font-family':family,'font-size':v.fontSize,'font-weight':v.fontWeight,
  'line-height':v.lineHeight,'letter-spacing':v.letterSpacing??'normal','font-feature-settings':features,
  'text-transform':v.textTransform,'text-decoration-line':v.textDecoration})
}
function component(k,v){
 const bottom=/^0 0 (.+)$/.exec(v.border||'')
 const css=[sampleStyle({'box-sizing':'border-box','min-width':'0','min-height':'0','flex-shrink':'0',
  'background-color':v.backgroundColor,color:v.textColor,'border-radius':v.rounded,padding:v.padding??(v.size?'0':null),
  width:v.width??v.size,height:typeof v.height==='number'?v.height+'px':v.height??v.size,
  border:bottom?'0':v.border,'border-color':v.borderColor,
  'border-bottom':v['item-divider']?'1px solid '+v['item-divider']:bottom?.[1],
  'border-left':v.activeIndicator?'1px solid '+v.activeIndicator:null,
  'box-shadow':v.shadow,'aspect-ratio':v['aspect-ratio']}),sampleType(v.typography)].join(';')
 const attr='style="'+esc(css)+'"',label=esc(k)
 let sample
 if(v.headerTypography){
  const th=sampleStyle({'background-color':v.headerBackground,padding:v.cellPadding})+';'+sampleType(v.headerTypography)
  const td=sampleStyle({padding:v.cellPadding,'border-bottom':'1px solid '+v.rowBorder})+';'+sampleType(v.bodyTypography)
  sample='<table '+attr+'><thead><tr><th style="'+esc(th)+'">'+label+'</th></tr></thead><tbody><tr><td style="'+esc(td)+'">'+esc(d.label)+'</td></tr></tbody></table>'
 }else if(/button|cta/.test(k)){
  sample='<button '+attr+' aria-label="'+label+'" onclick="toast(\'已体验 · \'+this.getAttribute(\'aria-label\'))">'+(v.size?'＋':label)+'</button>'
 }else if(/input|search/.test(k)){
  sample='<input '+attr+' placeholder="'+label+'" aria-label="'+label+'">'
 }else{
  const caption=v.captionTypography?'<small style="'+esc(sampleType(v.captionTypography))+'">'+esc(d.label)+'</small>':esc(d.label)
  sample='<div '+attr+'>'+(v.size||parseFloat(v.height)<12?'':label+' · '+caption)+'</div>'
 }
 const note=(typeof v.height==='number'?'<small>原稿高度未注明单位，样张按 px 展示。</small>':'')+
  (v.activeIndicator||v['item-divider']||v.rowBorder?'<small>标识线按原稿颜色展示，1px 实线仅为示意。</small>':'')
 return '<details><summary>'+label+'</summary><div class="stage" style="overflow:auto">'+sample+'</div>'+note+'<pre>'+esc(JSON.stringify(v,null,2))+'</pre></details>'
}
