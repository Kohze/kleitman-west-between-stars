"""Plot dyadic series and the continuous middle-rank envelope for the paper."""
import os
from pathlib import Path
base = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(base/"tmp"/"mpl"))
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
ink,sea,gold,gray = "#12344D","#076660","#B55820","#536778"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":9,
    "mathtext.fontset":"stix", "text.color":ink, "axes.labelcolor":ink,
    "xtick.color":gray, "ytick.color":gray, "pdf.fonttype":42})
def tak(x):
    y=np.zeros_like(x)
    for i in range(32):
        z=x*(2**i)
        y+=np.abs(z-np.rint(z))*2.**(-i)
    return y
def phase(t):
    x=2.**(-(t%1))
    return tak(x)/x-(t%1)
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.83))
fig.subplots_adjust(left=.075,bottom=.22,right=.977,top=.845,wspace=.265)
for ax in (a,b):
    ax.spines[['left','right','top']].set_visible(False)
    ax.spines['bottom'].set_color('#B5C4CD')
    ax.tick_params(length=0,pad=4,labelsize=8)
    ax.grid(axis='y',color='#DDE6EB',lw=.6)
    ax.set_axisbelow(True)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
a.set_title('Limiting deficit',loc='left',fontweight='bold',size=10,pad=7)
n=2**16
t=np.arange(2*n+1)/n
lam=1-np.log(2)
f=phase(t)
running=np.minimum.accumulate((f+lam*t)[::-1])[::-1]-lam*t
a.plot(t[:n+1],f[:n+1],color=ink,lw=.92,label='$A=0$')
a.plot(t[:n+1],running[:n+1],color=sea,lw=1.55,label=r'$A\geq 1$')
a.set(xlim=(0,1),ylim=(-.008,.55),xticks=[0,.25,.5,.75,1],yticks=[0,.1,.2,.3,.4],xlabel=r'Fractional offset $\theta$')
a.legend(loc='upper left',borderaxespad=.12,frameon=False,ncol=2,handlelength=1.7)
star=.8735682607471
x=np.linspace(.5,1,n+1)
w=tak(x)-x*(1-np.log(2*x))
b.set_title('First zero after one half',loc='left',fontweight='bold',size=10,pad=7)
b.axhline(0,color=ink,lw=.7)
b.plot(x,w,color=ink,lw=.92)
b.fill_between(x,w,0,where=(x<=star),color=sea,alpha=.12)
b.plot(star,0,'o',color=gold,ms=4)
b.annotate(r'$x_* \simeq 0.873568$',xy=(star,0),xytext=(.555,-.17),color=gold,
    arrowprops=dict(arrowstyle='->',lw=.85,color=gold),fontsize=10)
b.text(.525,.247,'$W(x)$',color=ink,size=11)
b.set(xlim=(.5,1),ylim=(-.33,.32),xticks=[.5,.6,.7,.8,.9,1],yticks=[-.3,-.2,-.1,0,.1,.2,.3],xlabel=r'Cube density $x$')
assert abs(phase(np.array([.5]))[0]-.3843157794)<1e-8
assert abs(running[n//2]-lam/2)<1e-8
assert abs(tak(np.array([star]))[0]-star*(1-np.log(2*star)))<1e-8
for dest in (base/'evidence'/'middle_profile.pdf',base/'tmp'/'between'/'profile.png'):
    dest.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(dest,dpi=165,metadata={"CreationDate":None,"ModDate":None} if dest.suffix=='.pdf' else {})
