"""Step 3. Check the crosswalk and the inputs against the source documents.

Plain-language note: for each definition and each published number, this opens
the source and confirms the text is really there. It cannot judge whether the
paraphrase is fair. That part is yours (docs/REVIEW_NOTES.md).
"""
import json, pathlib, re, subprocess
from crosswalk_rows import ROWS
from sources import SOURCES
ROOT = pathlib.Path(__file__).resolve().parent.parent; RAW = ROOT/"data/raw"
norm = lambda t: re.sub(r"\s+", " ", t.replace("\u2019","'").replace("‐","-")).lower()
cache = {}
def text(key, page=None):
    fn = RAW/SOURCES[key][0]; k=(key,page)
    if k not in cache:
        if fn.suffix == ".pdf":
            a = ["pdftotext","-layout"] + (["-f",str(page),"-l",str(page)] if page else []) + [str(fn),"-"]
            t = subprocess.run(a, capture_output=True, text=True).stdout
        elif fn.suffix == ".pptx":
            from pptx import Presentation
            t = "\n".join(s.text_frame.text for sl in Presentation(fn).slides for s in sl.shapes if s.has_text_frame)
        elif fn.suffix == ".xlsx":
            import openpyxl
            t = " ".join(str(getattr(x.value,"text",x.value)) + " " + (x.comment.text if x.comment else "") for ws in openpyxl.load_workbook(fn) if ws.sheet_state=="visible" for r in ws.iter_rows(max_row=41) for x in r if x.value or x.comment)
        else: t = fn.read_text(encoding="utf-8")
        cache[k] = norm(t)
    return cache[k]
out, bad = ["QA report. Plain meaning: each line says whether a definition or number was found in its source document.",""], 0
for r in ROWS:
    if r["status"] == "secondary_only":
        out.append(f"PENDING  {r['id']} {r['term']}: EIA draft form not yet read directly"); continue
    ok = norm(r["anchor"]) in text(r["source"], r["page"] or None); bad += not ok
    out.append(f"{'PASS' if ok else 'FAIL'}  {r['id']} {r['term']} | '{r['anchor']}' | {SOURCES[r['source']][0]} p.{r['page'] or 'slides'}")
checks = [("TACMAR","4,004 MW"),("TACMAR","3,522 MW"),("TACMAR","9,042 MW"),("LLWGAPR","4008 MW"),("LLWGAPR","3701 MW"),("LLWGMAY","9062 MW"),("LLWGMAY","3900 MW"),("LLWGMAY","3701 MW"),("LLWG","tickets being identified as cancelled or duplicate"),("MOO11","4,833 MW"),("MOO11","9,456 MW"),("EPRI","was 1.32 in 2024"),
 ("EIAINS","IT Design Capacity cannot exceed Total Contracted Facility Load (item 11)"),("EIAINS","typically 15 or 30 minutes"),("EIAINS","met by any on-site generation"),("EIAINS","applies to the campus total"),
 ("EIAINS","PUE is calculated by EIA"),("EIAINS","multiplying the kVA by the power factor"),("EIAFORM","They do not stop you from submitting"),("EIAFORM","IT Design Capacity exceeds Item 11"),("EIAFORM","Campus IT Design Capacity (sum of buildings)"),
 ("LLWG","8927 MW"),("LLWG","3900 MW"),("LLWG","3675 MW"),("MOO7","9,456 MW"),("MOO7","4,370 MW"),("MOO8","4,316 MW"),("MOO9","4,132 MW"),("MOO","9,456 MW"),("MOO","5,115 MW"),
 ("AES26","6335 0 4435"),("AES27","6,485 MW"),("AES27","capacity and demand values are identical"),("DLC","1,145 MW"),("DLC","186 186"),("DLC","130 130"),("DLC","9.5% to 27.5%"),
 ("EXC","10,475"),("EXC","7,482"),("EXC","1,550"),("EXC","1,195"),("DLC","utilization rate of 70%"),("EXC","70% (Default)"),("DOM","9.8 ESA + 7.1 CLOA + 30.1 ELOA"),("DOM","16.6 GW"),("DOM","peak of 4 GW"),
 ("EPRI","62% to 80%"),("IMPACT","44% to 54%"),("IMPACT","177.4 GW"),("IMPACT","184.3 GW"),("FRAPI","2027-01-26"),("AEP","In Year 1, 50% of Contract Capacity"),("AEP","15,000 kW plus 85%"),("AEP","Effective: August 28, 2026"),
 ("GS5","60% of the kVA"),("GS5","Eighty-five percent of the Customer's contracted demand"),("GS5","less than 69 kV"),("TXRULE","effective 10/08/2026")]
for k,s in checks:
    ok = norm(s) in text(k); bad += not ok
    out.append(f"{'PASS' if ok else 'FAIL'}  number/phrase '{s}' in {SOURCES[k][0]}")
st = json.loads((ROOT/"report/stats.json").read_text())
arith = [("ERCOT status groups add to published total 466.5 GW", st["q_sum"]==466.5),
 ("Dominion contracts add to 47 GW", st["dom"]["sum"]==47.0),
 ("AEP Ohio minimum at 75 MW equals 57.5 from both tariff bands", 15+.85*50==57.5),
 ("Approved to Energize in June equals its two parts (3.2 + 5.7 GW, rounded)", round(8927/1000,1)==round(3.2+5.7,1))]
for n,ok in arith: bad += not ok; out.append(f"{'PASS' if ok else 'FAIL'}  arithmetic: {n}")
out += ["", "READ BY EYE from chart images on ERCOT slides 3 and 4 (not machine-checkable): 466,497 MW total and the six status-group values.",
        f"", f"TOTAL FAILURES: {bad}"]
(ROOT/"data/processed/qa_report.txt").write_text("\n".join(out)+"\n", encoding="utf-8")
print("\n".join(out)); raise SystemExit(bool(bad))
