#!/usr/bin/env python3
"""Smakssignal fra Suno-biblioteket: hvilke målbare trekk har låtene Nikolai jobbet mest videre med?

Antall klipp per tekst (clip_count_in_library i tekster/suno/) brukes som mål på hvor mye en låt ble
fulgt opp. Det er investering, ikke en dom: remastere og mashups teller med, og nyere låter har hatt
kortere tid. Derfor sammenlignes trekkene innen samme måned. Ingen API.

  python3 eval/suno_smak.py      # skriver tabellen til stdout (tar et par minutter)
"""
import json, math, os, re, statistics, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RIM = ROOT/"dicts/rim-bm"
PRON = {"jeg","du","vi","de","dem","han","hun","hu","eg","me"}
TALL = set("en ett to tre fire fem seks sju syv åtte ni ti elleve tolv tretten fjorten femten seksten sytten atten nitten tjue tretti førti femti seksti sytti åtti nitti hundre tusen million millioner halv halvt kvart".split())
def sek_type(n):
    n=n.lower()
    if re.search(r"verse|vers\b|\brap\b", n): return "vers"
    if re.search(r"chorus|hook|refreng|krok", n) and "pre" not in n: return "hook"
    return "annet"
rows=[]
for f in sorted((ROOT/"tekster/suno").glob("*.md")):
    if f.name=="README.md": continue
    t=f.read_text(encoding="utf-8")
    m=re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    if not m: continue
    fm, body = m.groups()
    cc=re.search(r"clip_count_in_library:\s*(\d+)", fm); ca=re.search(r'created_at:\s*"([^"]+)"', fm)
    if not cc: continue
    with tempfile.NamedTemporaryFile("w",suffix=".txt",delete=False,encoding="utf-8") as tf: tf.write(body); p=tf.name
    r=subprocess.run([sys.executable,str(RIM),"--tekst",p,"--sjekk","--streng","--profil","hoggorm","--json"],capture_output=True,text=True)
    os.unlink(p)
    try: d=json.loads(r.stdout)
    except Exception: continue
    vers=[l for s in d["seksjoner"] if sek_type(s["navn"])=="vers" for l in s["linjer"]]
    hook=[l for s in d["seksjoner"] if sek_type(s["navn"])=="hook" for l in s["linjer"]]
    alle=[l for s in d["seksjoner"] for l in s["linjer"]]
    if len(vers)<8 or not hook: continue
    def clean(w): return re.sub(r"[^\wæøåÆØÅ]","",w.lower())
    first=[clean(l["ord"][0]) for l in vers if l["ord"]]
    words=[clean(w) for l in vers for w in l["ord"]]
    adl=[l for l in alle if re.search(r"\([^)]*\)\s*$", l["tekst"])]
    def echo(l):
        a=re.search(r"\(([^)]*)\)\s*$", l["tekst"]).group(1).lower()
        return clean(l["sluttord"]) and clean(l["sluttord"]) in a
    port=d.get("port") or {}
    ukjent=0
    for w in (port.get("advarsler") or []):
        if "ikke i ordbanken" in w["melding"]:
            ukjent=len(w["melding"].split(":",1)[1].split(","))
    rimet=sum(1 for s in d["seksjoner"] if sek_type(s["navn"])=="vers" for l in s["linjer"] if l.get("type")=="treff")
    feat={
      "fil":f.name,"klipp":int(cc.group(1)),"dato":ca.group(1)[:10] if ca else "",
      "verslinjer":len(vers),
      "vers_stav":statistics.mean(l["stav"] for l in vers),
      "hook_stav":statistics.mean(l["stav"] for l in hook),
      "pronomenstart":sum(w in PRON for w in first)/len(first),
      "tall_i_vers":int(any(w in TALL for w in words) or bool(re.search(r"\d"," ".join(l["tekst"] for l in vers)))),
      "adlib_andel":len(adl)/len(alle),
      "ekko_andel":(sum(echo(l) for l in adl)/len(adl)) if adl else 0,
      "rene_rim":port.get("rimandel") or 0,
      "rimandel_vers":rimet/len(vers),
      "bildeandel":(port["bildelinjer"]/port["verslinjer"]) if port.get("verslinjer") else 0,
      "portfeil":len(port.get("feil",[])),
      "engelsk_ukjent":ukjent/ max(1,len(set(words))),
      "unike_linjer":len({l["tekst"].lower() for l in alle})/len(alle),
      "hook_linjer":len(hook),
    }
    rows.append(feat)

def rank(xs):
    o=sorted(range(len(xs)),key=lambda i:xs[i]); r=[0]*len(xs); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and xs[o[j+1]]==xs[o[i]]: j+=1
        for k in range(i,j+1): r[o[k]]=(i+j)/2
        i=j+1
    return r
def spear(a,b):
    ra,rb=rank(a),rank(b); ma,mb=statistics.mean(ra),statistics.mean(rb)
    num=sum((x-ma)*(y-mb) for x,y in zip(ra,rb)); den=math.sqrt(sum((x-ma)**2 for x in ra)*sum((y-mb)**2 for y in rb))
    return num/den if den else 0

TREKK = [k for k in rows[0] if k not in ("fil", "klipp", "dato")] if rows else []
print(f"{len(rows)} tekster med minst åtte verslinjer og et refreng.\n")
print("| Trekk | alle | oktober | november |")
print("|---|---|---|---|")
grupper = {"alle": rows, "okt": [r for r in rows if r["dato"].startswith("2026-10")],
           "nov": [r for r in rows if r["dato"].startswith("2026-11")]}
for key in TREKK:
    ut = [f"{spear([r[key] for r in g], [r['klipp'] for r in g]):+.2f}" if len(g) > 10 else "–" for g in grupper.values()]
    print(f"| {key} | " + " | ".join(ut) + " |")
print("\nSpearman-korrelasjon med antall klipp. Med cirka hundre tekster er |rho| under 0,2 svakt.")
