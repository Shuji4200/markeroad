import langs as L,runpy,sys,io,contextlib,json
o=L.report;L.report=lambda:None
with contextlib.redirect_stdout(io.StringIO()): runpy.run_path('build.py')
m=list(dict.fromkeys(L.BY['en'].miss));json.dump(m,open('/tmp/segs.json','w'),ensure_ascii=False)
for i,x in enumerate(m): print(i,x.replace('\n','⏎'))
