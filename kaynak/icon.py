from PIL import Image,ImageDraw
import os
def fg(S):
    k=4;n=S*k;im=Image.new('RGBA',(n,n),(0,0,0,0));d=ImageDraw.Draw(im);u=n/108
    d.rounded_rectangle([34*u,28*u,74*u,80*u],5*u,fill='white')
    d.rectangle([40*u,28*u,42*u,80*u],fill='#C9D3EA')
    for y in (38,44): d.rounded_rectangle([47*u,y*u,(68 if y==38 else 61)*u,(y+2)*u],u,fill='#1F3A7A')
    d.rounded_rectangle([47*u,69*u,66*u,74*u],u,fill='#FFE066')
    p=[(44,58),(51,58),(54,62),(58,49),(62,65),(64,58),(71,58)]
    d.line([(x*u,y*u) for x,y in p],fill='#D0242B',width=int(2.4*u),joint='curve')
    return im.resize((S,S),Image.LANCZOS)
for q,m in(('mdpi',1),('hdpi',1.5),('xhdpi',2),('xxhdpi',3),('xxxhdpi',4)):
    os.makedirs('res/mipmap-'+q,exist_ok=True);f=fg(int(108*m));f.save('res/mipmap-%s/ic_fg.png'%q)
    S=int(108*m);bg=Image.new('RGBA',(S,S),'#16264D');bg.alpha_composite(f);c=int(18*m);bg.crop((c,c,S-c,S-c)).save('res/mipmap-%s/ic_launcher.png'%q)
