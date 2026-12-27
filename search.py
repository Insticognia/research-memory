import sqlite3,sys,os
q=sys.argv[1] if len(sys.argv)>1 else "prime parity"
con=sqlite3.connect(os.path.expanduser("~/workspace/research-memory/memory.db"))
rows=con.execute("""SELECT d.kind,d.field,d.name FROM fts JOIN docs d ON d.id=fts.rowid
WHERE fts MATCH ? ORDER BY rank LIMIT 10""",(q,)).fetchall()
for r in rows: print(" | ".join(r))
print("النتائج:",len(rows))
