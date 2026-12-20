import os,re
os.chdir('/input')
f,=os.listdir()
open('../output/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))