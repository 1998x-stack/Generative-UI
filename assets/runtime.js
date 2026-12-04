'use strict';
for (const root of document.querySelectorAll('[data-quadratic]')) {
  const q=s=>root.querySelector(s), controls=[...root.querySelectorAll('[data-coeff]')];
  const defaults=controls.map(el=>el.value), NS='http://www.w3.org/2000/svg';
  const tidy=n=>Number(n.toFixed(2)).toString();
  function update(){
    const [a,b,c]=controls.map(el=>Number(el.value)); const vx=-b/(2*a), vy=c-b*b/(4*a), delta=b*b-4*a*c;
    const rootSpan=delta>=0?Math.sqrt(delta)/(2*a):0;
    const xmin=Math.min(-5,vx-2,vx-rootSpan-.6),xmax=Math.max(5,vx+2,vx+rootSpan+.6),span=xmax-xmin;
    const fn=x=>a*x*x+b*x+c;
    const ymin=Math.min(-1,vy)-1,ymax=Math.max(1,fn(xmin),fn(xmax))+1;
    const X=x=>40+(x-xmin)/span*302,Y=y=>242-(y-ymin)/(ymax-ymin)*222;
    const grid=q('[data-grid]');grid.replaceChildren();
    function el(tag,attrs,text){const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;grid.append(n);}
    for(let j=0;j<=5;j++){const x=xmin+j*span/5,y=ymin+j*(ymax-ymin)/5;el('path',{d:`M${X(x)} 20V242`,class:'gridline'});el('path',{d:`M40 ${Y(y)}H342`,class:'gridline'});el('text',{x:X(x),y:258,'text-anchor':'middle','font-size':10},tidy(x));el('text',{x:35,y:Y(y)+4,'text-anchor':'end','font-size':10},tidy(y));}
    el('path',{d:`M40 ${Y(0)}H342 M${X(0)} 20V242`,class:'axis'});
    q('[data-curve]').setAttribute('d',Array.from({length:201},(_,i)=>{const x=xmin+span*i/200;return `${i?'L':'M'}${X(x).toFixed(2)} ${Y(fn(x)).toFixed(2)}`}).join(' '));
    q('[data-symmetry]').setAttribute('d',`M${X(vx)} 20V242`);q('[data-vertex]').setAttribute('cx',X(vx));q('[data-vertex]').setAttribute('cy',Y(vy));
    const rootGroup=q('[data-root-markers]');rootGroup.replaceChildren();
    if(delta>=0){const roots=delta===0?[vx]:[(-b-Math.sqrt(delta))/(2*a),(-b+Math.sqrt(delta))/(2*a)];for(const r of roots){const mark=document.createElementNS(NS,'circle');mark.setAttribute('cx',X(r));mark.setAttribute('cy',Y(0));mark.setAttribute('r','4');mark.setAttribute('class','root-marker');rootGroup.append(mark);}}
    q('[data-equation]').textContent=`y = ${a===1?'':a}x²${b===0?'':(b<0?' − ':' + ')+(Math.abs(b)===1?'':Math.abs(b))+'x'}${c===0?'':(c<0?' − ':' + ')+Math.abs(c)}`;
    q('[data-vertex-text]').textContent=`(${tidy(vx)}, ${tidy(vy)})`;q('[data-discriminant]').textContent=tidy(delta);q('[data-roots]').textContent=delta>1e-9?'2':delta< -1e-9?'0':'1';
    controls.forEach(el=>{q(`[data-value="${el.dataset.coeff}"]`).textContent=el.value;});
  }
  controls.forEach(el=>el.addEventListener('input',update));q('[data-reset]').addEventListener('click',()=>{controls.forEach((el,i)=>el.value=defaults[i]);update();});update();
}
