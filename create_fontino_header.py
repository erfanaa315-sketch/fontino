from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random

W,H=1600,320
# fonts
REG='/home/user/assets/fonts/Vazirmatn-Regular.ttf'
BOLD='/home/user/assets/fonts/Vazirmatn-Bold.ttf'

def font(size,bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size=size, layout_engine=ImageFont.Layout.RAQM)

def hex_to_rgb(h):
    h=h.lstrip('#')
    return tuple(int(h[i:i+2],16) for i in (0,2,4))

def lerp(a,b,t): return int(a+(b-a)*t)

img=Image.new('RGB',(W,H),'#080B18')
px=img.load()
c1=hex_to_rgb('#070A18'); c2=hex_to_rgb('#130A2B')
for y in range(H):
    for x in range(W):
        t=(y/H)*0.8+(x/W)*0.2
        px[x,y]=tuple(lerp(c1[i],c2[i],t) for i in range(3))
rgba=img.convert('RGBA')

def glow(cx,cy,r,color,alpha=90,blur=70):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g,'RGBA')
    gd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*hex_to_rgb(color),alpha))
    g=g.filter(ImageFilter.GaussianBlur(blur))
    rgba.alpha_composite(g)

glow(260,100,190,'#8A5CFF',80,70)
glow(1300,80,230,'#00D5FF',55,85)
glow(980,280,230,'#FF3DB8',38,90)
img=rgba.convert('RGB')
d=ImageDraw.Draw(img,'RGBA')
# subtle grid
for x in range(0,W,80): d.line((x,0,x,H),fill=(255,255,255,5),width=1)
for y in range(0,H,80): d.line((0,y,W,y),fill=(255,255,255,5),width=1)
# random tiny stars deterministic
random.seed(7)
for _ in range(70):
    x=random.randint(30,W-30); y=random.randint(20,H-20)
    a=random.randint(20,70)
    d.ellipse((x,y,x+1,y+1),fill=(255,255,255,a))

# Header shadow
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA')
sd.rounded_rectangle((80,82,1520,198),radius=38,fill=(0,0,0,115))
shadow=shadow.filter(ImageFilter.GaussianBlur(22))
tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')

# Header glass
header=(80,76,1520,190)
d.rounded_rectangle(header,radius=38,fill=(255,255,255,22),outline=(255,255,255,48),width=1)
# top soft highlight line
d.arc((92,78,1508,225),180,360,fill=(255,255,255,22),width=2)
# inner subtle purple edge
d.rounded_rectangle((86,82,1514,184),radius=34,outline=(132,92,255,32),width=1)

# Persian text helper
F_logo=font(36,True); F_nav=font(22,False); F_btn=font(22,True)
def rtl(x,y,text,f,fill,anchor='ra'):
    d.text((x,y),text,font=f,fill=fill,anchor=anchor,direction='rtl',language='fa')

def ltr(x,y,text,f,fill,anchor='la'):
    d.text((x,y),text,font=f,fill=fill,anchor=anchor)

# Right logo placeholder
logo_box=(1408,103,1466,161)
d.rounded_rectangle(logo_box,radius=19,fill=(132,92,255,44),outline=(132,92,255,150),width=2)
# placeholder mark: simple F / glyph draft lines
d.ellipse((1423,118,1451,146),outline=(255,255,255,160),width=2)
d.line((1437,112,1437,152),fill=(255,255,255,190),width=3)
d.line((1426,132,1448,132),fill=(32,245,200,200),width=3)
rtl(1392,141,'فونتینو',F_logo,(255,255,255,245))

# Nav items from right to left
nav_y=137
# active home pill
d.rounded_rectangle((1172,105,1256,162),radius=24,fill=(255,255,255,18),outline=(255,255,255,34),width=1)
rtl(1232,140,'خانه',F_nav,(255,255,255,230))
rtl(1070,140,'تاریخچه جست‌وجو',F_nav,(215,222,255,178))
rtl(820,140,'فونت محبوب',F_nav,(215,222,255,178))

# Left actions
# signup primary button with pseudo gradient
# draw gradient inside rounded mask
btn=(108,102,242,164)
mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask); md.rounded_rectangle(btn,radius=26,fill=255)
grad=Image.new('RGBA',(W,H),(0,0,0,0)); gp=grad.load()
ca=hex_to_rgb('#845CFF'); cb=hex_to_rgb('#20F5C8')
for y in range(btn[1],btn[3]):
    for x in range(btn[0],btn[2]):
        t=(x-btn[0])/(btn[2]-btn[0])
        col=tuple(lerp(ca[i],cb[i],t) for i in range(3))
        gp[x,y]=(*col,255)
tmp=img.convert('RGBA'); tmp.alpha_composite(Image.composite(grad,Image.new('RGBA',(W,H),(0,0,0,0)),mask)); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
d.rounded_rectangle(btn,radius=26,outline=(255,255,255,55),width=1)
rtl(214,140,'ثبت نام',F_btn,(255,255,255,255))

# cart glass button
cart=(262,102,330,164)
d.rounded_rectangle(cart,radius=25,fill=(255,255,255,18),outline=(255,255,255,48),width=1)
# cart icon
d.line((282,123,289,123,294,144,315,144),fill=(255,255,255,220),width=3)
d.line((292,130,315,130),fill=(255,255,255,190),width=3)
d.ellipse((294,148,300,154),fill=(32,245,200,230))
d.ellipse((310,148,316,154),fill=(32,245,200,230))
# small badge
d.ellipse((315,104,333,122),fill=(255,61,184,255))
ltr(321,119,'0',font(12,True),(255,255,255,255),anchor='mm')

# Small caption below header for context (very minimal)
rtl(1515,246,'کانسپت هدر — تم نئونی شیشه‌ای، فونت فارسی یکدست: Vazirmatn',font(18,False),(220,225,255,115))

out='/home/user/fontino_header_mockup.png'
img.save(out,quality=95)
print(out)
