import math,random,struct,wave,sys
R=44100;N=R*10;b=[0.0]*N;random.seed(4)
def add(t0,d,f,v,a=.01,r=.03):
    for i in range(int(d*R)):
        t=i/R;e=min(1,t/a,(d-t)/r);k=int(t0*R)+i
        if 0<=k<N:b[k]+=v*max(e,0)*f(t)
sin=lambda f:lambda t:math.sin(2*math.pi*f*t)
ring=lambda t:(math.sin(2*math.pi*440*t)+math.sin(2*math.pi*480*t))/2
bell=lambda f:lambda t:math.exp(-5*t)*(math.sin(2*math.pi*f*t)+.3*math.sin(4*math.pi*f*t))
add(0.05,.85,ring,.3);add(1.15,.75,ring,.3)
add(2.0,.22,sin(240),.45);add(2.28,.32,sin(180),.45)
add(3.65,.5,ring,.25);add(4.2,.5,bell(520),.22)
lp=0
for i in range(int(.55*R)):
    lp+=.08*(random.uniform(-1,1)-lp);t=i/R;b[int(5.05*R)+i]+=1.1*lp*math.sin(math.pi*t/.55)
add(5.55,.32,ring,.25);add(5.9,.7,bell(784),.3)
add(6.9,.8,bell(880),.3);add(7.05,.9,bell(1175),.3)
for f in(392,494,587,784):add(8.45,1.5,lambda t,f=f:math.exp(-1.8*t)*math.sin(2*math.pi*f*t),.13,.02,.4)
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,R,N,'NONE',''))
w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,x))*32000)) for x in b));w.close()
