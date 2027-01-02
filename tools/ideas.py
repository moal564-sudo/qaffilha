import json,os,html
from playwright.sync_api import sync_playwright
# the draft of ideas and what is left, as a PDF: reads ideas.json here, writes the PDF here
d=json.load(open('ideas.json'));e=html.escape;G=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public'));name=d['file']
C={'sapphire':('#2c6378','#f3efe9'),'fern':('#50654c','#f3ece1'),'copper':('#9f4209','#e0e7e6'),'burgundy':('#5d022b','#fef0f0'),'pine':('#0e4027','#f7f1e5'),'wine':('#65444e','#efdfcd')}
F=''.join(f"@font-face{{font-family:{n};src:url(file://{G}/fonts/{f}-{s}.woff2);font-weight:{w};unicode-range:{u}}}" for n,f,w in(('Cairo','cairo','200 1000'),('Readex','readex','160 700')) for s,u in(('arabic','U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-200B,U+2010-206F')))
CSS=F+'''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font:400 16px/1.75 Readex;color:#072014;background:#f7f1e5;direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{background:#0e4027;color:#f7f1e5;padding:28px 46px 26px;display:flex;justify-content:space-between;align-items:center;border-radius:0 0 34px 34px}header img{width:84px;height:84px;border-radius:24px}h1{font:900 40px/1.3 Cairo}header p{font:500 17px/1.6 Readex}
main{padding:0 46px 20px}h2{font:900 23px/1.4 Cairo;margin:20px 0 10px;break-after:avoid}
.i{border-radius:28px;padding:15px 18px 18px;margin-bottom:14px;break-inside:avoid}.i>div{display:flex;align-items:center;gap:14px;padding:0 6px 11px}.i h3{font:900 24px/1.4 Cairo;flex:1}.i .n{font:900 30px/1 Cairo;width:30px;text-align:center}.i .m{border-radius:20px;padding:4px 16px 5px;font:700 14px/1.6 Readex;white-space:nowrap}
.i dl{border-radius:20px;padding:13px 20px 12px;display:grid;grid-template-columns:88px 1fr;row-gap:4px;align-items:baseline}.i dt{font:800 16px/1.7 Cairo}.i dd{color:#072014}
.t{background:#fffdf8;border-radius:20px;padding:10px 20px;margin-bottom:8px;display:flex;align-items:center;gap:14px;break-inside:avoid}.t i{width:24px;height:24px;border-radius:50%;border:3px solid #0e4027;flex:none;display:grid;place-items:center}.t.ok i{background:#0e4027}.t.ok svg{display:block}.t svg{display:none}.t b{flex:1;font:600 16px/1.6 Readex}.t.ok b{color:#4b5c50}.t span{border-radius:18px;padding:3px 15px 4px;font:700 13.5px/1.6 Readex;background:#efdfcd;color:#65444e;white-space:nowrap}.t.ok span{background:#0e4027;color:#f7f1e5}.t.now span{background:#9f4209;color:#e0e7e6}
.f{background:#65444e;color:#efdfcd;border-radius:24px;padding:14px 24px 15px;margin-top:16px;font:600 16px/1.75 Readex;break-inside:avoid}table.pg{width:100%;border-collapse:separate;border-spacing:0}table.pg>thead>tr>th{height:24px;padding:0}table.pg>tbody>tr>td{padding:0;vertical-align:top;font:400 16px/1.7 Readex}table.pg>tbody>tr{break-inside:auto}'''
def card(k,x):
    a,b=C[x['color']];return f'<div class="i" style="background:{a};color:{b}"><div><span class="n">{k}</span><h3>{e(x["title"])}</h3>'+(f'<span class="m" style="background:{b};color:{a}">{e(x["when"])}</span>' if x.get('when') else '')+f'</div><dl style="background:{b};color:{a}">'+''.join(f'<dt>{e(p)}</dt><dd>{e(q)}</dd>' for p,q in x['rows'])+'</dl></div>'
TICK='<svg width="13" height="10" viewBox="0 0 13 10" fill="none" stroke="#f7f1e5" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 5.2 5 8.5 11.5 1.5"/></svg>'
todo=lambda x:f'<div class="t {x[2]}"><i>{TICK}</i><b>{e(x[0])}</b><span>{e(x[1])}</span></div>'
B=f'<h2 style="margin-top:0">{e(d["h_ideas"])}</h2>'+''.join(card(k+1,x) for k,x in enumerate(d['ideas']))+f'<h2>{e(d["h_left"])}</h2>'+''.join(map(todo,d['left']))+(f'<div class="f">{e(d["foot"])}</div>' if d.get('foot') else '')
H=f'''<!doctype html><html lang="ar"><head><meta charset="utf-8"><title>{e(name[:-4])}</title><style>{CSS}</style></head><body><header><div><h1>{e(d["title"])}</h1><p>{e(d["sub"])}</p></div><img src="file://{G}/icons/512.png"></header><table class="pg"><thead><tr><th></th></tr></thead><tbody><tr><td><main>{B}</main></td></tr></tbody></table></body></html>'''
open('i.html','w').write(H)
with sync_playwright() as pw:
    try:b=pw.chromium.launch(channel='chrome')
    except Exception:b=pw.chromium.launch()
    p=b.new_page();p.goto('file://'+os.path.abspath('i.html'));p.evaluate('document.fonts.ready');p.wait_for_timeout(300);p.pdf(path=name,format='A4',print_background=True,prefer_css_page_size=True);b.close()
print(os.path.abspath(name))
