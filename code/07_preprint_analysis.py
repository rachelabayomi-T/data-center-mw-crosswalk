"""Step 7. Extra analysis for the preprint: ERCOT vintages, conversion equations, completeness coding.

Plain-language note: writes report/preprint_stats.json and three CSV files. The preprint reads its numbers from there.
"""
import csv, json, pathlib
from crosswalk_rows import ROWS
ROOT = pathlib.Path(__file__).resolve().parent.parent
def write(n, cols, rows):
    with open(ROOT/"data/processed"/n,"w",newline="",encoding="utf-8") as f: w=csv.writer(f); w.writerow(cols); w.writerows(rows)
# ERCOT queue totals by snapshot month, as printed in four successive reports (read from chart images)
vint = {"2025-05":[169615]*1,"2025-06":[172828],"2025-07":[182408],"2025-08":[189328],"2025-09":[195423],"2025-10":[212095],"2025-11":[230799],"2025-12":[237189],
 "2026-01":[233125],"2026-02":[241748],"2026-03":[410618,418998],"2026-04":[445793,438028],"2026-05":[438595,471415],"2026-06":[466497]}
write("ercot_queue_vintages.csv",["snapshot","first_published_mw","latest_mw","revision_pct"],[(k,v[0],v[-1],round(100*(v[-1]/v[0]-1),1)) for k,v in vint.items()])
obs = [("2026-03",9042,4004,3522),("2026-05",9062,3900,3701),("2026-06",8927,3900,3675),("2026-07",9456,4370,None),("2026-08",9456,4316,None),("2026-09",9456,4132,None),("2026-10",9456,5115,None),("2026-11",9456,4833,None)]
write("ercot_observed.csv",["month","approved_mw","nonsimultaneous_mw","simultaneous_mw"],obs)
alltime = {"2026-03":5.778,"2026-04":5.9,"2026-05":7.1,"2026-06":5.7}
m7=[o[2] for o in obs if o[0]>="2026-05"]
# completeness of each definition: S stated, N not stated, - not applicable (rules in the preprint, Appendix A)
code = dict(D1="---",D2="---",D3="---",Q1="NSN",Q2="NNN",Q3="NSS",Q4="NNN",Q5="NNN",Q6="NNS",C1="N-S",C2="NSN",C3="N-N",C4="--N",C5="--N",C6="N-S",M1="S-S",M2="S--",M3="S-N",M4="S-N",M5="NSN",M6="NSN",M7="NSN",M8="NNN")
assert set(code)=={r["id"] for r in ROWS}
write("definition_completeness.csv",["id","peak_interval","coincidence","onsite_generation"],[(r["id"],*code[r["id"]]) for r in ROWS])
comp=[(sum(c[i]=="S" for c in code.values()), sum(c[i]!="-" for c in code.values())) for i in range(3)]
aep=lambda c: 15+.85*(c-25) if c<=75 else min(57.5+c-75,.85*c)
g=lambda a:(lambda q:(1-q**-12)/(12*(1-1/q)))((1+a)**(1/11))
s=dict(vint=vint,obs=obs,alltime=alltime,code=code,comp=comp,mean7=round(sum(m7)/7),max7=max(m7),r7=round(100*sum(m7)/7/max(m7),1),
 div={o[0]:round(o[2]/o[3],3) for o in obs if o[3]},util={o[0]:round(100*o[2]/o[1],1) for o in obs},
 floor={c:round(100*aep(c)/c,1) for c in (30,50,75,100,117,150)},g={int(a*100):round(100*g(a),1) for a in (.1,.25,.5,1,2)},
 crit=round(100*(1-1/1.3),1),crit_ramp=round(100/1.3,1),pue_crit=round(100*(1-1/1.32),1),lo=round(110*.62,1),hi=round(150*.80,1),be=round(6.25/.15,1))
(ROOT/"report/preprint_stats.json").write_text(json.dumps(s,indent=1)); print(json.dumps({k:s[k] for k in s if k not in("vint","code","obs")}))
