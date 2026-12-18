#!/usr/bin/env python3
"""Generate print.png and demo.gif with PIL (deterministic, offline)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
ACCENT='#fbbf24'; TITLE='ARA 2062 — Space Settlement Futures Notebook'; SUB='Moon and Mars settlement scenarios with resource loops — on your'; MOTIF='dome'; BARS=[('Water loop', 94), ('Air loop', 91), ('Food grown locally', 55), ('Overall closure', 86)]
def font(sz,bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
A=hexrgb(ACCENT)
def draw_motif(d,cx,cy,R,phase):
    if MOTIF=="dome":
        d.arc([cx-R,cy-R,cx+R,cy+R],180,360,fill=A,width=6)
        d.line([cx-R-30,cy,cx+R+30,cy],fill=(120,130,150),width=5)
        for i,r in enumerate([R*0.78,R*0.55,R*0.32]):
            col=A if i%2==0 else (125,211,252)
            d.arc([cx-r,cy-r,cx+r,cy+r],180+phase*40,360+phase*40,fill=col,width=5)
        for i in range(5):
            x=cx-R+30+i*(2*R-60)/4; d.rectangle([x-16,cy-34,x+16,cy],outline=A,width=3)
    elif MOTIF=="arc":
        d.arc([cx-R,cy-R*0.7,cx+R,cy+R*0.7],180,360,fill=A,width=7)
        for i in range(6):
            ang=math.radians(180+i*36+phase*10)
            x=cx+R*math.cos(ang); y=cy+R*0.7*math.sin(ang)
            d.ellipse([x-13,y-13,x+13,y+13],fill=A if i<4 else (125,211,252))
        d.line([cx-R,cy,cx+R,cy],fill=(120,130,150),width=4)
    else:
        for row in range(3):
            for col in range(4):
                x=cx-R+col*(2*R/4)+8; y=cy-R*0.55+row*(R*0.55)
                on=(row*4+col)%3!=1
                d.rounded_rectangle([x,y,x+2*R/4-16,y+R*0.42],10,outline=A if on else (90,100,120),width=3)
                d.rectangle([x+14,y+10,x+2*R/4-30,y+R*0.42-16],fill=A if on else (50,58,75))
def frame(phase=0.0):
    img=Image.new("RGB",(1200,750),(10,13,20)); d=ImageDraw.Draw(img,"RGBA")
    for i in range(60):
        x=(i*197)%1200; y=(i*131)%750; d.ellipse([x,y,x+3,y+3],fill=(255,255,255,60))
    d.rounded_rectangle([40,36,250,86],25,fill=A)
    d.text((66,48),TITLE.split("—")[0].strip(),font=font(26,True),fill=(17,19,28))
    d.text((40,110),TITLE.split("—",1)[1].strip() if "—" in TITLE else TITLE,font=font(42,True),fill=(238,241,248))
    d.text((40,168),SUB,font=font(23),fill=(170,179,200))
    d.rounded_rectangle([40,220,700,660],24,fill=(255,255,255,14),outline=(255,255,255,40),width=2)
    draw_motif(d,370,540,250,phase)
    d.rounded_rectangle([730,220,1160,660],24,fill=(255,255,255,14),outline=(255,255,255,40),width=2)
    y=260
    for label,val in BARS:
        d.text((765,y),label,font=font(22),fill=(207,214,232))
        d.rounded_rectangle([765,y+36,1125,y+54],9,fill=(255,255,255,30))
        w=int(360*min(1.0,val/100)*(0.55+0.45*phase)) if phase else int(360*min(1.0,val/100))
        if w>0: d.rounded_rectangle([765,y+36,765+w,y+54],9,fill=A)
        y+=92
    for i,lab in enumerate(["EN","PT","ES"]):
        x=930+i*76
        d.rounded_rectangle([x,40,x+64,84],22,fill=A if i==0 else (255,255,255,25))
        d.text((x+16,50),lab,font=font(20,True),fill=(17,19,28) if i==0 else (207,214,232))
    return img
def main():
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    frame(1.0).save(os.path.join(ROOT,"assets","print.png"))
    frames=[frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()
