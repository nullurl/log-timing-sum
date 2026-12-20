from re import*
from glob import*
f,=glob('/input/*')
open(f.replace('in','out'),'w').write(str(sum(map(int,findall(r'took=(\d+)ms',open(f).read())))))
