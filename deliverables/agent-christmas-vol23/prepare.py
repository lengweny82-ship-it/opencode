from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage
import numpy as np,json
from layout import compose
R=Path(__file__).parent;C=Path('/home/user/.cache/agent-christmas-vol23')
for n in ['artwork','designs']:(C/n).mkdir(exist_ok=True)
SELECT={'01':[],'02':[],'03':[2,4,5],'04':[81,82,98,99,103,104,107,108,109,110,111,113,114],'05':[],'06':[156,157,160],'07':[],'08':[],'09':[],'10':[]}
report=[]
for i,p in enumerate(sorted((C/'inputs').glob('*.png'))):
 im=Image.open(p).convert('RGB');a=np.array(im);rgb=a.astype(float);lo=rgb.min(2);spread=rgb.max(2)-lo;white=(lo>=239)&(spread<=13);external=(lo>140)&(spread<24)
 seed=np.zeros(external.shape,bool);seed[0]=external[0];seed[-1]=external[-1];seed[:,0]=external[:,0];seed[:,-1]=external[:,-1];outside=ndimage.binary_propagation(seed,mask=external);labels,n=ndimage.label(white);selected=np.isin(labels,SELECT[p.name[:2]])&white;bg=ndimage.binary_propagation(outside|selected,mask=external|selected)
 shadow=np.zeros(bg.shape,bool)
 alpha=np.where(bg,0.,1.);edge=(~bg)&ndimage.binary_dilation(bg);solid=(~bg)&(~ndimage.binary_dilation(bg,iterations=2))
 if solid.any():
  _,ind=ndimage.distance_transform_edt(~solid,return_indices=True);nearest=rgb[ind[0],ind[1]];estimate=np.max((255-rgb)/np.maximum(255-nearest,1),axis=2);usable=edge&(estimate>.03)&(estimate<1)&(lo>140);alpha[usable]=np.clip(estimate[usable],0,1);rgb[usable]=255-(255-rgb[usable])/alpha[usable,None]
 rgba=np.dstack([np.clip(rgb,0,255).astype('uint8'),np.round(alpha*255).astype('uint8')]);rgba[rgba[:,:,3]==0,:3]=0
 art=Image.fromarray(rgba);bbox=art.getbbox();art=art.crop(bbox);art.save(C/'artwork'/p.name);out=compose(art,i);out.save(C/'designs'/p.name)
 report.append(dict(file=p.name,source_dimensions=list(im.size),crop_box=list(bbox),background_method='edge-connected neutral white and gray, with selected enclosed gaps; intentional whites retained',background_components=SELECT[p.name[:2]],internal_pixels_removed=int((bg&~outside).sum()),floor_tint_pixels_removed=int(shadow.sum())))
 print('PREPARED',p.name,art.size,flush=True)
for name,color in [('dark','#263B3C'),('light','#e7decb'),('magenta','#a33e76')]:
 sheet=Image.new('RGB',(1800,850),color);d=ImageDraw.Draw(sheet)
 for i,p in enumerate(sorted((C/'designs').glob('*.png'))):
  im=Image.open(p);im.thumbnail((350,370));x=i%5*360;y=i//5*425;sheet.paste(im,(x,y),im);d.text((x+8,y+395),p.stem,fill='white' if name!='light' else '#172929')
 sheet.save(R/f'review-{name}.jpg',quality=94)
(R/'transparency-checks.json').write_text(json.dumps(report,indent=2))
