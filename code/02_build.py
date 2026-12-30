"""Step 2. Write the crosswalk table and work out every number in the report.

Plain-language note: nothing in the report is typed by hand. This step writes
report/stats.json, and the report reads its numbers from there.
"""
import csv, json, pathlib
from crosswalk_rows import ROWS, F
from sources import SOURCES
ROOT = pathlib.Path(__file__).resolve().parent.parent
def write(path, rows, cols):
    with open(ROOT/path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
write("data/processed/crosswalk.csv", [dict(r, url=SOURCES[r["source"]][1]) for r in ROWS], F+["url"])

# ---- published inputs, copied from the sources (03_qa.py finds each one in its document)
q = dict(total=466497, no_study=257.6, review=151.1, s94=11.8, s95=37.1, a2e_not_op=3.2, observed=5.7,
         a2e_june=8927, nonsim_june=3900, sim_june=3675)
a2e = 9456
monthly = {"June":3900, "July":4370, "August":4316, "September":4132, "October":5115}
pjm = [("AES Ohio, 2026 forecast",2033,6335,4435,"AES26"),("AES Ohio, 2027 forecast",2033,6485,6485,"AES27"),
       ("Duquesne Light, 2027 forecast",2047,186,130,"DLC"),("ComEd, 2027 forecast",2047,10475,7482,"EXC"),("PECO, 2027 forecast",2047,1550,1195,"EXC")]
dlc_req = 1145
dom = dict(esa=9.8, cloa=7.1, eloa=30.1, total=47, peak25=4, fc46=16.6)

# ---- illustrative assumptions for the worked example (not data)
IT, R, U, PF = 100, 1.30, 0.70, 0.95
fac = IT*R; met = fac*U
def aep_min(c):  # MW, Schedule DCT New Load after ramp
    if c <= 75: return 15 + .85*(c-25)
    return min(57.5 + (c-75), .85*c)
ramp = [.50,.65,.80,.90]
ex = [
 ("IT design capacity", IT, "assumed"),
 ("Facility design load", fac, f"{IT} x {R}"),
 ("Requested and contracted (set equal to facility design)", fac, "assumed"),
 ("Metered facility peak", met, f"{fac:.0f} x {U}"),
 ("AEP Ohio billed minimum after ramp", aep_min(fac), "Schedule DCT table"),
 ("Dominion transmission minimum", .85*fac, "85% of contracted demand"),
 ("Dominion on-peak generation minimum", .60*fac, "60% of contracted demand"),
]
write("data/processed/worked_example.csv", [dict(measure=a,mw=round(b,1),how=c) for a,b,c in ex], ["measure","mw","how"])
write("data/processed/pjm_capacity_demand.csv", [dict(filing=a,year=y,capacity_mw=c,demand_mw=d,ratio=round(d/c,3),source=s) for a,y,c,d,s in pjm], ["filing","year","capacity_mw","demand_mw","ratio","source"])
th = [("EIA-872 survey",1,"IT"),("AEP Ohio and Dominion tariffs",25,"fac"),("PJM large load adjustment",50,"fac"),("Texas §25.194",75,"fac")]
write("data/processed/threshold_translation.csv", [dict(rule=a,stated_mw=m,basis="IT design" if b=="IT" else "Conditional: non-IT threshold treated as gross facility design",
   **{f"other_basis_at_{r}": round(m*r if b=="IT" else m/r,1) for r in (1.1,1.3,1.5)}) for a,m,b in th],
   ["rule","stated_mw","basis","other_basis_at_1.1","other_basis_at_1.3","other_basis_at_1.5"])
ms = list(monthly.values()); mean = sum(ms)/len(ms)
fams = {f: sum(r["family"]==f for r in ROWS) for f in ("IT design","Requested","Contracted","Metered")}
stats = dict(
 n_rows=len(ROWS), n_primary=sum(r["status"]=="primary_checked" for r in ROWS), n_secondary=sum(r["status"]=="secondary_only" for r in ROWS),
 fams=fams, q=q, q_sum=round(q["no_study"]+q["review"]+q["s94"]+q["s95"]+q["a2e_not_op"]+q["observed"],1),
 a2e=a2e, monthly=monthly, util_oct=round(100*5115/a2e,1), util_sep=round(100*4132/a2e,1),
 june_share=round(100*3900/466497,2), month_mean=round(mean), month_max=max(ms), month_ratio=round(100*mean/max(ms),1),
 sim_ratio=round(100*3675/3900,1), alltime_vs_sim=round(5.7/3.675,2),
 pjm=[dict(filing=a,year=y,cap=c,dem=d,ratio=round(d/c,2)) for a,y,c,d,_ in pjm],
 dlc=dict(req=dlc_req,cap=186,dem=130,cap_pct=round(100*186/dlc_req,1),dem_pct=round(100*130/dlc_req,1)),
 dom=dict(dom, sum=round(dom["esa"]+dom["cloa"]+dom["eloa"],1), ratio=round(100*4/9.8), fc_ratio=round(100*16.6/47)),
 gen=dict(own=50,contract=round(fac-50),util=round(100*met/(fac-50))),
 ex=dict(IT=IT,R=R,U=U,PF=PF,fac=round(fac,1),met=round(met,1),aep=round(aep_min(fac),1),domt=round(.85*fac,1),domg=round(.6*fac,1),
   gap=round(aep_min(fac)-met,1), it_met=round(100*met/IT), kva=round(fac/PF,1), dom_kva=round(.85*fac/PF,1), kva_pct=round(100*(1/PF-1),1),
   ramp=[round(fac*x,1) for x in ramp], ramp_floor1=round(.85*fac*.5,1), aep_cap=round(17.5/.15,1)))
(ROOT/"report/stats.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding="utf-8")
print(json.dumps(stats, indent=0, ensure_ascii=False))
