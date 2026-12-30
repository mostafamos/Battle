from pathlib import Path
import struct,shutil
with open('Qadisiyyah-636-Dialogue.mp4','rb') as src,open('soundtrack.patch','rb') as delta,open('Qadisiyyah-636-Flight.mp4','wb') as out:
 for i in range(5850):
  position,size,audio=struct.unpack('<III',delta.read(12))
  out.write(delta.read(audio))
  src.seek(position)
  out.write(src.read(size))
 shutil.copyfileobj(delta,out)
