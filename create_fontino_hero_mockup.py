from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os, math

W,H=1600,1100
YEKAN='/home/user/assets/fonts/Yekan.ttf'
if not os.path.exists(YEKAN): YEKAN='/home/user/assets/fonts/Vazirmatn-Regular.ttf'

def font(size):
    return ImageFont.truetype(YEKAN, size=size, layout_engine=ImageFont.Layout.RAQM)

def rgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lerp(a,b,t): return int(a+(b-a)*t)

def rounded(d,box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def rtl(d,x,y,text,f,fill,anchor='rm'):
    d.text((x,y),text,font=f,fill=fill,anchor=anchor,direction='rtl',language='fa')
def rtlc(d,x,y,text,f,fill):
    d.text((x,y),text,font=f,fill=fill,anchor='mm',direction='rtl',language='fa')
def ltr(d,x,y,text,f,fill,anchor='lm'):
    d.text((x,y),text,font=f,fill=fill,anchor=anchor)

# BG
img=Image.new('RGB',(W,H),'#080B18')
px=img.load(); c1=rgb('#070A18'); c2=rgb('#12092B')
for y in range(H):
    for x in range(W):
        t=(y/H)*0.78+(x/W)*0.22
        px[x,y]=tuple(lerp(c1[i],c2[i],t) for i in range(3))
rgba=img.convert('RGBA')

def glow(cx,cy,r,color,alpha,blur):
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g,'RGBA')
    gd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*rgb(color),alpha))
    g=g.filter(ImageFilter.GaussianBlur(blur)); rgba.alpha_composite(g)

glow(240,120,280,'#845CFF',80,95)
glow(1330,125,310,'#00D5FF',62,110)
glow(1060,900,330,'#FF3DB8',45,125)
glow(210,880,280,'#20F5C8',25,120)
img=rgba.convert('RGB')
d=ImageDraw.Draw(img,'RGBA')
# grid
for x in range(0,W,80): d.line((x,0,x,H),fill=(255,255,255,5),width=1)
for y in range(0,H,80): d.line((0,y,W,y),fill=(255,255,255,5),width=1)
random.seed(30)
for _ in range(90):
    x=random.randint(30,W-30); y=random.randint(30,H-30); a=random.randint(15,58)
    d.ellipse((x,y,x+1,y+1),fill=(255,255,255,a))

# HEADER (approved, compact, top no dark strip)
header=(80,22,1520,110)
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA')
sd.rounded_rectangle((header[0],header[1]+7,header[2],header[3]+7),radius=30,fill=(0,0,0,115))
shadow=shadow.filter(ImageFilter.GaussianBlur(22))
tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
rounded(d,header,30,(255,255,255,22),(255,255,255,52),1)
rounded(d,(87,29,1513,103),25,(0,0,0,0),(132,92,255,36),1)
cy=(header[1]+header[3])//2+1
F_brand=font(34); F_nav=font(21); F_btn=font(20)
rtl(d,1450,cy,'فونتینو',F_brand,(255,255,255,248))
for txt,x in [('خانه',1230),('تاریخچه جست‌وجو',1045),('فونت محبوب',805),('درباره ما',620)]:
    rtlc(d,x,cy,txt,F_nav,(255,255,255,230) if txt=='خانه' else (218,225,255,180))
# Signup button
signup=(105,41,221,91)
mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask); md.rounded_rectangle(signup,radius=22,fill=255)
grad=Image.new('RGBA',(W,H),(0,0,0,0)); gp=grad.load(); ca=rgb('#845CFF'); cb=rgb('#20F5C8')
for yy in range(signup[1],signup[3]):
    for xx in range(signup[0],signup[2]):
        t=(xx-signup[0])/(signup[2]-signup[0]); col=tuple(lerp(ca[i],cb[i],t) for i in range(3)); gp[xx,yy]=(*col,255)
tmp=img.convert('RGBA'); tmp.alpha_composite(Image.composite(grad,Image.new('RGBA',(W,H),(0,0,0,0)),mask)); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
rounded(d,signup,22,(0,0,0,0),(255,255,255,60),1); rtlc(d,163,cy,'ثبت نام',F_btn,(255,255,255,255))
cart=(245,41,393,91); rounded(d,cart,22,(255,255,255,18),(255,255,255,52),1)
# cart icon
ix,iy=356,cy
d.line((ix-34,iy-10,ix-27,iy-10,ix-23,iy+11,ix+6,iy+11),fill=(255,255,255,220),width=3)
d.line((ix-22,iy-2,ix+6,iy-2),fill=(255,255,255,185),width=3)
d.ellipse((ix-18,iy+16,ix-11,iy+23),fill=(32,245,200,230)); d.ellipse((ix+1,iy+16,ix+8,iy+23),fill=(32,245,200,230))
d.ellipse((ix+6,iy-29,ix+24,iy-11),fill=(255,61,184,255)); d.text((ix+15,iy-20),'0',font=font(12),fill=(255,255,255,255),anchor='mm')
rtlc(d,302,cy,'سبد خرید',F_btn,(255,255,255,230))

# BODY proposal
F_badge=font(20); F_h1=font(64); F_h1b=font(58); F_sub=font(27); F_small=font(18); F_card=font(24); F_cardb=font(28); F_num=font(28)
# badge right
badge=(1088,168,1450,222); rounded(d,badge,25,(32,245,200,26),(32,245,200,90),1)
rtl(d,1422,201,'ابزار تشخیص فونت فارسی از روی تصویر',F_badge,(136,255,230,245))
d.ellipse((1110,185,1132,207),fill=(32,245,200,105))

# headline
rtl(d,1450,322,'فونت فارسی داخل تصویرت رو',F_h1,(255,255,255,255))
rtl(d,1450,402,'در چند ثانیه پیدا کن',F_h1b,(181,147,255,255))
# underline neon
for i in range(5):
    d.arc((920-i*2,405+i,1445+i*2,505+i),185,357,fill=(0,213,255,85-i*14),width=3)
# subtitle
rtl(d,1450,500,'عکس یا اسکرین‌شاتت رو آپلود کن؛ فونتینو نزدیک‌ترین فونت‌های فارسی رو',F_sub,(225,231,255,205))
rtl(d,1450,542,'با درصد شباهت و پیش‌نمایش قابل مقایسه بهت پیشنهاد می‌ده.',F_sub,(225,231,255,180))

# CTA buttons
primary=(1240,595,1450,660); rounded(d,primary,29,(132,92,255,255),None,1)
rtl(d,1410,637,'شروع با آپلود',F_card,(255,255,255,255))
# simple upload icon
d.line((1280,635,1280,610),fill=(255,255,255,230),width=4); d.polygon([(1280,603),(1266,618),(1294,618)],fill=(255,255,255,230)); d.arc((1255,622,1305,654),0,180,fill=(255,255,255,210),width=3)
secondary=(980,595,1215,660); rounded(d,secondary,29,(255,255,255,17),(255,255,255,55),1)
rtl(d,1185,637,'نمونه نتیجه',F_card,(255,255,255,230))

# mini feature chips
chips=[('فارسی و عربی', '#845CFF'),('پیشنهاد مشابه', '#20F5C8'),('درصد شباهت', '#00D5FF')]
x=1450
for label,col in chips:
    tw=d.textbbox((0,0),label,font=F_small,direction='rtl',language='fa')[2]
    w=tw+54; box=(x-w,710,x,758); rounded(d,box,24,(*rgb(col),33),(*rgb(col),95),1)
    rtl(d,x-22,741,label,F_small,(255,255,255,215)); d.ellipse((x-w+18,728,x-w+32,742),fill=(*rgb(col),220))
    x-=w+18

# Upload card left
card=(105,168,825,790)
# shadow
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA')
sd.rounded_rectangle((card[0],card[1]+10,card[2],card[3]+10),radius=44,fill=(0,0,0,105))
shadow=shadow.filter(ImageFilter.GaussianBlur(24)); tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
rounded(d,card,44,(255,255,255,18),(255,255,255,48),1)
rounded(d,(125,190,805,770),34,(0,0,0,0),(132,92,255,28),1)
# top label
rtl(d,780,232,'تصویرت رو اینجا بنداز',F_cardb,(255,255,255,245))
rtl(d,780,268,'یا برای انتخاب فایل کلیک کن',F_small,(215,222,255,150))

# dashed upload area
upload=(155,310,775,555); rounded(d,upload,34,(9,12,31,145),(132,92,255,95),2)
# dashed border overlay manually
for xx in range(upload[0]+28,upload[2]-28,34):
    d.line((xx,upload[1]+1,xx+16,upload[1]+1),fill=(132,92,255,135),width=2)
    d.line((xx,upload[3]-1,xx+16,upload[3]-1),fill=(132,92,255,100),width=2)
for yy in range(upload[1]+28,upload[3]-28,34):
    d.line((upload[0]+1,yy,upload[0]+1,yy+16),fill=(132,92,255,100),width=2)
    d.line((upload[2]-1,yy,upload[2]-1,yy+16),fill=(132,92,255,100),width=2)
# icon circle
rounded(d,(420,350,510,440),30,(132,92,255,54),(132,92,255,120),1)
d.line((465,405,465,373),fill=(255,255,255,225),width=5); d.polygon([(465,363),(445,384),(485,384)],fill=(255,255,255,225)); d.line((442,416,488,416),fill=(255,255,255,170),width=4)
rtlc(d,465,483,'JPG / PNG / WEBP',F_small,(210,218,255,150))

# process steps bottom card
steps=[('۱','آپلود تصویر'),('۲','انتخاب ناحیه متن'),('۳','دیدن فونت‌های مشابه')]
x0=735
for num,title in steps:
    box=(x0-170,610,x0,700); rounded(d,box,26,(255,255,255,16),(255,255,255,34),1)
    d.ellipse((x0-48,628,x0-18,658),fill=(32,245,200,65),outline=(32,245,200,150),width=1)
    rtlc(d,x0-33,649,num,F_small,(130,255,230,255))
    rtl(d,x0-62,675,title,F_small,(255,255,255,215))
    x0-=190

# Results preview bottom wide
results=(105,835,1450,1030); rounded(d,results,40,(255,255,255,15),(255,255,255,42),1)
rtl(d,1410,884,'پیش‌نمایش نتیجه تشخیص',F_cardb,(255,255,255,240))
rtl(d,1410,923,'همان متن تصویر با فونت‌های پیشنهادی نمایش داده می‌شود تا طراح سریع مقایسه کند.',F_small,(215,222,255,145))
# cards
res=[('ایران‌سنس', '۸۷٪', '#845CFF'),('دانا', '۸۲٪', '#20F5C8'),('وزیر', '۷۶٪', '#00D5FF'),('یکان', '۷۱٪', '#FF3DB8')]
x=910
for name,score,col in res:
    box=(x,930,x+160,1005); rounded(d,box,24,(255,255,255,13),(*rgb(col),90),1)
    rtl(d,x+135,960,name,F_small,(255,255,255,225)); ltr(d,x+22,959,score,font(19),( *rgb(col),255),anchor='lm')
    rtl(d,x+135,990,'فروش ویژه',font(22),(230,235,255,220))
    x-=180
# left original text sample
rounded(d,(150,910,390,995),28,(255,255,255,230),None,1)
rtlc(d,270,962,'فروش ویژه',font(34),(21,22,50,255))
rtl(d,390,885,'متن داخل تصویر',F_small,(210,218,255,150))

# footer design note
rtl(d,1450,1070,'پیشنهاد بدنه صفحه اول — خلوت، تمرکز روی آپلود، با همان تم هدر',font(18),(220,225,255,120))
out='/home/user/fontino_home_body_proposal.png'
img.save(out,quality=95)
print(out)
