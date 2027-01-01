import sys,subprocess
src,out,ss,dur,kf=sys.argv[1:6]; zoom=float(sys.argv[6]) if len(sys.argv)>6 else 1.0; cy=float(sys.argv[7]) if len(sys.argv)>7 else .5
K=[tuple(map(float,k.split(':'))) for k in kf.split(',')]
e=str(K[-1][1])
for (t0,x0),(t1,x1) in reversed(list(zip(K,K[1:]))):
    e=f"if(lt(t,{t1}),{x0}+({x1}-{x0})*(1-cos(PI*(t-{t0})/({t1}-{t0})))/2,{e})"
w=f"ih*9/16*{zoom}"; h=f"ih*{zoom}"
x=f"max(0,min(iw-ow,iw*({e})-ow/2))"
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss',ss,'-t',dur,'-i',src,'-vf',f"crop=w='{w}':h='{h}':x='{x}':y='(ih-oh)*{cy}',scale=1080:1920:flags=lanczos,setsar=1",'-an','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',out],check=True)
