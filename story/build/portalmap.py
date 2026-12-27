"""Backdrop of the portal screen: the ark's silhouette."""
from PIL import Image, ImageDraw
import numpy as np, fleet
def run(out):
    B=Image.new("RGBA",(520,210),(8,13,22,244)); d=ImageDraw.Draw(B)
    for y in range(0,210,15): d.line([0,y,520,y],fill=(13,22,34,244))
    for x in range(0,520,15): d.line([x,0,x,210],fill=(13,22,34,244))
    a=fleet.cached("morningstar"); a=a[0] if isinstance(a,(tuple,list)) else a; a=a.convert("RGBA"); a=a.crop(a.getbbox()); w=500; h=max(1,round(a.height*w/a.width)); a=np.array(a.resize((w,h),Image.BOX).resize((w,max(h,44)),Image.BOX)).astype(float); l=a[...,:3].mean(-1,keepdims=True)/255; a[...,:3]=np.array((70,150,190))*(.35+l*1.1); a[1::2,:,3]*=.7; a[...,3]*=.75; a=Image.fromarray(a.clip(0,255).astype("uint8")); B.alpha_composite(a,(10,92-a.height//2))
    d.rectangle([0,0,519,209],outline=(24,40,54,255)); d.rectangle([1,1,518,208],outline=(206,160,66,255)); d.rectangle([3,3,516,206],outline=(46,82,100,255)); d.rectangle([4,4,515,22],fill=(20,34,48,255)); d.line([4,23,515,23],fill=(206,160,66,255)); d.line([8,165,511,165],fill=(46,82,100,255)); B.save(out+"/interface/sfl/portalback.png")
