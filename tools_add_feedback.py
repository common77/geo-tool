"""在 HTML 的 </body> 前插入「意見回饋」mailto 按鈕（可重複執行，已有就換新）。
用法：python add_feedback.py 檔案.html 工具名稱"""
import re, sys, urllib.parse
path, name = sys.argv[1], sys.argv[2]
MAIL = "geology09023@gmail.com"
subj = urllib.parse.quote(f"【意見回饋】{name}")
body = urllib.parse.quote(f"工具：{name}\n問題或建議：\n\n（可附上截圖或範例檔）\n")
snip = f'''<!-- feedback-btn:start -->
<a id="fb-btn" href="mailto:{MAIL}?subject={subj}&amp;body={body}" title="寄信給作者：{MAIL}">✉ 意見回饋</a>
<style>
#fb-btn{{position:fixed;right:16px;bottom:16px;z-index:9999;padding:8px 14px;border-radius:999px;background:#3d6b4f;color:#fff;font:14px/1.2 "Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.25);opacity:.85}}
#fb-btn:hover{{opacity:1}}
@media print{{#fb-btn{{display:none}}}}
</style>
<script>
(function(){{
  var API="https://countapi.mileshilliard.com/api/v1/", NS="geo-tool-common77-";
  function hit(k){{return fetch(API+"hit/"+NS+k).then(function(r){{return r.ok?r.json():null}}).catch(function(){{return null}})}}
  function get(k){{return fetch(API+"get/"+NS+k).then(function(r){{return r.ok?r.json():null}}).catch(function(){{return null}})}}
  var isNew=false; try{{isNew=!localStorage.getItem("geoToolVisited");localStorage.setItem("geoToolVisited","1")}}catch(e){{}}
  var once=false; try{{once=sessionStorage.getItem("geoToolOpened");sessionStorage.setItem("geoToolOpened","1")}}catch(e){{}}
  var pu=isNew?hit("users"):get("users"), po=once?get("opens"):hit("opens");
  Promise.all([pu,po]).then(function(v){{
    var box=document.getElementById("visit-stats"); if(!box||!v[0]||!v[1])return;
    var f=function(x){{return Number(x.value).toLocaleString("en-US")}};
    document.getElementById("vs-users").textContent=f(v[0]);
    document.getElementById("vs-opens").textContent=f(v[1]);
    box.hidden=false;
  }});
}})();
</script>
<!-- feedback-btn:end -->
'''
t = open(path, encoding="utf-8").read()
t = re.sub(r"<!-- feedback-btn:start -->.*?<!-- feedback-btn:end -->\n?", "", t, flags=re.S)
i = t.rfind("</body>")
t = t[:i] + snip + t[i:]
open(path, "w", encoding="utf-8").write(t)
print("ok", path)
