from PIL import Image
TITLES=[None]*10
def compose(art,index,size=1024):
 art=art.convert('RGBA');art=art.crop(art.getbbox());scale=950/1024*size/max(art.size);art=art.resize((round(art.width*scale),round(art.height*scale)),Image.Resampling.LANCZOS);out=Image.new('RGBA',(size,size));out.alpha_composite(art,((size-art.width)//2,(size-art.height)//2));return out
