import sys,glob,os
from PIL import Image,ImageDraw
d=sys.argv[1]; n=int(sys.argv[2]); fs=sorted(glob.glob(d+'/*.jpg')); w,h=2000//n,2000//n*9//16; s=Image.new('RGB',(w*n,h*((len(fs)+n-1)//n)))
for i,f in enumerate(fs):
    im=Image.open(f).resize((w,h)); ImageDraw.Draw(im).text((4,2),os.path.basename(f)[2:-4],fill='yellow',stroke_width=2,stroke_fill='black'); s.paste(im,(i%n*w,i//n*h))
s.save(d+'.jpg',quality=88)
