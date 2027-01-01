import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/766750501076/scratchpad/map'
# 번호: (소스, 시작, 길이)
G={1:('IMG_6280',1.2,2.2),2:('ride',0,1.35),3:('IMG_1402',26.7,1.35),4:('IMG_0993',1.3,1.35),5:('IMG_8853',11.0,1.35),6:('IMG_9332',1.95,1.35),7:('IMG_2496',11.6,1.35),8:('IMG_7559',11.42,1.35),9:('IMG_7964',6.35,1.35),10:('IMG_3289',23.2,1.35),11:('IMG_7945',19.9,1.35),12:('IMG_6280',5.0,1.35),13:('IMG_4526',1.5,1.35),14:('IMG_8495',6.2,1.35),15:('IMG_7302',7.0,1.35),16:('IMG_0073',12.2,1.1),17:('IMG_0132',.9,1.3),18:('IMG_0096',13.2,2.8)}
# 얼굴 블러: 번호 -> (타원 x0,y0,x1,y1, 시작초)
B={4:(545,888,730,1090,0),5:(890,-70,1140,200,0),6:(180,785,445,1075,0),13:(335,695,488,885,.2)}
from PIL import Image,ImageDraw,ImageFilter
def cut(n):
    s,t,d=G[n]; p=S+'/seg/ride2.mp4' if s=='ride' else f'{S}/orig/{s}.mov'
    if s=='ride': subprocess.run(['python3','/home/user/Oak_insta/studio/pan_crop.py',S+'/../sled/orig/0038.mp4',p,'26.88','1.5','0:.42,1.5:.42'],check=True)
    base='scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p'; ex=[]; f=['-vf',base]
    if n in B:
        *e,t0=B[n]; m=Image.new('L',(1080,1920),0); ImageDraw.Draw(m).ellipse(e,fill=255); mp=f'{S}/seg/m{n}.png'; m.filter(ImageFilter.GaussianBlur(10)).save(mp)
        ex=['-loop','1','-i',mp]; f=['-filter_complex',f"[0:v]{base},split[a][b];[b]boxblur=28:3,format=yuva420p[c];[1:v]format=gray[m];[c][m]alphamerge[d];[a][d]overlay=enable='{t0 if isinstance(t0,str) else f"gte(t,{t0})"}':shortest=1,format=yuv420p"]
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',p,*ex,'-t',str(d+.1),'-an',*f,'-c:v','libx264','-crf','14','-preset','veryfast','-threads','2',f'{S}/seg/{n:02d}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{S}/seg/{n:02d}.mp4','-vf',f"fps=6/{d},scale=230:-1,tile=6x1,drawtext=text='{n}':x=6:y=6:fontsize=40:fontcolor=yellow:box=1:boxcolor=black",'-frames:v','1',f'{S}/seg/s{n:02d}.jpg'],check=True)
if __name__=='__main__':
    N=[int(x) for x in sys.argv[1:]] or list(G)
    with ThreadPoolExecutor(3) as e: list(e.map(cut,N))
