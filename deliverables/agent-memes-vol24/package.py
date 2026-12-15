from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,zipfile,hashlib,shutil
R=Path(__file__).parent;C=Path('/home/user/.cache/agent-memes-vol24');U=Path('/home/user/.cache/github-push/deliverables');D=U/'agent-memes-vol24'
manifest=json.loads((R/'manifest.json').read_text());assert len(manifest)==10
listings=json.loads((R/'listings.json').read_text());assert len(listings)==10
colors=['#E8DFCD','#47626B','#E6DDCB','#E7DDCA','#A3B8C0','#E5DCCA','#A0B4BF','#E4DCD0','#D7D0C4','#3E5B66']
names=['JETT: NOODLE WIND','OMEN: FITTED SHEET','SOVA: DRONE SELFIE','RAZE: PAINT MISHAP','KILLJOY: CABLE KNOT','BREACH: TINY TEACUP','CHAMBER: STUCK SNACK','NEON: SHOELACE DELAY','VIPER: ONION TEARS','GEKKO + WINGMAN: SNACK']
fontroot=Path('/usr/share/fonts/truetype/dejavu')
def font(size,bold=False):return ImageFont.truetype(str(fontroot/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
sheet=Image.new('RGB',(2500,1400),'#f4f1eb');draw=ImageDraw.Draw(sheet)
draw.text((35,24),'VALORANT EVERYDAY MEMES / VOL.24',font=font(44,True),fill='#172b2c')
draw.text((38,82),'10 cute + funny designs  /  Transparent PNG 7000 x 7000 px  /  Shop tag: elmestka',font=font(23),fill='#465653')
for i,(p,hx,name) in enumerate(zip(sorted((C/'designs').glob('*.png')),colors,names)):
 x=25+i%5*495;y=135+i//5*575;draw.rounded_rectangle((x,y,x+470,y+550),radius=18,fill='white')
 tile=Image.new('RGBA',(450,435),hx);im=Image.open(p).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((425,415));tile.alpha_composite(im,((450-im.width)//2,(435-im.height)//2));sheet.paste(tile.convert('RGB'),(x+10,y+10));draw.text((x+18,y+455),f'{i+1:02d}  {name}',font=font(21,True),fill='#172b2c');draw.text((x+18,y+501),f'SHIRT  {hx}',font=font(21),fill='#5b6570')
draw.text((35,1320),'AI-generated 1408 x 768 px sources, cropped and enlarged. Transparent print PNGs; shirt colors are previews.',font=font(22),fill='#465653');draw.text((35,1355),'Unofficial Valorant fan art. Not endorsed by Riot. No commercial authorization guaranteed.',font=font(21),fill='#465653');sheet.save(R/'preview.jpg',quality=94)
readme=(R/'README.md').read_text(encoding='utf-8')
(R/'README.md').write_text(readme,encoding='utf-8');(R/'START_HERE.txt').write_text(readme,encoding='utf-8')

checks=[]
for item in manifest:
 p=C/'exports'/item['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256']
 with Image.open(p) as im:
  im.load();assert im.size==(7000,7000) and im.mode=='RGBA';alpha=im.getchannel('A');ext=alpha.getextrema();bbox=alpha.getbbox();assert ext==(0,255) and all(im.getpixel(pt)[3]==0 for pt in [(0,0),(6999,0),(0,6999),(6999,6999)])
  hist=alpha.histogram();checks.append(dict(file=p.name,mode=im.mode,size=list(im.size),alpha_extrema=list(ext),alpha_bounding_box=list(bbox),transparent_pixels=hist[0],partial_alpha_pixels=sum(hist[1:255]),corner_alpha_zero=True))
(R/'export-validation.json').write_text(json.dumps(checks,indent=2))
pack=C/'Agent_Memes_Vol24_elmestka_10_Everyday_Designs_7000x7000.zip'
include=['copy-ready-all-details.md','README.md','START_HERE.txt','preview.jpg','redbubble-listing-copy.md','Listing_Copy_EN_DE_FR_ES.txt','listings.json','titles-and-colors.md','Titles_And_Colors_EN_DE_FR_ES.txt','Titles_And_Colors_EN_DE_FR_ES.csv','garment-colors.md','Garment_Colors.txt','Garment_Colors.csv','manifest.json','transparency-checks.json','export-validation.json','tag-validation.json','tags-only.md','Tags_Only_EN_DE_FR_ES.txt','Tags_Only_EN_DE_FR_ES.csv']
with zipfile.ZipFile(pack,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for item in manifest:z.write(C/'exports'/item['file'],'PNG_7000x7000/'+item['file'])
 for name in include:z.write(R/name,name)
with zipfile.ZipFile(pack) as z:
 assert z.testzip() is None;pngs=[n for n in z.namelist() if n.startswith('PNG_7000x7000/')];assert len(pngs)==10
assert pack.stat().st_size<100*1024*1024
(R/'download-checks.json').write_text(json.dumps(dict(zip=pack.name,bytes=pack.stat().st_size,sha256=hashlib.sha256(pack.read_bytes()).hexdigest(),zip_crc_test='passed',png_count=10,listing_count=40),indent=2))
D.mkdir(parents=True,exist_ok=True)
for p in R.iterdir():
 if p.is_file() and p.suffix!='.py':shutil.copy2(p,D/p.name)
source=[]
for p in sorted((C/'raw').glob('*.png')):
 entry=dict(design=p.stem,native_dimensions=list(Image.open(p).size),native_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 for kind,folder in [('native','raw'),('selected-input','inputs'),('clean-artwork','artwork'),('composition','designs')]:
  target=D/'sources'/kind/p.name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(C/folder/p.name,target);entry[kind]=str(target.relative_to(D));entry[kind+'_sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
 source.append(entry)
provenance=dict(rights='Unofficial Valorant fan art; no commercial authorization guaranteed',illustrations=source,lettering='no written slogans or watermarks; Omen has an illustrative question mark',shop_tag='elmestka',shop_name_printed_in_art=False,shop_tag_in_all_languages=True)
(D/'source-reference.json').write_text(json.dumps(provenance,indent=2));(R/'source-reference.json').write_text(json.dumps(provenance,indent=2))
shutil.copy2(pack,U/pack.name)
print('PACKAGE_COMPLETE',pack.stat().st_size,hashlib.sha256(pack.read_bytes()).hexdigest(),flush=True)
