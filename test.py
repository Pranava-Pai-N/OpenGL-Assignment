import sys, math, random
import numpy as np
import pygame
from pygame.locals import *

try:
    from OpenGL.GL   import *
    from OpenGL.GLU  import *
    from OpenGL.GLUT import *
except ImportError:
    print("Install: pip install PyOpenGL PyOpenGL_accelerate")
    sys.exit(1)


WIN_W, WIN_H = 1280, 720
FPS          = 60
TITLE        = "THE FIRST FLIGHT • Kitty Hawk 1903"
TOTAL_DUR    = 300.0   



SKY_TOP    = (0.28, 0.40, 0.56)
SKY_MID    = (0.52, 0.62, 0.70)
SKY_HOR    = (0.78, 0.74, 0.64)
SAND_BASE  = (0.74, 0.67, 0.52)
SAND_DARK  = (0.56, 0.50, 0.38)
WOOD_COL   = (0.54, 0.39, 0.21)
CANVAS_COL = (0.86, 0.82, 0.70)
METAL_COL  = (0.48, 0.48, 0.52)
COAT_COL   = (0.17, 0.14, 0.10)
SKIN_COL   = (0.70, 0.54, 0.43)



def clamp(v, lo, hi): return max(lo, min(hi, v))
def lerp(a, b, t):    return a + (b-a)*clamp(t,0,1)
def ease(t):          t=clamp(t,0,1); return t*t*(3-2*t)
def ease_out(t):      t=clamp(t,0,1); return 1-(1-t)**2
def ease_in_out(t):   
    t = clamp(t, 0, 1)
    return t * t * (3 - 2 * t)


BEATS = [
    (0.0,  7.0, "title_card"),
    (7.0, 14.0, "dawn_reveal"),
    (21.0, 22.0, "preflight"),
    (43.0, 24.0, "wilbur_speech"),
    (67.0, 16.0, "engine_start"),
    (83.0, 18.0, "rail_slide"),
    (101.0, 38.0, "liftoff"),
    (139.0, 28.0, "aerial"),
    (167.0, 22.0, "crash"),
    (189.0, 20.0, "reunion"),
    (209.0, 38.0, "monologue"),
    (247.0, 20.0, "epilogue"),
    (267.0, 33.0, "end_card"),
]


SUBS = [

    (1.5, "THE FIRST FLIGHT",                                              5.0, "main_title"),
    (4.5, "Kitty Hawk, North Carolina • December 17, 1903",              3.5, "caption"),

    (8.5, "5:30 AM.  The Atlantic wind never sleeps.",                     5.5, "narrator"),
    (15.0, "Two brothers from Dayton, Ohio have camped here three months.", 6.0, "narrator"),
    (19.5, "Today is different.",                                           3.5, "narrator"),

    (22.5, "WILBUR: The anemometer reads twenty-seven miles per hour.",     6.0, "dialogue"),
    (29.5, "ORVILLE: Good. We need the headwind.",                          4.5, "dialogue"),
    (35.0, "WILBUR: It's freezing, Orv.  The engine oil is like molasses.", 5.5, "dialogue"),
    (41.5, "ORVILLE: Then we warm it up.  We go today.",                    4.5, "dialogue"),

    (44.5, "WILBUR: Langley had fifty thousand dollars and government men.", 6.0, "dialogue"),
    (51.5, "WILBUR: We had eighteen hundred.",                              4.5, "dialogue"),
    (57.0, "WILBUR: And we had something he didn't.",                       4.5, "dialogue"),
    (62.5, "ORVILLE (quietly): We had each other.",                         5.0, "dialogue"),

    (68.5, "10:35 AM.  Orville climbs aboard the lower wing.",              5.5, "narrator"),
    (75.0, "The engine  built in their Dayton bicycle shop ",             5.0, "narrator"),
    (81.0, "coughs twice, sputters, then SCREAMS to life.",                 4.5, "narrator"),

    (84.5, "ORVILLE (internal): The lift is a calculation.",                4.5, "dialogue"),
    (90.0, "ORVILLE (internal): The drag is a choice.",                     4.0, "dialogue"),
    (95.0, "ORVILLE (internal): But the courage?",                          3.5, "dialogue"),
    (99.5, "ORVILLE (internal): The courage is a damn miracle.",            4.5, "dialogue"),

    (102.5, "WILBUR: Hold her steady  don't over-correct!",                 5.5, "dialogue"),
    (109.5, "The scraping sound stops.",                                     3.5, "narrator"),
    (114.0, "A ghostly whoosh of wind through wire.",                        4.5, "narrator"),
    (119.5, "WILBUR:  SHE'S UP!!",                                          3.0, "dialogue"),
    (123.5, "WILBUR:  ORVILLE  YOU'RE UP!!",                               3.5, "dialogue"),
    (128.0, "ORVILLE: I'm flying...  I'm actually ",                        5.0, "dialogue"),
    (134.5, "FLIGHT CLOCK:  11.5 ... 12 SECONDS",                                     4.0, "caption"),

    (140.5, "It was not a graceful glide.",                                  5.0, "narrator"),
    (146.5, "It was a violent bucking bronco of wood and wire.",             5.5, "narrator"),
    (153.5, "120 feet of pure defiance against the dirt that birthed us.",   6.0, "narrator"),
    (160.5, "ORVILLE: It's alive!  The air is a living thing!",              5.5, "dialogue"),

    (168.5, "12 seconds.",                                                   3.0, "narrator"),
    (172.5, "Then the earth reclaimed them.",                                4.5, "narrator"),
    (178.0, "A heavy thud.  The engine cuts.  Silence  only the wind.",     5.5, "narrator"),

    (190.5, "WILBUR (sprinting): Twelve seconds and 120 feet apart!  We've stayed up twelve seconds!", 6.0, "dialogue"),
    (197.5, "ORVILLE (laughing): It felt like a lifetime, Will.",            5.5, "dialogue"),
    (203.5, "ORVILLE: We're not mechanics anymore.  We're... we're birds.",  5.5, "dialogue"),

    (210.5, "The world will tell you that you are limited ",                6.0, "narrator"),
    (217.5, "by your tools, your town, your pedigree.",                      5.5, "narrator"),
    (224.0, "They'll say: if man were meant to fly,",                        5.0, "narrator"),
    (230.0, "he'd have been born with wings.",                               4.5, "narrator"),
    (235.5, "They. Are. Wrong.",                                             4.5, "narrator"),
    (241.0, "We weren't born with wings",                                    4.0, "narrator"),
    (246.0, "so that we could have the honour of building them.",            5.5, "narrator"),

    (248.5, "That day, the Wright brothers flew four times.",                5.5, "narrator"),
    (255.5, "The longest flight: 59 seconds. 852 feet.",                    5.5, "narrator"),
    (262.5, "The world would never be the same.",                            5.5, "narrator"),

    (269.0, "Your twelve-second flight is waiting.",                         6.0, "narrator"),
    (276.5, "It doesn't have to be pretty.",                                 5.0, "narrator"),
    (282.5, "It doesn't have to be long.",                                   5.0, "narrator"),
    (288.5, "It just has to be first.",                                      5.5, "narrator"),
    (295.5, "GET OFF THE RAIL.",                                             6.0, "caption"),
    (303.0, "December 17, 1903 - The day the world got smaller.",          6.5, "caption"),
]



def _make_terrain(grid=90, size=80.0, seed=7):
    rng  = random.Random(seed)
    step = size/grid
    H    = [[0.0]*(grid+1) for _ in range(grid+1)]
    for r in range(grid+1):
        for c in range(grid+1):
            x = c*step-size/2; z = r*step-size/2
            h = (math.sin(x*.13)*.85 + math.cos(z*.17)*.70 +
                 math.sin(x*.055+z*.075)*1.55 + math.cos(x*.28)*.28 +
                 rng.uniform(-.10,.10))
            H[r][c] = max(0.0, h*.65)
    verts=[]; cols=[]
    for r in range(grid):
        for c in range(grid):
            x0=c*step-size/2; z0=r*step-size/2; x1=x0+step; z1=z0+step
            q=[(x0,H[r][c],z0),(x1,H[r][c+1],z0),
               (x1,H[r+1][c+1],z1),(x0,H[r+1][c],z1)]
            for tri in [(0,1,2),(0,2,3)]:
                for vi in tri:
                    vx,vy,vz = q[vi]
                    t=clamp(vy/1.4,0,1)
                    verts.append((vx,vy,vz))
                    cols.append((lerp(SAND_BASE[0],SAND_DARK[0],t),
                                 lerp(SAND_BASE[1],SAND_DARK[1],t),
                                 lerp(SAND_BASE[2],SAND_DARK[2],t)))
    return verts,cols

_TV,_TC = _make_terrain()

def draw_terrain():
    glBegin(GL_TRIANGLES)
    for v,c in zip(_TV,_TC):
        glColor3f(*c); glVertex3fv(v)
    glEnd()



def draw_sky(dawn=1.0):
    top=( lerp(.14,SKY_TOP[0],dawn), lerp(.17,SKY_TOP[1],dawn), lerp(.21,SKY_TOP[2],dawn))
    mid=( lerp(.38,SKY_MID[0],dawn), lerp(.40,SKY_MID[1],dawn), lerp(.43,SKY_MID[2],dawn))
    hor=( lerp(.52,SKY_HOR[0],dawn), lerp(.57,SKY_HOR[1],dawn), lerp(.52,SKY_HOR[2],dawn))
    glDisable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
    glOrtho(0,1,0,1,-1,1)
    glMatrixMode(GL_MODELVIEW); glPushMatrix(); glLoadIdentity()
    glBegin(GL_QUADS)
    glColor3f(*top); glVertex2f(0,1); glVertex2f(1,1)
    glColor3f(*mid); glVertex2f(1,.54); glVertex2f(0,.54)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(*mid); glVertex2f(0,.54); glVertex2f(1,.54)
    glColor3f(*hor); glVertex2f(1,.28); glVertex2f(0,.28)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(*hor); glVertex2f(0,.28); glVertex2f(1,.28)
    glColor3f(*hor); glVertex2f(1, 0); glVertex2f(0, 0)
    glEnd()
    glPopMatrix(); glMatrixMode(GL_PROJECTION); glPopMatrix()
    glMatrixMode(GL_MODELVIEW); glEnable(GL_DEPTH_TEST)


_CLD = [(random.uniform(-60,60),random.uniform(12,22),
         random.uniform(-90,-25),random.uniform(9,20),
         random.uniform(2,6)) for _ in range(16)]

def draw_clouds(t):
    glDisable(GL_LIGHTING)
    glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
    for cx,cy,cz,cw,ch in _CLD:
        x=cx+t*.55
        glColor4f(.91,.89,.87,.50)
        glBegin(GL_QUADS)
        glVertex3f(x-cw,cy,cz); glVertex3f(x+cw,cy,cz)
        glVertex3f(x+cw,cy+ch,cz); glVertex3f(x-cw,cy+ch,cz)
        glEnd()
    glDisable(GL_BLEND); glEnable(GL_LIGHTING)



def draw_ocean():
    glDisable(GL_LIGHTING)
    glColor3f(.32,.46,.56)
    glBegin(GL_QUADS)
    glVertex3f(-150,-.3,-150); glVertex3f(150,-.3,-150)
    glVertex3f(150, .02,-70); glVertex3f(-150,.02,-70)
    glEnd()
    glEnable(GL_LIGHTING)



RAIL = 18.0
def draw_rail():
    for s in (-.15,.15):
        glColor3f(*WOOD_COL)
        glBegin(GL_QUADS)
        glVertex3f(-RAIL/2,.08,s+.06); glVertex3f(RAIL/2,.08,s+.06)
        glVertex3f(RAIL/2,.08,s-.06); glVertex3f(-RAIL/2,.08,s-.06)
        glEnd()
        glColor3f(WOOD_COL[0]-.07,WOOD_COL[1]-.07,WOOD_COL[2]-.07)
        glBegin(GL_QUADS)
        glVertex3f(-RAIL/2,0,s-.06); glVertex3f(RAIL/2,0,s-.06)
        glVertex3f(RAIL/2,.08,s-.06); glVertex3f(-RAIL/2,.08,s-.06)
        glEnd()
    glColor3f(WOOD_COL[0]-.11,WOOD_COL[1]-.11,WOOD_COL[2]-.11)
    for i in range(-9,10):
        x=i*(RAIL/18)
        glBegin(GL_QUADS)
        glVertex3f(x-.05,.04,-.38); glVertex3f(x+.05,.04,-.38)
        glVertex3f(x+.05,.04, .38); glVertex3f(x-.05,.04, .38)
        glEnd()


def box(x,y,z,w,h,d,col):
    glColor3f(*col)
    hw,hh,hd=w/2,h/2,d/2
    glBegin(GL_QUADS)
    for nx,ny,nz,ax,ay,az,bx,by,bz,cx2,cy2,cz2 in [
        ( 0, 0, 1, -hw,-hh,hd, hw,-hh,hd, hw,hh,hd),
        ( 0, 0,-1,  hw,-hh,-hd,-hw,-hh,-hd,-hw,hh,-hd),
        (-1, 0, 0, -hw,-hh,-hd,-hw,-hh, hd,-hw,hh, hd),
        ( 1, 0, 0,  hw,-hh, hd, hw,-hh,-hd, hw,hh,-hd),
        ( 0, 1, 0, -hw, hh, hd, hw, hh, hd, hw,hh,-hd),
        ( 0,-1, 0, -hw,-hh,-hd, hw,-hh,-hd, hw,-hh,hd),
    ]:
        glNormal3f(nx,ny,nz)
        glVertex3f(x+ax,y+ay,z+az); glVertex3f(x+bx,y+by,z+bz)
        glVertex3f(x+cx2,y+cy2,z+cz2)

        glVertex3f(x+ax-(bx-ax)+(cx2-ax),
                   y+ay-(by-ay)+(cy2-ay),
                   z+az-(bz-az)+(cz2-az))
    glEnd()

def line3(p0,p1,col,w=1.5):
    glColor3f(*col); glLineWidth(w)
    glBegin(GL_LINES); glVertex3fv(p0); glVertex3fv(p1); glEnd()
    glLineWidth(1.0)


def draw_wing(cx,cy,cz,span,chord):
    glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
    hs=span/2
    glColor4f(*CANVAS_COL,.91)
    glBegin(GL_QUADS)
    glVertex3f(cx-hs,cy,cz-chord/2); glVertex3f(cx+hs,cy,cz-chord/2)
    glVertex3f(cx+hs,cy,cz+chord/2); glVertex3f(cx-hs,cy,cz+chord/2)
    glEnd()

    glColor3f(WOOD_COL[0]-.04,WOOD_COL[1]-.04,WOOD_COL[2]-.04)
    glLineWidth(2.5)
    glBegin(GL_LINES)
    glVertex3f(cx-hs,cy,cz+chord/2); glVertex3f(cx+hs,cy,cz+chord/2)
    glVertex3f(cx-hs,cy,cz-chord/2); glVertex3f(cx+hs,cy,cz-chord/2)
    glEnd()
    glLineWidth(1.2)
    glColor3f(.49,.35,.17)
    for xi in range(int(-hs),int(hs)+1,2):
        glBegin(GL_LINES)
        glVertex3f(cx+xi,cy+.01,cz-chord/2); glVertex3f(cx+xi,cy+.01,cz+chord/2)
        glEnd()
    glLineWidth(1.0); glDisable(GL_BLEND)


def draw_prop(angle,side=1):
    glPushMatrix()
    glTranslatef(side*1.15,.12,-.38); glRotatef(angle,0,0,1)
    for a in (0,90):
        glPushMatrix(); glRotatef(a,0,0,1)
        glColor3f(WOOD_COL[0]+.04,WOOD_COL[1]+.04,WOOD_COL[2]+.04)
        glBegin(GL_TRIANGLES)
        glVertex3f(0,0,0); glVertex3f(0,.95,.06); glVertex3f(0,-.95,.06)
        glEnd(); glPopMatrix()
    glPopMatrix()

def draw_flyer(prop_a, pitch=0.0, bank=0.0, wobble=0.0):
    glPushMatrix()
    glRotatef(pitch,0,0,1); glRotatef(bank,1,0,0); glRotatef(wobble,0,1,0)
    SP=12.3; CH=1.95

    draw_wing(0,0,0,SP,CH); draw_wing(0,1.1,0,SP,CH)

    for xs in [-5.6,-3.7,-1.8,0,1.8,3.7,5.6]:
        for zs in (-CH/2+.1, CH/2-.1):
            line3((xs,0,zs),(xs,1.1,zs),WOOD_COL,2.5)

    glColor3f(.24,.24,.24); glLineWidth(1.0)
    for xs in [-5.6,-1.8,1.8]:
        d=3.8
        glBegin(GL_LINES)
        glVertex3f(xs,0,-.8); glVertex3f(xs+d,1.1,-.8)
        glVertex3f(xs+d,0,-.8); glVertex3f(xs,1.1,-.8)
        glVertex3f(xs,0,.8); glVertex3f(xs+d,1.1,.8)
        glVertex3f(xs+d,0,.8); glVertex3f(xs,1.1,.8)
        glEnd()

    draw_wing(0,0,3.8,3.8,.85)
    for xs in (-1.6,1.6):
        line3((xs,0,CH/2+.1),(xs,.05,3.8),WOOD_COL,2.0)

    glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
    glColor4f(*CANVAS_COL,.87)
    for s in (-.55,.55):
        glBegin(GL_QUADS)
        glVertex3f(-.8,0,s-.08); glVertex3f(-.8,0,s+.08)
        glVertex3f(-2.5,.9,s+.08); glVertex3f(-2.5,.9,s-.08)
        glEnd()
    glDisable(GL_BLEND)

    box(0,-.10,0, 6.5,.12,.20, WOOD_COL)
    for s in (-.55,.55):
        box(0,-.06,s, 6.0,.07,.07, (WOOD_COL[0]-.05,)*3)

    box(.25,.18,-.18, .85,.48,.52, METAL_COL)
    box(.60,.45,-.14, .11,.38,.11, (.22,.22,.24))
    for s in (-.35,.35):
        box(.25,.10,s, 1.4,.06,.06, (.24,.24,.26))

    draw_prop(prop_a,1); draw_prop(prop_a+90,-1)

    box( .50, .12, .14, 1.55,.21,.36, COAT_COL)
    box(1.18, .28, .14,  .25,.25,.25, SKIN_COL)
    box(1.18, .42, .14,  .29,.09,.29, (.11,.09,.07))
    box( .08, .15, .17,  .45,.09,.09, COAT_COL)
    box( .08, .15,-.17,  .45,.09,.09, COAT_COL)
    glPopMatrix()



def draw_person(x,y,z,run=0.0,facing=0.0):
    glPushMatrix()
    glTranslatef(x,y,z); glRotatef(facing,0,1,0)
    leg=math.sin(run*5.5)*18
    box(0,.75,0, .27,.48,.20, COAT_COL)
    box(0,1.20,0, .21,.21,.21, SKIN_COL)
    box(0,1.37,0, .28,.06,.28, (.10,.08,.06))
    box(0,1.46,0, .20,.14,.20, (.10,.08,.06))
    box(-.20,.84,0, .11,.34,.11, COAT_COL)
    box( .20,.84,0, .11,.34,.11, COAT_COL)
    glPushMatrix(); glTranslatef(-.08,0,0); glRotatef(leg,1,0,0)
    box(0,.32,0, .11,.44,.11, (.12,.10,.08)); glPopMatrix()
    glPushMatrix(); glTranslatef( .08,0,0); glRotatef(-leg,1,0,0)
    box(0,.32,0, .11,.44,.11, (.12,.10,.08)); glPopMatrix()
    glPopMatrix()


class Wind:
    N=900
    def __init__(self):
        self.pos=np.random.uniform([-38,0,-38],[38,4.5,38],(self.N,3)).astype(np.float32)
        self.vel=np.zeros((self.N,3),np.float32)
        self.vel[:,0]=np.random.uniform(5,14,self.N)
        self.vel[:,1]=np.random.uniform(-.3,.5,self.N)
        self.vel[:,2]=np.random.uniform(-1.3,1.3,self.N)
        self.a=np.random.uniform(.12,.65,self.N).astype(np.float32)
    def update(self,dt,spd=1.0):
        self.pos+=self.vel*dt*spd
        self.pos[:,0]=np.where(self.pos[:,0]>42,-42,self.pos[:,0])
        self.pos[:,1]=np.maximum(self.pos[:,1],.02)
    def draw(self,a=1.0):
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
        glEnable(GL_POINT_SMOOTH); glPointSize(1.6)
        glBegin(GL_POINTS)
        for i in range(self.N):
            glColor4f(.83,.77,.61,float(self.a[i])*a*.52)
            glVertex3fv(self.pos[i])
        glEnd()
        glDisable(GL_POINT_SMOOTH); glDisable(GL_BLEND); glEnable(GL_LIGHTING)

class Smoke:
    N=130
    def __init__(self):
        self.pos=np.zeros((self.N,3),np.float32)
        self.vel=np.zeros((self.N,3),np.float32)
        self.life=np.random.uniform(0,1,self.N).astype(np.float32)
        self.maxl=np.random.uniform(1.6,3.8,self.N).astype(np.float32)
        self.orig=np.array([0.35,.42,-.15],np.float32)
    def set_orig(self,x,y,z): self.orig[:]=[x,y,z]
    def update(self,dt,on=True):
        self.life+=dt
        dead=self.life>self.maxl
        if on and np.any(dead):
            n=int(np.sum(dead))
            self.pos[dead]=self.orig+np.random.uniform(-.07,.07,(n,3))
            self.vel[dead,0]=np.random.uniform(-.4,.4,n)
            self.vel[dead,1]=np.random.uniform(.55,1.5,n)
            self.vel[dead,2]=np.random.uniform(-.18,.18,n)
            self.life[dead]=0
        self.pos+=self.vel*dt
        self.vel[:,0]+=np.random.uniform(-.03,.03,self.N)*dt*30
    def draw(self,a=1.0):
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
        glEnable(GL_POINT_SMOOTH); glPointSize(8)
        glBegin(GL_POINTS)
        for i in range(self.N):
            t=clamp(self.life[i]/max(self.maxl[i],.01),0,1)
            g=.48+t*.32
            glColor4f(g,g,g,(1-t)*.48*a)
            glVertex3fv(self.pos[i])
        glEnd()
        glDisable(GL_POINT_SMOOTH); glDisable(GL_BLEND); glEnable(GL_LIGHTING)

class Burst:
    N=220
    def __init__(self):
        self.on=False
        self.pos=np.zeros((self.N,3),np.float32)
        self.vel=np.zeros((self.N,3),np.float32)
        self.life=np.ones(self.N,np.float32)*999
    def trigger(self,x,y,z):
        self.on=True; self.life[:]=0
        self.pos[:]=[x,y+.1,z]
        spd=np.random.uniform(1,9,self.N)
        ang=np.random.uniform(0,2*math.pi,self.N)
        el=np.random.uniform(.1,math.pi/2,self.N)
        self.vel[:,0]=spd*np.cos(ang)*np.cos(el)
        self.vel[:,1]=spd*np.sin(el)
        self.vel[:,2]=spd*np.sin(ang)*np.cos(el)
    def update(self,dt):
        if not self.on: return
        self.life+=dt; self.pos+=self.vel*dt
        self.vel[:,1]-=9.8*dt
        self.pos[:,1]=np.maximum(self.pos[:,1],0)
    def draw(self):
        if not self.on: return
        glDisable(GL_LIGHTING)
        glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
        glEnable(GL_POINT_SMOOTH); glPointSize(3)
        glBegin(GL_POINTS)
        for i in range(self.N):
            a=clamp(1-self.life[i]/1.8,0,1)*.82
            glColor4f(SAND_BASE[0],SAND_BASE[1],SAND_BASE[2],a)
            glVertex3fv(self.pos[i])
        glEnd()
        glDisable(GL_POINT_SMOOTH); glDisable(GL_BLEND); glEnable(GL_LIGHTING)



def push2d():
    glDisable(GL_DEPTH_TEST); glDisable(GL_LIGHTING)
    glEnable(GL_BLEND); glBlendFunc(GL_SRC_ALPHA,GL_ONE_MINUS_SRC_ALPHA)
    glMatrixMode(GL_PROJECTION); glPushMatrix(); glLoadIdentity()
    glOrtho(0,WIN_W,0,WIN_H,-1,1)
    glMatrixMode(GL_MODELVIEW); glPushMatrix(); glLoadIdentity()

def pop2d():
    glPopMatrix(); glMatrixMode(GL_PROJECTION); glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glDisable(GL_BLEND); glEnable(GL_DEPTH_TEST); glEnable(GL_LIGHTING)

def fill_rect(x,y,w,h,col):
    glColor4f(*col)
    glBegin(GL_QUADS)
    glVertex2f(x,y); glVertex2f(x+w,y)
    glVertex2f(x+w,y+h); glVertex2f(x,y+h)
    glEnd()

def fade_screen(a,col=(0,0,0)):
    if a<=0: return
    push2d(); fill_rect(0,0,WIN_W,WIN_H,(*col,clamp(a,0,1))); pop2d()

def gtext(x,y,txt,col=(1,1,1,1),big=False):
    push2d()
    glColor4f(*col)
    glRasterPos2f(x,y)
    f = GLUT_BITMAP_TIMES_ROMAN_24 if big else GLUT_BITMAP_HELVETICA_18
    for ch in txt:
        glutBitmapCharacter(f,ord(ch))
    pop2d()

def tw(txt,big=False): return len(txt)*(15 if big else 10)
def cx(txt,big=False): return (WIN_W-tw(txt,big))//2



def draw_sub(text,a,style):
    if not text or a<=0: return
    push2d()
    fill_rect(0,0,WIN_W,68,(0,0,0,clamp(a*.68,0,1)))
    pop2d()
    if style=="main_title":
        gtext(cx(text,True), WIN_H//2+28, text,(1.0,.92,.70,a),big=True)
        return
    if style=="caption":
        col=(0.82,.78,.68,a)
    elif style=="narrator":
        col=(0.96,.90,.74,a)
    else:  
        col=(1.0,1.0,1.0,a)
    label=""
    if style=="narrator": label="▸  "
    full=label+text
    gtext(max(18,(WIN_W-tw(full))//2), 26, full, col)



def draw_title_card(a):
    fade_screen(a*.90)
    t1="THE FIRST FLIGHT"
    t2="Kitty Hawk, North Carolina • December 17, 1903"
    t3="A Cinematic OpenGL Experience"
    gtext(cx(t1,True),WIN_H//2+32,t1,(1.0,.92,.70,a),big=True)
    gtext(cx(t2),WIN_H//2-4,t2,(0.85,.80,.68,a*.92))
    gtext(cx(t3),WIN_H//2-36,t3,(0.60,.56,.48,a*.78))

def draw_end_card(a):
    fade_screen(clamp(a,0,1))
    lines=[
        (WIN_H//2+100,"Your twelve-second flight is waiting.",  True, (1.0,.92,.70,a)),
        (WIN_H//2+ 62,"It doesn't have to be pretty.",          False,(0.85,.80,.68,a*.9)),
        (WIN_H//2+ 30,"It doesn't have to be long.",            False,(0.85,.80,.68,a*.9)),
        (WIN_H//2-  2,"It just has to be first.",               False,(0.85,.80,.68,a*.9)),
        (WIN_H//2- 55,"GET OFF THE RAIL.",                      True, (1.0,.84,.42,a)),
        (WIN_H//2-105,"December 17, 1903 The day the world got smaller.",False,(0.60,.56,.48,a*.78)),
    ]
    for y,txt,big,col in lines:
        gtext(cx(txt,big),y,txt,col,big)


def apply_cam(eye,tgt,up=(0,1,0)):
    glMatrixMode(GL_PROJECTION); glLoadIdentity()
    gluPerspective(52,WIN_W/WIN_H,.1,500)
    glMatrixMode(GL_MODELVIEW); glLoadIdentity()
    gluLookAt(*eye,*tgt,*up)

def _beat(t):
    lab,lo,dur="end_card",0.0,43.0
    for s,d,l in BEATS:
        if t>=s: lab,lo,dur=l,t-s,d
    return lab,lo,dur

class Sim:
    def __init__(self):
        self.t=0.0
        self.wind=Wind(); self.smoke=Smoke(); self.burst=Burst()
        self.burst_done=False
        self.dawn=0.0
        self.fx=-RAIL/2; self.fy=0.12; self.fz=0.0
        self.fp=0.0; self.fb=0.0; self.fw=0.0
        self.prop=0.0; self.engine=False
        self.wx=-9.0; self.wrun=0.0; self.wface=90.0
        self.flight_t=0.0
        self.fade=1.0
        self.eye=[0.0,6.0,28.0]; self.tgt=[0.0,1.5,0.0]
        self.si=0        
        self.stxt=""     
        self.sstyle="narrator"
        self.stimer=0.0
        self.salpha=0.0

    def _pump_subs(self):
        while self.si<len(SUBS):
            gt,txt,dur,sty=SUBS[self.si]
            if self.t>=gt:
                self.stxt=txt; self.sstyle=sty
                self.stimer=dur; self.salpha=1.0
                self.si+=1
            else: break
        if self.stimer>0:
            self.stimer-=1/FPS
            if self.stimer<0.6:
                self.salpha=clamp(self.stimer/.6,0,1)
            else:
                self.salpha=1.0
            if self.stimer<=0:
                self.stxt=""; self.salpha=0.0

    def update(self,dt):
        self.t=min(self.t+dt, TOTAL_DUR)
        self.wind.update(dt,1.0+(0.5 if self.engine else 0))
        self.smoke.update(dt,self.engine)
        self.burst.update(dt)
        self._pump_subs()

        if self.engine: self.prop+=dt*870
        beat,lt,bdur=_beat(self.t)
        p=clamp(lt/max(bdur,.01),0,1)

        if beat=="title_card":
            self.fade=1.0; self.dawn=0.0
            self.eye=[0,6,28]; self.tgt=[0,1.5,0]

        elif beat=="dawn_reveal":
            self.dawn=ease(p)
            self.fade=max(0.0,1.0-lt*1.4)
            d=lerp(42,28,ease_out(p)); h=lerp(12,5,ease_out(p))
            ang=math.radians(-20+lt*.8)
            self.eye=[d*math.sin(ang),h,d*math.cos(ang)]; self.tgt=[0,1.2,0]

        elif beat=="preflight":
            self.fade=0.0; self.dawn=1.0
            ang=math.radians(lt*4.5)
            r=13
            self.eye=[r*math.sin(ang),2.8,r*math.cos(ang)]; self.tgt=[0,.8,0]
            self.wx=-4.0; self.wface=80.0

        elif beat=="wilbur_speech":
            ang=math.radians(175+lt*5)
            self.eye=[7*math.sin(ang),1.9,7*math.cos(ang)]; self.tgt=[-1,1.1,.4]
            self.wx=-3.2; self.wface=55+math.sin(lt)*.5*5

        elif beat=="engine_start":
            self.engine=True
            self.smoke.set_orig(self.fx+.3,self.fy+.38,-.18)
            shake=math.sin(lt*42)*.055*(1 if lt<7 else 0)
            self.eye=[self.fx+3.5,1.9+shake,6]; self.tgt=[self.fx,.5,0]

        elif beat=="rail_slide":
            self.engine=True
            sl=ease_in_out(p)
            self.fx=lerp(-RAIL/2,RAIL/2,sl); self.fy=0.12
            self.smoke.set_orig(self.fx+.3,self.fy+.38,-.18)
            self.wx=self.fx-3.8; self.wrun=self.t*2.6; self.wface=90.0
            shake=sl*math.sin(lt*30)*.04
            self.eye=[self.fx+7,3.6+shake,12]; self.tgt=[self.fx,1.0,0]

        elif beat=="liftoff":
            self.engine=True
            self.flight_t+=dt
            fc=self.flight_t
            arc=clamp(fc/12.0,0,1)
            self.fx=RAIL/2+fc*3.9
            self.fy=0.12+math.sin(arc*math.pi)*4.4+math.sin(fc*2.9)*.23
            self.fp=math.sin(fc*3.4)*8+math.sin(fc*7.2)*3
            self.fb=math.sin(fc*2.8)*5+math.sin(fc*5.4)*2.5
            self.fw=math.sin(fc*1.9)*4
            self.smoke.set_orig(self.fx+.3,self.fy+.38,-.18)
            self.wx=self.fx-5.2+math.sin(self.t*1.3)*.4
            self.wrun=self.t*3.2; self.wface=90.0
            if lt<6:
                self.eye=[self.fx-7,self.fy+2.5,9]; self.tgt=[self.fx,self.fy+.5,0]
            elif lt<18:
                pp=(lt-6)/12
                self.eye=[lerp(self.fx-7,-6,pp),lerp(self.fy+2.5,7,pp),lerp(9,22,pp)]
                self.tgt=[self.fx,self.fy,0]
            else:
                self.eye=[self.fx-10,1.8,16]; self.tgt=[self.fx,self.fy+1,0]

        elif beat=="aerial":
            self.engine=True
            self.fx=RAIL/2+28
            self.fy=2.6+math.sin(lt*.38)*.6
            self.fp=math.sin(lt*.75)*7; self.fb=math.sin(lt*.52)*5
            self.smoke.set_orig(self.fx+.3,self.fy+.38,-.18)
            ang=math.radians(-35+lt*5.5)
            r=lerp(20,14,p)
            self.eye=[self.fx+r*math.sin(ang),self.fy+lerp(4.5,-.5,p),r*math.cos(ang)]
            self.tgt=[self.fx,self.fy,0]
            self.wx=self.fx-12; self.wrun=self.t*2; self.wface=90.0

        elif beat=="crash":
            self.engine=False
            if not self.burst_done and lt<.25:
                self.burst.trigger(self.fx,0,0); self.burst_done=True
            self.fy=max(.12,self.fy-dt*6)
            self.fp*=.88; self.fb*=.88; self.fw*=.88
            tgt=self.fx-2.2
            if self.wx<tgt: self.wx+=dt*6.5; self.wrun=self.t*3.5
            else: self.wrun=0
            self.eye=[self.fx-5,1.0,9]; self.tgt=[self.fx,.5,0]

        elif beat=="reunion":
            self.wx=self.fx-2.0; self.wrun=0; self.wface=42.0
            ang=math.radians(25+lt*3.5)
            self.eye=[self.fx+9*math.sin(ang),3.2,9*math.cos(ang)]
            self.tgt=[self.fx-1,.8,0]

        elif beat=="monologue":
            self.engine=False; self.wface=68
            d=13+lt*.35
            self.eye=[self.fx-d*.45,3.2+lt*.12,d]
            self.tgt=[self.fx-2,.5,0]
            if p>.82: self.fade=(p-.82)/.18

        elif beat=="epilogue":
            d=52+lt*.4
            self.eye=[self.fx-12,28,d]; self.tgt=[self.fx,0,0]
            self.fade=clamp((lt-10)/8,0,1)

        elif beat=="end_card":
            self.fade=clamp(lt/2.5,0,1)

    def draw(self):
        glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
        beat,lt,_=_beat(self.t)
        p=clamp(lt/max(_,.01),0,1)

        draw_sky(self.dawn)
        apply_cam(self.eye,self.tgt)

        glEnable(GL_LIGHTING); glEnable(GL_LIGHT0)
        glLightfv(GL_LIGHT0,GL_POSITION,[12,20,10,0])
        glLightfv(GL_LIGHT0,GL_DIFFUSE,[.88,.80,.67,1])
        glLightfv(GL_LIGHT0,GL_AMBIENT,[.28,.32,.38,1])
        glLightfv(GL_LIGHT0,GL_SPECULAR,[.18,.16,.12,1])
        glEnable(GL_COLOR_MATERIAL)
        glColorMaterial(GL_FRONT_AND_BACK,GL_AMBIENT_AND_DIFFUSE)

        draw_ocean()
        draw_clouds(self.t*.3)
        draw_terrain()
        draw_rail()

        glPushMatrix()
        glTranslatef(self.fx,self.fy,self.fz)
        draw_flyer(self.prop,self.fp,self.fb,self.fw)
        glPopMatrix()

        glDisable(GL_LIGHTING)
        self.smoke.draw(); self.burst.draw()
        glEnable(GL_LIGHTING)

        draw_person(self.wx,0,1.6,self.wrun,self.wface)

        for ox,oy,oz in [(-10,0,3),(4,0,-6),(7,0,5),(-6,0,-4)]:
            draw_person(self.fx*.08+ox,oy,oz,0,90)

        glDisable(GL_LIGHTING)
        self.wind.draw(clamp(self.dawn,.3,1))

        if self.fade>.01:
            fade_screen(self.fade)

        if beat=="title_card":
            ta=1.0
            if lt<1.2: ta=lt/1.2
            if lt>5.2: ta=clamp(1-(lt-5.2)/1.4,0,1)
            draw_title_card(ta)
        elif beat=="end_card":
            ea=clamp((lt-2)/2.5,0,1)
            if lt>40: ea=clamp(1-(lt-40)/2.5,0,1)
            draw_end_card(ea)
        else:
            draw_sub(self.stxt,self.salpha,self.sstyle)

        if beat=="liftoff":
            fc=clamp(self.flight_t,0,12)
            bar=f"FLIGHT  {fc:04.1f}s / 12.0s"
            gtext(cx(bar),WIN_H-46,bar,(1.0,.88,.38,.88))

        push2d()
        fill_rect(0,WIN_H-24,WIN_W,24,(0,0,0,.45))
        pop2d()
        pct=clamp(self.t/TOTAL_DUR*100,0,100)
        blb=beat.replace("_"," ").upper()
        hud=f"THE FIRST FLIGHT  •  T+{self.t:05.1f}s  [{blb}]  {pct:.0f}%   ESC=quit  SPACE=skip  R=restart  F=fullscreen"
        gtext(0,WIN_H-18,hud,(.68,.63,.52,.80))


def main():
    pygame.init(); glutInit()
    pygame.display.set_mode((WIN_W,WIN_H),DOUBLEBUF|OPENGL)
    pygame.display.set_caption(TITLE)
    glEnable(GL_DEPTH_TEST); glEnable(GL_NORMALIZE); glShadeModel(GL_SMOOTH)
    glClearColor(.04,.06,.09,1)

    sim=Sim(); clock=pygame.time.Clock(); fs=False

    while True:
        dt=min(clock.tick(FPS)/1000.0,.05)
        for ev in pygame.event.get():
            if ev.type==QUIT: pygame.quit(); sys.exit()
            elif ev.type==KEYDOWN:
                if ev.key==K_ESCAPE: pygame.quit(); sys.exit()
                elif ev.key==K_r: sim=Sim()
                elif ev.key==K_f:
                    fs=not fs
                    pygame.display.set_mode((WIN_W,WIN_H),
                        DOUBLEBUF|OPENGL|(FULLSCREEN if fs else 0))
                elif ev.key==K_SPACE:
                    beat,lt,_=_beat(sim.t)
                    for s,d,l in BEATS:
                        if s>sim.t: sim.t=s; break
        if sim.t>=TOTAL_DUR: sim=Sim()  
        sim.update(dt); sim.draw()
        pygame.display.flip()

if __name__=="__main__":
    main()