"""Run from the venue directory with python3.12 -B replay.py."""
from pathlib import Path
import subprocess
import sys
from timeit import repeat

from checks import oracle, profile


example = Path('public/README.md').read_text().split('```python\n')[1].split('```')[0]
subprocess.run([sys.executable,'-B','-c',example],cwd='public',check=True)
print('readme example passed')
for obj,expected in [('{"jobs":[]}',0),('{"jobs":[[1,3,2],[0,2,2],[0,1,1]]}',3),
                     ('{"jobs":[[0,2,1],[0,2,1]]}',1)]:
    result=subprocess.run([sys.executable,'-B','solution.py'],cwd='public',check=True,
                          input=obj,text=True,capture_output=True)
    assert result.stdout == f'{expected}\n' and not result.stderr
    print(obj,expected,result.returncode)
for n in (6,10,14):
    jobs=[(i,i+1,1) for i in reversed(range(n))]
    direct=lambda:max(v for _,v,_ in oracle(jobs))
    compressed=lambda:profile(jobs).best
    assert direct() == compressed() == n
    print(n, 'touching; seconds per call, min of 3 runs')
    for count,fn in [(1,direct),(1000,compressed)]:
        print('direct' if count == 1 else 'compressed',
              min(repeat(fn,number=count,repeat=3))/count)
