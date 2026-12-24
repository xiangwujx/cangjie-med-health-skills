# -*- coding: utf-8 -*-
"""扫「名著简牍·农业与食品科学」目录，生成 tools/catalog-agri.json，并在 README 追加规模总表。
去重口径：(作者, 书名)；同名 .md/.docx 取 .md；尾标剥离 SY/LY/FY/WY/TS/JG/Y/J/@。
"""
import io, json, os, re, sys
from pypinyin import lazy_pinyin

SRC = r"E:\吴翔\书籍\哲学书\名著简牍\农业与食品科学"
ROOT = r"C:\cj\med"
TAIL = re.compile(r"[\s]*(SY|LY|FY|WY|TS|JG|Y|J|@)$")

def slugify(title):
    s = re.sub(r"[《》：:，,。！!？?、；;“”\"'（）()\[\]【】—\-·]", "", title)
    parts = lazy_pinyin(s)
    slug = "-".join(p for p in parts if p)
    slug = re.sub(r"-{2,}", "-", slug).strip("-").lower()
    return slug

books, seen = [], set()
names = sorted(os.listdir(SRC))
for fn in names:
    if not fn.endswith(".md"):
        continue
    stem = fn[:-3]
    stem = TAIL.sub("", stem)
    m = re.match(r"^(.*?)《(.*)》$", stem)
    if not m:
        print("SKIP(no pattern):", fn, file=sys.stderr)
        continue
    author, title = m.group(1).strip(), m.group(2).strip()
    key = (author, title)
    if key in seen:
        continue
    seen.add(key)
    books.append({"author": author, "title": title, "src": fn})

# 与既有册比对（作者+书名）
old = json.load(io.open(os.path.join(ROOT, "tools", "catalog.json"), encoding="utf-8"))
oldkeys = {(b["author"], b["title"]) for b in old}
dup = [b for b in books if (b["author"], b["title"]) in oldkeys]

start = len(old) + 1
out = []
for i, b in enumerate(books):
    idx = "p%03d" % (start + i)
    slug = slugify(b["title"])
    out.append({
        "idx": idx,
        "dir": "%s-%s" % (idx, slug),
        "label": "%s《%s》" % (b["author"], b["title"]),
        "author": b["author"],
        "title": b["title"],
        "src": b["src"],
    })

json.dump(out, io.open(os.path.join(ROOT, "tools", "catalog-agri.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

# 追加 README 节
rp = os.path.join(ROOT, "README.md")
txt = io.open(rp, encoding="utf-8").read()
if "农业与食品科学卷规模总表" not in txt:
    lines = ["", "## 农业与食品科学卷规模总表（%d 册）" % len(out), "",
             "本卷为并入本库的第 2 个学科卷（2026-12-24 起），源稿为「名著简牍·农业与食品科学」目录（同名 .md/.docx 取 .md，按作者与书名去重），编号接续 p060 起；上表 59 行不因本卷改动。", "",
             "| # | 书目 | 状态 | 目录 |", "|--|--|--|--|"]
    for b in out:
        lines.append("| %d | %s | 待蒸馏 | `books/%s/` |" % (int(b["idx"][1:]), b["label"], b["dir"]))
    txt = txt.rstrip("\n") + "\n" + "\n".join(lines) + "\n"
    io.open(rp, "w", encoding="utf-8").write(txt)

print("books=%d, start=%d, dup_with_old=%d" % (len(out), start, len(dup)))
for b in out:
    print(b["idx"], b["dir"], "|", b["label"], "|", b["src"])
