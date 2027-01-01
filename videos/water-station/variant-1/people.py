from kitv1 import *
s=skia.Surface(2000,1500);c=s.getCanvas();c.clear(C('#1746F2'))
K=dict
fig(c,0,'ate',260,260,.72,'happy',L=K(t=(60,300),k='open',b=-1,a=-95,s=-1),R=K(t=(470,880),k='fist',b=-1,a=160,s=-1))
fig(c,0,'ate',760,260,.72,'worry',L=K(t=(120,250),k='open',b=-1,a=-50,s=1),R=K(t=(420,900),k='pinch',b=-1,a=130,s=-1))
fig(c,0,'girl',1240,260,.72,'talk',L=K(t=(60,690),k='point',b=1,a=-160,s=1),R=K(t=(560,640),k='grip',b=-1,a=-80,s=-1))
fig(c,0,'kuya',1740,260,.72,'happy',L=K(t=(40,420),k='thumb',b=-1,a=-90+70,s=1),R=K(t=(400,860),k='grip',b=-1,a=180,s=1))
fig(c,0,'ate',260,1000,.72,'shock',L=K(t=(40,380),k='open',b=-1,a=-100,s=1),R=K(t=(560,380),k='open',b=1,a=-80,s=-1))
fig(c,0,'ate',780,1000,.72,'talk',L=K(t=(150,800),k='offer',b=1,a=-20,s=1),R=K(t=(450,800),k='offer',b=-1,a=200,s=-1))
fig(c,0,'ate',1300,1000,.72,'happy',L=K(t=(390,800),k='fist',b=1,a=-20,s=1),R=K(t=(210,830),k='fist',b=-1,a=195,s=-1))
bigarm(c,0,'girl',2000,1450,1700,1000,'point',1,a=-9,side=-1)
s.makeImageSnapshot().save('people.jpg',skia.kJPEG,88)
