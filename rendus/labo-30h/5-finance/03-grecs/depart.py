"""Grecs du call BS européen sans dividendes, vega par 1,00 de sigma."""
from math import exp,log,sqrt,pi,erf,isfinite
from pathlib import Path
import importlib.util
def _pricer():
    p=Path(__file__).resolve().parents[1]/'01-pricer'/'solution.py'
    s=importlib.util.spec_from_file_location('pricer',p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m.prix
prix=_pricer()
def grecs(S,K,T,r,sigma):
    if not all(isfinite(x) for x in (S,K,T,r,sigma)) or min(S,K,T,sigma)<=0:
        raise ValueError('S,K,T,sigma strictement positifs, paramètres finis')
    d1=(log(S/K)+(r+sigma*sigma/2)*T)/(sigma*sqrt(T))
    phi=exp(-d1*d1/2)/sqrt(2*pi)
    delta=(1+erf(d1/sqrt(2)))/2
    gamma=phi/(S*sigma*sqrt(T))
    vega=S*phi*sqrt(T)/100
    return delta,gamma,vega
def differences(S,K,T,r,sigma,h=.01,k=.00001):
    if not 0<h<S or not 0<k<sigma:raise ValueError('pas centraux valides requis')
    c=lambda s,v:prix(s,K,T,r,v)[0]
    return ((c(S+h,sigma)-c(S-h,sigma))/(2*h),
            (c(S+h,sigma)-2*c(S,sigma)+c(S-h,sigma))/h**2,
            (c(S,sigma+k)-c(S,sigma-k))/(2*k))
if __name__=='__main__':
    args=(100,100,1,.05,.2)
    for name,x,y in zip(('delta','gamma','vega'),grecs(*args),differences(*args)):
        print(f'{name}: analytique {x:.9f} ; différence finie {y:.9f}')
