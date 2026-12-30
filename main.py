import os, glob
for inp in sorted(glob.glob("/input/*.in")):
    out="/output/"+os.path.basename(inp)[:-3]+".out"
    os.makedirs("/output",exist_ok=True)
    res=[]
    with open(inp,encoding="utf-8",errors="surrogateescape") as f: data=f.read()
    lines=data.split("\n")
    if lines and lines[-1]=="": lines.pop()
    for line in lines:
        inq=False; commas=0; i=0
        while i<len(line):
            c=line[i]
            if c=='"':
                if inq and i+1<len(line) and line[i+1]=='"': i+=2; continue
                inq=not inq
            elif c==',' and not inq: commas+=1
            i+=1
        res.append(str(commas+1))
    open(out,"w").write("\n".join(res)+("\n" if res else ""))
