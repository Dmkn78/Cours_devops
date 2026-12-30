"""Black–Scholes européen sans dividendes, unités annuelles, données fictives."""
from math import erf, exp, isfinite, log, sqrt

def N(x):
    return 0.5 * (1.0 + erf(x / sqrt(2.0)))

def prix(S, K, T, r, sigma):
    """Retourne (call, put), prix par unité de sous-jacent."""
    if not all(isfinite(x) for x in (S, K, T, r, sigma)):
        raise ValueError("entrées finies requises")
    if S <= 0 or K <= 0 or T < 0 or sigma < 0:
        raise ValueError("S,K positifs ; T,sigma non négatifs")
    if T == 0:
        return max(S-K, 0), max(K-S, 0)
    actualise = K * exp(-r*T)
    if sigma == 0:
        return max(S-actualise, 0), max(actualise-S, 0)
    d1 = (log(S/K) + (r+sigma*sigma/2)*T)/(sigma*sqrt(T))
    d2 = d1 - sigma*sqrt(T)
    return S*N(d1)-actualise*N(d2), actualise*N(-d2)-S*N(-d1)

if __name__ == "__main__":
    print("S=K=100, T=1, r=5 %, sigma=20 %")
    c,p=prix(100,100,1,.05,.2)
    print(f"Call : {c:.8f} ; Put : {p:.8f}")
