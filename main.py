import glob,re
f,=glob.glob('/input/*')
open('/out'+f[3:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))))