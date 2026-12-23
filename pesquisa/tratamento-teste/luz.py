import cv2,numpy as np
z=np.load('geo.npz');D=z['D'];V=z['V']>.999
def ret(V,ar):
    h,w=V.shape;I=cv2.integral(V.astype(np.uint8));best=(0,)
    for cw in range(w,300,-12):
        ch=int(cw/ar)
        if ch>h: continue
        S=I[ch::6,cw::6]-I[:-ch:6,cw::6][:len(I[ch::6])]-I[ch::6,:-cw:6][:,:len(I[0,cw::6])]+I[:-ch:6,:-cw:6][:len(I[ch::6]),:len(I[0,cw::6])]
        y,x=np.where(S>=cw*ch)
        if len(x): j=np.argmax(x-0.3*y);return x[j]*6,y[j]*6,cw,ch
np.set_printoptions(precision=2)
img=cv2.fastNlMeansDenoisingColored(D.astype(np.uint8),None,1.6,14,5,17).astype(np.float32)/255
lin=np.where(img<=.04045,img/12.92,((img+.055)/1.055)**2.4)
h,w=lin.shape[:2];M=z['M']
def pt(x,y):q=M@np.array([x,y,1.]);return (q[:2]/q[2])
# branco: amostra do lencol real, deixando um resto de calor
x,y=pt(1000,690).astype(int);wb=np.median(lin[y-25:y+25,x-40:x+40].reshape(-1,3),0);print('lencol BGR',wb)
lin*=wb.mean()/wb*np.array([.925,1.,1.05])
Y=lin@np.array([.0722,.7152,.2126],np.float32)
# janela azul (outra temperatura): neutraliza so ela
b=np.clip((lin[...,0]/(lin[...,2]+1e-4)-1.12)/.5,0,1);b=cv2.GaussianBlur(b.astype(np.float32),(0,0),3)[...,None]
lin=lin*(1-b*.88)+Y[...,None]*np.array([1.03,1.,.98])*b*.88
# luz: reforca a direcao que ja existe (janela a esquerda), queda para a direita e para cima
X,Yy=np.meshgrid(np.arange(w),np.arange(h));jx,jy=pt(330,330);d=np.hypot((X-jx),(Yy-jy)*1.0)/pt(1536,500)[0]
ev=1.42-1.45*np.clip((d-.22)/.78,0,1)**.9
cx,cy=pt(1010,640);ev+=.55*np.exp(-(((X-cx)/330)**2+((Yy-cy)/190)**2))      # travesseiro e canto da cama
ev-=1.15*b[...,0]                                                             # segura a janela
ev+=.0
lin=lin*(2**ev)[...,None].astype(np.float32)
Y=lin@np.array([.0722,.7152,.2126],np.float32)
T=Y*(1+Y/1.7**2)/(1+Y*.92);lin=lin*(T/(Y+1e-5))[...,None]*1.12
o=np.clip(lin,0,1);o=np.where(o<=.0031308,o*12.92,1.055*o**(1/2.4)-.055)
L=cv2.cvtColor(o.astype(np.float32),cv2.COLOR_BGR2LAB);l=L[...,0]
l=l+.28*(l-cv2.GaussianBlur(l,(0,0),28))+.35*(l-cv2.GaussianBlur(l,(0,0),1.6))
t=np.clip(l/100,0,1);l=100*(t+.10*np.sin(2*np.pi*(t-.02))*-1*.55)
hue=np.degrees(np.arctan2(L[...,2],L[...,1]));C=np.hypot(L[...,1],L[...,2])
S=cv2.GaussianBlur(D.astype(np.float32),(0,0),2.2)
rg=(S[...,2]+2)/(S[...,1]+2);wood=np.clip((rg-1.33)/.12,0,1)
reg=np.zeros((h,w),np.uint8)
for p in([(850,340),(1536,300),(1536,600),(850,600)],[(655,510),(890,510),(890,600),(720,790),(675,790)]): cv2.fillPoly(reg,[np.array([pt(*q) for q in p]).astype(int)],1)
wood=wood*reg;wood=cv2.morphologyEx(wood.astype(np.float32),cv2.MORPH_CLOSE,np.ones((13,13)));wood=cv2.GaussianBlur(wood,(0,0),1.6)[...,None]
cv2.imwrite('madeira.jpg',(wood[...,0]*255).astype(np.uint8))
sh=np.clip(l/70,.25,1)[...,None];alvo=np.array([1.6,9.6],np.float32)*sh          # neutro quente, igual em toda parede e tecido
low=cv2.GaussianBlur(L[...,1:],(0,0),22);N=alvo+(L[...,1:]-low)*.35+(low-alvo)*.16
wd=L[...,1:]*np.array([.88,.62],np.float32)+np.array([2.2,0],np.float32)
L[...,1:]=N*(1-wood)+wd*wood
g=cv2.GaussianBlur(np.random.default_rng(7).normal(0,1,l.shape).astype(np.float32),(0,0),.8);L[...,0]=np.clip(l+g*1.25,1.5,96)
O=np.clip(cv2.cvtColor(L.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
cv2.imwrite('tudo.png',O)
x,y,cw,ch=ret(V,1.5);print('aberta',x,y,cw,ch);cv2.imwrite('foto-aberta.png',cv2.resize(O[y:y+ch,x:x+cw],(1800,1200),interpolation=cv2.INTER_LANCZOS4))
a=pt(700,470);cw=470;ch=int(cw*1.25);x=int(a[0]-30);y=int(pt(870,350)[1]-150);print('detalhe',x,y,V[y:y+ch,x:x+cw].all());cv2.imwrite('foto-detalhe.png',cv2.resize(O[y:y+ch,x:x+cw],(1200,1500),interpolation=cv2.INTER_LANCZOS4))
