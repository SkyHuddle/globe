from q_share_common import *
import vinyl, time
t=time.time(); L=pack('try1', vinyl.COUNTRIES, (0,430,1080,1800), seed=3); print(time.time()-t)
s=canvas(COL['EU'])
for k,x,y,w,a in L: stick(s.c,k,x/3,y/3,w/3,a,3,shade=0xFF3A1D00)
s.changed(); print(s.save(D+'_try.png'))
