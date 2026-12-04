from components.common import e,section

def render(s,i,lang):
    layers=s['layers']; W=600; H=len(layers)*100+20; nodes={}; out=[]; uid=f'dg{i}'
    for row,layer in enumerate(layers):
        for col,n in enumerate(layer):
            cx=W*(col+1)/(len(layer)+1); y=15+row*100; nodes[n['id']]=(cx,y,row); out.append((n,cx,y))
    a=[f'<svg class="figure" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{uid}t {uid}d"><title id="{uid}t">{e(s["title"])}</title><desc id="{uid}d">{e(s["caption"])}</desc><defs><marker id="{uid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="var(--muted)"/></marker><marker id="{uid}b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="var(--orange)"/></marker></defs>']
    for z in s['edges']:
        x,y,r=nodes[z['from']]; X,Y,R=nodes[z['to']]; fb=z.get('feedback',False)
        if fb:
            # Outer lane, away from node boxes; diagram supports one backward edge by validator.
            d=f'M{x+88} {y+32} H590 V{Y+32} H{X+88}'
        else:
            mid=(y+64+Y)/2; d=f'M{x} {y+64} V{mid} H{X} V{Y}'
        a.append(f'<path d="{d}" class="edge {"edge-feedback" if fb else ""}" marker-end="url(#{uid}{"b" if fb else "a"})"/>')
    for n,x,y in out:
        a.append(f'<rect x="{x-88}" y="{y}" width="176" height="64" rx="8" class="{"node-emphasis" if y==15 else "node"}"/><text x="{x}" y="{y+25 if n.get("detail") else y+37}" text-anchor="middle" class="node-text" style="font-size:15px">{e(n["label"])}</text>')
        if n.get('detail'):a.append(f'<text x="{x}" y="{y+46}" text-anchor="middle" style="font-size:12px">{e(n["detail"])}</text>')
    lookup={n['id']:n['label'] for layer in layers for n in layer}; connections=''.join(f'<li>{e(lookup[z["from"]])} → {e(lookup[z["to"]])}{("（反馈）" if lang=="zh-CN" else " (feedback)") if z.get("feedback") else ""}</li>' for z in s['edges'])
    mobile='<div class="diagram-mobile">'+''.join('<div class="diagram-layer">'+''.join(f'<div><strong>{e(n["label"])}</strong><small>{e(n.get("detail",""))}</small></div>' for n in layer)+'</div>' for layer in layers)+'</div>'
    feedback=''.join(f'<p class="diagram-feedback">{"反馈：" if lang=="zh-CN" else "Feedback: "}{e(lookup[z["from"]])} ↩ {e(lookup[z["to"]])}</p>' for z in s['edges'] if z.get('feedback'))
    mobile=mobile[:-6]+feedback+f'<p class="subtle">{"分层概览；具体连接如下。" if lang=="zh-CN" else "Layer overview; exact connections below."}</p><ul class="subtle">{connections}</ul></div>'
    body='<div class="chart-viewport"><div class="diagram-wide">'+''.join(a)+'</svg></div>'+mobile+'</div>'+f'<p class="subtle">{e(s["caption"])}</p><details><summary>{"查看连接关系" if lang=="zh-CN" else "View connections"}</summary><ul>{connections}</ul></details>'
    return section(s,body,'panel')
