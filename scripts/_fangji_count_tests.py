import os, unittest, importlib.util
tot=0; rows=[]
for f in sorted(os.listdir("tests")):
    if not (f.startswith("test") and f.endswith(".py")): continue
    mod=f[:-3]; path=os.path.join("tests", f)
    try:
        spec=importlib.util.spec_from_file_location("tmp_"+mod, path)
        m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        n=unittest.TestLoader().loadTestsFromModule(m).countTestCases()
        tot+=n; rows.append((mod,n,""))
    except Exception as e:
        rows.append((mod,-1,repr(e)[:60]))
print("TOTAL=",tot)
for r in rows: print("%-42s %5s %s"%r)
