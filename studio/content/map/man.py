# 17번 컷 뒤쪽 사람 얼굴: 움직임을 따라가며 흐리게
import subprocess
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/766750501076/scratchpad/map/seg'; K=[(152,520),(130,485),(108,473),(92,446),(78,427),(67,409),(42,374),(44,335),(28,277),(10,254),(-60,200)]
r=subprocess.Popen(['ffmpeg','-v','error','-i',S+'/17.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',S+'/17b.mp4'],stdin=subprocess.PIPE)
n=0
while True:
    b=r.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3: break
    im=Image.frombytes('RGB',(1080,1920),b); u=min(n/30*8,len(K)-1.001); i=int(u); f=u-i; x,y=[K[i][j]*(1-f)+K[i+1][j]*f for j in(0,1)]
    bx=(int(x)-95,int(y)-100,int(x)+95,int(y)+100); c=im.crop(bx); m=Image.new('L',c.size,0); ImageDraw.Draw(m).ellipse((18,18,172,182),fill=255); im.paste(c.filter(ImageFilter.GaussianBlur(17)),bx[:2],m.filter(ImageFilter.GaussianBlur(7))); w.stdin.write(im.tobytes()); n+=1
w.stdin.close(); w.wait(); print(n)
