# Poly Haven(CC0)の写真から質感用の画像を作る。  mkdir -p build/ph && cd build/ph && python3 ../../tools/make_textures.py
import json,urllib.request,os,cv2,numpy as np
H={'User-Agent':'yururi-ensen-game/1.0'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read()
L=dict(wood2='fine_grained_wood',stone='worn_rock_natural_01',tile2='granular_concrete',plaster2='white_stucco',cloth='rough_linen',straw2='thatch_roof_angled',bark='japanese_cedar_bark')
G=dict(grass='leafy_grass',path='park_dirt',sand='coast_sand_01',soil='farm_soil')
for n,a in {**L,**G}.items():
    if os.path.exists(n+'_d.jpg'): continue
    f=json.loads(get('https://api.polyhaven.com/files/'+a))
    for k,q in dict(d='Diffuse',h='Displacement',r='Rough').items():
        if q in f: open(f'{n}_{k}.jpg','wb').write(get(f[q]['1k']['jpg']['url']))
S=512
def hp(g,s,c):
    g=g.astype(np.float32); p=np.pad(g,S//2,mode='wrap'); b=cv2.GaussianBlur(p,(0,0),s)[S//2:-S//2,S//2:-S//2]; d=g-b; return np.clip(127+d*(c/max(1e-3,d.std())),0,255)
R=lambda n,k:cv2.resize(cv2.imread(f'{n}_{k}.jpg',0),(S,S),interpolation=cv2.INTER_AREA)
strip=[]
for n in L:
    d=R(n,'d'); h=d if n.startswith('wood') else R(n,'h'); s=24 if n[:4] in('wood','ston','tile','plas','stra') else 60
    strip.append(np.dstack([hp(R(n,'r'),s,24),hp(h,s,40),hp(d,s,38)]).astype(np.uint8))
o='../../public/tex/'
cv2.imwrite(o+'detail.jpg',np.vstack(strip),[cv2.IMWRITE_JPEG_QUALITY,86])
gs=[]
for n in G:
    c=cv2.resize(cv2.imread(n+'_d.jpg'),(S,S),interpolation=cv2.INTER_AREA); x=np.dstack([hp(c[:,:,i],30,34) for i in range(3)]).astype(np.uint8); gs.append(x); cv2.imwrite(o+n.rstrip('2')+'.jpg',x,[cv2.IMWRITE_JPEG_QUALITY,86])

