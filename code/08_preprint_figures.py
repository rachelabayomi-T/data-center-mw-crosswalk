"""Step 8. Draw the preprint's ten figures (Matplotlib and Seaborn). Usage: python 08_preprint_figures.py [output folder]"""
import json, pathlib, sys
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, seaborn as sns
from matplotlib.patches import FancyBboxPatch
from matplotlib.colors import ListedColormap
from crosswalk_rows import ROWS
ROOT=pathlib.Path(__file__).resolve().parent.parent; OUT=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"report/preprint_figures"; OUT.mkdir(parents=True,exist_ok=True)
s=json.loads((ROOT/"report/preprint_stats.json").read_text()); b=json.loads((ROOT/"report/stats.json").read_text())
sns.set_theme(style="ticks",rc={"font.family":"DejaVu Sans","font.size":8,"axes.labelsize":9,"xtick.labelsize":7.5,"ytick.labelsize":7.5,"legend.fontsize":7.5,"axes.linewidth":.8,
 "xtick.direction":"in","ytick.direction":"in","xtick.top":True,"ytick.right":True,"xtick.minor.visible":True,"ytick.minor.visible":True,"legend.frameon":False,"savefig.dpi":300,"pdf.fonttype":42,"lines.linewidth":1.6,"axes.edgecolor":"black","text.color":"black","axes.labelcolor":"black","xtick.color":"black","ytick.color":"black"})
BL,OR,GR,INK,MU="#1f77d0","#e8590c","#0a9d6e","#111111","#6b6b6b"; W=3.45
def grid(ax,a="both"): ax.grid(axis=a,ls=":",lw=.6,color="#c4c4c4",zorder=0); ax.set_axisbelow(True)
def save(f,n): f.savefig(OUT/f"{n}.pdf",bbox_inches="tight",pad_inches=.03); f.savefig(f"/tmp/{n}.png",dpi=130,bbox_inches="tight",pad_inches=.03); plt.close(f)
nom=lambda ax,w:ax.tick_params(axis=w,which="minor",length=0)
# 1 schematic
f,ax=plt.subplots(figsize=(7.1,2.75)); ax.set_xlim(0,100); ax.set_ylim(0,40); ax.axis("off")
def box(x,y,w,h,t,c,fs=8.5,fc="white"): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1",fc=fc,ec=c,lw=1.4)); ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs)
ax.add_patch(FancyBboxPatch((1,13),61,26,boxstyle="round,pad=0,rounding_size=1",fc="#f6f8fb",ec=MU,lw=1,ls="--")); ax.text(2.5,36.6,"Facility or campus boundary",fontsize=7.5,color=MU,va="center")
box(3,17,17,14,"IT equipment\n(servers, storage,\nnetwork)",BL,7.3); box(24,17,17,14,"Cooling, power\nconversion,\nlighting",GR,8); box(45,17,15,14,"On-site\ngeneration",OR,8)
box(69,17,12,14,"Utility\nmeter",INK,8); box(87,17,12,14,"Grid",INK,8)
for x0,x1 in ((62,69),(81,87)): ax.annotate("", (x0,24),(x1,24),arrowprops=dict(arrowstyle="->",color=INK,lw=1.1))
for x0,x1,y,t,c in((3,20,10.5,"IT boundary: D1–D3, M2",BL),(3,60,4.6,"Facility boundary, grid plus on-site: M1 (Q5 and M8 state facility load)",GR),(66,99,10.5,"Grid boundary: Q1–Q4, C1–C3, C6,\nM3–M4 (C4, C5: service rating)",INK)):
    ax.annotate("",(x0,y),(x1,y),arrowprops=dict(arrowstyle="|-|,widthA=.25,widthB=.25",color=c,lw=1.2)); ax.text((x0+x1)/2 if x0!=3 or x1!=20 else x0,y-1.6,t,ha="left" if (x0,x1)==(3,20) else "center",va="top",fontsize=7.5)
save(f,"fig01_boundaries")
# 2 completeness heatmap
ids=[r["id"] for r in ROWS]; pub={"Dominion Energy Virginia":"Dominion"}
lab=[f"{r['id']}  {pub.get(r['publisher'],r['publisher'])}" for r in ROWS]; M=np.array([[{"-":0,"N":1,"S":2}[x] for x in s["code"][i]] for i in ids])
f,ax=plt.subplots(figsize=(W,4.6)); sns.heatmap(M,ax=ax,cmap=ListedColormap(["#efefef","#f6c7a8","#1f77d0"]),cbar=False,linewidths=1,linecolor="white",yticklabels=lab,xticklabels=["Peak\ninterval","Coincidence\nrule","On-site\ngeneration"])
for (i,j),v in np.ndenumerate(M): ax.text(j+.5,i+.52,["n/a","no","yes"][v],ha="center",va="center",fontsize=7,color="white" if v==2 else INK)
ax.tick_params(which="both",length=0); ax.xaxis.tick_top(); ax.tick_params(axis="y",rotation=0); save(f,"fig02_completeness")
# 3 ladder
q=b["q"]; rows=[("Tracked queue",q["total"],0),("Approved to\nEnergize",q["a2e_june"],0),("All-time peaks,\nsummed",5700,1),("June peaks,\nsummed",q["nonsim_june"],1),("June peak\nof the sum",q["sim_june"],1)]
f,ax=plt.subplots(figsize=(W,2.6))
for i,(n,v,m) in enumerate(rows): ax.plot(v,4-i,"o" if m else ("s" if i==0 else "D"),ms=7,color=OR if m else (MU if i==0 else BL),zorder=3); ax.annotate(f"{v:,}" if v!=5700 else "≈5,700",(v,4-i),xytext=(-8 if i==0 else 8,0),textcoords="offset points",ha="right" if i==0 else "left",va="center",fontsize=7.5,bbox=dict(fc="white",ec="none",pad=.8))
ax.set_xscale("log"); ax.set_xlim(2e3,1e6); ax.set_ylim(-.6,4.6); ax.set_yticks(range(5)); ax.set_yticklabels([r[0] for r in rows][::-1]); nom(ax,"y"); grid(ax); ax.set_xlabel("MW (log scale)")
ax.plot([],[],"s",color=MU,label="Mixed queue"); ax.plot([],[],"D",color=BL,label="Approved"); ax.plot([],[],"o",color=OR,label="Metered"); f.legend(*ax.get_legend_handles_labels(),loc="lower center",bbox_to_anchor=(.55,.97),ncol=3,handletextpad=.2,columnspacing=.8); f.tight_layout(); save(f,"fig03_ladder")
# 4 vintages
k=list(s["vint"]); x=np.arange(len(k)); mon=["May","Jun","Jul","Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar","Apr","May","Jun"]
f,ax=plt.subplots(figsize=(W,2.7)); ax.plot(x,[s["vint"][i][-1]/1e3 for i in k],"-o",color=BL,ms=4,label="Latest published",zorder=3)
fx=[i for i in x if len(s["vint"][k[i]])>1]; ax.plot(fx,[s["vint"][k[i]][0]/1e3 for i in fx],"s",mfc="white",mec=OR,mew=1.4,ms=6,label="First published",zorder=4)
ax.annotate("May 2026 restated by +7.5%",(12,475),xytext=(6.2,520),fontsize=7.5,va="center",ha="center",arrowprops=dict(arrowstyle="-",lw=.8,color=INK,shrinkB=4))
ax.set_xticks(x); ax.set_xticklabels([m+("\n2025" if i==0 else "\n2026" if i==8 else "") for i,m in enumerate(["M","J","J","A","S","O","N","D","J","F","M","A","M","J"])],fontsize=7); nom(ax,"x"); ax.set_ylim(0,560); ax.set_ylabel("Tracked large load (GW)"); grid(ax,"y"); ax.legend(loc="lower right"); f.tight_layout(); save(f,"fig04_vintages")
# 5 observed
o=s["obs"]; xi=[int(r[0][-2:]) for r in o]; full=list(range(3,12)); bymonth=dict(zip(xi,o))
f,ax=plt.subplots(figsize=(W,2.8)); ax.plot(full,[bymonth[i][1]/1e3 if i in bymonth else np.nan for i in full],"-D",color=BL,ms=4.5,label="Approved to Energize"); ax.plot(full,[bymonth[i][2]/1e3 if i in bymonth else np.nan for i in full],"-o",color=OR,ms=4.5,label="Monthly peaks, summed")
z=[(a,r[3]/1e3) for a,r in zip(xi,o) if r[3]]; ax.plot(full,[bymonth[i][3]/1e3 if i in bymonth and bymonth[i][3] else np.nan for i in full],"--^",color=GR,ms=5,label="Monthly peak of the sum")
for a,r in zip(xi,o): ax.annotate(f"{100*r[2]/r[1]:.0f}%",(a,r[2]/1e3),xytext=(0,6),textcoords="offset points",ha="center",fontsize=7)
ax.set_xlim(2.5,11.6); ax.set_xticks(range(3,12)); ax.set_xticklabels(["Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov"]); nom(ax,"x"); ax.set_ylim(0,13.5); ax.set_ylabel("GW"); ax.set_xlabel("Month of 2026"); grid(ax,"y"); ax.legend(loc="upper left",ncol=1,labelspacing=.25); f.tight_layout(); save(f,"fig05_observed")
# 6 PJM ratios
A26c=[35,270,1245,3250,4700,6020]+[6335]*4; A26d=[25,189,872,2275,3290,4214]+[4435]*4
CEc=[2070,3379,4919,6286,7670,8744,9520,10071,10401]; CEd=[1378,2269,3351,4372,5418,6223,6794,7188,7426]; PEc=[135,489,793,968,1105,1162,1190,1190,1412]; PEd=[105,382,616,747,848,887,907,907,1084]
DLc=[48,89,130,156]; DLd=[33,62,91,109]
f,ax=plt.subplots(figsize=(W,2.9)); 
ax.plot(range(2027,2036),np.ones(9),"-D",color=BL,ms=4,label="AES Ohio, 2027 filing"); ax.plot(range(2027,2036),np.array(PEd)/PEc,"-^",color=GR,ms=4.5,label="PECO, 2027 filing"); ax.plot(range(2027,2036),np.array(A26d[1:])/A26c[1:],"--D",mfc="white",color=BL,ms=4,label="AES Ohio, 2026 filing")
ax.plot(range(2027,2036),np.array(CEd)/CEc,"-o",color=OR,ms=4,label="ComEd, 2027 filing"); ax.plot(range(2032,2036),np.array(DLd)/DLc,":s",color=INK,ms=4,label="Duquesne Light, 2027 filing")
ax.set_ylim(.6,1.28); ax.set_ylabel("Demand / capacity"); ax.set_xlabel("Forecast year"); ax.set_xticks(range(2027,2036,2)); nom(ax,"x"); grid(ax,"y"); ax.legend(loc="upper left",ncol=1,labelspacing=.2,borderaxespad=.3,fontsize=7); f.tight_layout(); save(f,"fig06_pjm_ratio")
# 7 heatmap
Rv=[1.1,1.2,1.3,1.4,1.5]; Uv=[.8,.75,.7,.65,.62]; H=np.array([[100*r*u for r in Rv] for u in Uv])
f,ax=plt.subplots(figsize=(W,2.7)); sns.heatmap(H,ax=ax,cmap="viridis",annot=True,fmt=".0f",annot_kws={"size":8},linewidths=.8,linecolor="white",xticklabels=Rv,yticklabels=Uv,cbar_kws={"label":"Metered peak per 100 MW\nof IT design capacity (MW)"})
ax.tick_params(which="both",length=0); ax.tick_params(axis="y",rotation=0); ax.set_xlabel("Design ratio $R$ (facility / IT)"); ax.set_ylabel("Utilization $U$ (peak / contract)"); f.tight_layout(); save(f,"fig07_conversion_heatmap")
# 8 floors
C=np.linspace(25.01,200,800); aep=np.where(C<=75,15+.85*(C-25),np.minimum(57.5+C-75,.85*C))
f,ax=plt.subplots(figsize=(W,2.9)); ax.plot(C,.85*C,"-",color=BL,label="Dominion, transmission"); ax.plot(C,aep,"--",color=OR,label="AEP Ohio"); ax.plot(C,.6*C,"-.",color=GR,label="Dominion, on-peak generation"); ax.plot(C,.7*C,":",color=INK,label="Metered peak at $U=0.70$")
ax.plot([s["be"]],[.7*s["be"]],"o",mfc="white",mec=INK,ms=6,zorder=5); ax.annotate(f"AEP Ohio floor passes\n0.70 of contract at {s['be']:.0f} MW",(s["be"],.7*s["be"]),xytext=(107,20),fontsize=7.2,va="center",bbox=dict(fc="white",ec="none",pad=1),zorder=6); ax.plot([46,105],[28,21],color=INK,lw=.7,zorder=2)
ax.set_xlim(20,200); ax.set_ylim(0,205); ax.set_xlabel("Contracted demand (MW)"); ax.set_ylabel("Demand (MW)"); grid(ax); ax.legend(loc="upper left",labelspacing=.25); f.tight_layout(); save(f,"fig08_floors")
# 9 mean/max
g=np.linspace(0,2,300); qq=(1+g)**(1/11); r=np.ones_like(g); r[1:]=(1-qq[1:]**-12)/(12*(1-1/qq[1:]))
f,ax=plt.subplots(figsize=(W,2.5)); ax.plot(100*g,r,color=BL); 
for a in(.25,.5,1): v=s["g"][str(int(a*100))]/100; ax.plot(100*a,v,"o",mfc="white",mec=BL,ms=5.5); ax.annotate(f"{v:.2f}",(100*a,v),xytext=(-24,-11) if a==.5 else (6,4),textcoords="offset points",fontsize=7.5)
ax.axhline(s["r7"]/100,ls="--",lw=1,color=OR); ax.text(190,s["r7"]/100+.008,"ERCOT, May–Nov 2026: 0.85",ha="right",va="bottom",fontsize=7.5,color="#b8420a")
ax.set_xlim(0,200); ax.set_ylim(.6,1.02); ax.set_xlabel("Growth: first to twelfth month (%)"); ax.set_ylabel("Average / highest\nmonthly peak"); grid(ax); f.tight_layout(); save(f,"fig09_mean_max")
# 10 on-site
gam=np.linspace(0,.5,200); f,axs=plt.subplots(2,1,figsize=(W,4.1),sharex=True); a,c=axs
for u,col,ls in((.62,GR,"-."),(.70,OR,"-"),(.80,BL,"--")): a.plot(100*gam,u/(1-gam),ls,color=col,label=f"$U_0={u:.2f}$")
a.axhline(1,lw=.8,color=INK); a.set_ylabel("Item 14 / Item 11"); a.set_ylim(.5,1.7); a.legend(loc="upper left"); a.plot(100*50/130,.7/(1-50/130),"o",mfc="white",mec=OR,ms=6,zorder=5)
for p_,col,ls in((1.1,GR,"-."),(1.32,OR,"-"),(1.5,BL,"--")): c.plot(100*gam,p_*(1-gam),ls,color=col,label=f"True PUE {p_:.2f}")
c.axhline(1,lw=.8,color=INK); c.set_ylabel("Item 24 / Item 22"); c.set_ylim(.5,1.7); c.legend(loc="upper right"); c.set_xlabel("Share supplied on site (%)"); c.set_xlim(0,50)
for i,t in zip(axs,"ab"): grid(i); i.text(-.17,1.0,f"({t})",transform=i.transAxes,fontweight="bold",fontsize=9)
f.tight_layout(); save(f,"fig10_onsite"); print("ten figures written to",OUT)
