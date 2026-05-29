from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, os

W, H = 1600, 1100
img = Image.new('RGB', (W, H), '#090B1A')
d = ImageDraw.Draw(img)

# ---------- Helpers ----------
def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0,2,4))

def lerp(a,b,t): return int(a + (b-a)*t)

def add_linear_gradient(base, top='#0B1026', bottom='#120A2D'):
    px = base.load()
    c1, c2 = hex_to_rgb(top), hex_to_rgb(bottom)
    for y in range(H):
        t = y/(H-1)
        for x in range(W):
            # diagonal softness
            tt = min(1, max(0, t*0.85 + x/W*0.15))
            px[x,y] = tuple(lerp(c1[i], c2[i], tt) for i in range(3))

add_linear_gradient(img)
d = ImageDraw.Draw(img, 'RGBA')

# fonts
FONT_REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONT_SERIF_BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'

def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size=size, layout_engine=ImageFont.Layout.RAQM)

f_logo = font(34, True)
f_nav = font(20)
f_btn = font(22, True)
f_hero = font(58, True)
f_hero2 = font(52, True)
f_sub = font(26)
f_small = font(19)
f_card_title = font(24, True)
f_num = font(36, True)
f_result = font(25, True)
f_percent = font(30, True)
f_preview_big = font(38, True)
f_badge = font(18, True)

# Persian/RTL text helper
def rtl_text(draw, xy, text, font_obj, fill, anchor='ra', **kwargs):
    draw.text(xy, text, font=font_obj, fill=fill, anchor=anchor, direction='rtl', language='fa', **kwargs)

def ltr_text(draw, xy, text, font_obj, fill, anchor='la', **kwargs):
    draw.text(xy, text, font=font_obj, fill=fill, anchor=anchor, **kwargs)

def rounded_rect(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def glow_circle(layer, cx, cy, r, color, blur=70, alpha=110):
    g = Image.new('RGBA', (W,H), (0,0,0,0))
    gd = ImageDraw.Draw(g, 'RGBA')
    gd.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(*hex_to_rgb(color), alpha))
    g = g.filter(ImageFilter.GaussianBlur(blur))
    layer.alpha_composite(g)

# layer for glows
rgba = img.convert('RGBA')
# background glows
glow_circle(rgba, 250, 130, 220, '#8A5CFF', blur=90, alpha=80)
glow_circle(rgba, 1360, 180, 270, '#00D5FF', blur=100, alpha=65)
glow_circle(rgba, 1260, 980, 300, '#FF3DB8', blur=120, alpha=50)
glow_circle(rgba, 130, 920, 280, '#22FFC8', blur=120, alpha=35)
img = rgba.convert('RGB')

d = ImageDraw.Draw(img, 'RGBA')

# subtle grid / abstract strokes
for x in range(70, W, 80):
    d.line((x, 0, x, H), fill=(255,255,255,7), width=1)
for y in range(60, H, 80):
    d.line((0, y, W, y), fill=(255,255,255,5), width=1)

# decorative Persian glyphs
for i, ch in enumerate(['ف','ی','گ','ک','ن','ط','م']):
    x = [180, 420, 760, 1160, 1450, 980, 290][i]
    y = [270, 760, 150, 720, 410, 930, 980][i]
    d.text((x,y), ch, font=font(80, True), fill=(255,255,255,16), anchor='mm', direction='rtl', language='fa')

# ---------- Navbar ----------
nav_box = (90, 55, 1510, 135)
rounded_rect(d, nav_box, 30, fill=(255,255,255,18), outline=(255,255,255,38), width=1)
# logo icon
rounded_rect(d, (1365, 75, 1424, 114), 18, fill=(132,92,255,255))
d.ellipse((1378, 83, 1411, 108), fill=(13,18,45,255))
d.line((1386, 96, 1404, 96), fill=(255,255,255,230), width=4)
rtl_text(d, (1345, 101), 'فونت‌یاب', f_logo, (255,255,255,255))
# nav items (right-to-left)
rtl_text(d, (1055, 101), 'خانه', f_nav, (255,255,255,210))
rtl_text(d, (955, 101), 'روش کار', f_nav, (255,255,255,160))
rtl_text(d, (830, 101), 'نمونه نتایج', f_nav, (255,255,255,160))
rtl_text(d, (690, 101), 'قیمت‌گذاری', f_nav, (255,255,255,160))
# left button
rounded_rect(d, (118, 73, 285, 118), 22, fill=(255,255,255,235))
rtl_text(d, (258, 103), 'شروع رایگان', f_btn, (17,18,43,255))

# ---------- Hero Text ----------
# badge
rounded_rect(d, (1120, 185, 1455, 232), 22, fill=(28,245,196,28), outline=(70,255,215,90), width=1)
rtl_text(d, (1433, 216), 'ویژه طراحان فارسی‌زبان', f_badge, (120,255,225,255))
d.ellipse((1138, 199, 1168, 219), fill=(34,255,200,90))

rtl_text(d, (1450, 328), 'فونت فارسی را', f_hero, (255,255,255,255))
# gradient-ish emphasis by drawing shadow and text
rtl_text(d, (1450, 395), 'از روی عکس پیدا کن', f_hero2, (181,147,255,255))
# underline neon
for i in range(6):
    d.arc((1030-i*2, 410+i, 1440+i*2, 482+i), 184, 356, fill=(0,220,255,90-i*12), width=3)

subtitle = ['عکس، اسکرین‌شات یا پوستر را آپلود کن؛', 'ابزار نزدیک‌ترین فونت‌های فارسی را با درصد شباهت نشان می‌دهد.']
rtl_text(d, (1450, 475), subtitle[0], f_sub, (224,230,255,210))
rtl_text(d, (1450, 518), subtitle[1], f_sub, (224,230,255,185))

# CTA buttons
rounded_rect(d, (1240, 565, 1450, 630), 28, fill=(132,92,255,255))
rtl_text(d, (1418, 607), 'آپلود تصویر', f_btn, (255,255,255,255))
# upload icon
cx, cy = 1278, 598
d.line((cx, cy+13, cx, cy-12), fill=(255,255,255,230), width=4)
d.polygon([(cx, cy-18),(cx-12, cy-4),(cx+12, cy-4)], fill=(255,255,255,230))
d.arc((cx-23,cy-5,cx+23,cy+27), 0, 180, fill=(255,255,255,230), width=3)

rounded_rect(d, (965, 565, 1215, 630), 28, fill=(255,255,255,18), outline=(255,255,255,55), width=1)
rtl_text(d, (1185, 607), 'دیدن نمونه نتیجه', f_btn, (255,255,255,230))

# stats
stats = [('۱۲۰۰+', 'فونت قابل ایندکس'), ('۱۰ ثانیه', 'تا نتیجه اولیه'), ('٪۹۰', 'تمرکز روی فارسی')]
x_positions = [1365, 1165, 960]
for (num, label), x in zip(stats, x_positions):
    rounded_rect(d, (x-145, 690, x+35, 785), 28, fill=(255,255,255,13), outline=(255,255,255,30), width=1)
    rtl_text(d, (x+10, 716), num, f_num, (255,255,255,245))
    rtl_text(d, (x+10, 750), label, f_small, (210,218,255,160))

# ---------- Main app mockup left ----------
# app container shadow
shadow = Image.new('RGBA', (W,H), (0,0,0,0))
sd = ImageDraw.Draw(shadow, 'RGBA')
rounded_rect(sd, (105, 178, 865, 875), 44, fill=(0,0,0,95))
shadow = shadow.filter(ImageFilter.GaussianBlur(24))
tmp = img.convert('RGBA')
tmp.alpha_composite(shadow)
img = tmp.convert('RGB')
d = ImageDraw.Draw(img, 'RGBA')

rounded_rect(d, (105, 178, 865, 875), 44, fill=(16,20,48,230), outline=(255,255,255,45), width=1)
# top browser bar
rounded_rect(d, (130, 205, 840, 264), 24, fill=(255,255,255,20), outline=(255,255,255,25), width=1)
for i,c in enumerate([(255,91,132),(255,206,86),(69,255,183)]):
    d.ellipse((160+i*30, 227, 176+i*30, 243), fill=(*c,230))
rounded_rect(d, (300, 222, 662, 247), 12, fill=(255,255,255,18))
ltr_text(d, (320, 240), 'fontyab.ai/search', font(15), (255,255,255,120))

# upload card
rounded_rect(d, (150, 295, 820, 505), 34, fill=(255,255,255,16), outline=(255,255,255,42), width=1)
# dashed border simulation
for i in range(0, 630, 22):
    d.line((170+i, 315, min(170+i+10,800),315), fill=(132,92,255,130), width=2)
    d.line((170+i, 485, min(170+i+10,800),485), fill=(132,92,255,90), width=2)
for i in range(0, 170, 22):
    d.line((170, 315+i,170,min(315+i+10,485)), fill=(132,92,255,90), width=2)
    d.line((800, 315+i,800,min(315+i+10,485)), fill=(132,92,255,90), width=2)
# upload icon
rounded_rect(d, (440, 330, 530, 420), 30, fill=(132,92,255,55), outline=(132,92,255,100), width=1)
d.line((485, 386, 485, 350), fill=(255,255,255,220), width=5)
d.polygon([(485,342),(466,362),(504,362)], fill=(255,255,255,220))
d.line((460, 398, 510, 398), fill=(255,255,255,180), width=4)
rtl_text(d, (705, 449), 'تصویر نوشته را اینجا رها کن', font(25, True), (255,255,255,235))
rtl_text(d, (665, 480), 'JPG, PNG, WEBP  تا ۱۰ مگابایت', font(17), (210,218,255,135))

# crop preview area
rounded_rect(d, (150, 535, 475, 805), 32, fill=(9,12,31,255), outline=(255,255,255,35), width=1)
# fake poster preview gradient
for yy in range(552, 788):
    t=(yy-552)/(788-552)
    col=(lerp(18,96,t), lerp(25,40,t), lerp(65,164,t), 255)
    d.line((168,yy,457,yy), fill=col)
# fake selected text bounding box
rounded_rect(d, (200, 628, 430, 705), 18, fill=(255,255,255,230))
rtl_text(d, (405, 682), 'فروش ویژه', font(34, True), (21,22,50,255))
d.rectangle((190, 618, 440, 715), outline=(39,255,205,240), width=4)
# handles
for x,y in [(190,618),(440,618),(190,715),(440,715)]:
    d.ellipse((x-6,y-6,x+6,y+6), fill=(39,255,205,255))
rtl_text(d, (440, 837), '۱. انتخاب ناحیه متن', font(19, True), (140,255,228,240))

# right side fields/results mini
rounded_rect(d, (500, 535, 820, 608), 24, fill=(255,255,255,16), outline=(255,255,255,35), width=1)
rtl_text(d, (790, 565), 'متن تشخیص‌داده‌شده', font(17), (210,218,255,140))
rtl_text(d, (790, 596), 'فروش ویژه', font(28, True), (255,255,255,245))

# mini results cards
result_cards = [
    ('ایران‌سنس Bold', '۸۷٪', '#845CFF'),
    ('دانا Heavy', '۸۲٪', '#20F5C8'),
    ('وزیر Bold', '۷۶٪', '#00D5FF'),
]
y=630
for name, perc, col in result_cards:
    rounded_rect(d, (500, y, 820, y+58), 20, fill=(255,255,255,15), outline=(255,255,255,30), width=1)
    d.ellipse((785, y+19, 805, y+39), fill=(*hex_to_rgb(col),230))
    rtl_text(d, (770, y+37), name, font(19, True), (255,255,255,225))
    ltr_text(d, (525, y+38), perc, font(23, True), (*hex_to_rgb(col),255), anchor='la')
    y+=70

# ---------- Results section bottom/right ----------
rounded_rect(d, (900, 820, 1450, 1015), 40, fill=(255,255,255,15), outline=(255,255,255,38), width=1)
rtl_text(d, (1415, 865), 'نمونه نمایش نتیجه', f_card_title, (255,255,255,235))
rtl_text(d, (1415, 902), 'همان متن با فونت‌های پیشنهادی رندر می‌شود تا سریع مقایسه کنی.', font(18), (210,218,255,150))

# result preview row
cards = [
    ('ایران‌سنس', '۸۷٪', (132,92,255)),
    ('دانا', '۸۲٪', (32,245,200)),
    ('وزیر', '۷۶٪', (0,213,255)),
]
for i,(name,score,c) in enumerate(cards):
    x0=920+i*170
    rounded_rect(d, (x0, 925, x0+150, 995), 24, fill=(255,255,255,14), outline=(*c,90), width=1)
    rtl_text(d, (x0+128, 956), name, font(17, True), (255,255,255,220))
    ltr_text(d, (x0+20, 956), score, font(18, True), (*c,255))
    rtl_text(d, (x0+128, 985), 'فروش ویژه', font(21, True), (230,235,255,220))

# lower left feature chips
features = [
    ('آپلود سریع', '#845CFF'),
    ('کراپ ناحیه متن', '#20F5C8'),
    ('پیشنهاد فونت مشابه', '#00D5FF'),
    ('لینک خرید/دانلود', '#FF3DB8'),
]
x=120
for label,col in features:
    tw = d.textbbox((0,0), label, font=font(19, True), direction='rtl', language='fa')[2]
    rounded_rect(d, (x, 920, x+tw+60, 970), 25, fill=(*hex_to_rgb(col),35), outline=(*hex_to_rgb(col),100), width=1)
    d.ellipse((x+18, 937, x+34, 953), fill=(*hex_to_rgb(col),230))
    rtl_text(d, (x+tw+45, 953), label, font(19, True), (255,255,255,220))
    x += tw+85

# Footer small note
rtl_text(d, (1450, 1055), 'کانسپت بصری نسخه اول — تاریک، نئونی، گلس‌مورفیسم، مخصوص جامعه طراحان', font(18), (220,225,255,120))

# sharpen slightly
# already RGB
out = '/home/user/fontyab_homepage_mockup.png'
img.save(out, quality=95)
print(out)
