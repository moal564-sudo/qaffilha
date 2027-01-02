import json,os,html,datetime as D
from playwright.sync_api import sync_playwright
# the plan of one month as a PDF: reads plan.json here, writes the PDF here
d=json.load(open('plan.json'));e=html.escape;G=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public'));name=f"خطة قفلها {d['month']} {d['year']}.pdf"
DN=['الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد']
C={'اضبطها':('#2c6378','#f3efe9'),'وين يروح؟':('#50654c','#f3ece1'),'بدون عذر':('#9f4209','#e0e7e6'),'كم زدت؟':('#5d022b','#fef0f0'),'قفّل يومك':('#0e4027','#f7f1e5'),'سألتونا':('#65444e','#efdfcd'),'تشويق':('#e0e7e6','#9f4209'),'التدشين':('#0e4027','#f7f1e5')}
F=''.join(f"@font-face{{font-family:{n};src:url(file://{G}/fonts/{f}-{s}.woff2);font-weight:{w};unicode-range:{u}}}" for n,f,w in(('Cairo','cairo','200 1000'),('Readex','readex','160 700')) for s,u in(('arabic','U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-200B,U+2010-206F')))
CSS=F+'''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font:400 15.5px/1.75 Readex;color:#072014;background:#f7f1e5;direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{background:#0e4027;color:#f7f1e5;padding:28px 46px 26px;display:flex;justify-content:space-between;align-items:center;border-radius:0 0 34px 34px}header img{width:84px;height:84px;border-radius:24px}h1{font:900 40px/1.3 Cairo}header p{font:500 17px/1.6 Readex}
main{padding:0 46px 20px}.big{background:#9f4209;color:#e0e7e6;border-radius:26px;padding:16px 26px 18px;font:900 27px/1.45 Cairo}.big span{display:block;font:600 15px/1.6 Readex}
h2{font:900 23px/1.4 Cairo;margin:20px 0 8px;break-after:avoid}.box{background:#fffdf8;border-radius:24px;padding:13px 22px 8px;break-inside:avoid}li{margin-bottom:7px}ul,ol{padding-right:22px}
.dt{display:flex;flex-wrap:wrap;gap:10px}.dt div{background:#fffdf8;border-radius:18px;padding:9px 18px}.dt b{font:800 16px/1.5 Cairo;display:block}
table{width:100%;border-collapse:separate;border-spacing:0 7px}td{background:#fffdf8;padding:9px 16px;vertical-align:middle}tr{break-inside:avoid}td:first-child{border-radius:0 16px 16px 0;font:800 15.5px/1.5 Cairo;white-space:nowrap}td:nth-child(2){white-space:nowrap}td:last-child{border-radius:16px 0 0 16px}.s{display:inline-block;border-radius:20px;padding:5px 14px;font:800 14px/1.4 Cairo;white-space:nowrap}th{text-align:right;font:600 13px/1 Readex;color:#4b5c50;padding:18px 16px 2px}
.you{background:#65444e;color:#efdfcd;border-radius:24px;padding:15px 24px 10px;break-inside:avoid}.you h2{margin:0 0 6px}table.pg{border-spacing:0}table.pg>thead>tr>th{height:22px;padding:0}table.pg>tbody>tr{break-inside:auto}table.pg>tbody>tr>td{background:none;padding:0;border-radius:0;font:400 15.5px/1.75 Readex;white-space:normal;vertical-align:top}'''
li=lambda x,t='ul':f'<{t}>'+''.join(f'<li>{e(i)}</li>' for i in x)+f'</{t}>'
sec=lambda h,x:f'<h2>{h}</h2><div class="box">{li(x)}</div>' if x else ''
def row(c):
    t=D.date.fromisoformat(c['date']);a,b=C.get(c['series'],('#072014','#f7f1e5'));return f'<tr><td>{DN[t.weekday()]} {t.day}</td><td>{e(c.get("time","9:00 م"))}</td><td><span class="s" style="background:{a};color:{b}">{e(c["series"])}</span></td><td>{e(c["idea"])}</td></tr>'
you='<div style="height:20px"></div><div class="you"><h2>'+e(d.get('you_title','قراراتك'))+'</h2>'+li(d['you'],'ol')+'</div>' if d.get('you') else ''
H=f'''<html lang="ar"><head><meta charset="utf-8"><title>{name[:-4]}</title><style>{CSS}</style></head><body><header><div><h1>خطة {e(d["month"])} {d["year"]}</h1><p>{e(d.get("sub","مسودة نراجعها سوا قبل بداية الشهر بأسبوع"))}</p></div><img src="file://{G}/icons/512.png"></header><table class="pg"><thead><tr><th></th></tr></thead><tbody><tr><td><main>
<div class="big"><span>فكرة الشهر</span>{e(d["idea"])}</div>
<h2>تواريخ تهمنا</h2><div class="dt">{''.join(f'<div><b>{e(a)}</b>{e(b)}</div>' for a,b in d["dates"])}</div>
{sec("وش صار الشهر اللي راح",d.get("last"))}{sec("وش أقترح نجدده",d.get("change"))}
<h2 style="margin-bottom:-14px">مقاطع الشهر</h2><table><thead><tr><th>اليوم</th><th>الساعة</th><th>السلسلة</th><th>الفكرة</th></tr></thead>{''.join(map(row,d["clips"]))}</table>
{sec("الجديد في التطبيق",d.get("app"))}
{you}</main></td></tr></tbody></table></body></html>'''
open('p.html','w').write(H)
with sync_playwright() as pw:
    try:b=pw.chromium.launch(channel='chrome')
    except Exception:b=pw.chromium.launch()
    p=b.new_page();p.goto('file://'+os.path.abspath('p.html'));p.evaluate('document.fonts.ready');p.wait_for_timeout(300);p.pdf(path=name,format='A4',print_background=True,prefer_css_page_size=True);b.close()
print(os.path.abspath(name))
