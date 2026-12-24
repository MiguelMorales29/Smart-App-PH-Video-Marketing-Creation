"""Flat pieces for posters and for textures on 3D objects: burst, look-alike QR that no phone can open, and six feature icons."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motion-kit'))
from stills import *
import random
def surf(n,w,h,fn):
    os.makedirs(f'{HERE}/tex',exist_ok=True);z=skia.Surface(w,h);c=z.getCanvas();c.clear(0);fn(c,w,h);z.makeImageSnapshot().save(f'{HERE}/tex/{n}.png',skia.kPNG)
def fakeqr(c,x,y,s,col='#111111',seed=4,n=25,logo=None):
    """looks like a QR code but holds no address: only two finders are complete, so no phone can open it"""
    rd=random.Random(seed);q=s/n;p=P(col)
    def fi(i,j):c.drawRRect(rr(x+i*q,y+j*q,7*q,7*q,q*1.4),p);c.drawRRect(rr(x+(i+1)*q,y+(j+1)*q,5*q,5*q,q),P(WHITE));c.drawRRect(rr(x+(i+2)*q,y+(j+2)*q,3*q,3*q,q*.7),p)
    for i in range(n):
        for j in range(n):
            if (i<8 and j<8) or (i>n-9 and j<8) or (i<8 and j>n-9):continue
            if logo and abs(i-n/2+.5)<5 and abs(j-n/2+.5)<5:continue
            if rd.random()<.47:c.drawRRect(rr(x+i*q+.4,y+j*q+.4,q-.8,q-.8,q*.28),p)
    fi(0,0);fi(n-7,0);fi(0,n-7)
    for a,b in((1,4),(3,1),(5,5)):c.drawRect(RC(x+(n-7+a)*q,y+b*q,q,q),P(WHITE))     # break one finder
    if logo:pic(c,logo,x+s/2,y+s/2,w=q*8.4,r=q*1.6)
def star(c,x,y,R,r,n,col,rot=0,line=None):
    p=skia.Path()
    for i in range(n*2):a=math.pi*i/n+rot;q=R if i%2==0 else r;(p.moveTo if i==0 else p.lineTo)(x+q*math.cos(a),y+q*math.sin(a))
    p.close();c.drawPath(p,P(col) if not line else line)
def ic_qr(c,x,y):c.drawRRect(rr(x-105,y-105,210,210,30),P(WHITE));fakeqr(c,x-85,y-85,170,'#0B1633',7,17)
def ic_bell(c,x,y):
    p=skia.Path();p.moveTo(x-100,y+58);p.cubicTo(x-60,y+20,x-78,y-20,x-66,y-50);p.cubicTo(x-50,y-110,x+50,y-110,x+66,y-50);p.cubicTo(x+78,y-20,x+60,y+20,x+100,y+58);p.close();c.drawCircle(x,y+78,28,P('#0B1633'));c.drawPath(p,P('#FFD400'));c.drawPath(p,S('#0B1633',12));c.drawCircle(x+66,y-66,38,P('#FF2D3F'));text(c,'1',x+66,y-48,'BC',52,WHITE,'c')
def ic_stamp(c,x,y):
    for i in range(6):
        a=x-90+(i%3)*90;b=y-45+(i//3)*92;c.drawCircle(a,b,38,P(WHITE));c.drawCircle(a,b,38,S('#0B1633',7))
        if i<5:star(c,a,b,26,11,5,'#FF2D3F',-math.pi/2)
        else:text(c,'LIBRE',a,b+9,'BC',25,'#0B1633','c')
def ic_pos(c,x,y):
    c.drawRRect(rr(x-100,y-95,200,140,22),P('#0B1633'));c.drawRRect(rr(x-84,y-80,168,108,12),P('#2DE8B3'));text(c,'₱596',x,y-8,'BC',66,'#0B1633','c');c.drawRect(RC(x-24,y+45,48,28),P('#0B1633'));c.drawRRect(rr(x-80,y+68,160,24,12),P('#0B1633'))
def ic_web(c,x,y):
    c.drawRRect(rr(x-120,y-85,190,150,18),P(WHITE));c.drawRRect(rr(x-120,y-85,190,34,14),P('#0B1633'));[c.drawCircle(x-102+i*20,y-68,6,P(WHITE)) for i in range(3)];c.drawRRect(rr(x-104,y-34,158,46,8),P('#FF6A2B'));c.drawRRect(rr(x-104,y+22,72,30,8),P('#C9D2E6'));c.drawRRect(rr(x-20,y+22,72,30,8),P('#C9D2E6'));c.drawRRect(rr(x+30,y-60,96,170,20),P('#0B1633'));c.drawRRect(rr(x+38,y-50,80,150,14),P('#0047FF'));c.drawRRect(rr(x+54,y-10,48,48,14),P(WHITE))
def ic_inv(c,x,y):
    for i,(l,o) in enumerate((('Pandesal',1),('Monay',1),('Ensaymada',0))):
        yy=y-92+i*66;c.drawRRect(rr(x-130,yy,260,56,18),P(WHITE));text(c,l,x-112,yy+38,'BC',34,'#0B1633');c.drawRRect(rr(x+56,yy+12,60,32,16),P('#0FA968' if o else '#FF2D3F'));c.drawCircle(x+(100 if o else 72),yy+28,12,P(WHITE))
