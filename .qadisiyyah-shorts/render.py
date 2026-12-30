from timing import pieces
import subprocess as sp,hashlib,json
from pathlib import Path
src='Qadisiyyah-636-Voices.mp4'
out='Qadisiyyah-636-Shorts.mp4'
def digest(f):
 h=hashlib.sha256()
 with open(f,'rb') as stream:
  for b in iter(lambda:stream.read(1048576),b''):h.update(b)
 return h.hexdigest()
assert digest(src)=='994a23c5843582a82e7bd6fb2ebf80b6be6ce18b6a600fbcc92f9835c255ad11'
# For each output frame select the nearest input frame center, exactly once.
sel=[]; kept=[]
for a,b,c,d in pieces:
 start=a*3
 length=(b-a)*3; count=(d-c)*3
 sel.append(f'between(n,{start},{3*b-1})*gt(floor(((n-{start}+1)*{count}+{length//2})/{length}),floor(((n-{start})*{count}+{length//2})/{length}))')
 for j in range(length):
  if ((j+1)*count+length//2)//length>(j*count+length//2)//length:kept.append(start+j)
 assert len(kept)==3*d
assert len(kept)==5370 and kept[0]==0 and kept[-1]==5849
assert all(1<=j-i<=2 for i,j in zip(kept,kept[1:]))
vf="select='"+'+'.join(sel)+"',setpts=N/(30*TB)"
sp.run(['ffmpeg','-hide_banner','-v','error','-stats','-xerror','-y','-i',src,'-i','short.m4a','-map','0:v:0','-map','1:a:0','-vf',vf,'-r','30','-c:v','libx264','-preset','veryfast','-crf','15','-maxrate','18M','-bufsize','32M','-g','60','-profile:v','high','-level:v','4.1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-metadata:s:a:0','language=ara','-movflags','+faststart',out],check=True)
meta=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-show_format','-of','json',out]))
v,s=meta['streams']
assert int(v['nb_frames'])==5370 and v['avg_frame_rate']=='30/1' and v['width']==1080 and v['height']==1920
assert float(v['duration'])==179 and abs(float(s['duration'])-179)<.01 and float(meta['format']['duration'])<179.1
assert s['codec_name']=='aac' and int(s['sample_rate'])==48000 and s['channels']==2
sp.run(['ffmpeg','-loglevel','error','-xerror','-i',out,'-f','null','-'],check=True)
print('SHA256',digest(out))
Path('checksum.txt').write_text(digest(out)+'  '+out+'\n')
