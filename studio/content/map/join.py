import subprocess,sys
sys.path.insert(0,'/tmp/claude-0/s/766750501076/scratchpad/map'); from segs import G,S
out=sys.argv[1]; t=0;fs=[]
for n in range(1,19): a=round(t*30);t=round(t+G[n][2],4);fs.append(round(t*30)-a)
tot=sum(fs); print(fs,tot)
i=[];f=''
for k,n in enumerate(range(1,19)): i+=['-i',f'{S}/seg/{n:02d}.mp4' if n!=17 else S+'/seg/17b.mp4']; f+=f'[{k}:v]trim=end_frame={fs[k]},setpts=PTS-STARTPTS[v{k}];'
for k in range(4): i+=['-framerate','30','-i',f'{S}/ov{k}/%04d.png']
f+=''.join(f'[v{k}]' for k in range(18))+'concat=n=18[v];'+''.join(f'[{18+k}:v]' for k in range(4))+"concat=n=4,format=rgba[o];[v][o]overlay=shortest=1,format=yuv420p[x]"
subprocess.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',f,'-map','[x]','-r','30','-c:v','libx264','-crf','17','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],check=True)
