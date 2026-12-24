from pathlib import Path
p=Path("prepare.py")
import ast,sys
s=p.read_text();l=next(l for l in s.splitlines() if l.startswith(' fixes='))
a=ast.literal_eval(l.split('=',1)[1]);a[int(sys.argv[1])]=list(zip(sys.argv[2::2],sys.argv[3::2]));p.write_text(s.replace(l,' fixes='+repr(a)))
