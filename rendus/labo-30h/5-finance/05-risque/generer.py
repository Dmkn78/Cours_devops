"""Chocs de spot fictifs, T/r/sigma constants; écrit tableau CSV et graphique PNG."""
import argparse,csv,importlib.util
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'03-grecs'/'solution.py'
s=importlib.util.spec_from_file_location('grecs',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
args=(100,100,1,.05,.2)
def lignes():
    S,K,T,r,sigma=args;delta,gamma,_=m.grecs(*args);c0=m.prix(*args)[0]
    rows=[]
    for h in range(-20,21):
        vrai=m.prix(S+h,K,T,r,sigma)[0]-c0
        lin=delta*h;quad=lin+.5*gamma*h*h
        rows.append((h,vrai,lin,quad,vrai-lin,vrai-quad))
    return rows
def main():
    import os,tempfile
    with tempfile.TemporaryDirectory() as cache:
        os.environ.setdefault("MPLCONFIGDIR",cache)
        os.environ.setdefault("XDG_CACHE_HOME",cache)
        render()

def render():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    q=argparse.ArgumentParser();q.add_argument('dossier',nargs='?',type=Path,default=Path(__file__).parent);a=q.parse_args()
    a.dossier.mkdir(exist_ok=True,parents=True);rows=lignes()
    with (a.dossier/'chocs.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(['choc_S','variation_exacte','delta','delta_gamma','erreur_delta','erreur_delta_gamma'])
        for row in rows:w.writerow([row[0],*(f'{x:.9f}' for x in row[1:])])
    x,c,l,q,e1,e2=zip(*rows)
    fig,ax=plt.subplots(2,1,figsize=(8.5,6.6),sharex=True,gridspec_kw={'height_ratios':[2,1]},layout='constrained')
    ax[0].plot(x,c,color='#0B2447',lw=2.6,label='Variation exacte')
    ax[0].plot(x,l,color='#E07A36',ls='--',lw=2,label='Delta')
    ax[0].plot(x,q,color='#168AAD',ls='-.',lw=2,label='Delta + gamma')
    ax[0].set_ylabel('Variation du prix');ax[0].set_title('Call fictif : approximation du risque spot');ax[0].legend(loc='upper left')
    ax[1].plot(x,e1,color='#E07A36',ls='--',label='Exact − delta')
    ax[1].plot(x,e2,color='#168AAD',ls='-.',label='Exact − delta − gamma')
    ax[1].axhline(0,color='#666',lw=.8);ax[1].set_xlabel('Choc de spot ΔS');ax[1].set_ylabel('Erreur signée');ax[1].legend()
    for a0 in ax:a0.grid(alpha=.22);a0.axvline(0,color='#999',lw=.7)
    fig.savefig(a.dossier/'chocs.png',dpi=150,metadata={'Title':'Risque spot fictif du call'})
    plt.close(fig)
    print(f'{len(rows)} chocs ; erreurs absolues max delta={max(abs(v) for v in e1):.9f}, delta-gamma={max(abs(v) for v in e2):.9f}')
    for h in (-20,-10,0,10,20):print(next(row for row in rows if row[0]==h))
if __name__=='__main__':main()
