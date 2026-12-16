// 场景控件、首页缩略场景与演示共享同一份配置。
const L=d.lab, kind=L.kind, key=d.slug, options=L.options
const ranges={
 apple:[4,1,2,'档'],tesla:[3,1,2,'档'],dji:[30,1,10,'分钟'],cal:[90,15,30,'分钟'],
 stripe:[2000,10,260,'元'],wise:[2000,10,600,'元'],revolut:[2000,50,500,'元'],
 mastercard:[2000,10,350,'元'],nerdwallet:[2000,50,850,'元'],mercury:[2000,100,700,'元'],
 discord:[6,1,3,'条'],intercom:[60,5,15,'分钟'],slack:[6,1,3,'条'],superhuman:[24,1,4,'小时'],
 elevenlabs:[20,1,10,'×'],spotify:[20,1,10,'×'],framer:[1200,100,500,'ms'],
 figma:[40,2,12,'px'],miro:[48,2,16,'px'],webflow:[48,2,24,'px'],lovable:[40,2,12,'px'],
 raycast:[3,1,2,'条'],mintlify:[3,1,2,'条'],jobright:[100,5,75,'%'],cohere:[100,5,60,'%'],'x.ai':[100,5,65,'%'],
 cursor:[8,1,2,'格'],ollama:[8192,512,2048,'个词元'],warp:[5,1,3,'条'],'opencode.ai':[4,1,2,'行'],'mistral.ai':[5,1,3,'行'],
 hp:[20,1,5,'台'],meta:[4,1,2,'件'],playstation:[4,1,2,'个'],vodafone:[6,1,2,'台'],
 bmw:[5,1,2,'人'],uber:[6,1,2,'人'],renault:[900,25,300,'km'],
 'bmw-m':[10,1,6,'级'],ferrari:[100,1,42,'秒'],nvidia:[3840,320,1920,'px'],'together.ai':[32,1,8,'路'],
 aljazeera:[64,2,40,'px'],theverge:[64,2,46,'px'],wired:[28,1,18,'px'],
 bugatti:[100,5,60,'%'],lamborghini:[100,5,40,'%'],spacex:[120,1,30,'秒'],runwayml:[29,1,6,'秒'],
 airtable:[280,10,180,'px'],pinterest:[210,10,130,'px'],clay:[100,5,65,'%'],ibm:[5,1,3,'级'],sap:[5,1,2,'级'],
 '1win':[10,1,2,'分'],'nintendo-2001':[50,5,20,'分'],binance:[100,1,58,'点'],kraken:[30,1,8,'%'],
 coinbase:[30,1,7,'天'],posthog:[28,1,7,'天'],oura:[7,1,5,'天'],replicate:[4,1,2,'倍'],
 shopify:[50,1,8,'件'],starbucks:[4,1,2,'份'],nike:[4,1,1,'双'],mydealz:[8,1,2,'件'],
 clickhouse:[80,5,20,'次'],mongodb:[100,5,40,'条'],supabase:[4,1,2,'行'],sentry:[40,1,8,'次'],oracle:[80,5,20,'笔'],
 composio:[30,1,5,'条'],expo:[5,1,2,'个'],hashicorp:[20,1,3,'个'],minimax:[5,1,2,'份'],
 vercel:[10,1,3,'个'],voltagent:[6,1,2,'个'],zapier:[20,1,6,'条']
}
const [max,unit,start,suffix]=ranges[key]||[4,1,2,'行']
const txt={
 claude:'先梳理用户需求。制作三版原型。邀请团队评审。记录结论。',
 notion:'确认里程碑。整理灵感。完善组件。发布周报。',
 resend:'欢迎加入团队。完成个人设置。领取模板。查看日历。',
 sanity:'春季工作室开放。限额预约。现场提供材料。欢迎来访。',
 slack:'原型已更新，欢迎查看。',discord:'周末一起组队吗？',intercom:'已收到问题，正在核对。',superhuman:'整理下周发布计划',
 aljazeera:'城市如何重新连接河流与社区',theverge:'下一块屏幕，藏在哪里？',wired:'计算的下一站',
 raycast:'窗口',mintlify:'安装',cohere:'权限',jobright:'界面','x.ai':'模型'
}
const inputs={news:'编辑标题',chat:'输入内容',write:'编辑原稿',search:'查找关键词'}
const pictures=!!L.photo
const fmt=n=>Number(n.toFixed(2)).toLocaleString('zh-CN')
const amount=n=>key==='apple'?[128,256,512,1024][n-1]+' GB':key==='tesla'?(n+17)+' 英寸':kind==='audio'?n/10+suffix:n+suffix
const sampleRows={
 clickhouse:['直接访问','搜索引擎','活动邀请','合作站点'],oracle:['华东','西南','华北','海外'],
 sentry:['加载超时','资源缺失','格式不符','连接中断'],mongodb:['North','Lake','Spring','Hill'],supabase:['alpha','juniper','iris','sunny']
}
const actions={
 composio:['读取权限','映射字段','同步条目'],expo:['校验入口','打包资源','生成预览'],
 hashicorp:['读取状态','差异预览','沙盒确认'],minimax:['解析输入','排队处理','生成样本'],
 vercel:['检查版本','构建文件','预览就绪'],voltagent:['检索','归纳','校对'],zapier:['接收数据','整理字段','写入样表']
}
const usage={
 apple:'选择容量，比较同一机型不同版本的价格。',cal:'选择时区后，日历同步换算三个可用时间。',figma:'切换排列方向，拖动间距，观察选框尺寸。',spotify:'选择曲目并试听合成节拍。可以暂停、切歌或调整速度。',stripe:'改变金额和付款方式，核对本地试算的费用与合计。',tesla:'选择车款和轮毂，观察配置清单与模拟总价。',vercel:'切换分支和任务数量，运行一次隔离的构建预演。'
}
let demo, audioCtx, beats, clockTimer, historyRows=[],slot=0, stepNum=0
function clearPlayback(){
 clearInterval(beats);clearInterval(clockTimer);beats=null;clockTimer=null
 if(audioCtx){audioCtx.close().catch(()=>{});audioCtx=null}
}
function cleanupLab(){clearPlayback();demo?.destroy();demo=null;historyRows=[];slot=0;stepNum=0}
function metric(v,hint){return `<strong class="metric">${esc(v)}</strong><small>${esc(hint)}</small>`}
function bars(arr,labels){
 return arr.map((v,i)=>`<div class="barRow"><span>${esc(labels[i])}</span><i><b style="width:${v/Math.max(...arr,1)*100}%"></b></i><b>${fmt(v)}</b></div>`).join('')
}
function state(i,n,input,done=false){
 const opt=options[i], word=input.trim(), hi=Math.max(1,n), icon=['●','◆','▲'][i]
 let view='',result='',detail='',note=''
 if(kind==='config'||kind==='cart'){
  const [base,fee,feature]={
   apple:[[4999,5999,6999],500,'存储升级'],tesla:[[221000,259000,298000],3600,'轮毂选装'],
   hp:[[3599,5599,7599],0,'整机采购'],meta:[[1999,2599,3099],169,'配件'],
   playstation:[[3180,2780,4080],429,'手柄'],vodafone:[[79,129,199],15,'共享附加费'],
   starbucks:[[24,28,32],4,'浓缩加量'],nike:[[699,699,729],0,'试穿清单'],shopify:[[499,429,529],0,'库存货值'],
   mydealz:[[119,249,149],0,'满 300 减 50']
  }[key]
  let quantity=fee?1:hi,extra=fee*(hi-(key==='meta'||key==='playstation'?0:1)),discount=key==='mydealz'&&quantity*base[i]>=300?50:0
  const total=base[i]*quantity+extra-discount
  result=opt+' · '+amount(hi)+' · ¥'+fmt(total)
  view=metric('¥'+fmt(total),key==='vodafone'?'每月模拟费用':feature)+`<div class="priceLine"><b>${opt}</b><span>${quantity} × ¥${base[i]}</span></div><div class="priceLine"><span>${feature}</span><b>${discount?'− ¥'+discount:extra?'+ ¥'+extra:amount(hi)}</b></div>`
 }else if(kind==='canvas'){
  const columns={figma:[3,1,2],miro:[2,3,2],webflow:[4,2,1],lovable:[1,2,3],framer:[2,2,2]}[key][i]
  let gap=key==='framer'?14:hi
  const names={figma:['Shape','Text','Icon'],miro:['访谈','洞察','提议','原型','投票','计划'],webflow:['Hero','Content','Case','Links'],lovable:['Intro','Work','Contact'],framer:['01','02','03','04']}[key]
  result=opt+' · '+(key==='framer'?amount(hi):columns+' 列 / '+gap+'px')
  view=`<div class="canvasBox" style="grid-template-columns:repeat(${columns},minmax(0,1fr));gap:${gap}px">${names.map((label,j)=>`<span style="background:${['#ffd15e','#c5b5ff','#a4e6bd','#ff907a','#aacedf','#ffc7e9'][(j+i)%6]}">${label}</span>`).join('')}</div>`
  if(key==='webflow')view+='<code>grid-template-columns: repeat('+columns+', 1fr)</code>'
 }else if(kind==='pay'){
  const rate={stripe:[.015,.01,0],wise:[1.24,.806,1],mastercard:[.01,0,.02]}[key]
  let cost=rate?hi*rate[i]:0,limit=[2400,3000,4200][i]
  result=key==='wise'?'预计到账 '+fmt(cost):key==='stripe'||key==='mastercard'?'模拟合计 ¥'+fmt(hi+cost):key==='revolut'?'可用限额 ¥'+fmt(hi):'预算剩余 ¥'+fmt(limit-hi)
  view=`<div class="bankCard"><small>${opt}　 /　 SAMPLE</small>${metric(fmt(hi),result)}<span>••••　 0042</span></div>`
  detail=key==='wise'?'教学系数 '+rate[i]+' · 虚构货币':rate?'教学费率 '+fmt(100*rate[i])+'% · 费用 ¥'+fmt(cost):'参考预算 ¥'+fmt(limit)
 }else if(kind==='chart'||kind==='rings'){
  const arr=[74,57,88,70,92,63,81].map((v,j)=>Math.round((v+i*12+j*2)%63+32))
  if(key==='posthog'){
   const funnel=[128,71,32].map(v=>v*hi)
   result=opt+' · '+funnel[i]+' 人 · '+fmt(100*funnel[i]/funnel[0])+'%'
   view=bars(funnel,options)
  }else if(key==='oura'){
   const avg=Math.round(arr.slice(-hi).reduce((x,y)=>x+y,0)/hi)
   result=hi+' 天平均 '+avg+' 分'
   view=`<div class="ring" style="--fill:${avg}%"><b>${avg}</b></div>`
  }else{
   let data=Array.from({length:key==='coinbase'?hi:16},(_,x)=>Math.round(50+15*Math.sin(x*.9+i)+i*4+x*.85))
   let count=data.filter(v=>v>=hi).length
   result=key==='binance'?count+' 个点达到阈值':key==='kraken'?data.filter((v,t)=>t&&Math.abs(v/data[t-1]-1)*100>=hi).length+' 次波动提醒':hi+' 天 · '+fmt((data.at(-1)/data[0]-1)*100)+'%'
   const pts=data.map((v,j)=>[Math.round(400*j/Math.max(1,data.length-1)),190-v*1.8].join(',')).join(' ')
   view=metric(data.at(-1)+' pts',result)+`<svg viewBox="0 0 400 200"><path d="M0 50H400M0 100H400M0 150H400" stroke="currentColor" opacity=".15"/><polyline points="${pts}" fill="none" stroke="var(--a)" stroke-width="4"/>${key==='binance'?`<path d="M0 ${190-hi*1.8}h400" stroke="currentColor" stroke-dasharray="5 5"/>`:''}</svg>`
  }
 }else if(kind==='book'||kind==='drive'){
  if(key==='renault'){
   const dist=[360,260,310][i]
   result='途中补能 '+Math.max(0,Math.ceil(hi/dist)-1)+' 次'
   view=metric(hi+' km',result)+bars([dist,hi],['单程模拟续航','计划里程'])
  }else if(key==='uber'){
   result=opt+' · '+hi+' 人 · ¥'+(18+i*14+2*hi)
   view=metric('12 min',result)+'<div class="journey">●　市民广场 ──── ◆　艺术中心</div>'
   if(hi>[3,4,6][i])note='乘客数超过模拟座位数，请减少人数或换多人车型。'
  }else{
   const hours=[9,12,15].map(h=>h+(key==='cal'?[0,1,-8][i]:0))
   const m=hours[slot]*60+(key==='cal'?hi:30)
   result=opt+' · '+hours[slot]+':00 – '+Math.floor(m/60)+':'+String(m%60).padStart(2,'0')
   view=`<b>12 月 16 日　/　周三</b><div class="dateStrip">${[14,15,16,17,18].map(x=>`<span class="${x===16?'chosen':''}">${x}</span>`).join('')}</div>`+metric(hours[slot]+':00',key==='cal'?'冬季时区示例 · '+amount(hi):hi+' 人试驾')
   detail=hours.map((h,j)=>`<button data-slot="${j}" aria-pressed="${j===slot}">${h}:00</button>`).join(' ')
  }
 }else if(kind==='paint'||kind==='tune'||kind==='camera'){
  if(kind==='paint'){
   let color=(key==='bugatti'?['#155d98','#a2abb6','#111827']:['#17171a','#d09a38','#687687'])[i]
   result=opt+' · '+L.control+' '+amount(hi)
   view=`<div class="leather" style="background-color:${color};--shine:${hi/100}"></div>`
  }else if(key==='ferrari'){
   const times=[32,41,16];times[i]=hi
   result='模拟圈速 '+times.reduce((a,b)=>a+b,0)+' 秒'
   view=bars(times,options)
  }else if(key==='dji'){
   const cnt=Math.floor(hi*60/[2,5,10][i])
   result=cnt+' 张 · 24 fps 合成 '+fmt(cnt/24)+' 秒'
   view=metric(cnt+' 帧',result)
  }else if(key==='replicate'){
   const w=Math.round(640*[hi,1,1/hi][i]),h=Math.round(480*[hi,1/hi,1/hi][i])
   result=w+' × '+h+' px'
   view=`<div class="resizer" style="aspect-ratio:${w}/${h};width:${Math.min(100,w/8)}%">${result}</div>`
  }else{
   const figures=key==='nvidia'?[38,56,89].map(v=>Math.round(v*1920/hi)):key==='together.ai'?[40,27,13].map(v=>Math.round(v*Math.sqrt(hi))):[25,48,62].map(v=>v+3*hi)
   result=figures[i]+(key==='nvidia'?' fps':key==='together.ai'?' tokens/s':' / 100')+' · '+opt
   view=metric(result,'模拟指标')+bars(figures,options)
  }
 }else if(kind==='timeline'||kind==='audio'){
  let wide=key==='runwayml'?[2.35,1,.56][i]:2
  let offset=key==='spacex'?i*180+hi:hi
  result=kind==='audio'?opt+' · '+amount(hi)+' · '+[96,120,144].map(b=>Math.round(b*hi/10))[i]+' BPM':key==='spacex'?opt+' · T + '+offset+' s':'入点 '+hi+'s · 片长 '+(30-hi)+'s'
  view=kind==='audio'?`<div class="sound">${Array.from({length:45},(_,j)=>`<i style="height:${15+72*Math.abs(Math.sin((j+1)*(i+1)*.83)*Math.cos(j*.27))}%"></i>`).join('')}</div>`:`<div class="shot" style="aspect-ratio:${wide};background-image:url(${L.photo||''})"></div>`
  view+=`<progress id="playhead" max="100" value="${kind==='audio'?0:100*hi/max}"></progress><small>${result}</small>`
 }else if(kind==='query'){
  let rows=sampleRows[key].map((x,j)=>[x,[18,82,42,7][(j+i)%4]+i*3])
  rows=key==='supabase'?rows.slice(0,hi):rows.filter(r=>r[1]>=hi)
  let val=rows.reduce((a,r)=>a+r[1],0)
  result=opt+' · '+rows.length+' 行 · 合计 '+val
  const query={clickhouse:'GROUP BY '+opt+' HAVING count ≥ '+hi,mongodb:'{ count: { $gte: '+hi+' } }',sentry:'events ≥ '+hi+' · group by issue',oracle:'SUM(orders) · '+opt,supabase:'SELECT * FROM '+opt+' LIMIT '+hi}
  view=`<code>${query[key]}</code>`+bars(rows.map(r=>r[1]),rows.map(r=>r[0]))
  if(!rows.length)note='没有匹配的记录，请降低阈值。'
 }else if(kind==='pipe'){
  let sequence=[...actions[key]]
  if(key==='voltagent')sequence=[...sequence.slice(i),...sequence.slice(0,i)]
  if(key==='zapier')sequence[0]=opt
  result=opt+' · '+hi+suffix+' · '+(done?sequence[2]:'等待执行')
  view=sequence.map((x,j)=>`<div class="node"><b>${done?'✓':'0'+(j+1)}</b> ${x}<small>${done?hi+suffix:'待处理'}</small></div>`).join('')
  detail=key==='composio'?'授权范围仅限本地示例数据':key==='hashicorp'?'计划新增 '+hi+' 个模拟节点':'所有步骤均在本机模拟'
 }else if(kind==='board'||kind==='score'){
  if(kind==='score'){
   const score=key==='1win'?[[2,1],[82,76],[4,5]][i]:[12+i*3,17-i]
   if(key!=='1win'&&done)score[0]+=5
   view=metric(score.join('　:　'),key==='1win'?'主场　/　客场':'玩家 A　/　玩家 B')+bars(score,['A','B'])
   result=key==='1win'?(Math.abs(score[0]-score[1])>=hi?'已到达提醒分差':'未达到提醒分差'):(score[0]>=hi?'达成目标':'距离目标 '+(hi-score[0])+' 分')
  }else{
   let target={airtable:'进行中',clay:'已补全',pinterest:'已存入',ibm:'技术支持组',sap:'待审批'}[key]
   result=(done?target:'待处理')+' · '+opt+' · '+amount(hi)
   if(key==='clay'&&hi>85)note='模拟匹配度为 85%，请降低匹配阈值。'
   view=`<div class="board">${[done?0:1,done?1:0].map((on,j)=>`<div><small>${j?target:'待处理'}</small>${on?`<div class="ticket" style="max-width:${['airtable','pinterest'].includes(key)?hi+'px':'100%'}">${opt}<br>${key==='clay'&&done?'客户档案 · 上海 · 设计团队':amount(hi)}</div>`:''}</div>`).join('')}</div>`
  }
 }else if(kind==='code'){
  const cmd={cursor:['const rate = 2;','const total = price * 2;','return price * 2;'],ollama:['small','general','vision'],'opencode.ai':['updateTitle()','renderCard()','checkTitle()'],warp:['ls','status','history'],'mistral.ai':['message','code','json']}[key][i]
  const lines={cursor:['function quote(price) {',' '.repeat(hi)+(done?'+ ':'− ')+(done?cmd:'let cost = price * 2;'),'}'],
   ollama:['$ ollama run '+cmd,'/set parameter num_ctx '+hi,'› 本地示意 · 未执行命令'],
   'opencode.ai':[...Array.from({length:hi},(_,j)=>'  '+(j+1)+'  // '+opt),'- '+cmd,'+ await '+cmd],
   warp:['$ '+cmd,...Array.from({length:hi},(_,j)=>['project / workspace','stage / '+(j+1),'revision '+(j+1)][i])],
   'mistral.ai':['{','  "format": "'+cmd+'",','  "lines": '+hi,'}']}[key]
  view='<pre>'+esc(lines.join('\n'))+'</pre>'
  result=opt+' · '+amount(hi)+' · '+(done?'已生成预览':'本地草稿')
 }else if(kind==='news'){
  result=opt+' · '+word
  view=`<small>${opt}　/　FEATURE　 01</small><h3 class="headline" style="font-size:${hi}px">${esc(word)}</h3><div class="columnText">城市的节奏如何改变？从一段街道出发，观察建筑、技术与人的日常关系。</div>`
 }else if(kind==='chat'){
  const from={slack:'项目讨论',discord:'频道消息',intercom:'客户咨询',superhuman:'邮件提醒'}[key]
  result=opt+' · '+amount(hi)+' · '+(done?word:'待确认')
  view='<b># '+opt+'</b><p class="bubble">'+from+'　 ·　'+L.control+' '+amount(hi)+'</p>'+historyRows.slice(-hi).map(v=>'<p class="bubble">'+esc(v)+'</p>').join('')+'<p class="bubble own">'+esc(word)+'</p>'
 }else if(kind==='search'){
  const sources={raycast:['应用窗口','窗口地址片段','窗口平铺'],mintlify:['安装命令','安装配置','安装示例'],cohere:['权限说明','权限案例','权限模型'],jobright:['界面研究','界面原型','界面实现'],'x.ai':['模型推理','模型语言','模型视觉']}[key]
  const nHits=['raycast','mintlify'].includes(key)?hi:3
  let hits=sources.map((s,j)=>[s,96-Math.abs(i-j)*18]).filter(([s,p])=>(s+opt).includes(word)&&(nHits===hi&&['raycast','mintlify'].includes(key)||p>=hi)).sort((a,b)=>b[1]-a[1]).slice(0,nHits)
  if(!hits.length)note='没有命中，恢复示例关键词或降低门槛。'
  view='<code>⌕　'+esc(word)+'</code>'+hits.map(([s,p])=>`<div class="priceLine">${s}<b>${p}%</b></div>`).join('')
  result=opt+' · '+hits.length+' 条 · '+(hits[0]?.[0]||'无匹配')
 }else{
  let parts=word.split(/[。！；\n]+/).filter(Boolean).slice(0,hi)
  const prefix=key==='notion'?['☐ ','# ','❯ '][i]:key==='claude'?['','• ',''][i]:''
  const text=parts.map(x=>prefix+x).join(key==='claude'&&i===2?'，':'\n')
  result=opt+' · '+parts.length+' 段 · '+(done?'已生成':'预览')
  view=`<div class="sheet"><small>${key==='resend'?'Subject / ':''}${opt}</small><h3>${esc(parts[0]||'…')}</h3><div style="white-space:pre-line">${esc(text)}</div></div>`
 }
 if(inputs[kind]&&!word)note='请先填写'+inputs[kind]+'。'
 if(!n)note=L.control+'必须大于零，请恢复有效值。'
 return {view,detail,result,note}
}
function home(){
 return `<div class="hero @@LAYOUT@@ family-${L.style} ${pictures?'withPic':''}"><div class="intro">
 <div class="edition"><b>${esc(d.label)}</b><span>DESIGN SYSTEM　/　${d.issue}</span></div>
 <h1>${esc(profile().styleName)}</h1><p>${L.guide}</p>
 <div class="tags">${profile().tags.slice(0,3).map(t=>'<span>'+esc(t)+'</span>').join('')}</div>
 <div class="row"><button class="cta" onclick="go(3)">${L.title}　↗</button><button class="plain" onclick="go(1)">设计参数 →</button><button class="plain" onclick="go(2)">阅读规范</button></div></div>
 <div class="exhibit" role="button" tabindex="0" aria-label="体验${L.title}" onclick="go(3)" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();go(3)}">${face()}</div><button type="button" id="sceneSwitch">暂停 · ${sceneName}</button></div>
 <div class="introLine"><div><small>适用场景</small><b>${d.good}</b></div><div><small>不适用</small><b>${d.bad}</b></div><div><small>阅读与检索</small>${chooser()}</div></div>
 ${quickLook()}${credit()}`
}
function credit(){
 return L.credit?`<details class="credits"><summary>摄影来源与许可 · ${esc(L.credit.author)}</summary><p>${esc(L.credit.title)}　 /　 ${esc(L.credit.author)}　 /　 Wikimedia Commons</p><p>${esc(L.credit.url)}</p><p>${esc(L.credit.license)}　 ${esc(L.credit.terms)}</p><p>使用原始预览图，页面按容器裁切显示。封面中的图片部分沿用原许可。</p></details>`:''
}
function examples(){
 historyRows=[];slot=0
 return `<div class="experience"><div class="between"><small>${esc(d.label)}　/　相关实例 · 离线教学</small><button id="labReset">重置实例</button></div>
 <h1>${L.title}</h1><p>${usage[key]||('切换'+L.pick+'并调节'+L.control+'，观察结果，再点击“'+L.run+'”。')} 仅使用模拟数据，无外部操作。</p>
 <div id="workBench"><div class="monitor">${pictures?`<img class="workPhoto" src="${L.photo}" alt="场景参考">`:''}<div id="live"></div></div>
 <div class="controls"><h3>${L.pick}</h3><div id="choices" class="row">${options.map((x,i)=>`<button aria-pressed="${!i}" data-index="${i}">${x}</button>`).join('')}</div>
 ${inputs[kind]?`<label>${inputs[kind]}<textarea maxlength="200" id="userText">${esc(txt[key]||'')}</textarea></label>`:''}
 <label class="between">${L.control}<output id="unit"></output><input type="range" min="0" max="${max}" step="${unit}" id="level" value="${start}"></label>
 <div id="other"></div><div class="row"><button id="runLab" class="cta">${L.run}</button><button id="undoLab">撤回上一步</button>${kind==='audio'||kind==='timeline'?'<button id="stopLab">暂停播放</button>':''}</div>
 <div role="status" id="answer"></div><button id="recover" hidden>恢复有效值</button>
 <div id="activity"></div></div></div>
 <div class="row"><button id="replayLab">自动演示</button><button class="plain" onclick="go(1,7)">查看组件 ↗</button><button class="plain" onclick="go(1,1)">查看配色 ↗</button></div>
 <details><summary>实现说明与异常恢复</summary>${L.guide} 控件只更新当前页面。把“${L.control}”拖至 0 可触发异常，再恢复有效值，已选的${L.pick}会保留。使用右下角面板单步或重播。${kind==='audio'?'音频为浏览器现场合成的短音，不含录音或人声。':''}</details>${credit()}</div>`
}
function startLab(){
 let selected=0, previous=[],savedLevel=start
 const el=$('#level'), edit=$('#userText'),opts=all('#choices button')
 const mark=()=>({selected,level:el.value,word:edit?.value,slot,rows:[...historyRows]})
 function show(commit=false){
  if(!commit)clearPlayback()
  opts.forEach((b,j)=>b.setAttribute('aria-pressed',j===selected))
  const n=+el.value,s=state(selected,n,edit?.value||'',commit)
  $('#unit').textContent=n?amount(n):'0'
  $('#live').innerHTML=s.view
  $('#other').innerHTML=s.detail
  $('#recover').hidden=!s.note
  $('#runLab').disabled=!!s.note
  $('#undoLab').disabled=!previous.length
  $('#answer').dataset.state=s.note?'invalid':commit?'done':'ready'
  $('#answer').textContent=s.note||(commit?'已完成 · ':'预览 · ')+s.result
  $('#activity').innerHTML=historyRows.slice(-3).map((x,j)=>'<div class="logItem">✓　'+esc(x)+'</div>').join('')
  if(!s.note)savedLevel=n
  if(commit&&!s.note){
   if(key==='framer'&&!reduce.matches)$('#live .canvasBox').animate([{opacity:0,transform:['none','translateY(60px)','scale(.65)'][selected]},{opacity:1,transform:'none'}],{duration:n,fill:'both'})
   if(kind==='audio'||kind==='timeline')playClip(selected,n)
  }
  return s
 }
 function zero(){
  clearPlayback();selected=0;el.value=start;slot=0;previous=[];historyRows=[]
  if(edit)edit.value=txt[key]||''
  show()
 }
 opts.forEach((b,j)=>b.onclick=()=>{selected=j;show()})
 el.oninput=()=>show()
 if(edit)edit.oninput=()=>show()
 $('#other').onclick=e=>{if(e.target.hasAttribute('data-slot')){slot=+e.target.dataset.slot;show()}}
 $('#recover').onclick=()=>{el.value=savedLevel;if(edit&&(!edit.value.trim()||kind==='search'))edit.value=txt[key];show()}
 $('#runLab').onclick=()=>{
  const prior=mark(),s=show(true);if(s.note)return
  previous.push(prior);historyRows.push(s.result)
  $('#undoLab').disabled=false
  $('#activity').insertAdjacentHTML('beforeend','<div class="logItem">✓　'+esc(s.result)+'</div>')
 }
 $('#undoLab').onclick=()=>{
  const a=previous.pop();if(!a)return
  selected=a.selected;el.value=a.level;slot=a.slot;historyRows=a.rows;if(edit)edit.value=a.word
  show()
 }
 if($('#stopLab'))$('#stopLab').onclick=()=>{clearPlayback();$('#answer').textContent='已暂停 · '+options[selected]}
 $('#labReset').onclick=()=>demo.reset()
 $('#replayLab').onclick=()=>demo.replay()
 show()
 const steps=[
  {sel:'#choices button:nth-child(2)',tip:'切换'+L.pick+'为'+options[1]},
  {sel:'#level',value:0,tip:'试试无效的'+L.control},
  {sel:'#recover',tip:'恢复有效输入并保留当前选择'},
  {sel:'#level',value:Math.min(start+unit,max),tip:'调整'+L.control},
  {sel:'#runLab',tip:L.run}]
 demo=window.DesignForgeDemo.mount({root:$('.experience'),getActivePageKey:()=>key,pageLabels:{[key]:d.label},scenarios:{[key]:[{name:L.title,steps}]},defaultMode:'single',autoPlay:false,stepIntervalMs:2350,onReset:zero})
}
function playClip(i,n){
 clearPlayback();let t=0
 if(kind==='audio'&&navigator.userActivation?.isActive&&window.AudioContext){
  audioCtx=new AudioContext()
  const notes=[[220,330,392,440,392,330],[294,370,440,554,494,370],[165,247,330,392,330,247]][i]
  let pos=0
  const beat=()=>{
   if(!audioCtx)return
   const o=audioCtx.createOscillator(), g=audioCtx.createGain(),now=audioCtx.currentTime
   o.type=key==='spotify'?'triangle':'sine';o.frequency.value=notes[pos++%notes.length]
   g.gain.setValueAtTime(.035,now);g.gain.exponentialRampToValueAtTime(.0001,now+.2)
   o.connect(g);g.connect(audioCtx.destination);o.start();o.stop(now+.21)
  }
  beat();beats=setInterval(beat,60000/([96,120,144][i]*n/10))
 }
 const duration=kind==='audio'?8000/(n/10):key==='runwayml'?(30-n)*1000:8000
 clockTimer=setInterval(()=>{t+=100;const bar=$('#playhead');if(!bar||document.hidden)return clearPlayback();bar.value=100*t/duration;if(t>=duration)clearPlayback()},100)
}
