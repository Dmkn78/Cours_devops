"""Courbe pédagogique : obligations annuelles, nominal 100, prix pleins fictifs."""
from math import exp, isfinite, log, sqrt

def bootstrap(quotes):
    """quotes : (maturité entière en années, coupon en monnaie/an, prix plein)."""
    D={0:1.0}
    for t,c,p in quotes:
        if not isinstance(t,int) or isinstance(t,bool) or t!=len(D) or t<1:
            raise ValueError("échéances 1,2,... sans lacune et dans l'ordre")
        if not all(isfinite(x) for x in (c,p)) or c<0 or p<=0:
            raise ValueError("prix positif et coupon non négatif, tous deux finis")
        df=(p-c*sum(D[i] for i in range(1,t)))/(100+c)
        if not isfinite(df) or df<=0:
            raise ValueError("facteur d'actualisation non positif")
        D[t]=df
    if len(D)<2:
        raise ValueError("au moins une cotation")
    return D

def prix(cashflows,D):
    cashflows=tuple(cashflows)
    if any(not isfinite(c) for _,c in cashflows):
        raise ValueError("flux finis")
    return sum(c*facteur(t,D) for t,c in cashflows)

def facteur(t,D):
    """Interpolation log-linéaire de D, hypothèse explicite; pas d'extrapolation."""
    if not isfinite(t) or t<0 or t>max(D):
        raise ValueError("échéance hors courbe")
    if t in D: return D[t]
    lo=max(x for x in D if x<t)
    hi=min(x for x in D if x>t)
    a=(t-lo)/(hi-lo)
    return exp((1-a)*log(D[lo])+a*log(D[hi]))

def taux_zero(t,D):
    if t<=0:
        raise ValueError("taux spot défini pour t>0")
    return -log(facteur(t,D))/t

QUOTES=[(1,0,98),(2,5,99.4),(3,4,96.96)]

if __name__=="__main__":
    D=bootstrap(QUOTES)
    for t in (1,2,3):
        print(f"{t} an(s) : D={D[t]:.6f} ; zéro continu={100*taux_zero(t,D):.4f} %")
    print(f"D(1,5)={facteur(1.5,D):.6f} (convention log-linéaire)")
