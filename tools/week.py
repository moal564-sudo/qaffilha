import json,os,html,datetime as D
from playwright.sync_api import sync_playwright
# the summary of a week (or of everything so far) as a PDF: reads week.json here, writes the PDF here
d=json.load(open('week.json'));e=html.escape;G=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public'));name=d['file']
DN=['الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد']
SN={'direct':'مباشر','tiktok':'تيك توك','instagram':'إنستقرام','snapchat':'سناب شات','x':'إكس','youtube':'يوتيوب','google':'قوقل','whatsapp':'واتساب','other':'غيرها'}
PC={'tiktok':('#9f4209','#e0e7e6'),'instagram':('#5d022b','#fef0f0'),'snapchat':('#2c6378','#f3efe9'),'x':('#65444e','#efdfcd'),'youtube':('#50654c','#f3ece1')}
F=''.join(f"@font-face{{font-family:{n};src:url(file://{G}/fonts/{f}-{s}.woff2);font-weight:{w};unicode-range:{u}}}" for n,f,w in(('Cairo','cairo','200 1000'),('Readex','readex','160 700')) for s,u in(('arabic','U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-200B,U+2010-206F')))
CSS=F+'''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font:400 15.5px/1.75 Readex;color:#072014;background:#f7f1e5;direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{background:#0e4027;color:#f7f1e5;padding:28px 46px 26px;display:flex;justify-content:space-between;align-items:center;border-radius:0 0 34px 34px}header img{width:84px;height:84px;border-radius:24px}h1{font:900 40px/1.3 Cairo}header p{font:500 17px/1.6 Readex}
main{padding:0 46px 20px}h2{font:900 23px/1.4 Cairo;margin:20px 0 8px;break-after:avoid}h3{font:800 17px/1.5 Cairo;margin:0 0 4px}.box{background:#fffdf8;border-radius:24px;padding:14px 22px 9px;break-inside:avoid;margin-bottom:10px}li{margin-bottom:6px}ul,ol{padding-right:22px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;break-inside:avoid}.t{border-radius:22px;padding:11px 18px 9px}.t b{display:block;font:900 37px/1.2 Cairo}.t span{font:600 14px/1.5 Readex;display:block}.t small{font:600 12.5px/1.5 Readex;opacity:.85}
.v{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.v div{background:#fffdf8;border-radius:20px;padding:6px 16px}.v b{font:800 16px/1.4 Cairo}.lk{margin-top:0;break-inside:avoid}.lk a{font:800 15px/1.6 Cairo;color:#0e4027;text-underline-offset:5px;text-decoration-thickness:1.5px}
.d{display:flex;gap:10px;align-items:flex-end;background:#fffdf8;border-radius:24px;padding:16px 20px 10px;margin-top:10px;break-inside:avoid}.d div{flex:1;text-align:center;font:600 13px/1.5 Readex}.d i{display:block;background:#0e4027;border-radius:9px 9px 4px 4px;margin:3px auto 5px;width:74%}.d b{font:800 15px/1.3 Cairo;display:block}.d small{color:#9f4209;font:700 12.5px/1.5 Readex;display:block;min-height:19px}
table{width:100%;border-collapse:separate;border-spacing:0 6px}td{background:#fffdf8;padding:8px 15px;vertical-align:middle}tr{break-inside:avoid}td:first-child{border-radius:0 15px 15px 0;font:800 15px/1.5 Cairo;white-space:nowrap}td:last-child{border-radius:15px 0 0 15px}th{text-align:right;font:600 13px/1 Readex;color:#4b5c50;padding:14px 15px 2px}.num{font:800 15px/1.5 Cairo}
.p{border-radius:26px;padding:15px 22px 16px;margin-bottom:10px;break-inside:avoid}.p h3{font:900 21px/1.4 Cairo;margin-bottom:8px}.p .r{display:flex;flex-wrap:wrap;gap:22px}.p .r div{font:600 13.5px/1.4 Readex}.p .r b{display:block;font:900 30px/1.2 Cairo}.p p{font:500 14px/1.6 Readex;margin-top:7px}
.you{background:#65444e;color:#efdfcd;border-radius:24px;padding:15px 24px 10px;break-inside:avoid;margin-top:20px}.you h2{margin:0 0 6px}a{color:inherit}table.pg{border-spacing:0}table.pg>thead>tr>th{height:24px;padding:0}table.pg>tbody>tr>td{background:none;padding:0;border-radius:0;font:400 15.5px/1.75 Readex;white-space:normal;vertical-align:top}table.pg>tbody>tr{break-inside:auto}'''
li=lambda x,t='ul':f'<{t}>'+''.join(f'<li>{e(i)}</li>' for i in x)+f'</{t}>'
fm=lambda v:'لم يصل' if v is None else f'{v:,}' if isinstance(v,int) else e(str(v))
CL=[('#0e4027','#f7f1e5'),('#2c6378','#f3efe9'),('#9f4209','#e0e7e6'),('#65444e','#efdfcd')]
def tiles(T):return '<div class="g">'+''.join(f'<div class="t" style="background:{CL[i%4][0]};color:{CL[i%4][1]}"><b>{fm(t[1])}</b><span>{e(t[0])}</span>{f"<small>{e(t[2])}</small>" if len(t)>2 and t[2] else ""}</div>' for i,t in enumerate(T))+'</div>'
def days(X):
    m=max([x['v'] for x in X]+[1]);o='<div class="d">'
    for x in X:t=D.date.fromisoformat(x['date']);o+=f'<div><b>{x["v"]}</b><i style="height:{max(4,round(74*x["v"]/m))}px"></i>{DN[t.weekday()]}<small>{"+"+str(x["n"])+" سجّل" if x.get("n") else ""}</small></div>'
    return o+'</div>'
s=d.get('site') or {};B=''
if d.get('lead'):B+=f'<div class="box" style="margin-top:4px;font:600 16.5px/1.8 Readex">{e(d["lead"])}</div>'
if s:
    B+='<h2>أرقام الموقع</h2>'+tiles(s['tiles'])
    if s.get('days'):B+=days(s['days'])
    if s.get('src'):B+='<div class="v">'+''.join(f'<div>{SN.get(a,a)} <b>{n}</b></div>' for a,n in s['src'])+'</div>'
    if s.get('note'):B+=f'<p style="margin-top:8px;color:#4b5c50;font-size:14px">{e(s["note"])}</p>'
if d.get('platforms'):
    B+='<h2>أرقام المنصات</h2>'
    for p in d['platforms']:
        a,b=PC.get(p['id'],('#072014','#f7f1e5'));B+=f'<div class="p" style="background:{a};color:{b}"><h3>{SN.get(p["id"],p["id"])}</h3><div class="r">'+''.join(f'<div><b>{fm(t[1])}</b>{e(t[0])}</div>' for t in p['tiles'])+f'</div>{"<p>"+e(p["note"])+"</p>" if p.get("note") else ""}</div>'
        if p.get('clips'):B+='<table><thead><tr>'+''.join(f'<th>{h}</th>' for h in p.get('cols',['اليوم','المقطع','مشاهدات','إعجابات','تعليقات']))+'</tr></thead>'+''.join('<tr>'+''.join(f'<td class="{"num" if i>1 else ""}">{fm(c)}</td>' for i,c in enumerate(r))+'</tr>' for r in p['clips'])+'</table>'
if d.get('done'):B+='<h2>وش سوينا</h2>'+''.join(f'<div class="box"><h3>{e(h)}</h3>{li(x)}</div>' for h,x in d['done'])
for h,k in(('وش صار','happened'),('وش الجاي','next')):
    if d.get(k):B+=f'<h2>{h}</h2><div class="box">{li(d[k])}</div>'
if d.get('links'):B+='<h2>الروابط</h2><div class="v lk">'+''.join(f'<div><a href="{e(u)}">{e(a)}</a></div>' for a,u in d['links'])+'</div>'
if d.get('you'):B+=f'<div class="you"><h2>يحتاج منك</h2>{li(d["you"],"ol")}</div>'
H=f'''<html lang="ar"><head><meta charset="utf-8"><title>{e(name[:-4])}</title><style>{CSS}</style></head><body><header><div><h1>{e(d["title"])}</h1><p>{e(d["sub"])}</p></div><img src="file://{G}/icons/512.png"></header><table class="pg"><thead><tr><th></th></tr></thead><tbody><tr><td><main>{B}</main></td></tr></tbody></table></body></html>'''
open('w.html','w').write(H)
with sync_playwright() as pw:
    try:b=pw.chromium.launch(channel='chrome')
    except Exception:b=pw.chromium.launch()
    p=b.new_page();p.goto('file://'+os.path.abspath('w.html'));p.evaluate('document.fonts.ready');p.wait_for_timeout(300);p.pdf(path=name,format='A4',print_background=True,prefer_css_page_size=True);b.close()
print(os.path.abspath(name))
