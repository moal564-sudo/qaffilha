import json,os,html,datetime as D
from playwright.sync_api import sync_playwright
# the daily update as a PDF: reads data.json here, writes the PDF here
d=json.load(open('data.json'));e=html.escape;G=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public'))
DN=['الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت','الأحد'];MN=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر']
t=D.date.fromisoformat(d['today']);full=lambda x:f'{DN[x.weekday()]} {x.day} {MN[x.month-1]}';name=f"أبديت قفلها الأسبوع {d['week']} {full(t)} {t.year}.pdf"
def when(s):
    x=D.datetime.strptime(s,'%Y-%m-%d %H:%M');h=x.hour%12 or 12;return ('اليوم' if x.date()==t else 'أمس' if x.date()==t-D.timedelta(1) else full(x.date()))+f'، {h}:{x.minute:02d} '+('ص' if x.hour<12 else 'م')
F=''.join(f"@font-face{{font-family:{n};src:url(file://{G}/fonts/{f}-{s}.woff2);font-weight:{w};unicode-range:{u}}}" for n,f,w in(('Cairo','cairo','200 1000'),('Readex','readex','160 700')) for s,u in(('arabic','U+0600-06FF,U+0750-077F,U+200C-200F,U+FB50-FDFF,U+FE70-FEFF'),('latin','U+0000-00FF,U+2000-200B,U+2010-206F')))
CSS=F+'''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font:400 15.5px/1.75 Readex;color:#072014;background:#f7f1e5;direction:rtl;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{background:#0e4027;color:#f7f1e5;padding:22px 46px 20px;display:flex;justify-content:space-between;align-items:center;border-radius:0 0 34px 34px}header img{width:84px;height:84px;border-radius:24px}h1{font:900 40px/1.3 Cairo}header p{font:500 18px/1.6 Readex}
main{padding:24px 46px 20px}.n{display:flex;gap:14px}.n div{flex:1;border-radius:26px;padding:13px 22px 11px}.n b{display:block;font:900 48px/1.15 Cairo}.n span{font:600 16px/1.5 Readex}
h2{font:900 22px/1.4 Cairo;margin:15px 0 7px;break-after:avoid}.w{display:flex;justify-content:space-between}.w div{text-align:center;font:600 13.5px/1.5 Readex;width:13%}.w i{display:flex;align-items:center;justify-content:center;width:54px;height:54px;border-radius:50%;margin:0 auto 5px;font:900 22px/1 Cairo;border:6px solid #d8d0bd;font-style:normal}.w .on i{border-color:#0e4027;background:#0e4027;color:#f7f1e5}.w .past i{border-color:#0e4027}
table{width:100%;border-collapse:separate;border-spacing:0 7px}td{background:#fffdf8;padding:10px 18px}tr{break-inside:avoid}td:first-child{border-radius:0 16px 16px 0;font:800 18px/1.5 Cairo}td:last-child{border-radius:16px 0 0 16px;text-align:left;color:#4b5c50}.new{display:inline-block;background:#9f4209;color:#e0e7e6;font:700 12.5px/1 Readex;border-radius:20px;padding:5px 11px;margin-right:10px}
li{margin-bottom:7px}ul{padding-right:22px}.box{background:#fffdf8;border-radius:24px;padding:13px 22px 8px;break-inside:avoid}.v{display:flex;flex-wrap:wrap;gap:8px}.v div{background:#fffdf8;border-radius:20px;padding:7px 17px}.v .k{background:#2c6378;color:#f3efe9}.v b{font:800 17px/1.4 Cairo}footer{padding:0 46px 14px;color:#4b5c50;font-size:13px}'''
SN={'direct':'مباشر','tiktok':'تيك توك','instagram':'إنستقرام','snapchat':'سناب شات','x':'إكس','youtube':'يوتيوب','google':'قوقل','whatsapp':'واتساب','other':'غيرها'}
vis=d.get('site') or {}
site=f'<h2>زيارات الموقع اليوم</h2><div class="v"><div class="k"><b>{vis.get("opens",0)}</b> زيارة من <b>{vis.get("phones",0)}</b> جوال</div>'+''.join(f'<div>{SN.get(x["s"],"غيرها")} <b>{x["n"]}</b></div>' for x in (d.get('src') or [])[:6])+'</div>' if 'site' in d else ''
ul=lambda x:'<ul>'+''.join(f'<li>{e(i)}</li>' for i in x)+'</ul>'
days=''.join(f'<div class="{"on" if D.date.fromisoformat(x["date"])==t else "past" if D.date.fromisoformat(x["date"])<t else ""}"><i>{x["n"] if D.date.fromisoformat(x["date"])<=t else ""}</i>{DN[D.date.fromisoformat(x["date"]).weekday()]}</div>' for x in d['days'])
P=d['people'];rows=''.join(f'<tr><td>{e(p["name"][:60])}{" <span class=new>جديد</span>" if p.get("new") else ""}</td><td>{when(p["at"])}</td></tr>' for p in P[:400]);more=f'<p>وقبلهم {len(P)-400} غيرهم.</p>' if len(P)>400 else ''
H=f'''<html lang="ar"><head><meta charset="utf-8"><title>{name[:-4]}</title><style>{CSS}</style></head><body><header><div><h1>أبديت قفّلها</h1><p>الأسبوع {d["week"]}، اليوم {d["day"]}<br>{full(t)} {t.year}</p></div><img src="file://{G}/icons/512.png"></header><main>
<div class="n"><div style="background:#0e4027;color:#f7f1e5"><b>{d["total"]}</b><span>كل اللي سجّلوا</span></div><div style="background:#9f4209;color:#e0e7e6"><b>{d["new"]}</b><span>جدد من أمس</span></div><div style="background:#2c6378;color:#f3efe9"><b>{d["active_today"]}</b><span>استخدموه اليوم</span></div><div style="background:#65444e;color:#efdfcd"><b>{d["bells"]}</b><span>فعّلوا التنبيه</span></div></div>
<h2>تسجيلات هذا الأسبوع</h2><div class="w">{days}</div>
{site}
<h2>وش صار اليوم</h2><div class="box">{ul(d.get("news") or ["ما فيه شي جديد غير الأرقام اللي فوق."])}</div>
<h2>وش الجاي</h2><div class="box">{ul(d.get("next") or ["ما فيه شي مجدول."])}</div>
<h2 style="margin-bottom:-22px">اللي سجّلوا</h2><table><thead><tr><th colspan="2" style="height:22px"></th></tr></thead>{rows}</table>{more}</main><footer>الأرقام من قاعدة بيانات قفّلها وقت إصدار الملف. الملف فيه الاسم ووقت التسجيل بس، وتسجيل كل واحد يبقى له.</footer></body></html>'''
open('r.html','w').write(H)
with sync_playwright() as pw:
    try:b=pw.chromium.launch(channel='chrome')
    except Exception:b=pw.chromium.launch()
    p=b.new_page();p.goto('file://'+os.path.abspath('r.html'));p.evaluate('document.fonts.ready');p.wait_for_timeout(300);p.pdf(path=name,format='A4',print_background=True,prefer_css_page_size=True);b.close()
print(os.path.abspath(name))
