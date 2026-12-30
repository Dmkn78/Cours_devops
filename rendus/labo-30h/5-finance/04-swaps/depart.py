"""Swaps par annuels synthétiques, calendrier unitaire, mono-courbe."""
from math import isfinite
QUOTES=[.02,.025,.028,.03]
def bootstrap(rates):
    D=[]
    for s in rates:
        if not isfinite(s) or s<=-1:raise ValueError('taux par fini et > -100 % requis')
        df=1/(1+s)**(len(D)+1)
        if not isfinite(df) or df<=0:raise ValueError('facteur non positif')
        D.append(df)
    if not D:raise ValueError('aucune cotation')
    return D
def swap_pv(D,n,s,nominal=1):
    if not 1<=n<=len(D):raise ValueError('maturité hors courbe')
    return nominal*(1-D[n-1]-s*sum(D[:n]))
if __name__=='__main__':
    D=bootstrap(QUOTES)
    for i,(r,d) in enumerate(zip(QUOTES,D),1):
        print(f'{i} an(s) ; swap {100*r:.2f} % ; D={d:.9f} ; PV={swap_pv(D,i,r):+.12e}')
