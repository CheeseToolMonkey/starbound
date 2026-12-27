"""Builds the mod's ship sprites from the installed game's own ship art."""
import sys, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
SRC="/home/user/osb/run/assets/packed/ships/"
def hull(name, plate, trim, seed=1, windows=(255,214,120)):
    im=Image.open(SRC+name+".png").convert("RGBA"); bl=Image.open(SRC+name+"blocks.png").convert("RGBA")
    a=np.array(im); b=np.array(bl); H,W=a.shape[:2]
    # block image is 8px per cell, aligned to the bottom-left with an offset from the structure file
    import json,re
    st=json.loads(re.sub(r"//.*","",open(SRC+name+".structure").read()))
    ox,oy=st["backgroundOverlays"][0]["position"]
    inner=((b[...,:3]!=[255,0,0]).any(-1)) & ((b[...,:3]!=[255,255,255]).any(-1)) & (b[...,3]>0)
    big=np.kron(inner,np.ones((8,8),bool)); bh=big.shape[0]
    mask=np.zeros((H,W),bool)
    # overlay lower-left in blocks is (ox,oy) relative to the block image's lower-left
    x0=int(round(-ox*8)); y0=H-(bh-int(round(oy*8)))
    for_y=slice(max(0,y0),min(H,y0+bh)); for_x=slice(max(0,x0),min(W,x0+big.shape[1]))
    mask[for_y,for_x]=big[for_y.start-y0:for_y.stop-y0, for_x.start-x0:for_x.stop-x0]
    rnd=random.Random(seed); P=np.zeros((H,W,3),float)
    yy=np.arange(H)[:,None]; xx=np.arange(W)[None,:]
    base=np.array(plate,float)
    P[:]=base
    row=yy//24; shift=(row*37)%64
    cell=((xx+shift)//64+row*7)
    rng=np.random.default_rng(seed); shade=rng.uniform(.82,1.08,4096)[cell%4096]
    P*=shade[...,None]
    P[(yy%24<2)[:,0]]*=.62
    P[((xx+shift)%64<2)]*=.68
    P[(yy%24==2)[:,0]]*=1.25
    win=((yy%48>=30)&(yy%48<37)&((xx+shift)%32>=10)&((xx+shift)%32<18)&(rng.uniform(0,1,4096)[((xx+shift)//32+row*13)%4096]<.55))
    P[win]=windows
    out=a.copy().astype(float)
    out[mask,:3]=P[mask]; out[mask,3]=255
    # trim: hull reds become the faction colour, greys lean to the plate colour
    r,g,bb=out[...,0],out[...,1],out[...,2]; nm=~mask
    red=nm&(r>g*1.35)&(r>bb*1.35)&(r>60)
    lum=out[...,:3].mean(-1,keepdims=True)/255
    out[red,:3]=(np.array(trim)*(lum*1.7))[red].clip(0,255)
    grey=nm&~red&(np.abs(r-g)<24)&(np.abs(g-bb)<24)
    t=np.array(plate,float)/max(plate)
    out[grey,:3]=(out[...,:3]*(0.35+0.65*t))[grey]
    return Image.fromarray(out.clip(0,255).astype("uint8"),"RGBA"), mask
def shrink(im,s,colors=40,outline=(14,14,20)):
    w,h=int(im.width*s),int(im.height*s)
    p=im.convert("RGBa").resize((w,h),Image.BOX).convert("RGBA")
    a=np.array(p); al=a[...,3]>110
    rgb=Image.fromarray(a[...,:3]).quantize(colors,dither=0).convert("RGB")
    o=np.dstack([np.array(rgb),np.where(al,255,0).astype("uint8")])
    # contrast and a one pixel dark outline keep the pixel-art look after scaling
    e=al&~(np.roll(al,1,0)&np.roll(al,-1,0)&np.roll(al,1,1)&np.roll(al,-1,1))
    o[...,:3]=((o[...,:3].astype(float)-90)*1.18+92).clip(0,255); o[e,:3]=outline
    o[~al]=0
    im=Image.fromarray(o.astype("uint8"),"RGBA"); bb=im.getbbox(); im=im.crop(bb)
    return im
if __name__=="__main__":
    S=Image.new("RGBA",(1500,900),(20,24,44,255)); y=10
    for n,pl,tr,s in [("human/humanT5",(176,186,200),(60,190,230),.27),("apex/apexT5",(120,112,116),(210,40,40),.4),("apex/apexT1",(120,112,116),(210,40,40),.3),("apex/apexT8",(110,102,108),(210,40,40),.6),("human/humanT6",(150,160,170),(70,130,220),.3)]:
        im=shrink(hull(n,pl,tr)[0],s); print(n,im.size); S.alpha_composite(im,(10,y)); y+=im.height+8
        if n.endswith("T5") and "human" in n: S.alpha_composite(im.resize((im.width*3,im.height*3),0),(560,10))
        if n.endswith("apexT5"): S.alpha_composite(im.resize((im.width*2,im.height*2),0),(680,260))
    S.save("/tmp/art.png")
