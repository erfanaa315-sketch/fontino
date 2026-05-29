from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os

W,H=1600,300
YEKAN='/home/user/assets/fonts/Yekan.ttf'
# fallback if needed
if not os.path.exists(YEKAN): YEKAN='/home/user/assets/fonts/Vazirmatn-Regular.ttf'

def font(size):
    return ImageFont.truetype(YEKAN, size=size, layout_engine=ImageFont.Layout.RAQM)

def hex_to_rgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lerp(a,b,t): return int(a+(b-a)*t)

# Background
img=Image.new('RGB',(W,H),'#080B18')
px=img.load(); c1=hex_to_rgb('#070A18'); c2=hex_to_rgb('#12092B')
for y in range(H):
    for x in range(W):
        t=(y/H)*0.78+(x/W)*0.22
        px[x,y]=tuple(lerp(c1[i],c2[i],t) for i in range(3))
rgba=img.convert('RGBA')

def glow(cx,cy,r,color,alpha,blur):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g,'RGBA')
    gd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*hex_to_rgb(color),alpha))
    g=g.filter(ImageFilter.GaussianBlur(blur)); rgba.alpha_composite(g)

glow(240,80,210,'#8A5CFF',75,78)
glow(1320,70,240,'#00D5FF',55,90)
glow(980,260,250,'#FF3DB8',38,100)
img=rgba.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
# subtle grid
for x in range(0,W,80): d.line((x,0,x,H),fill=(255,255,255,5),width=1)
for y in range(0,H,80): d.line((0,y,W,y),fill=(255,255,255,5),width=1)
random.seed(12)
for _ in range(55):
    x=random.randint(30,W-30); y=random.randint(18,H-18); a=random.randint(18,62)
    d.ellipse((x,y,x+1,y+1),fill=(255,255,255,a))

# shadow
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA')
header=(80,76,1520,188)
sd.rounded_rectangle((header[0],header[1]+7,header[2],header[3]+7),radius=38,fill=(0,0,0,120))
shadow=shadow.filter(ImageFilter.GaussianBlur(22))
tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
# glass box
d.rounded_rectangle(header,radius=38,fill=(255,255,255,22),outline=(255,255,255,52),width=1)
d.rounded_rectangle((87,83,1513,181),radius=34,outline=(132,92,255,36),width=1)
d.arc((95,77,1505,216),180,360,fill=(255,255,255,20),width=2)

F_brand=font(43); F_nav=font(25); F_btn=font(24); F_icon=font(20)
cy=(header[1]+header[3])//2 + 1

def rtl_center(x,y,text,f,fill):
    d.text((x,y),text,font=f,fill=fill,anchor='mm',direction='rtl',language='fa')
def rtl_right(x,y,text,f,fill):
    d.text((x,y),text,font=f,fill=fill,anchor='rm',direction='rtl',language='fa')
def rtl_box(box,text,f,fill):
    x=(box[0]+box[2])//2; y=(box[1]+box[3])//2 + 1
    d.text((x,y),text,font=f,fill=fill,anchor='mm',direction='rtl',language='fa')

# Brand right - no logo
rtl_right(1450,cy,'فونتینو',F_brand,(255,255,255,248))
# little neon dot as brand accent, not logo
d.ellipse((1463,cy-5,1473,cy+5),fill=(32,245,200,230))

# Nav - all plain, no active box
nav_items=[('خانه',1230),('تاریخچه جست‌وجو',1045),('فونت محبوب',805),('درباره ما',620)]
for txt,x in nav_items:
    col=(255,255,255,230) if txt=='خانه' else (218,225,255,180)
    rtl_center(x,cy,txt,F_nav,col)

# Left actions: signup and cart, vertically centered
signup=(105,101,240,163)
# gradient primary button
mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask); md.rounded_rectangle(signup,radius=27,fill=255)
grad=Image.new('RGBA',(W,H),(0,0,0,0)); gp=grad.load(); ca=hex_to_rgb('#845CFF'); cb=hex_to_rgb('#20F5C8')
for y in range(signup[1],signup[3]):
    for x in range(signup[0],signup[2]):
        t=(x-signup[0])/(signup[2]-signup[0])
        col=tuple(lerp(ca[i],cb[i],t) for i in range(3)); gp[x,y]=(*col,255)
tmp=img.convert('RGBA'); tmp.alpha_composite(Image.composite(grad,Image.new('RGBA',(W,H),(0,0,0,0)),mask)); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
d.rounded_rectangle(signup,radius=27,outline=(255,255,255,60),width=1)
rtl_box(signup,'ثبت نام',F_btn,(255,255,255,255))

cart=(260,101,405,163)
d.rounded_rectangle(cart,radius=27,fill=(255,255,255,18),outline=(255,255,255,52),width=1)
# cart icon left inside box
ix,iy=284,cy
# basket
d.line((ix-10,iy-10,ix-2,iy-10,ix+2,iy+11,ix+31,iy+11),fill=(255,255,255,220),width=3)
d.line((ix+2,iy-2,ix+31,iy-2),fill=(255,255,255,185),width=3)
d.ellipse((ix+5,iy+16,ix+12,iy+23),fill=(32,245,200,230))
d.ellipse((ix+25,iy+16,ix+32,iy+23),fill=(32,245,200,230))
# badge
d.ellipse((ix+31,iy-29,ix+50,iy-10),fill=(255,61,184,255))
d.text((ix+40,iy-19),'0',font=font(13),fill=(255,255,255,255),anchor='mm')
# text centered a bit right of icon
rtl_center(360,cy,'سبد خرید',F_btn,(255,255,255,230))

# Export
out='/home/user/fontino_header_v2.png'
img.save(out,quality=95)
print(out)
