from numpy import*
class Policy:
 phase=0
 def __init__(s,t,b,g,*_):s.g=g;s.c=s.f(t[0],b);s.home=next(s.c)
 step=lambda s,*x:s.c.send(x)
 def f(s,t,b):
  L,P,C=map(t.__eq__,'jmr');F=full(2,.035);H=array([[1.5*k,1.3,-.8,0,1,0]for k in(-L,L)]);Q=+H;i=0;N=angle;B=pi;D=1,1j,0;q,_,p,M=yield H
  def K(k,x,z,t,h=0):
   X,Y,Z,A=b[k];x-=X+1j*Y;r=abs(x);a=N(x)-.0014/r;j=(a-A+B)%(2*B)-B;g=h==C==0;r=r-h+1j*(z-Z-.123+.214*g);l=acos(clip(6.969*abs(r)**2-1.00774,-1,1));u=3.0406-N(r*(1.1324+exp(1j*l)));v=l-2.866;e=.0873-u-v+B/2*g;f=C*(N(R)-j)/sin(e)
   return j,u,v,f,e,(a-t+B*(1+L-L*k))%(2*B)-B if g else t-f*cos(e)
  while i<len(p):
   X,Y,Z,*A=s.g[i];X+=1j*Y;x=p[i]@D;R=M[i,::3]@D
   if abs(x-X)<.005*L*(R.real>=.998):i+=1;continue
   s.i=i;k=0;j=1*(x.real>0);u,v,t=L*A or(.025*P,0,0);o=u+1j*v-.01j*(v==-.002);j^=abs(X+o-b[j][0])*L>.35;t%=B-2*B*j
   while k<10:
    s.phase={0:'approach',4:'turn'*C}.get(k)
    if L*k==1 and abs(p[i]@D-x)>.013:s.phase='recover';k=9
    if k>8:y=H[j]
    elif C:j=...;r=.09*(k>7);x*=1-(k>1)*.2;y=K(0,x-R*(.235+r),Z,0),K(1,x+R*(.24+r),Z,-1.58*(k>3))
    elif k<4:y=K(j,x+o*R,(.115,.015)[0<k<3],N(R)+t)
    else:y=K(j,X+L*o,Z+.01*L+.025*P+(.134,.039,.002,.002)[k%4],t,(1-L)*(.2217-.0027*P))
    F[j]=(.011,.035)[P+C or k>8]*(k<2 or k>6);r=linspace([[1]],0,325<<(k==4))
    for Q[j]in y+(Q[j]-y)*r*r*(3-2*r):q,_,p,M=yield ravel(c_[Q+18*(Q-q[:16].reshape(2,8)[:,:6]),F])
    k+=1
   i+=1;i*=1-L
  while 1:s.phase='done';yield ravel(c_[H,F])
