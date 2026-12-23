import cv2,numpy as np
from scipy.optimize import least_squares
A=cv2.imread('../antes.png');h,w=A.shape[:2]
B=cv2.resize(cv2.imread('limpo.png'),(w,h),interpolation=cv2.INTER_CUBIC)
# 1. objetos soltos: IA so dentro da mascara
m=np.zeros((h,w),np.uint8)
for p in([(1050,615),(1140,590),(1345,590),(1350,675),(1290,725),(1130,700),(1045,655)],[(875,730),(960,725),(1115,755),(1110,780),(1050,800),(1015,885),(905,940),(880,935),(935,865),(880,800)],[(1090,820),(1185,760),(1310,765),(1420,850),(1536,880),(1536,1024),(1330,1024),(1200,960),(1090,875)],[(785,535),(825,522),(855,540),(822,563)]): cv2.fillPoly(m,[np.array(p)],255)
core=m.copy();m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)));m[:,:0]=0
pw=np.zeros_like(m);cv2.fillPoly(pw,[np.array([(885,470),(1170,455),(1175,560),(900,600)]),np.array([(1195,450),(1536,450),(1536,585),(1200,592)])],255);m[(pw>0)&(core==0)]=0
m[(np.indices(m.shape)[1]>868)&(np.indices(m.shape)[0]<585)]=0
o=cv2.SIFT_create(4000);ga,gb=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in(A,B)]
k1,d1=o.detectAndCompute(gb,255-m);k2,d2=o.detectAndCompute(ga,255-m)
g=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,2) if x.distance<.75*y.distance]
H,inl=cv2.findHomography(np.float32([k1[x.queryIdx].pt for x in g]),np.float32([k2[x.trainIdx].pt for x in g]),cv2.RANSAC,3)
B=cv2.warpPerspective(B,H,(w,h),borderMode=cv2.BORDER_REPLICATE); print('pontos de alinhamento',int(inl.sum()),'de',len(g))
f=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7))),(0,0),4)[...,None]/255.
ring=(cv2.dilate(m,np.ones((41,41)))>0)&(m==0)
off=cv2.GaussianBlur((A.astype(np.float32)-B)*ring[...,None],(0,0),45)/(cv2.GaussianBlur(ring.astype(np.float32),(0,0),45)[...,None]+1e-3)
C=A*(1-f)+np.clip(B+off,0,255)*f
print('area da foto tocada pela IA: %.1f%%'%((f>0.004).mean()*100))
# 2. verticais: gira a camera virtual, sem inventar pixel
F=1024.;K=np.array([[F,0,w/2],[0,F,h/2],[0,0,1]])
L=[((645,0),(705,520)),((335,0),(437,440)),((862,360),(882,520)),((1522,322),(1530,470))]
def R(a):return cv2.Rodrigues(np.array([0,a[2],0]))[0]@cv2.Rodrigues(np.array([a[0],0,0]))[0]@cv2.Rodrigues(np.array([0,0,a[1]]))[0]
def P(M,p):q=M@np.array([*p,1.]);return q[:2]/q[2]
def e(a):
    M=K@R(a)@np.linalg.inv(K);r=[]
    for p,q in L:u,v=P(M,p),P(M,q);r.append((v[0]-u[0])/np.hypot(*(v-u)))
    for p,q in[((900,366),(1518,334))]:u,v=P(M,p),P(M,q);r.append(.6*(v[1]-u[1])/np.hypot(*(v-u)))
    return r
s=least_squares(lambda b:e([b[0],b[1],0.])[:4],[0.,0.]);s.x=np.array([*s.x,0.]);print('inclinacao corrigida (graus)',np.degrees(s.x),'erro final (graus)',np.degrees(e(s.x)))
M=K@R(s.x)@np.linalg.inv(K);u,v=P(M,(900,366)),P(M,(1518,334));k=(v[1]-u[1])/(v[0]-u[0]);print('nivelamento da cabeceira (graus)',np.degrees(np.arctan(k)));M=np.array([[1,0,0],[-k*.9,1,0],[0,0,1.]])@M;c=np.array([P(M,p) for p in((0,0),(w,0),(w,h),(0,h))]);T=np.array([[1,0,-c[:,0].min()],[0,1,-c[:,1].min()],[0,0,1.]])
Z=tuple(int(min(v,4000)) for v in np.ceil(np.ptp(c,axis=0)));D=cv2.warpPerspective(C.astype(np.float32),T@M,Z,flags=cv2.INTER_LANCZOS4);V=cv2.warpPerspective(np.ones((h,w),np.float32),T@M,Z)
np.savez('geo.npz',D=np.clip(D,0,255),V=V,M=T@M);cv2.imwrite('reto.jpg',np.clip(D,0,255).astype(np.uint8));cv2.imwrite('limpo_comp.jpg',C);print(Z)
