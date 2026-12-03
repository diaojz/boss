#!/usr/bin/env python3
"""把 template.html + Swiper + questions.js 拼成单文件 ../index.html。用法：python3 -I build.py（在 src 目录外调用，传绝对路径亦可）"""
import os
d = os.path.dirname(os.path.abspath(__file__))
r = lambda n: open(os.path.join(d, n), encoding="utf-8").read()
t = r("template.html")
# Swiper 源码里可能含 </script>，转义以防截断
js = r("s.js").replace("</script>", "<\\/script>")
out = (t.replace("/*__SWIPER_CSS__*/", r("s.css"))
        .replace("/*__SWIPER_JS__*/", js)
        .replace("/*__QUESTIONS__*/", r("questions.js")))
dst = os.path.join(d, "..", "index.html")
open(dst, "w", encoding="utf-8").write(out)
print("ok", os.path.getsize(dst))
