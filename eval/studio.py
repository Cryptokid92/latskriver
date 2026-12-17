"""Lokalt låtstudio. Kjør fra prosjektroten."""
import argparse
import json
import math
import re
import statistics
import subprocess
import sys
import wave
from array import array
from pathlib import Path

ROT = Path(__file__).resolve().parents[1]


def les(fil):
    return fil.read_text(encoding="utf-8")


def lagre(fil, data):
    innhold = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
    with fil.open("x", encoding="utf-8") as ut:
        ut.write(innhold + "\n")


def melodi(bpm, noter, fil):
    """Hvert felt er en åttendedel. Bindestreken forlenger forrige tone."""
    if not 40 <= bpm <= 240 or not 1 <= len(noter) <= 128:
        raise ValueError("Bruk 40–240 BPM og 1–128 felt")
    lyd = array("h")
    steg = 16000 * 30 / bpm
    i = 0
    while i < len(noter):
        felt = noter[i]
        i += 1
        if felt == ".":
            lyd.extend([0] * (round(i * steg) - len(lyd)))
            continue
        if not felt.isdigit() or not 36 <= int(felt) <= 96:
            raise ValueError("Bruk MIDI-tall 36–96, . for pause og - etter tone")
        while i < len(noter) and noter[i] == "-":
            i += 1
        frekvens = 440 * 2 ** ((int(felt) - 69) / 12)
        n = round(i * steg) - len(lyd)
        for j in range(n):
            styrke = min(1, j / 100, (n - j) / 400)
            lyd.append(round(12000 * styrke * math.sin(2 * math.pi * frekvens * j / 16000)))
    if not any(lyd):
        raise ValueError("Melodien trenger en tone")
    if sys.byteorder == "big":
        lyd.byteswap()
    with fil.open("xb") as ut, wave.open(ut, "wb") as wav:
        wav.setparams((1, 2, 16000, 0, "NONE", ""))
        wav.writeframes(lyd.tobytes())


def analyser(fil):
    import numpy as np

    rå = subprocess.check_output([
        "ffmpeg", "-v", "error", "-nostdin", "-protocol_whitelist", "file",
        "-i", str(fil.resolve()), "-t", "600", "-ac", "1", "-ar", "8000",
        "-f", "s16le", "-"
    ])
    x = np.frombuffer(rå, dtype="<i2").astype(float) / 32768
    if len(x) < 8000:
        raise ValueError("Trenger minst ett sekund lyd")
    nivå = np.sqrt(np.mean(x[:len(x)//160*160].reshape(-1, 160)**2, axis=1))
    if nivå.max() < 0.0001:
        raise ValueError("Ingen målbar lyd")
    puls = np.maximum(0, np.diff(nivå))
    puls -= puls.mean()
    bpm = None
    if len(puls) >= 400 and puls.std() > 0.001:
        treff = [(float(np.mean(puls[k:] * puls[:-k]) / puls.var()), k)
                 for k in range(17, 51)]
        styrke, avstand = max(treff)
        if styrke > 0.25:
            bpm = round(3000 / avstand)
    # Periodiske vinduer gir en grov tonekurve, også for instrumenter.
    toner = []
    for start in range(0, len(x) - 399, 800):
        bit = x[start:start+400]
        bit = bit - bit.mean()
        if bit.std() < nivå.max() * 0.05:
            continue
        kor = np.correlate(bit, bit, "full")[399:]
        topper = [k for k in range(8, 101) if kor[k-1] < kor[k] >= kor[k+1]
                  and kor[k] > 0.55 * kor[0]]
        if topper:
            toner.append(round(69 + 12 * math.log2(8000 / topper[0] / 440)))
    return {
        "sekunder": round(len(x)/8000, 2),
        "bpm_anslag": bpm,
        "energi_8": [round(100 * float(delbit.mean()/nivå.max()))
                     for delbit in np.array_split(nivå, 8)],
        "lavt_nivå_pct": round(100 * float(np.mean(nivå < nivå.max()*0.05))),
        "tonespenn_halvtoner": round(float(np.ptp(np.percentile(toner, [10, 90]))))
        if len(toner) >= 5 else None,
    }


def tekstdata(fil):
    linjer = [s.strip() for s in les(fil).splitlines() if s.strip()]
    hook = neste = None
    ordtelling = []
    for s in linjer:
        if s.startswith("["):
            if re.match(r"\[(chorus|hook|refreng)\b", s, re.I) and hook is None:
                neste = len(ordtelling)
        elif not s.startswith("{"):
            if neste is not None and hook is None:
                hook = neste
            ordtelling.append(len(s.split()))
    if not ordtelling:
        raise ValueError("Tom sangtekst")
    return {"linjer_før_hook": hook, "ord_per_linje": round(statistics.mean(ordtelling), 2),
            "variasjon_ord": round(statistics.pstdev(ordtelling), 2)}


def profil(mappe):
    grupper = {}
    for fil in sorted(mappe.glob("*.json")):
        data = json.loads(les(fil))
        grupper.setdefault(data["valg"], []).append(data)
    resultat = {}
    for valg, rader in grupper.items():
        mål = {"antall": len(rader), "notater": [r["notat"] for r in rader]}
        for navn in ("bpm_anslag", "lavt_nivå_pct", "tonespenn_halvtoner",
                     "linjer_før_hook", "ord_per_linje", "variasjon_ord"):
            tall = [r[navn] for r in rader if r[navn] is not None]
            if tall:
                mål[navn] = {"median": statistics.median(tall), "n": len(tall)}
        mål["energi_8"] = [statistics.median(t) for t in zip(*(r["energi_8"] for r in rader))]
        resultat[valg] = mål
    return resultat


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="modus", required=True)
    m = sub.add_parser("melodi")
    m.add_argument("bpm", type=int)
    m.add_argument("mønster")
    m.add_argument("wav", type=Path)
    sub.add_parser("profil").add_argument("artist")
    s = sub.add_parser("lytt")
    s.add_argument("artist")
    s.add_argument("id")
    s.add_argument("lyd", type=Path)
    s.add_argument("tekst", type=Path)
    s.add_argument("valg", choices=["favoritt", "forkastet"])
    s.add_argument("notat")
    a = p.parse_args()
    try:
        if a.modus == "melodi":
            melodi(a.bpm, a.mønster.split(), a.wav)
            return
        for felt in (a.artist, getattr(a, "id", "ok")):
            if not re.fullmatch(r"[\w-]+", felt):
                raise ValueError("Bruk bokstaver, tall, bindestrek eller understrek")
        mappe = ROT / ".studio" / a.artist / "lytting"
        if a.modus == "lytt":
            data = {**tekstdata(a.tekst), **analyser(a.lyd), "valg": a.valg, "notat": a.notat}
            mappe.mkdir(parents=True, exist_ok=True)
            lagre(mappe / (a.id + ".json"), data)
        else:
            data = profil(mappe)
        print(json.dumps(data, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, ImportError, subprocess.CalledProcessError) as feil:
        p.error(str(feil))


if __name__ == "__main__":
    main()
