() => {
 const visible=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility==='visible'&&s.opacity!=='0'&&!e.closest('[aria-hidden="true"]')};
 const findings=[],figures=[];const add=(code,where,detail)=>findings.push({code,where,detail});const round=n=>Math.round(n*100)/100;
 for(const [i,svg] of [...document.querySelectorAll('svg.figure')].filter(visible).entries()){
   const where=svg.getAttribute('aria-labelledby')||`svg-${i}`,sr=svg.getBoundingClientRect(),labels=[];
   for(const el of [...svg.querySelectorAll('text')].filter(visible)){
     const m=el.getScreenCTM();if(!m)continue;const r=el.getBoundingClientRect(),font=round(parseFloat(getComputedStyle(el).fontSize)*Math.hypot(m.c,m.d));
     if(el.textContent.trim()&&Number.isFinite(font))labels.push({r,font,text:el.textContent.trim().slice(0,100)});
   }
   const small=labels.filter(t=>t.font<11);if(small.length)add('SVG_SMALL',where,{count:small.length,minPx:Math.min(...small.map(t=>t.font)),sample:small.slice(0,4).map(t=>t.text)});
   const outside=labels.filter(({r})=>r.left<sr.left-2||r.right>sr.right+2||r.top<sr.top-2||r.bottom>sr.bottom+2);
   if(outside.length)add('SVG_OUTSIDE',where,{count:outside.length,sample:outside.slice(0,4).map(t=>t.text)});
   let collisions=[];for(let a=0;a<labels.length;a++)for(let b=a+1;b<labels.length;b++){
     const p=labels[a],q=labels[b],w=Math.min(p.r.right,q.r.right)-Math.max(p.r.left,q.r.left),h=Math.min(p.r.bottom,q.r.bottom)-Math.max(p.r.top,q.r.top);
     if(w>2&&h>2&&w*h>0.15*Math.min(p.r.width*p.r.height,q.r.width*q.r.height))collisions.push([p.text,q.text]);
   }
   if(collisions.length)add('SVG_OVERLAP',where,{count:collisions.length,sample:collisions.slice(0,4)});
   figures.push({where,width:round(sr.width),labels:labels.length,minLabelPx:labels.length?Math.min(...labels.map(t=>t.font)):null});
 }
 for(const [i,e] of [...document.querySelectorAll('main p,main li,main h1,main h2,main h3,main label')].filter(visible).entries()){
   const px=parseFloat(getComputedStyle(e).fontSize);if(px<12&&!e.classList.contains('sr-only'))add('HTML_SMALL',`text-${i}`,{px,text:e.textContent.trim().slice(0,80)});
 }
 return {version:1,findings,figures,headingPx:parseFloat(getComputedStyle(document.querySelector('h1')).fontSize),bodyPx:parseFloat(getComputedStyle(document.body).fontSize)};
}
