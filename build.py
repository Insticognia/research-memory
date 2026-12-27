import os, hashlib, sqlite3, re, json
ROOT=os.path.expanduser("~/workspace")
SOURCES=[("my-papers",f"{ROOT}/my-papers-review"),("ai-mode",f"{ROOT}/ai-mode-archive/archive-md")]
DB=f"{ROOT}/research-memory/memory.db"
if os.path.exists(DB): os.remove(DB)
con=sqlite3.connect(DB); c=con.cursor()
c.execute("CREATE TABLE docs(id INTEGER PRIMARY KEY, source TEXT, path TEXT, name TEXT, ext TEXT, size INT, sha TEXT, kind TEXT, field TEXT, text TEXT)")
c.execute("CREATE VIRTUAL TABLE fts USING fts5(name, text, content='docs', content_rowid='id')")
FIELDS={"نظرية الأعداد":r"prime|twin|beal|fermat|أولي|توأم","الأسس والمنطق":r"p vs|zfc|induction|combinator|motivic|proof|استقراء|منطق","النواة والاستقرار":r"kernel|stability|möbius|mobius|exploration|نواة|استقرار|عشوائية","بيولوجيا ودواء":r"bio|gene|protein|drug|جين|بروتين","شبكات عصبية":r"neural|mamba|pruning|شبك","شركات واقتصاد":r"corporate|scaling law|شركات"}
def classify(src,name,text):
    if src=="ai-mode": return "محادثة ذكاء اصطناعي"
    if name.lower() in ("license","readme.md"): return "ملف مشروع"
    if name.endswith(".zip"): return "حزمة برمجية"
    if name.endswith((".jpg",".png")): return "صورة"
    return "ورقة أو مسودة"
def field_of(name,text):
    hay=(name+" "+text[:2000]).lower()
    for f,pat in FIELDS.items():
        if re.search(pat,hay): return f
    return "غير مصنف"
n=0
for src,base in SOURCES:
    if not os.path.isdir(base): continue
    for dp,_,files in os.walk(base):
        if ".git" in dp: continue
        for fn in files:
            p=os.path.join(dp,fn); size=os.path.getsize(p)
            h=hashlib.sha256()
            with open(p,"rb") as fh:
                for chunk in iter(lambda:fh.read(1<<20),b""): h.update(chunk)
            text=""
            if fn.lower().endswith((".md",".txt")) and size<2_000_000:
                text=open(p,encoding="utf-8",errors="ignore").read()
            ext=os.path.splitext(fn)[1].lower()
            c.execute("INSERT INTO docs(source,path,name,ext,size,sha,kind,field,text) VALUES(?,?,?,?,?,?,?,?,?)",
                      (src,p,fn,ext,size,h.hexdigest(),classify(src,fn,text),field_of(fn,text),text[:200000]))
            n+=1
c.execute("INSERT INTO fts(rowid,name,text) SELECT id,name,text FROM docs")
con.commit()
# report
rep=[]
rep.append(f"الوثائق المفهرسة: {n}")
for row in c.execute("SELECT kind,COUNT(*) FROM docs GROUP BY kind ORDER BY 2 DESC"): rep.append(f"- {row[0]}: {row[1]}")
rep.append("الحقول:")
for row in c.execute("SELECT field,COUNT(*) FROM docs GROUP BY field ORDER BY 2 DESC"): rep.append(f"- {row[0]}: {row[1]}")
dups=list(c.execute("SELECT sha,COUNT(*) k,GROUP_CONCAT(name,' | ') FROM docs GROUP BY sha HAVING k>1"))
rep.append(f"مجموعات مكررة ببصمة متطابقة: {len(dups)}")
for d in dups: rep.append(f"- {d[2]}")
open(f"{ROOT}/research-memory/تقرير-ذاكرة-البحث.txt","w",encoding="utf-8").write("\n".join(rep))
print("\n".join(rep))
