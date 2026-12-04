from components.common import e,h,table,section

def render(s,i,lang):
    t=s['type']
    if t=='checkpoint':
        label='查看解析' if lang=='zh-CN' else 'Reveal explanation'
        return section(s,f'<p class="question">{e(s["question"])}</p><details class="checkpoint"><summary>{label}</summary><p>{e(s["answer"])}</p></details>','section checkpoint-section')
    if t=='text': return section(s,f'<p>{e(s["body"])}</p>')
    if t=='note': return section(s,f'<p>{e(s["body"])}</p>','note')
    if t=='metrics': return '<section class="metrics" aria-label="' + ('核心指标' if lang=='zh-CN' else 'Key metrics') + '">'+''.join(f'<div class="metric"><small>{e(x["label"])}</small><strong>{e(x["value"])}</strong><span>{e(x.get("detail",""))}</span></div>' for x in s['items'])+'</section>'
    if t=='steps': return section(s,'<ol class="steps">'+''.join(f'<li><span class="number" aria-hidden="true">{j+1}</span><div><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p></div></li>' for j,x in enumerate(s['items']))+'</ol>')
    if t=='comparison': return section(s,'<div class="split">'+''.join(f'<div><h3>{e(x["title"])}</h3><p>{e(x["body"])}</p></div>' for x in s['items'])+'</div>')
    if t=='table': return section(s,table(s['columns'],s['rows'])+ (f'<p class="subtle">{e(s["caption"])}</p>' if s.get('caption') else ''))
    if t=='sources': return '<section><h2>'+('来源与说明' if lang=='zh-CN' else 'Sources & notes')+'</h2><ul class="source-list">'+''.join(f'<li>{e(x["label"])}'+(f' — {e(x["detail"])}' if x.get('detail') else '')+'</li>' for x in s['items'])+'</ul></section>'
    raise ValueError(t)
