"""Tre anonyme låtskisser og ordrett kontroll av vinnerlinjene."""
import argparse
import json
import random
from pathlib import Path


def les(fil):
    return fil.read_text(encoding="utf-8").splitlines()


def skisse(fil):
    linjer = [s.strip() for s in les(fil) if s.strip()]
    if (len(linjer) < 7 or linjer[0] != "[Verse 1]" or linjer[5] != "[Chorus]"
            or any(s.startswith(("[", "{", "#", "`")) for s in linjer[1:5] + linjer[6:])):
        raise ValueError(f"{fil}: forventet [Verse 1], fire linjer og [Chorus] med tekst")
    return linjer[1:5] + linjer[6:]


def vis(kandidater):
    for navn, linjer in kandidater.items():
        print(f"\n{navn}\n[Verse 1]")
        for nr, linje in enumerate(linjer, 1):
            if nr == 5:
                print("[Chorus]")
            print(f"{nr}. {linje}")


def blind(mappe, filer):
    kandidater = [skisse(fil) for fil in filer]
    if len({tuple(s.casefold() for s in k) for k in kandidater}) != 3:
        raise ValueError("Kandidatene må være forskjellige")
    random.SystemRandom().shuffle(kandidater)
    runde = dict(zip("ABC", kandidater))
    mappe.mkdir(parents=True, exist_ok=True)
    with (mappe / "runde.json").open("x", encoding="utf-8") as ut:
        json.dump(runde, ut, ensure_ascii=False)
    vis(runde)


def velg(mappe, navn, numre):
    linjer = json.loads((mappe / "runde.json").read_text(encoding="utf-8"))[navn]
    if any(n < 1 or n > len(linjer) for n in numre):
        raise ValueError("Linjenummer utenfor vinnerskissen")
    valgte = [linjer[n - 1] for n in numre]
    if len({s.casefold() for s in valgte}) != 3:
        raise ValueError("Velg tre forskjellige tekstlinjer")
    with (mappe / "valg.json").open("x", encoding="utf-8") as ut:
        json.dump({"vinner": navn, "linjer": valgte}, ut, ensure_ascii=False)
    print(*valgte, sep="\n")


def sjekk(mappe, tekst):
    valg = json.loads((mappe / "valg.json").read_text(encoding="utf-8"))
    linjer = set(les(tekst))
    mangler = [s for s in valg["linjer"] if s not in linjer]
    if mangler:
        raise ValueError("Mangler ordrett:\n" + "\n".join(mangler))
    print("Alle tre vinnerlinjene er bevart.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mappe", type=Path, help="egen mappe per runde")
    kommando = parser.add_subparsers(required=True, dest="steg")
    kommando.add_parser("blind").add_argument("filer", nargs=3, type=Path)
    kommando.add_parser("vis")
    valg = kommando.add_parser("velg")
    valg.add_argument("navn", choices=list("ABC"))
    valg.add_argument("numre", type=int, nargs=3)
    kommando.add_parser("sjekk").add_argument("tekst", type=Path)
    a = parser.parse_args()
    try:
        if a.steg == "blind":
            blind(a.mappe, a.filer)
        elif a.steg == "vis":
            vis(json.loads((a.mappe / "runde.json").read_text(encoding="utf-8")))
        elif a.steg == "velg":
            velg(a.mappe, a.navn, a.numre)
        else:
            sjekk(a.mappe, a.tekst)
    except (OSError, ValueError, KeyError, TypeError) as feil:
        parser.error(str(feil))


if __name__ == "__main__":
    main()
