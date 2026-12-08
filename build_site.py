#!/usr/bin/env python3
"""Generate index.html for the Baby Central furniture TV slideshow
from manifest.csv (columns: file,brand,collection,source_page,image_url,width,height).
Design mirrors the babies board (white band, pink #d63384 / blue #4a9fe0 brand
colors from mystrollers.com branding): full-bleed photo, big caption band at
the bottom with brand + collection in floor-readable type, crossfade every
10s, self-refresh every 3 hours so pushed updates appear on their own."""
import csv, html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Baby Central Furniture Collections</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#fff;font-family:Arial,Helvetica,sans-serif;overflow:hidden}
#stage{position:fixed;inset:0;bottom:150px;background:#111}
.slide{position:absolute;inset:0;opacity:0;transition:opacity 1.6s ease-in-out}
.slide.on{opacity:1}
.slide img{width:100%;height:100%;object-fit:cover;display:block}
#band{position:fixed;left:0;right:0;bottom:0;height:150px;background:#fff;border-top:6px solid #d63384;display:flex;align-items:center;padding:0 40px;gap:36px}
#band img.logo{height:104px;flex:none}
#cap{min-width:0}
#cap .brand{color:#d63384;font-size:58px;font-weight:bold;line-height:1.05;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#cap .coll{color:#333;font-size:42px;line-height:1.1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#cap .brand .sep{color:#4a9fe0}
#tag{margin-left:auto;text-align:right;color:#666;font-size:24px;line-height:1.3;flex:none}
#tag b{color:#4a9fe0}
</style>
</head>
<body>
<div id="stage"></div>
<div id="band">
<img class="logo" src="logo.png" alt="Baby Central">
<div id="cap"><div class="brand" id="capBrand"></div><div class="coll" id="capColl"></div></div>
<div id="tag"><b>Baby Central</b><br>2436 McDonald Ave, Brooklyn</div>
</div>
<script>
var slides=__SLIDES__;
var stage=document.getElementById('stage');
slides.forEach(function(s,i){
  var d=document.createElement('div');d.className='slide'+(i===0?' on':'');
  var im=document.createElement('img');im.src=s.file;im.alt=s.brand+' '+s.collection;
  d.appendChild(im);stage.appendChild(d);
});
var idx=0;
function showCap(){
  var s=slides[idx];
  document.getElementById('capBrand').textContent=s.brand;
  document.getElementById('capColl').textContent=s.collection||'';
}
showCap();
setInterval(function(){
  var els=stage.children;
  els[idx].classList.remove('on');
  idx=(idx+1)%slides.length;
  els[idx].classList.add('on');
  showCap();
},10000);
setTimeout(function(){location.replace(location.pathname+'?v='+Date.now());},10800000);
</script>
</body>
</html>
"""

def main():
    rows = []
    with open(os.path.join(HERE, "manifest.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({
                "file": "images/" + r["file"],
                "brand": r["brand"],
                "collection": r["collection"],
            })
    out = TEMPLATE.replace("__SLIDES__", json.dumps(rows, ensure_ascii=False))
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"index.html written with {len(rows)} slides")

if __name__ == "__main__":
    main()
