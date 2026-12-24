"""Endireita a foto ORIGINAL por calculo, sem IA (teste recusado pelo usuario em 24/12/2026: fora do metodo, nao usar sem ordem dele).
Uso: python3 endireitar.py original.jpg saida.jpg [topo]
topo = altura em pixels, na original, logo acima do movel mais alto (o corte comeca ai).
Corrige a inclinacao da camera. Nao corrige o esticamento da lente. Supoe lente de celular de 26 mm."""
import sys
import cv2,numpy as np
from scipy.optimize import least_squares

def R(p,r):
    cp,sp,cr,sr=np.cos(p),np.sin(p),np.cos(r),np.sin(r)
    return np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])@np.array([[1,0,0],[0,cp,-sp],[0,sp,cp]])
def H(p,r,f,w,h):
    K=np.array([[f,0,w/2],[0,f,h/2],[0,0,1]]);return K@R(p,r)@np.linalg.inv(K)
def ap(M,P):
    q=np.c_[P,np.ones(len(P))]@M.T;return q[:,:2]/q[:,2:]
def angs(M,L):
    d=ap(M,L[:,2:])-ap(M,L[:,:2]);return (np.degrees(np.arctan2(d[:,0],d[:,1]))+90)%180-90

if __name__=="__main__":
    i=cv2.imread(sys.argv[1]);h,w=i.shape[:2];asp=w/h;top=int(sys.argv[3]) if len(sys.argv)>3 else 0
    g=cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(5,5),0)
    L=np.asarray(cv2.createLineSegmentDetector().detect(g)[0]).reshape(-1,4).astype(float)
    ln=np.hypot(*(L[:,2:]-L[:,:2]).T);k=(ln>h*.06)&(abs(angs(np.eye(3),L))<28);L,ln=L[k],ln[k]
    f=26/43.27*np.hypot(w,h)
    s=least_squares(lambda v:angs(H(*v,f,w,h),L)*np.sqrt(ln/ln.max()),[0,0],loss="soft_l1",f_scale=.5)
    M=H(*s.x,f,w,h);poly=ap(M,np.array([[0,0],[w,0],[w,h],[0,h]],float));c=poly.astype(np.float32).reshape(-1,1,2)
    y0=ap(M,np.array([[w/2,top]],float))[0,1];W=0;x=0
    for x0 in np.linspace(poly[:,0].min(),poly[:,0].max(),600):
        lo,hi=0,3*w
        for _ in range(16):
            m=(lo+hi)/2
            ok=all(cv2.pointPolygonTest(c,(float(a),float(b)),False)>=0 for a in(x0,x0+m) for b in(y0,y0+m/asp))
            lo,hi=(m,hi) if ok else (lo,m)
        if lo>W:W,x=lo,x0
    if W<w*.2: sys.exit("Corte pequeno demais: aumente o topo.")
    z=w/W;T=np.array([[z,0,-z*x],[0,z,-z*y0],[0,0,1]])
    cv2.imwrite(sys.argv[2],cv2.warpPerspective(i,T@M,(w,h),flags=cv2.INTER_LANCZOS4),[1,95])
    print("tombo mediano: antes %.2f, depois %.2f graus"%(np.median(abs(angs(np.eye(3),L))),np.median(abs(angs(M,L)))))
