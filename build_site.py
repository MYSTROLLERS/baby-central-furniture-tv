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
/* Legacy-safe CSS for old smart-TV browsers (e.g. Samsung Tizen):
   no inset shorthand, no flexbox/gap, no object-fit. Slides are
   background-image divs; slide 1 is in the static HTML so something
   shows even if the script never runs. */
*{margin:0;padding:0}
html,body{height:100%;background:#fff;font-family:Arial,Helvetica,sans-serif;overflow:hidden}
#stage{position:absolute;top:0;left:0;right:0;bottom:150px;background:#111}
.slide{position:absolute;top:0;left:0;width:100%;height:100%;background-position:center center;background-repeat:no-repeat;-webkit-background-size:cover;background-size:cover;opacity:0;-webkit-transition:opacity 1.6s ease-in-out;transition:opacity 1.6s ease-in-out}
.slide.on{opacity:1}
#band{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fff;border-top:6px solid #d63384}
#band img.logo{float:left;height:104px;margin:23px 30px 0 40px}
#tag{float:right;text-align:right;color:#666;font-size:24px;line-height:1.3;margin:48px 40px 0 0}
#tag b{color:#4a9fe0}
#cap{overflow:hidden;padding-top:22px}
#cap .brand{color:#d63384;font-size:58px;font-weight:bold;line-height:1.05;white-space:nowrap;overflow:hidden}
#cap .coll{color:#333;font-size:42px;line-height:1.1;white-space:nowrap;overflow:hidden}
</style>
</head>
<body>
<div id="stage">__FIRST_SLIDE__</div>
<div id="band">
<img class="logo" src="logo.png" alt="Baby Central">
<div id="tag"><b>Baby Central</b><br>2436 McDonald Ave, Brooklyn</div>
<div id="cap"><div class="brand" id="capBrand">__FIRST_BRAND__</div><div class="coll" id="capColl">__FIRST_COLL__</div></div>
</div>
<script>
var slides=__SLIDES__;
var stage=document.getElementById('stage');
for(var i=1;i<slides.length;i++){
  var d=document.createElement('div');d.className='slide';
  d.style.backgroundImage='url('+slides[i].file+')';
  stage.appendChild(d);
}
var idx=0;
function showCap(){
  var s=slides[idx];
  document.getElementById('capBrand').innerHTML=s.brand;
  document.getElementById('capColl').innerHTML=s.collection||'';
}
setInterval(function(){
  var els=stage.children;
  els[idx].className='slide';
  idx=(idx+1)%slides.length;
  els[idx].className='slide on';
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
    first = rows[0]
    first_slide = ('<div class="slide on" style="background-image:url(%s)"></div>'
                   % html.escape(first["file"], quote=True))
    out = (TEMPLATE
           .replace("__SLIDES__", json.dumps(rows, ensure_ascii=False))
           .replace("__FIRST_SLIDE__", first_slide)
           .replace("__FIRST_BRAND__", html.escape(first["brand"]))
           .replace("__FIRST_COLL__", html.escape(first["collection"])))
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(out)
    print(f"index.html written with {len(rows)} slides")

if __name__ == "__main__":
    main()
