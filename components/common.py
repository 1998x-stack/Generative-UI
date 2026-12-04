from html import escape
from decimal import Decimal

def e(v): return escape(str(v), quote=True)
def f(v): return format(v, '.6g') if isinstance(v,(float,int)) else str(v)
def h(s): return f'<h2>{e(s["title"])}</h2>' if s.get('title') else ''
def table(cols,rows):
    return '<div class="table-wrap" tabindex="0" role="region" aria-label="Data table"><table><thead><tr>'+''.join(f'<th scope="col">{e(x)}</th>' for x in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{e(x)}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def section(s,content,cls='section'): return f'<section class="{cls}">{h(s)}'+(f'<p class="insight">{e(s["insight"])}</p>' if s.get("insight") else "")+content+"</section>"
