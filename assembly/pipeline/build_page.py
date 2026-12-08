# Turns index.md into index.html. Run from the experiment folder:
#   python pipeline/build_page.py
import os
import re

import markdown

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(here, "index.md")).read()
title = re.search(r"^# (.+)$", src, re.M).group(1)
body = markdown.markdown(src, extensions=["tables", "admonition", "sane_lists"], tab_length=4)
body = re.sub(r'<img alt="([^"]*)" src="([^"]+)" />', r'<img src="\2" alt="\1" width="1600" height="1000" loading="lazy">', body)
page = open(os.path.join(here, "pipeline", "page.html")).read()
open(os.path.join(here, "index.html"), "w").write(page.replace("{{title}}", title).replace("{{body}}", body))
print("wrote index.html")
