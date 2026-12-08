# Turns index.md into index.html. Run from the experiment folder:
#   python pipeline/build_page.py
#
# A paragraph in index.md that holds only {{file:some/path}} is replaced with
# the contents of that file, so the page carries its own source.
import html
import os
import re

import markdown

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(here, "index.md")).read()
title = re.search(r"^# (.+)$", src, re.M).group(1)
body = markdown.markdown(src, extensions=["tables", "admonition", "sane_lists", "fenced_code", "toc"], tab_length=4)
body = re.sub(r'<img alt="([^"]*)" src="([^"]+)" />',
              r'<img src="\2" alt="\1" width="1600" height="1000" loading="lazy">', body)


def include(match):
    path = match.group(1)
    text = open(os.path.join(here, path)).read()
    return '<details>\n<summary>%s</summary>\n<pre><code>%s</code></pre>\n</details>' % (
        html.escape(path), html.escape(text))


# The shell is split instead of using replace, so that {{...}} text inside an
# included file is left alone.
shell = open(os.path.join(here, "pipeline", "page.html")).read().replace("{{title}}", html.escape(title), 1)
head, tail = shell.split("{{body}}", 1)
body = re.sub(r"<p>\{\{file:([^}]+)\}\}</p>", include, body)
open(os.path.join(here, "index.html"), "w").write(head + body + tail)
print("wrote index.html")
