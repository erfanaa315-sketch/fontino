from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, os
W,H=1600,1050
YEKAN='/home/user/assets/fonts/Yekan.ttf'

def font(s): return ImageFont.truetype(YEKAN,s,layout_engine=ImageFont.Layout.RAQM)
def rgb(h): h=h.strip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def lerp(a,b,t): return int(a+(b-a)*t)
def rounded(d,b,r,fill,outline=None,w=1): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def rtl(d,x,y,t,f,c,anchor='rm'): d.text((x,y),t,font=f,fill=c,anchor=anchor,direction='rtl',language='fa')
def rtlc(d,x,y,t,f,c): d.text((x,y),t,font=f,fill=c,anchor='mm',direction='rtl',language='fa')
def ltr(d,x,y,t,f,c,anchor='lm'): d.text((x,y),t,font=f,fill=c,anchor=anchor)
# bg
img=Image.new('RGB',(W,H),'#080B18'); px=img.load(); c1=rgb('#070A18'); c2=rgb('#12092B')
for y in range(H):
 for x in range(W):
  tt=(y/H)*0.78+(x/W)*0.22; px[x,y]=tuple(lerp(c1[i],c2[i],tt) for i in range(3))
rgba=img.convert('RGBA')
def glow(cx,cy,r,col,a,blur):
 g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g,'RGBA')
 gd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(*rgb(col),a)); g=g.filter(ImageFilter.GaussianBlur(blur)); rgba.alpha_composite(g)
glow(220,100,280,'#845CFF',76,95); glow(1330,130,320,'#00D5FF',58,110); glow(1030,850,330,'#FF3DB8',44,125); glow(200,850,270,'#20F5C8',22,120)
img=rgba.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
for x in range(0,W,80): d.line((x,0,x,H),fill=(255,255,255,5),width=1)
for y in range(0,H,80): d.line((0,y,W,y),fill=(255,255,255,5),width=1)
random.seed(55)
for _ in range(80):
 x=random.randint(30,W-30); y=random.randint(30,H-30); a=random.randint(15,55); d.ellipse((x,y,x+1,y+1),fill=(255,255,255,a))
# header compact
header=(80,22,1520,110)
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA'); sd.rounded_rectangle((80,29,1520,117),radius=30,fill=(0,0,0,110)); shadow=shadow.filter(ImageFilter.GaussianBlur(22))
tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
rounded(d,header,30,(255,255,255,22),(255,255,255,52),1); rounded(d,(87,29,1513,103),25,(0,0,0,0),(132,92,255,36),1)
cy=67
rtl(d,1450,cy,'فونتینو',font(34),(255,255,255,248))
for t,x in [('خانه',1230),('تاریخچه جست‌وجو',1045),('فونت محبوب',805),('درباره ما',620)]: rtlc(d,x,cy,t,font(21),(255,255,255,230) if t=='خانه' else (218,225,255,180))
# left buttons simplified
signup=(105,41,221,91); rounded(d,signup,22,(132,92,255,235),(255,255,255,55),1); rtlc(d,163,67,'ثبت نام',font(20),(255,255,255,255))
cart=(245,41,393,91); rounded(d,cart,22,(255,255,255,18),(255,255,255,52),1); rtlc(d,320,67,'سبد خرید',font(20),(255,255,255,230))
# small cart mark
ix,iy=365,67; d.line((ix-24,iy-8,ix-18,iy-8,ix-15,iy+9,ix+6,iy+9),fill=(255,255,255,210),width=2); d.line((ix-14,iy,ix+6,iy),fill=(255,255,255,170),width=2); d.ellipse((ix-11,iy+13,ix-6,iy+18),fill=(32,245,200,230)); d.ellipse((ix+2,iy+13,ix+7,iy+18),fill=(32,245,200,230))
# hero right
F_badge=font(20); F_h=font(54); F_hp=font(52); F_sub=font(24); F_btn=font(22); F_small=font(18)
badge=(1050,170,1450,222); rounded(d,badge,25,(32,245,200,26),(32,245,200,90),1); rtl(d,1422,202,'ابزار تشخیص فونت فارسی از روی تصویر',F_badge,(136,255,230,245)); d.ellipse((1074,187,1095,208),fill=(32,245,200,100))
rtl(d,1450,318,'فونت فارسی را',F_h,(255,255,255,255))
rtl(d,1450,392,'از روی تصویر پیدا کن',F_hp,(181,147,255,255))
for i in range(5): d.arc((1010-i*2,395+i,1445+i*2,480+i),185,357,fill=(0,213,255,78-i*13),width=3)
rtl(d,1450,486,'تصویر یا اسکرین‌شاتت را آپلود کن؛ فونتینو نزدیک‌ترین فونت‌ها را',F_sub,(225,231,255,205))
rtl(d,1450,526,'با درصد شباهت و پیش‌نمایش مرتب نشان می‌دهد.',F_sub,(225,231,255,180))
# cta buttons
primary=(1245,575,1450,635); rounded(d,primary,28,(132,92,255,255),None,1); rtl(d,1408,614,'شروع با آپلود',F_btn,(255,255,255,255))
secondary=(1010,575,1220,635); rounded(d,secondary,28,(255,255,255,17),(255,255,255,55),1); rtl(d,1192,614,'نمونه نتیجه',F_btn,(255,255,255,230))
# chips
x=1450
for label,col in [('فارسی و عربی','#845CFF'),('پیشنهاد مشابه','#20F5C8'),('درصد شباهت','#00D5FF')]:
 tw=d.textbbox((0,0),label,font=F_small,direction='rtl',language='fa')[2]; ww=tw+54; b=(x-ww,690,x,738); rounded(d,b,24,(*rgb(col),32),(*rgb(col),92),1); rtl(d,x-22,721,label,F_small,(255,255,255,215)); d.ellipse((x-ww+18,708,x-ww+32,722),fill=(*rgb(col),220)); x-=ww+18
# upload card left smaller
card=(105,170,755,760)
shadow=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(shadow,'RGBA'); sd.rounded_rectangle((card[0],card[1]+10,card[2],card[3]+10),radius=42,fill=(0,0,0,105)); shadow=shadow.filter(ImageFilter.GaussianBlur(24)); tmp=img.convert('RGBA'); tmp.alpha_composite(shadow); img=tmp.convert('RGB'); d=ImageDraw.Draw(img,'RGBA')
rounded(d,card,42,(255,255,255,18),(255,255,255,48),1); rounded(d,(125,192,735,740),32,(0,0,0,0),(132,92,255,28),1)
rtl(d,705,236,'آپلود تصویر',font(30),(255,255,255,245)); rtl(d,705,273,'یا فایل را بکش و اینجا رها کن',font(19),(215,222,255,150))
up=(155,320,705,535); rounded(d,up,32,(9,12,31,145),(132,92,255,95),2)
# dashed border
for xx in range(up[0]+25,up[2]-25,34): d.line((xx,up[1]+1,xx+16,up[1]+1),fill=(132,92,255,135),width=2); d.line((xx,up[3]-1,xx+16,up[3]-1),fill=(132,92,255,100),width=2)
for yy in range(up[1]+25,up[3]-25,34): d.line((up[0]+1,yy,up[0]+1,yy+16),fill=(132,92,255,100),width=2); d.line((up[2]-1,yy,up[2]-1,yy+16),fill=(132,92,255,100),width=2)
rounded(d,(385,360,475,450),30,(132,92,255,54),(132,92,255,120),1); d.line((430,415,430,382),fill=(255,255,255,225),width=5); d.polygon([(430,372),(410,393),(450,393)],fill=(255,255,255,225)); d.line((407,426,453,426),fill=(255,255,255,170),width=4); rtlc(d,430,486,'JPG / PNG / WEBP',F_small,(210,218,255,150))
# steps
steps=[('۱','آپلود'),('۲','انتخاب متن'),('۳','نتیجه')]; x0=685
for n,t in steps:
 b=(x0-145,595,x0,675); rounded(d,b,24,(255,255,255,16),(255,255,255,34),1); d.ellipse((x0-44,612,x0-16,640),fill=(32,245,200,65),outline=(32,245,200,150),width=1); rtlc(d,x0-30,633,n,font(17),(130,255,230,255)); rtl(d,x0-58,658,t,font(18),(255,255,255,215)); x0-=170
# result preview simplified bottom
resbox=(105,815,1450,1000); rounded(d,resbox,38,(255,255,255,15),(255,255,255,42),1)
rtl(d,1410,862,'نمونه نتیجه بعد از آپلود',font(30),(255,255,255,240)); rtl(d,1410,900,'فونت‌های مشابه با درصد شباهت و پیش‌نمایش همان متن نمایش داده می‌شوند.',F_small,(215,222,255,150))
# original sample
rounded(d,(150,895,385,980),27,(255,255,255,230),None,1); rtlc(d,268,948,'فروش ویژه',font(34),(21,22,50,255)); rtl(d,385,875,'متن تصویر',F_small,(210,218,255,150))
# result cards
x=890
for name,score,col in [('ایران‌سنس','۸۷٪','#845CFF'),('دانا','۸۲٪','#20F5C8'),('وزیر','۷۶٪','#00D5FF'),('یکان','۷۱٪','#FF3DB8')]:
 b=(x,900,x+160,975); rounded(d,b,24,(255,255,255,13),(*rgb(col),90),1); rtl(d,x+135,930,name,F_small,(255,255,255,225)); ltr(d,x+24,930,score,font(19),(*rgb(col),255)); rtl(d,x+135,960,'فروش ویژه',font(21),(230,235,255,220)); x-=180
rtl(d,1450,1030,'پیشنهاد بدنه صفحه اول — نسخه خلوت‌تر',font(18),(220,225,255,120))
out='/home/user/fontino_home_body_proposal_v2.png'; img.save(out,quality=95); print(out)
