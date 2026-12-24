from pathlib import Path
a=Path('../context-original')
s=(a/'install.py').read_text().replace('context-matters','evaluation-matters').replace('20261222work1','20261222cut2').replace('3:35','3:28').replace('3:51','3:35').replace('91cd0b52','9b4aa3d0').replace("version\": 1','version\": 2","version\": 2','version\": 3").replace('Context-Matters-v1','Evaluation-Matters-v2')
s=s.replace(" elif name=='course-assets/manifest.json':",'''  pairs.append(('A balance illustrates why higher stakes call for closer checks.', 'A balance illustrates why higher stakes call for closer checks. A student spots a missing outing and missing prices, then checks that all three outings fit a $50 budget.'))
 elif name=='course-assets/manifest.json':''')
Path('install.py').write_text(s)
s=(a/'course.cjs').read_text().replace("selectOption('prompt'","selectOption('evaluating'").replace("context-matters","evaluation-matters").replace("91cd0b52","9b4aa3d0").replace('length===57','length===58').replace('When you type','AI makes mistakes').replace('Luke and Nate','missing outing').replace('3:35','3:28').replace('Five specific sources','follow a three-step process').replace("v.currentTime>8","v.currentTime>34").replace("215.267","207.533").replace("214.7","207.0")
Path('course.cjs').write_text(s)
