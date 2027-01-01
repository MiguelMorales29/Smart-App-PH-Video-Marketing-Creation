from kitv1 import *
s=skia.Surface(2000,1500);c=s.getCanvas();c.clear(C('#1746F2'))
K=dict
"""every hand we use, on both sides, to check the thumbs. Rule in kitv1.thumb"""
A=[('ate','happy',K(t=(20,330),k='open',b=-1,a=-95),K(t=(580,330),k='open',b=1,a=-85)),('ate','worry',K(t=(120,250),k='back',b=-1,a=-50),K(t=(474,262),k='back',b=1,a=-128)),
('girl','happy',K(t=(40,420),k='thumb',b=-1,a=-25),K(t=(560,420),k='thumb',b=1,a=205)),('kuya','happy',K(t=(60,830),k='offer',b=1,a=-20),K(t=(540,830),k='offer',b=-1,a=200)),
('ate','happy',K(t=(140,820),k='fist',b=1,a=10),K(t=(470,960),k='fist',b=-1,a=165)),('girl','happy',K(t=(120,850),k='pinch',b=1,a=62),K(t=(480,850),k='pinch',b=-1,a=118)),
('kuya','happy',K(t=(-10,905),k='grip',b=1,a=60),K(t=(600,905),k='grip',b=-1,a=120)),('girl','shock',K(t=(60,690),k='point',b=1,a=-160),K(t=(540,690),k='point',b=-1,a=-20))]
for i,(w,m,l,r) in enumerate(A):fig(c,0,w,260+i%4*490,260+i//4*740,.68,m,L=l,R=r,h=560,alive=False)
s.makeImageSnapshot().save('people.jpg',skia.kJPEG,88)
