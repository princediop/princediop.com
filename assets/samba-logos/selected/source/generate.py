"""Draws the selected Samba logos and banners into ../svg. Run: python3 generate.py (no dependencies)."""
import math, os
W=os.path.dirname('.'); OUT=W+'/../svg'
L={}
def add(k,defs,body): L[k]=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000"><defs>{defs}</defs>{body}</svg>'
def bg(c): return f'<rect width="1000" height="1000" fill="{c}"/>'
f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def pts(P,close=True): return 'M'+'L'.join(f'{f(x)} {f(y)}' for x,y in P)+('Z' if close else '')
def star4(cx,cy,R,k=.13,rot=0):
    # four-point sparkle with concave sides
    d=''
    for i in range(4):
        a=rot+math.radians(90*i-90); b=a+math.radians(90)
        p=(cx+R*math.cos(a),cy+R*math.sin(a)); q=(cx+R*math.cos(b),cy+R*math.sin(b))
        m=(cx+R*k*math.cos((a+b)/2),cy+R*k*math.sin((a+b)/2))
        d+=('M' if i==0 else 'L')+f'{f(p[0])} {f(p[1])}'+f'Q{f(m[0])} {f(m[1])} {f(q[0])} {f(q[1])}'
    return d+'Z'
def lin(id,stops,x1=0,y1=1000,x2=1000,y2=0):
    return f'<linearGradient id="{id}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
MINT,VIO,PINK,YEL,BLUE='#7EF0B0','#9A40EA','#E46FA6','#FFE79A','#7096FF'

# ---- drawn letters: centre-line skeletons, r = half x-height ----
def lett(ch,x,y,r,w):
    """returns (path, advance) ; y = centre of x-height; x = left ink edge"""
    h=w/2; c=x+h
    if ch=='a': return f'M{f(c+2*r)} {f(y)}A{r} {r} 0 1 1 {f(c)} {f(y)}A{r} {r} 0 1 1 {f(c+2*r)} {f(y)}M{f(c+2*r)} {f(y-r-h)}V{f(y+r+h)}M{f(c+r)} {f(y-r)}H{f(c+2*r)}M{f(c+r)} {f(y+r)}H{f(c+2*r)}', 2*r+w
    if ch=='b': return f'M{f(c)} {f(y)}A{r} {r} 0 1 1 {f(c+2*r)} {f(y)}A{r} {r} 0 1 1 {f(c)} {f(y)}M{f(c)} {f(y-r-h-.95*r)}V{f(y+r+h)}M{f(c+r)} {f(y+r)}H{f(c)}', 2*r+w
    if ch=='m':
        q=r*.80
        return f'M{f(c)} {f(y+r+h)}V{f(y-r-h)}M{f(c)} {f(y-r)}H{f(c+q)}M{f(c)} {f(y-r+q)}A{f(q)} {f(q)} 0 0 1 {f(c+2*q)} {f(y-r+q)}V{f(y+r+h)}M{f(c+2*q)} {f(y-r+q)}A{f(q)} {f(q)} 0 0 1 {f(c+4*q)} {f(y-r+q)}V{f(y+r+h)}', 4*q+w
    if ch=='s':
        q=r/2; s=r*.62
        # soft s: two half circles joined by a level spine
        X0=x+h+q-.0*r
        return f'M{f(X0+s+q*.9)} {f(y-r)}H{f(X0)}A{f(q)} {f(q)} 0 0 0 {f(X0)} {f(y)}H{f(X0+s)}A{f(q)} {f(q)} 0 0 1 {f(X0+s)} {f(y+r)}H{f(X0-q*.9)}', 2*q+s+w
def word(t,x,y,r,w,gap):
    d='';X=x
    for ch in t:
        p,a=lett(ch,X,y,r,w); d+=p; X+=a+gap
    return d,X-gap-x

# 1A gradient word on black: tall stadium letters
def tall(t,r,v,w,gap):
    h=w/2;X=0;d=''
    T,B=-v,v   # straight part runs T..B, bowls beyond
    top,bot=T-r-h,B+r+h
    for ch in t:
        c=X+h
        bowl=lambda c:f'M{f(c)} {f(T)}A{r} {r} 0 0 1 {f(c+2*r)} {f(T)}V{f(B)}A{r} {r} 0 0 1 {f(c)} {f(B)}Z'
        if ch=='a': d+=bowl(c)+f'M{f(c+2*r)} {f(top)}V{f(bot)}M{f(c+r)} {f(T-r)}H{f(c+2*r)}M{f(c+r)} {f(B+r)}H{f(c+2*r)}'; a=2*r+w
        if ch=='b': d+=bowl(c)+f'M{f(c)} {f(top-1.25*r)}V{f(bot)}M{f(c+r)} {f(B+r)}H{f(c)}'; a=2*r+w
        if ch=='m':
            q=r*.86; d+=f'M{f(c)} {f(bot)}V{f(top)}M{f(c)} {f(T-r)}H{f(c+q)}M{f(c)} {f(T-r+q)}A{f(q)} {f(q)} 0 0 1 {f(c+2*q)} {f(T-r+q)}V{f(bot)}M{f(c+2*q)} {f(T-r+q)}A{f(q)} {f(q)} 0 0 1 {f(c+4*q)} {f(T-r+q)}V{f(bot)}'; a=4*q+w
        if ch=='s':
            q=(r+v)/2; s_=r*.35; x0=c+q
            d+=f'M{f(x0+s_+q*.92)} {f(T-r)}H{f(x0)}A{f(q)} {f(q)} 0 0 0 {f(x0)} 0H{f(x0+s_)}A{f(q)} {f(q)} 0 0 1 {f(x0+s_)} {f(B+r)}H{f(x0-q*.92)}'; a=2*q+s_+w
        X+=a+gap
    return d,X-gap,top-1.25*r,bot
r,w=56,58; d,tw,tp,bt=tall('samba',r,40,w,19); k=864/tw
add('1a-gradient-word',lin('g',[(0,PINK),(.45,VIO),(1,MINT)],0,60,tw,-60),bg('#0B0B10')+f'<g transform="translate(68 {500-(tp+bt)/2*k+20:.1f}) scale({k:.4f})"><path d="{d}" fill="none" stroke="url(#g)" stroke-width="{w}"/></g>')

# 1B stacked word, star in the sixth seat
r,w=88,76; g=16
d1,w1=word('sam',0,0,r,w,g); d2,w2=word('ba',0,0,r,w,g); k=760/w1
rowh=(2*r+w); y1=0; y2=rowh+ .95*r+30
top=-rowh/2; bot=y2+rowh/2; ty=500-(top+bot)/2*k
sx=(w2+g+w1)/2+6; sR=(w1-w2-g)/2-2
add('1b-stacked-star',lin('g',[(0,'#FF7A45'),(.5,'#FF4F58'),(1,'#9440F0')]),bg('url(#g)')+f'<g transform="translate(120 {ty:.1f}) scale({k:.4f})"><path d="{d1}" fill="none" stroke="#fff" stroke-width="{w}"/><path transform="translate(0 {y2:.1f})" d="{d2}" fill="none" stroke="#fff" stroke-width="{w}"/><path d="{star4(sx,y2,sR,.16)}" fill="#FFE98A"/></g>')

# 1C poster lettering warped to a dance wave
def arc(cx,cy,rx,ry,a0,a1,n=24): return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
s=.13 # slit (x units of a unit-wide cell)
sy=.045
glyph={
 'S':[[*arc(.5,.16,.5,.16,180,360,48),(1,.33),(.60,.33),(.60,.20),(.47,.20),(.47,.33),*[(0.47+.0*i,.33) for i in range(1)],*arc(.62,.33,.15,.07,180,90),*arc(.6,.56,.4,.16,270,360),(1,.84),*arc(.5,.84,.5,.16,0,180,48),(0,.67),(.40,.67),(.40,.80),(.53,.80),(.53,.67),*arc(.38,.67,.15,.07,0,-90),*arc(.4,.44,.4,.16,90,180)]],
 'A':[[(0,1),*arc(.5,.2,.5,.2,180,360,48),(1,1),(.565,1),(.565,.70),(.435,.70),(.435,1)],[*arc(.5,.27,.065,.05,180,360),(.565,.56),(.435,.56)]],
 'M':[[(0,1),(0,0),(.34,0),(.5,.34),(.66,0),(1,0),(1,1),(.70,1),(.70,.42),(.55,.80),(.45,.80),(.30,.42),(.30,1)]],
 'B':[[(0,0),*arc(.5,.2,.5,.2,270,360),(1,.36),*arc(.80,.36,.2,.13,0,70),*arc(.80,.64,.2,.13,-70,0),(1,.8),*arc(.5,.8,.5,.2,0,90),(0,1)],[(.435,.19),*arc(.50,.24,.065,.05,270,360),(.565,.39),(.435,.39)],[(.435,.60),(.565,.60),*arc(.50,.76,.065,.05,0,90),(.435,.81)]],
}
def env(u): # u 0..1 across; returns top,bottom
    return 150+95*math.sin(2*math.pi*(u*1.0+.02)), 850+95*math.sin(2*math.pi*(u*1.0+.02)+.9)
def warp(P,x0,x1):
    out=[]
    n=len(P)
    for i in range(n):
        a,b=P[i],P[(i+1)%n]; m=max(1,int(math.hypot((b[0]-a[0])*40,(b[1]-a[1])*20)))
        for j in range(m):
            x=a[0]+(b[0]-a[0])*j/m; y=a[1]+(b[1]-a[1])*j/m
            X=x0+(x1-x0)*x; t,bm=env((X-70)/860); out.append((X,t+(bm-t)*y))
    return pts(out)
ws=[1,1,1.32,1,1.02]; gap=22; unit=(860-4*gap)/sum(ws); X=70; d=''
for ch,ww in zip('SAMBA',ws):
    for P in glyph[ch]: d+=warp(P,X,X+unit*ww)
    X+=unit*ww+gap
add('1c-poster-wave','',bg('#F0421C')+f'<path d="{d}" fill="#FFE9C7" fill-rule="evenodd"/>')

# ---- S skeleton: sampled centre line ----
def scl(cx,cy,R,sx=1.0,a0=-28,n=160,flat=0):
    """two stacked arcs; start upper right, end lower left. a0 = start angle"""
    P=[]
    for i in range(n+1):
        a=math.radians(a0-(270+a0+0)*i/n) if False else None
    # upper circle centre (cx,cy-R): from angle a0 counter-clockwise (screen) to 90deg (bottom)
    sweep=360+a0-90
    for i in range(n+1):
        t=math.radians(a0-sweep*i/n); P.append((cx+sx*R*math.cos(t),cy-R+R*math.sin(t)))
    for i in range(1,n+1):
        t=math.radians(-90+sweep*i/n); P.append((cx+sx*R*math.cos(t),cy+R+R*math.sin(t)))
    return P
def offset(P,o):
    Q=[]
    for i,(x,y) in enumerate(P):
        a=P[max(0,i-1)];b=P[min(len(P)-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1
        Q.append((x-dy/l*o,y+dx/l*o))
    return Q
def mix(a,b,t):
    A=[int(a[i:i+2],16) for i in (1,3,5)];B=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#%02X%02X%02X'%tuple(round(p+(q-p)*t) for p,q in zip(A,B))

# 2A rhythm lines S
P=scl(500,500,155,1.22,-20); d=''
for o in (-69,-23,23,69): d+=pts(offset(P,o),False)
add('2a-rhythm-lines',lin('g',[(0,MINT),(.5,VIO),(1,PINK)],560,130,440,870),bg('#000')+f'<path d="{d}" fill="none" stroke="url(#g)" stroke-width="25" stroke-linecap="round" stroke-linejoin="round"/>')

# 2B big S with the star seated in its opening
P=scl(478,512,150,1.2,-62)
add('2b-star-seat',lin('g',[(0,'#FF7A45'),(.5,'#FF4F58'),(1,'#9440F0')]),bg('url(#g)')+f'<path d="{pts(P,False)}" fill="none" stroke="#fff" stroke-width="150"/><path d="{star4(715,318,138,.14)}" fill="#7EF5C0"/>')

# 2C ticket S
def ticketS(cx,cy,W_,H,c,slot,depth):
    x0,x1,y0,y1=cx-W_/2,cx+W_/2,cy-H/2,cy+H/2; h=slot/2; u=y0+H*.335; l=y0+H*.665
    return (f'M{f(x0+c)} {f(y0)}H{f(x1-c)}A{c} {c} 0 0 1 {f(x1)} {f(y0+c)}V{f(u-h)}H{f(x1-depth)}A{f(h)} {f(h)} 0 0 0 {f(x1-depth)} {f(u+h)}H{f(x1)}V{f(y1-c)}A{c} {c} 0 0 1 {f(x1-c)} {f(y1)}H{f(x0+c)}A{c} {c} 0 0 1 {f(x0)} {f(y1-c)}V{f(l+h)}H{f(x0+depth)}A{f(h)} {f(h)} 0 0 0 {f(x0+depth)} {f(l-h)}H{f(x0)}V{f(y0+c)}A{c} {c} 0 0 1 {f(x0+c)} {f(y0)}Z')
add('2c-ticket-s','',bg('#CDB8FF')+f'<path transform="rotate(-8 500 500)" d="{ticketS(500,500,560,660,130,84,312)}" fill="#1C0B3B"/>')

# 3A burst with a beat
n=16; lens=[1,.47,.74,.47]; d=''
for i in range(n):
    a=2*math.pi*i/n-math.pi/2; R=390*lens[i%4]; hw=.125
    d+=pts([(500+R*math.cos(a),500+R*math.sin(a)),(500+100*math.cos(a+hw*1.7),500+100*math.sin(a+hw*1.7)),(500,500),(500+100*math.cos(a-hw*1.7),500+100*math.sin(a-hw*1.7))])
add('3a-beat-burst','',bg('#000')+f'<path d="{d}" fill="#fff"/>')

# 3B folded four-point star
R,m=410,128; body=''
cols=[(MINT,'#3FC98A'),(YEL,'#F5B84A'),(PINK,'#C23B7E'),('#B45CFF','#7424C9')]
for i,(c1,c2) in enumerate(cols):
    a=math.radians(90*i-90); tip=(500+R*math.cos(a),500+R*math.sin(a))
    for sgn,c in ((-1,c1),(1,c2)):
        b=a+sgn*math.pi/4; body+=f'<path d="{pts([(500,500),tip,(500+m*math.cos(b),500+m*math.sin(b))])}" fill="{c}" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>'
add('3b-folded-star','',bg('#000')+body)

# 3C star split by an S
sd=star4(500,500,440,.44); C=scl(500,500,100,1.3,-72)
a,b=C[0],C[1]; z,y_=C[-1],C[-2]
ext=lambda p,q,l:(p[0]+(p[0]-q[0])/math.hypot(p[0]-q[0],p[1]-q[1])*l,p[1]+(p[1]-q[1])/math.hypot(p[0]-q[0],p[1]-q[1])*l)
C=[ext(a,b,420)]+C+[ext(z,y_,420)]
right=pts(C+[(0,1000),(1000,1000)])
add('3c-star-s',f'<clipPath id="c"><path d="{sd}"/></clipPath>',bg('#0F5B3E')+f'<g clip-path="url(#c)"><rect width="1000" height="1000" fill="#FFC533"/><path d="{right}" fill="#FF6A3D"/><path d="{pts(C,False)}" fill="none" stroke="#0F5B3E" stroke-width="50" stroke-linejoin="round"/></g><path d="{sd}" fill="none" stroke="#0F5B3E" stroke-width="3"/>')

# 4A one-line script
def cr(P,a=.5,n=14):
    out=[];Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1:i+3]
        for j in range(n):
            t=j/n
            out.append(tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in (0,1)))
    return out+[P[-1]]
S=[(-.35,.12),(.1,.42),(.48,.98),(.62,1.02),(.66,.72),(.74,.36),(.62,.05),(.3,-.02),(.12,.14),(.3,.24),(.8,.1),(1.2,.3)]
A=[(1.55,.86),(1.95,1.0),(1.6,1.04),(1.22,.72),(1.12,.28),(1.35,0),(1.7,.22),(1.98,.92),(1.93,.35),(2.1,.02),(2.38,.3)]
def at(ox,P): return [(ox+x,y) for x,y in P]
aP=[(.1,.62),(.5,1.0),(.92,.86),(.5,1.0),(.06,.6),(.12,.14),(.42,-.02),(.8,.36),(.98,.92),(.95,.36),(1.14,-.01),(1.42,.2)]
S=[(-.55,.02),(-.1,.36),(.36,.96),(.5,1.03),(.56,.76),(.8,.36),(.62,.0),(.22,.02),(.08,.2),(.22,.02),(.62,-.03),(1.02,.14)]
M=[(.16,.94),(.12,.0),(.2,.56),(.55,1.0),(.8,.72),(.76,.0),(.86,.56),(1.2,1.0),(1.45,.72),(1.42,.26),(1.62,-.01),(1.9,.2)]
B=[(.32,1.0),(.62,1.75),(.5,2.08),(.27,1.84),(.16,1.1),(.12,.34),(.44,-.02),(.92,.2),(1.06,.66),(.88,.99),(.66,.84),(.8,.6),(1.2,.6)]
def smooth(P,step=.02,sig=.085):
    # even spacing, then a soft blur along the line: removes wobble, keeps the gesture
    Q=[P[0]];acc=0
    for a,b in zip(P,P[1:]):
        l=math.hypot(b[0]-a[0],b[1]-a[1]);t=step-acc
        while t<=l: Q.append((a[0]+(b[0]-a[0])*t/l,a[1]+(b[1]-a[1])*t/l));t+=step
        acc=l-(t-step)
    n=int(3*sig/step);K=[math.exp(-(i*step/sig)**2/2) for i in range(-n,n+1)];o=[]
    for i in range(len(Q)):
        m=min(i,len(Q)-1-i,n);k=K[n-m:n+m+1];s=sum(k)
        o.append(tuple(sum(w*Q[i+j-m][c] for j,w in enumerate(k))/s for c in (0,1)))
    return o
skel=smooth(cr(S+at(1.22,aP)+at(2.86,M)+at(4.76,B)+at(6.2,aP[:-1]+[(1.6,.34)])))
sk=[(x+.2*y,-y*1.22) for x,y in skel]
def fit(P,w,cx=500,cy=500):
    xs=[p[0] for p in P];ys=[p[1] for p in P];k=w/(max(xs)-min(xs));mx=(max(xs)+min(xs))/2;my=(max(ys)+min(ys))/2
    return [(cx+(x-mx)*k,cy+(y-my)*k) for x,y in P]
add('4a-one-line','',bg('#000')+f'<path d="{pts(fit(sk,860),False)}" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>')

# 4B pinwheel of ticket stubs, star left in the middle
def ticket(x,y,w,h,c,n,at=.5):
    m=x+w*at
    return f'M{f(x+c)} {f(y)}H{f(m-n)}A{n} {n} 0 0 0 {f(m+n)} {f(y)}H{f(x+w-c)}A{c} {c} 0 0 1 {f(x+w)} {f(y+c)}V{f(y+h-c)}A{c} {c} 0 0 1 {f(x+w-c)} {f(y+h)}H{f(m+n)}A{n} {n} 0 0 0 {f(m-n)} {f(y+h)}H{f(x+c)}A{c} {c} 0 0 1 {f(x)} {f(y+h-c)}V{f(y+c)}A{c} {c} 0 0 1 {f(x+c)} {f(y)}Z'
body=''
for i,c in enumerate(['#FF5A3C','#FFC533','#2FD08A','#FF8FC4']):
    x,y,w_,h_=164,196,412,200
    body+=f'<g transform="rotate({90*i} 500 500)"><path d="{ticket(x,y,w_,h_,40,30,.3)}" fill="{c}"/><path d="M{x+w_*.3} {y+52}V{y+h_-40}" stroke="#24103F" stroke-width="13" stroke-linecap="round" stroke-dasharray="0 32"/></g>'
add('4b-ticket-pinwheel','',bg('#24103F')+f'<g transform="rotate(-14 500 500)">{body}<path d="{star4(500,500,104,.16)}" fill="#fff"/></g>')

# 4C the dancing ticket
ink='#24103F'
def sideticket(x,y,w,h,c,n):
    m=y+h*.5
    return f'M{x+c} {y}H{x+w-c}A{c} {c} 0 0 1 {x+w} {y+c}V{m-n}A{n} {n} 0 0 0 {x+w} {m+n}V{y+h-c}A{c} {c} 0 0 1 {x+w-c} {y+h}H{x+c}A{c} {c} 0 0 1 {x} {y+h-c}V{m+n}A{n} {n} 0 0 0 {x} {m-n}V{y+c}A{c} {c} 0 0 1 {x+c} {y}Z'
add('4c-dancing-ticket','',bg('#FF6B3D')+f'''<g fill="none" stroke="{ink}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round">
<path d="M430 660C420 740 400 790 330 830L262 806"/><path d="M590 640C650 700 700 740 672 800C655 838 650 850 652 878H742"/><path d="M340 462C200 462 126 420 128 290"/><path d="M660 374C810 374 868 310 846 190"/></g>
<g transform="rotate(-9 500 420)"><path d="{sideticket(228,150,544,530,96,62)}" fill="#FFE9C7"/><circle cx="410" cy="376" r="42" fill="{ink}"/><circle cx="590" cy="376" r="42" fill="{ink}"/><path d="M392 480C430 580 570 580 608 480Z" fill="{ink}" stroke="{ink}" stroke-width="28" stroke-linejoin="round"/></g>''')

# 5A green slot, fine white word like its neighbours
def wide(x,y,h,w):
    d='';X=x;q=h/2;a=h*1.02
    d+=f'M{f(X+a*.92)} {f(y-q)}H{f(X+q/2)}A{f(q/2)} {f(q/2)} 0 0 0 {f(X+q/2)} {f(y)}H{f(X+a*.92-q/2)}A{f(q/2)} {f(q/2)} 0 0 1 {f(X+a*.92-q/2)} {f(y+q)}H{f(X)}'; X+=a*.92+h*.30
    A=lambda X:f'M{f(X)} {f(y+q)}L{f(X+a*.5)} {f(y-q)}L{f(X+a)} {f(y+q)}'
    d+=A(X);X+=a+h*.32
    d+=f'M{f(X)} {f(y+q)}V{f(y-q)}L{f(X+a*.56)} {f(y+q*.55)}L{f(X+a*1.12)} {f(y-q)}V{f(y+q)}';X+=a*1.12+h*.36
    d+=f'M{f(X)} {f(y-q)}H{f(X+a*.8-q/2)}A{f(q/2)} {f(q/2)} 0 0 1 {f(X+a*.8-q/2)} {f(y)}H{f(X)}M{f(X+a*.8-q/2)} {f(y)}A{f(q/2)} {f(q/2)} 0 0 1 {f(X+a*.8-q/2)} {f(y+q)}H{f(X)}V{f(y-q)}';X+=a*.8+h*.28
    d+=f'M{f(X-a*.8-h*.28)} {f(y+q)}V{f(y-q)}h{f(q)}M{f(X-a*.8-h*.28+q)} {f(y+q)}h{f(-q)}V{f(y)}'; d+=A(X);X+=a
    return d,X-x
d,tw=wide(0,0,100,22);k=770/tw
add('5a-green-slot','',bg('#0A7A4B')+f'<g transform="translate(115 500) scale({k:.4f})"><path d="{d}" fill="none" stroke="#fff" stroke-width="24" stroke-linejoin="round"/></g>')

# 5B folded ribbon S on gold
x0,x1=270,730; t=190; ys=[160,325,490,655]
seg=lambda xa,ya,xb,yb,c:f'<path d="{pts([(xa,ya),(xb,yb),(xb,yb+t),(xa,ya+t)])}" fill="{c}"/>'
add('5b-folded-gold','',bg('#FFB81C')+seg(x1,ys[0],x0,ys[1],'#0B0B4A')+seg(x0,ys[1],x1,ys[2],'#E8541E')+seg(x1,ys[2],x0,ys[3],'#0B0B4A'))

# 5C four-colour quarters
u=224; Y=500-336
def quarter(cx,cy,q,c):
    a=[(1,0),(0,1),(-1,0),(0,-1)]; p=a[q];n=a[(q+1)%4]
    return f'<path d="M{cx} {cy}L{cx+u*p[0]} {cy+u*p[1]}A{u} {u} 0 0 1 {cx+u*n[0]} {cy+u*n[1]}Z" fill="{c}" stroke="{c}" stroke-width="2.5"/>'
rd,gr,bl,ye='#F0502E','#FFF1DC','#4A97E0','#FFB81C'
add('5c-four-quarters','',bg('#000')+quarter(500,Y+u,2,rd)+quarter(500,Y+u,3,gr)+quarter(500,Y+u,1,bl)+quarter(500,Y+2*u,3,ye)+quarter(500,Y+2*u,0,rd)+quarter(500,Y+2*u,1,gr))

L.clear()
G,Y,O='#0F5B3E','#FFC533','#FF6A3D'; INK,LIL='#1C0B3B','#CDB8FF'

import itertools
K='#000000'; VI='#7B4DFF'; OR='#FF7A2F'; PE='#FFC9A3'; PK='#FF5C8A'; DV='#5B2BE0'; AM='#FFB23E'
def S5(cs,u=240,cx=500,cy=500,sw=2.5):
    y0=cy-1.5*u; out=''
    a=[(1,0),(0,1),(-1,0),(0,-1)]
    for (dy,q),c in zip([(1,2),(1,3),(1,1),(2,3),(2,0),(2,1)],cs):
        y=y0+dy*u;p=a[q];n=a[(q+1)%4]
        out+=f'<path d="M{f(cx)} {f(y)}L{f(cx+u*p[0])} {f(y+u*p[1])}A{f(u)} {f(u)} 0 0 1 {f(cx+u*n[0])} {f(y+u*n[1])}Z" fill="{c}" stroke="{c}" stroke-width="{sw}"/>'
    return out
# order: top-left, top-right, mid-left, mid-right, bottom-right, bottom-left
OPT={'a':[VI,LIL,OR,VI,OR,LIL],'b':[LIL,OR,VI,LIL,VI,OR],'c':[VI,OR,LIL,AM,VI,PK],'d':[OR,LIL,VI,OR,VI,LIL],'e':[VI,OR,VI,LIL,LIL,OR],'f':[LIL,VI,LIL,OR,OR,VI]}
def S2(c,cx=500,cy=500,k=1,rot=-8,cr=165): return f'<path transform="translate({f(cx)} {f(cy)}) rotate({rot}) scale({k:.4f}) translate(-500 -500)" d="{ticketS(500,500,560,660,cr,84,312)}" fill="{c}"/>'

# ======== selected direction: logos and banners ========
V5='#6B35F5'
MULTI=OPT['b']
def solid5(c,u,cx,cy):
    y=cy-1.5*u; a=lambda x,yy:f'A{f(u)} {f(u)} 0 0 1 {f(x)} {f(yy)}'
    return f'<path fill="{c}" d="M{f(cx)} {f(y)}{a(cx+u,y+u)}H{f(cx)}{a(cx+u,y+2*u)}{a(cx,y+3*u)}{a(cx-u,y+2*u)}H{f(cx)}{a(cx-u,y+u)}{a(cx,y)}Z"/>'
def svg(w,h,b,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{b}"/>{body}</svg>'
WORD=S+at(1.22,aP)+at(2.86,M)+at(4.76,B)+at(6.2,aP[:-1]+[(1.6,.34)])
slant=lambda P:[(x+.2*y,-y*1.22) for x,y in P]
def script(c,w,h,wordw,edge):
    core=slant(smooth(cr(WORD))); xs=[p[0] for p in core]; ys=[p[1] for p in core]
    k=wordw/(max(xs)-min(xs)); mx=(max(xs)+min(xs))/2; my=(max(ys)+min(ys))/2
    P=core
    if edge:
        n=int(w/2/k)+3; wave=lambda d:.30+.34*math.sin(d*1.15-.95)
        left=[(-.55-d*.5,wave(d*.5)) for d in range(2*n,1,-1)]; e=WORD[-1]
        right=[(e[0]+d*.5,.30+.34*math.sin(d*.575+.12)) for d in range(2,2*n)]
        P=slant(smooth(cr(left+WORD+right)))
    return f'<path d="{pts([(w/2+(x-mx)*k,h/2+(y-my)*k) for x,y in P],False)}" fill="none" stroke="{c}" stroke-width="{f(wordw*.0349)}" stroke-linecap="round" stroke-linejoin="round"/>'
def row(w,h,draw,step):
    n=int(w/2/step)+2; return ''.join(draw(w/2+i*step,i) for i in range(-n,n+1) if i)
OUTF={}
TH={'purple':(LIL,INK,'#BDA4FA'),'black':(K,LIL,'#1D1530')}
SZ={'company':(1128,191),'profile':(1584,396)}
for t,(b,c,tone) in TH.items():
    OUTF[f'logos/2c-{t}']=svg(1000,1000,b,S2(c))
    OUTF[f'logos/4a-{t}']=svg(1000,1000,b,script(c,1000,1000,860,False))
    for z,(w,h) in SZ.items():
        k=h*.66/690; st=h*.84
        OUTF[f'banners/2c-{t}-{z}']=svg(w,h,b,row(w,h,lambda x,i:S2(tone,x,h/2,k,-8 if i%2==0 else 8),st)+S2(c,w/2,h/2,k))
        OUTF[f'banners/4a-{t}-{z}']=svg(w,h,b,script(c,w,h,h*1.95,True))
OUTF['logos/4a-white-on-black']=svg(1000,1000,K,script('#FFFFFF',1000,1000,860,False))
for z,(w,h) in SZ.items(): OUTF[f'banners/4a-white-on-black-{z}']=svg(w,h,K,script('#FFFFFF',w,h,h*1.95,True))
for nm,(b,main,tone) in {'5c-solid-purple':(LIL,lambda u,x,y:solid5(V5,u,x,y),'#BDA4FA'),'5c-multicolor-black':(K,lambda u,x,y:S5(MULTI,u,x,y,u/300),'#1D1530')}.items():
    OUTF[f'logos/{nm}']=svg(1000,1000,b,main(240,500,500))
    for z,(w,h) in SZ.items():
        u=h*.68/3; OUTF[f'banners/{nm}-{z}']=svg(w,h,b,row(w,h,lambda x,i:solid5(tone,u,x,h/2),u*2.75)+main(u,w/2,h/2))
if __name__=='__main__':
    here=os.path.dirname(os.path.abspath(__file__))
    for k_,v in OUTF.items():
        p=os.path.join(here,'..','svg',k_+'.svg'); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(v)
