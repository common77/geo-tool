"""在 HTML 的 </body> 前插入「意見回饋」mailto 按鈕（可重複執行，已有就換新）。
用法：python add_feedback.py 檔案.html 工具名稱"""
import re, sys, urllib.parse
path, name = sys.argv[1], sys.argv[2]
MAIL = "geology09023@gmail.com"
GC_CODE = "geotools-tw"  # GoatCounter 站台代碼
subj = urllib.parse.quote(f"【意見回饋】{name}")
body = urllib.parse.quote(f"工具：{name}\n問題或建議：\n\n（可附上截圖或範例檔）\n")
gmail = f"https://mail.google.com/mail/?view=cm&fs=1&to={MAIL}&su={subj}&body={body}"
snip = f'''<!-- feedback-btn:start -->
<button type="button" id="fb-btn" title="意見回饋">✉ 意見回饋</button>
<div id="fb-pop" hidden role="dialog" aria-label="意見回饋">
  <div class="fb-t">意見回饋<button type="button" id="fb-x" aria-label="關閉">×</button></div>
  <p>問題或建議歡迎來信，可附截圖或範例檔：</p>
  <a class="fb-o" href="{gmail}" target="_blank" rel="noopener">用 Gmail 寫信</a>
  <a class="fb-o" href="mailto:{MAIL}?subject={subj}&amp;body={body}">用預設郵件程式</a>
  <button type="button" class="fb-o" id="fb-copy">複製收件人</button>
</div>
<style>
#fb-btn{{position:fixed;right:16px;bottom:16px;z-index:9999;padding:8px 14px;border:0;border-radius:999px;background:#3d6b4f;color:#fff;font:14px/1.2 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25);opacity:.85}}
#fb-btn:hover{{opacity:1}}
#fb-pop{{position:fixed;right:16px;bottom:60px;z-index:10000;width:270px;padding:14px;border-radius:12px;background:#fff;color:#1f2a2e;border:1px solid #d9d5cb;box-shadow:0 6px 24px rgba(0,0,0,.25);font:14px/1.5 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif}}
#fb-pop[hidden]{{display:none}}
#fb-pop .fb-t{{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:15px;margin-bottom:4px}}
#fb-pop p{{margin:0 0 10px;color:#5b6b70;font-size:13px}}
#fb-x{{border:0;background:none;font-size:20px;line-height:1;cursor:pointer;color:#5b6b70}}
#fb-pop .fb-o{{display:block;width:100%;box-sizing:border-box;margin:6px 0 0;padding:8px 10px;border:1px solid #d9d5cb;border-radius:8px;background:#f6f5f1;color:#1f2a2e;text-decoration:none;text-align:left;font:inherit;cursor:pointer;word-break:break-all}}
#fb-pop .fb-o:hover{{border-color:#3d6b4f;color:#3d6b4f}}
@media print{{#fb-btn,#fb-pop{{display:none!important}}}}
</style>
<script>
(function(){{
  var b=document.getElementById("fb-btn"),p=document.getElementById("fb-pop"),c=document.getElementById("fb-copy"),M="{MAIL}";
  b.onclick=function(e){{e.stopPropagation();p.hidden=!p.hidden}};
  document.getElementById("fb-x").onclick=function(){{p.hidden=true}};
  document.addEventListener("click",function(e){{if(!p.hidden&&!p.contains(e.target))p.hidden=true}});
  document.addEventListener("keydown",function(e){{if(e.key==="Escape")p.hidden=true}});
  c.onclick=function(){{
    var done=function(){{c.textContent="已複製收件人 ✓";setTimeout(function(){{c.textContent="複製收件人"}},2000)}};
    if(navigator.clipboard)navigator.clipboard.writeText(M).then(done,function(){{prompt("請複製信箱：",M)}});
    else prompt("請複製信箱：",M);
  }};
}})();
</script>
<div id="vs-mini" hidden>今日 <b class="vs-u">-</b> 人｜累計 <b class="vs-o">-</b> 人</div>
<style>
#vs-mini{{position:fixed;right:142px;bottom:20px;z-index:9998;padding:5px 12px;border-radius:999px;background:rgba(255,255,255,.92);border:1px solid #d9d5cb;color:#5b6b70;font:12.5px/1.2 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif}}
#vs-mini[hidden]{{display:none}}
#vs-mini b{{color:#3d6b4f;font-family:ui-monospace,Consolas,monospace}}
@media print{{#vs-mini{{display:none!important}}}}
</style>
<script>
(function(){{
  var GC="https://{GC_CODE}.goatcounter.com";
  var isNew=false; try{{isNew=!localStorage.getItem("geoToolUser2");localStorage.setItem("geoToolUser2","1")}}catch(e){{}}
  var sc=document.createElement("script"); sc.async=true; sc.src="https://gc.zgo.at/count.js";
  sc.setAttribute("data-goatcounter",GC+"/count");
  var day=new Date(Date.now()+8*3600e3).toISOString().slice(0,10), dayKey="day-"+day, isToday=false;
  try{{isToday=localStorage.getItem("geoToolDay")!==day;localStorage.setItem("geoToolDay",day)}}catch(e){{}}
  sc.onload=function(){{ setTimeout(function(){{ try{{
    if(isNew) window.goatcounter.count({{path:"new-user",title:"新使用者",event:true}});
    if(isToday) window.goatcounter.count({{path:dayKey,title:"今日使用者 "+day,event:true}});
  }}catch(e){{}} }},300); }};
  document.head.appendChild(sc);
  function bust(y){{var d=new Date(Date.UTC(y,0,1)+(Math.floor(Date.now()/600000)%9000)*864e5);return d.toISOString().slice(0,10)}}
  function get(path,q){{return fetch(GC+"/counter/"+path+".json?"+q).then(function(r){{return r.ok?r.json().then(function(j){{return j.count}}):(r.status===404?"0":null)}}).catch(function(){{return null}})}}
  setTimeout(function(){{
    Promise.all([get(dayKey,"end="+bust(2100)),get("new-user","start="+bust(2000))]).then(function(v){{
      if(v[0]==null||v[1]==null)return;
      var big=document.getElementById("visit-stats");
      if(big){{document.getElementById("vs-users").textContent=v[0];document.getElementById("vs-opens").textContent=v[1];big.hidden=false;}}
      else{{var m=document.getElementById("vs-mini");m.querySelector(".vs-u").textContent=v[0];m.querySelector(".vs-o").textContent=v[1];m.hidden=false;}}
    }});
  }},800);
}})();
</script>
<!-- feedback-btn:end -->
'''
import os, datetime
EXTRA = {
    "geo-calc.html": "  <p>計算公式已對照《建築物基礎構造設計規範》(112) 第 4、5、7、8 章與《建築物耐震設計規範及解說》(113.03.01) 2.5、11.1.3 節，並以獨立程式驗算。層狀地層穿剪、斜坡上基礎、懸臂式擋土壁不在本工具範圍。</p>\n",
    "section-column.html": "  <p>剖面地表沿剖面線自 DEM（TWD97 TM2）取樣，無 DEM 時以各孔孔口高程連線；鑽孔依投影範圍投影至剖面，孔與孔之間的地層界線依鑽孔深度直線相連，最外側鑽孔以外依地層位態換算的視傾角延伸（未填則平行地表）。圖中地層界線為依鑽孔資料自動連線的示意，未考慮斷層、褶皺、地層尖滅等構造，正式剖面仍應由地質技師依現地調查判釋修正。</p>\n",
}
ver = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).strftime("%Y-%m-%d")
foot = f"""<footer id="gt-foot">
  <p>地質工具箱以 <a href="https://github.com/common77/geo-tool/blob/main/LICENSE" target="_blank" rel="noopener">GNU GPL-3.0</a> 授權開放使用。原始碼與問題回報：<a href="https://github.com/common77/geo-tool" target="_blank" rel="noopener">github.com/common77/geo-tool</a>。</p>
  <p>使用人數由 <a href="https://www.goatcounter.com/" target="_blank" rel="noopener">GoatCounter</a> 計數服務統計，只記錄次數，不蒐集個人資料。</p>
  <p class="gt-ver">{name} 版本 {ver}</p>
{EXTRA.get(os.path.basename(path), "")}  <p>計算結果僅供參考，正式設計請依現行規範並由專業技師核對。<br>問題或建議歡迎來信：<a href="mailto:{MAIL}">{MAIL}</a></p>
</footer>
<style>
#gt-foot{{clear:both;max-width:1200px;margin:32px auto 0;padding:16px 20px 72px;border-top:1px solid #e3e0d8;color:#5b6b70;font:13px/1.7 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif}}
#gt-foot p{{margin:0 0 6px}}
#gt-foot a{{color:#3d6b4f}}
#gt-foot .gt-ver{{font-family:ui-monospace,Consolas,monospace;font-size:12.5px}}
@media print{{#gt-foot{{display:none!important}}}}
</style>
"""
snip = snip.replace("<!-- feedback-btn:start -->\n", "<!-- feedback-btn:start -->\n" + foot, 1)
if os.path.basename(path) != "index.html":
    snip = snip.replace("<!-- feedback-btn:end -->", """<a id="home-btn" href="./" title="回到地質工具箱首頁">⌂ 回主頁</a>
<style>
#home-btn{position:fixed;left:16px;bottom:16px;z-index:9999;padding:8px 14px;border-radius:999px;background:#fff;color:#3d6b4f;border:1px solid #3d6b4f;font:14px/1.2 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.2);opacity:.9}
#home-btn:hover{opacity:1;background:#3d6b4f;color:#fff}
@media print{#home-btn{display:none!important}}
</style>
<!-- feedback-btn:end -->""")
t = open(path, encoding="utf-8").read()
t = re.sub(r"<!-- feedback-btn:start -->.*?<!-- feedback-btn:end -->\n?", "", t, flags=re.S)
i = t.rfind("</body>")
t = t[:i] + snip + t[i:]
open(path, "w", encoding="utf-8").write(t)
print("ok", path)
