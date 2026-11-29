from pathlib import Path
from PIL import Image
import numpy as np,hashlib,json,time
from layout import compose,TITLES
R=Path(__file__).parent;C=Path('/home/user/.cache/agent-christmas-vol21');O=C/'exports';O.mkdir(exist_ok=True)
files=sorted((C/'artwork').glob('*.png'));assert len(files)==10
manifest=[]
for i,p in enumerate(files):
 start=time.time();im=compose(Image.open(p),i,7000);arr=np.array(im);arr[:,:,:3]=(np.round(arr[:,:,:3].astype(np.float32)/255*31)*255/31).astype('uint8');arr[arr[:,:,3]==0,:3]=0
 out=O/(p.stem+'_7000x7000.png');Image.fromarray(arr).save(out,optimize=True)
 with Image.open(out) as check:assert check.mode=='RGBA' and check.size==(7000,7000) and check.getpixel((0,0))[3]==0 and check.getextrema()[3][1]==255
 manifest.append(dict(file=out.name,slogan=TITLES[i],bytes=out.stat().st_size,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),source_dimensions=list(Image.open(C/'raw'/p.name).size),typography='no lettering; elmestka is included in listing tags only',illustration='AI-generated native 1024px source, trimmed and enlarged proportionally'))
 print('EXPORTED',out.name,out.stat().st_size,round(time.time()-start,1),'seconds',flush=True)
(R/'manifest.json').write_text(json.dumps(manifest,indent=2));print('EXPORTS_COMPLETE',flush=True)
