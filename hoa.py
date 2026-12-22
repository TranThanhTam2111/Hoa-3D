import sys
from pathlib import Path
from math import sin, cos, pi, tau
import random

sys.path.insert(0, str(Path(__file__).resolve().parent / ".deps"))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import pyglet
from pyglet.gl import *
from pyglet.graphics.shader import Shader, ShaderProgram

rng = random.Random(42)
alphabet = 'roseilybumpafntwhgv'
points = []
contours = []
X,Y,Z = np.eye(3)
def radial(a):
    return cos(a)*X + sin(a)*Z

def dot(p, color, word, i, size=6, kind=0, edge=False):
    if edge: size=-1.95 if word in ("rose", "lily", "bloom") else -3.1
    points.append((*p, *color, alphabet.index(word[i%len(word)]), size, kind, rng.random()))

def trace(track, p):
    if track:
        start=track[-1]
        count=int(np.ceil(np.linalg.norm(p-start)/.75))
        for i in range(1,count):
            contours.append((*(start+(p-start)*(i/count)),*points[-1][3:]))
    track.append(p)

def grid(n):
    return np.linspace(0,1,n)

for j,t in enumerate(grid(106)):
    y=-289+344*t
    r=32+abs(y+201)*(.58 if y<-201 else .78)
    n=int(tau*r/3.1)
    for i in range(n):
        a=tau*i/n
        fold=cos(4*a+.55)
        peak=(1-abs(sin(2*a+.275)))**1.5
        h=y+(35*peak-10)*t**5+6*cos(5*a)*(1-t)**5
        p=radial(a)*(r+(17*peak+3*fold)*t**4+1.8*sin(9*a))+h*Y
        c=np.array([.71,.435,.51])*(.86+.068*fold+.03*sin(9*a)+.1*(1-t))
        if j in (0,104,105): c=np.array([.92,.71,.76])
        dot(p,c*(.84 if j%2 else 1.08),'paper',i,6.9,edge=j in (0,105))
        if j>94:
            p=radial(a)*(r-13+21*abs(sin(2*a+.275))**6*t**5)+(y+27*t**6*abs(sin(2*a+.275))**6)*Y
            dot(p,[.94,.73,.78] if j>103 else [.61,.36,.44],'paper',i,6.3)

for j,r in enumerate(grid(26)*82):
    for i,a in enumerate(grid(max(2,int(tau*r/3)))*tau):
        dot(radial(a)*r+Y*(-288+6*cos(5*a)*r/82),[.71,.44,.52],'paper',i,6.9)

for j,y in enumerate(grid(10)*19-211):
    for i,a in enumerate(grid(103)*tau):
        dot(radial(a)*(42+1.7*sin(3*a))+y*Y,[.96,.89,.83],'ribbon',i,6.5,edge=j in (0,9))

for side in [-1,1]:
    for i,t in enumerate(grid(88)):
        a=t*tau
        for u in grid(10):
            p=[side*(8+31*(1-cos(a))+10*u),-204+16*sin(a)+12*(1-cos(a))+22*(u-.5),53+15*sin(a)]
            dot(p,np.array([1,.92,.83])*(.87+.15*cos(a)+.09*sin(u*pi)),'ribbon',i,edge=u==0 or u==1)
    for i,t in enumerate(grid(43)):
        for u in grid(10):
            dot([side*(48*t+21*u),-203-89*t+12*u,58+44*t+8*sin(6*t)],np.array([1,.88,.78])*(.86+.14*sin(t*9)),'ribbon',i,edge=u==0 or u==1)
for i,a in enumerate(grid(32)*tau):
    for b in grid(14)*pi:
        dot([18*cos(a)*sin(b),-201+15*cos(b),66+13*sin(a)*sin(b)],[1,.95,.9],'ribbon',i)

def flower(a,tilt,r,h,s,lily,cream=False):
    normal=Y*cos(tilt)+radial(a)*sin(tilt)
    U=radial(a+pi/2)
    V=np.cross(normal,U)
    center=r*radial(a)+h*Y
    if lily: center+=normal*(13 if r>120 else 9)+Y*5
    phase=rng.random()*tau
    def plane(b):
        return U*cos(b)+V*sin(b)
    for i,t in enumerate(grid(65)):
        for k in range(5):
            dot(center*t-(1-t)*110*Y+radial(k*1.257)*3,[.19,.42,.23],'green',i)
    for k in range(4):
        d=plane(phase+1.57*k)
        for i,t in enumerate(grid(40)):
            for u in grid(14)*2-1:
                p=center+s*(d*1.16*t+np.cross(normal,d)*u*.39*sin(pi*t)-normal*(.52-.32*t+.1*abs(u)))
                if p[1]<74 and np.hypot(p[0],p[2])>min(173,137+.76*p[1]): continue
                dot(p,np.array([.115,.30,.17])*(.68+.31*t+.23*(abs(u)<.12)),'green',i,edge=abs(u)>.999)
    if lily:
        for k in range(6):
            b=phase+k*pi/3
            d,e=plane(b),plane(b+pi/2)
            sides=[[],[]]
            for j,t in enumerate(grid(34)):
                w=(sin(pi*t)**.78)*(.265 if k%2 else .32)
                for i,u in enumerate(grid(max(2,int(2*w*s/2.3)+1))*2-1):
                    z=.43*sin(2.8*t)-.04*t+.104*u*u+.036*cos(17*t)*u*u
                    p=center+s*(d*t+e*w*u+normal*(z+.07*(k%2)))
                    if p[1]<100:
                        radius=np.hypot(p[0],p[2])
                        limit=168+.78*p[1]+.006*max(0,p[1]-55)**2
                        if radius>limit:
                            p[[0,2]]*=limit/radius
                    f=abs(u)**2
                    c=np.array([.91,.105+.60*f+.22*t,.36+.54*f+.14*t])
                    if abs(u)>.74 or t>.94: c=np.array([1,.95,.93])
                    if t<.22: c=np.array([.78,.65,.33])
                    if .24<t<.68 and rng.random()<.065: c*=.4
                    dot(p,c*(.7+.32*t+.1*cos(b)), 'lily' if k%2 else 'bloom',i,6.6,edge=abs(u)>.999)
                    if abs(u)>.999: trace(sides[int(u>0)],p)
        for k in range(7):
            d=plane(k*1.047)
            for i,t in enumerate(grid(32)):
                p=center+s*(normal*.69*t+d*(.26*t*t if k<6 else 0))
                dot(p,[.86,.81,.56],'lily',i,7)
            for i in range(24):
                dot(p+U*rng.uniform(-5,5)+V*rng.uniform(-3,3)+normal*rng.uniform(-3,3),[.79,.36,.105],'bloom',i,7)
    else:
        base=np.array([.78,.665,.48] if cream else [.79,.405,.435])
        for k in range(19):
            b=phase+k*2.4
            r0=.09+.91*(k/18)**.83
            sides=[[],[]]
            rim=[]
            for j,t in enumerate(grid(14)):
                for i,u in enumerate(grid(int(10+34*r0))*2-1):
                    radius=r0*(.49+.46*t+.1*t**6)*(1-.21*u*u)
                    z=.1+.68*t-.31*r0-.2*u*u+.04*sin(5*u+k)*t
                    p=center+s*(plane(b+u*1.04+.23*t)*radius+normal*z)
                    c=base*(.37+.61*t+.11*cos(b)-.1*u*u)+np.array([.04,.10,.095])*t**8
                    dot(p,c,'rose',i,6.2,edge=t==1 or abs(u)>.999)
                    if abs(u)>.999: trace(sides[int(u>0)],p)
                    if t==1: trace(rim,p)

flower(0,0,0,202,68,False)
for k in range(6):
    flower(k*tau/6+.45,.67,98,165,92 if k%2 else 67,k%2,k==2)
for k in range(11):
    lily=k in (0,2,4,7,9)
    flower(k*tau/11+.34,1.11,152,85,83 if lily else 59,lily,k in (1,5,8))

for side in (-1,1):
    for upper in (0,1):
        for i,t in enumerate(grid(34)):
            width=(23 if upper else 17)*sin(t*pi)**.64
            for u in grid(22)*2-1:
                p=[side*(2+(48 if upper else 34)*t), (34 if upper else -22)*t+width*u,0]
                c=np.array([.13,.76,1.])* (.79+.21*cos(5*u+3*t))
                if abs(u)>.83 or t>.9: c=[.09,.14,.34]
                if abs(u)>.94 and i%5==0: c=[.9,1,1]
                dot(p,c,'morpho' if upper else 'fly',i,4.8,1,edge=abs(u)>.999 or t==1)
for i in range(400):
    dot([rng.gauss(0,.38),rng.gauss(0,.38),rng.random()],[.64,.87,1],'fly',i,4,2)
window=pyglet.window.Window(680,780,caption="Hoa",resizable=True,visible=False)
vertex="""#version 330 core
in vec3 pos, tint;
in vec4 info;
in vec2 drift;
out float mist;
out float ink;
out vec3 col;
flat out float glyph;
out float fill;
uniform int surface;
uniform vec2 viewport;
uniform float tick, angle, tilt, zoom, focus;
vec3 butterfly(float t){
    float a=3.14159265+.9817477*t;
    float h=sin(a);
    float r=247.+8.*sin(3.*a);
    return vec3(r*cos(a), 278.*h-10.+13.*sin(4.*a), -360.*sin(a+.55));
}
void main(){
    vec3 p=pos;
    float s=min(viewport.x/630.,viewport.y/710.);
    float size=abs(info.y);
    glyph=info.x;
    bool petalEdge=info.y<0. && info.y>-3.;
    col=petalEdge?vec3(0.):(info.y<0.?tint*.45:tint);
    mist=0.;
    if(info.z<0.5){
        float age=(tick*155.-(p.y+310.))/115.-info.w*.53;
        float fly=1.-smoothstep(0.,1.,age);
        p.xz=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*p.xz;
        p.y-=focus;
        p.yz=mat2(cos(tilt),sin(tilt),-sin(tilt),cos(tilt))*p.yz;
        col*=clamp(.84+p.z*.00062,.52,1.04);
        if(fly>0.){
            vec2 origin=butterfly(tick-.38*max(age,0.)).xy;
            p.xy=mix(p.xy,origin,fly)+drift*fly*(14.+62.*(1.-fly));
            p.y+=90.*fly*(1.-fly);
            mist=smoothstep(0.,.84,fly);
            size*=mix(1.,.31,mist);
            col=mix(col,vec3(.90,.83,1.),.55*mist);
            col*=smoothstep(0.,.18,age);
        }
        if(age<0.) p.x=5000.;
        s*=zoom;
    }else{
        float delay=info.z<1.5?0.:.56*p.z;
        vec3 center=butterfly(tick-delay);
        float depth=1.+.00048*center.z;
        if(info.z<1.5){
            vec2 v=normalize(butterfly(tick+.02).xy-butterfly(tick-.02).xy);
            float beat=sin(15.*tick);
            p.x*=.68+.3*beat;
            p.y+=abs(pos.x)*.18*cos(15.*tick);
            p.xy=mat2(v.y,-v.x,v.x,v.y)*p.xy*depth;
        }else{
            p.xy=p.xy*(6.+44.*p.z);
            mist=.78;
            col*=1.-p.z;
            size*=1.-.7*p.z;
        }
        p.xy+=center.xy;
        p.z=mix(405.,center.z,smoothstep(3.5,4.6,tick))+info.w;
        size*=depth;
        s*=zoom;
    }
    ink=info.y<0.?(1.-mist)*(petalEdge?1.:.68):0.;
    if(surface==1){
        if(info.z>.5 || info.y<0. || mist>.015) p.x=5000.;
        p.z-=3.2;
        size=info.y>=7.?3.5:6.6;
    }else if(petalEdge) p.z+=.3;
    gl_Position=vec4(p.xy*2.*s/viewport,-p.z/600.,1.);
    gl_PointSize=max(1.,size*s);
    fill=(abs(info.y-6.9)<.01?.34:.55)*(1.-smoothstep(4.,14.,gl_PointSize));
}"""
fragment="""#version 330 core
in vec3 col;
flat in float glyph;
in float fill;
in float mist;
in float ink;
uniform int surface;
uniform sampler2D atlas;
out vec4 color;
void main(){
    vec2 uv=gl_PointCoord;
    if(surface==1){
        if(length(uv-.5)>.49) discard;
        color=vec4(col*.52,1.);
        return;
    }
    float mask=texture(atlas,vec2((glyph+uv.x)/32.,uv.y)).r;
    float a=max(mask,fill*(1.-smoothstep(.27,.5,length(uv-.5))));
    float soft=exp(-13.*dot(uv-.5,uv-.5));
    a=mix(a,.42*soft,mist);
    a=mix(a,1.-smoothstep(.25,.49,length(uv-.5)),ink);
    if(a<mix(.14,.035,mist))discard;
    color=vec4(col,a);
}"""
program=ShaderProgram(Shader(vertex,'vertex'),Shader(fragment,'fragment'))
points.extend(contours)
contours.clear()
data=np.array(points,dtype='f')
points.clear()
mesh=program.vertex_list(len(data),GL_POINTS,drift=('f',np.random.default_rng(27).standard_normal(len(data)*2).astype('f')),pos=('f',data[:,:3].flatten()),tint=('f',data[:,3:6].flatten()),info=('f',data[:,6:].flatten()))
im=Image.new('L',(1024,32))
draw=ImageDraw.Draw(im)
try:
    font=ImageFont.truetype('consolab.ttf',29)
except OSError:
    font=ImageFont.load_default(size=26)
for i,ch in enumerate(alphabet):
    draw.text((i*32+16,14),ch,255,font=font,anchor='mm')
tex=pyglet.image.ImageData(1024,32,'RGBA',im.convert('RGBA').tobytes(),pitch=4096).get_texture()
glEnable(GL_PROGRAM_POINT_SIZE)
glEnable(GL_DEPTH_TEST)
glEnable(GL_BLEND)
glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
glClearColor(.012,.008,.027,1)
tick=0.
paused=False
yaw=pitch=0.
scale=1.
def smooth(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

@window.event
def on_draw():
    window.clear()
    glClear(GL_DEPTH_BUFFER_BIT)
    program.use()
    glActiveTexture(GL_TEXTURE0)
    glBindTexture(tex.target,tex.id)
    program['atlas']=0
    near=smooth((tick-6.6)/2.5)-smooth((tick-10.6)/2.2)
    program['viewport']=window.get_framebuffer_size()
    program['tick']=tick
    program['angle']=yaw+3.48+.29*(tick-5.)
    program['tilt']=pitch+.315+.545*near
    program['zoom']=scale*(1+near*1.95)
    program['focus']=near*158.
    program['surface']=1
    mesh.draw(GL_POINTS)
    program['surface']=0
    mesh.draw(GL_POINTS)
    program.stop()

@window.event
def on_mouse_drag(x,y,dx,dy,buttons,modifiers):
    global yaw,pitch
    yaw-=dx*.009
    pitch+=dy*.009

@window.event
def on_mouse_scroll(x,y,sx,sy):
    global scale
    scale=max(.38,min(5,scale*1.13**sy))

@window.event
def on_key_press(symbol,modifiers):
    global tick,paused,yaw,pitch,scale
    key=pyglet.window.key
    if symbol==key.SPACE: paused=not paused
    if symbol==key.R:
        tick=yaw=pitch=0.
        scale=1.
        paused=False
    if symbol==key.ESCAPE: window.close()

def update(dt):
    global tick
    if not paused: tick+=min(.1,dt)

if __name__=='__main__':
    window.set_visible(True)
    pyglet.clock.schedule_interval(update,1/60)
    pyglet.app.run()



