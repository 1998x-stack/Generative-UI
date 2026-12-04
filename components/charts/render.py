from components.common import e,f,section,table
import math

def render(s,i,lang):
    labels=s['labels']; series=s['series']; n=len(labels); vals=[v for a in series for v in a['values']]; bar=s['kind']=='bar'
    lo=min(0,min(vals)) if bar else min(vals); hi=max(0,max(vals)) if bar else max(vals)
    if hi==lo: lo,hi=(min(0,lo-1),max(0,hi+1))
    raw=(hi-lo)/4; mag=10**math.floor(math.log10(raw)); step=next(k*mag for k in (1,2,2.5,5,10) if k*mag>=raw)
    lo=math.floor(lo/step)*step;hi=math.ceil(hi/step)*step
    colors=['var(--accent)','var(--blue)','var(--orange)']; dash=['','6 4','2 4']
    def svg(w,uid):
        height=260 if w>400 else 280; left=64; right=w-18; top=28; bottom=height-42; width=right-left
        y=lambda v:bottom-(v-lo)/(hi-lo)*(bottom-top)
        linear=s.get('xScale')=='linear'; xs=[float(z) for z in labels] if linear else list(range(n))
        x=lambda j:left+width*(j+.5)/n if bar else left+width*((xs[j]-xs[0])/(xs[-1]-xs[0]))
        a=[f'<svg class="figure" viewBox="0 0 {w} {height}" role="img" aria-labelledby="{uid}-title {uid}-desc"><title id="{uid}-title">{e(s["title"])}</title><desc id="{uid}-desc">{e(s["caption"])}</desc>']
        for k in range(round((hi-lo)/step)+1):
            v=lo+k*step; yy=y(v);a.append(f'<path d="M{left} {yy:.2f}H{right}" class="gridline"/><text x="{left-8}" y="{yy+4:.2f}" text-anchor="end">{e(f(v))}</text>')
        if lo<=0<=hi:a.append(f'<path d="M{left} {y(0):.2f}H{right}" class="axis"/>')
        last_tick=-1e9
        for j,label in enumerate(labels):
            # short tick labels; complete strings are in the accessible data table
            stride=max(1,math.ceil(n/(5 if w<400 else 8)))
            if j%stride==0 or j==n-1 and (j-(j//stride)*stride)>1:
                limit=max(4,min(18,int(width/n/9)-1)); label=label if len(label)<=limit else label[:limit-1]+'…'; xx=x(j); anchor='start' if not bar and j==0 else 'end' if not bar and j==n-1 else 'middle'; 
                if linear and (xx-last_tick<34 or (j<n-1 and x(n-1)-xx<34)):continue
                a.append(f'<text x="{xx:.2f}" y="{bottom+22}" text-anchor="{anchor}">{e(label)}</text>');last_tick=xx
        for k,z in enumerate(series):
            if bar:
                bw=width/n*.72/len(series)
                for j,v in enumerate(z['values']):
                    fill="var(--quiet-fill)" if len(series)==1 and "focus" in s and j!=s["focus"] else colors[k]; xx=x(j)+(k-(len(series)-1)/2)*bw-bw/2; yy=min(y(0),y(v)); hh=abs(y(v)-y(0)); a.append(f'<rect x="{xx:.2f}" y="{yy:.2f}" width="{max(1,bw-2):.2f}" height="{hh:.2f}" fill="{fill}" opacity="{1-k*.1}"><title>{e(labels[j])} · {e(z["name"])}: {e(f(v))} {e(s["unit"])}</title></rect>')
            else:
                path=' '.join(f'{"M" if j==0 else "L"}{x(j):.2f} {y(v):.2f}' for j,v in enumerate(z['values']));a.append(f'<path d="{path}" fill="none" stroke="{colors[k]}" stroke-width="2.4" stroke-dasharray="{dash[k]}" stroke-linejoin="round"/>')
                for j,v in enumerate(z['values']):a.append(f'<circle cx="{x(j):.2f}" cy="{y(v):.2f}" r="3" fill="{colors[k]}"><title>{e(labels[j])}: {e(f(v))}</title></circle>')
        # Direct value labels only for sparse single-series charts; reserve space and avoid collisions.
        if len(series)==1 and n<=5 and not linear:
            for j,v in enumerate(series[0]['values']):
                xx=x(j); yy=y(v); anchor='middle' if bar else ('start' if j==0 else 'end' if j==n-1 else 'middle');
                a.append(f'<text class="bar-label" x="{xx:.2f}" y="{yy-8 if yy>18 else yy+17:.2f}" text-anchor="{anchor}">{e(f(v))}</text>')
        if 'focus' in s and not bar:
            j=s['focus'];a.append(f'<circle cx="{x(j):.2f}" cy="{y(series[0]["values"][j]):.2f}" r="6" fill="none" stroke="var(--accent)" stroke-width="2"/>')
        return ''.join(a)+'</svg>' 
    legend='<div class="legend">'+''.join(f'<span><i class="{["","blue dashed","orange dotted"][k] if not bar else ["","blue","orange"][k]}"></i>{e(z["name"])}</span>' for k,z in enumerate(series))+'</div>'
    cols=[('类别' if lang=='zh-CN' else 'Category')]+[f'{z["name"]} ({s["unit"]})' for z in series]; rows=[[x]+[f(z['values'][j]) for z in series] for j,x in enumerate(labels)]
    key=(f'<p class="subtle">{e(s["unit"])}</p>'+legend) if len(series)>1 else f'<p class="chart-key">{e(series[0]["name"])} · {e(s["unit"])}</p>'
    body=f'<figure>{key}<div class="chart-viewport"><div class="chart-wide">{svg(650,f"ch{i}w")}</div><div class="chart-mobile">{svg(320,f"ch{i}m")}</div></div><figcaption>{e(s["caption"])}</figcaption></figure><details><summary>{"查看原始数据" if lang=="zh-CN" else "View underlying data"}</summary>{table(cols,rows)}</details>'
    return section(s,body,'panel')
