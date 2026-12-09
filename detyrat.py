"""Liste detyrash ne terminal."""
import argparse
import json
from pathlib import Path

SKEDARI = Path("detyrat.json")


def lexo(skedari=SKEDARI):
    skedari = Path(skedari)
    return json.loads(skedari.read_text(encoding="utf-8")) if skedari.exists() else []


def ruaj(detyrat, skedari=SKEDARI):
    Path(skedari).write_text(json.dumps(detyrat, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    komandat = parser.add_subparsers(dest="komanda", required=True)
    komandat.add_parser("shto", help="shto detyre").add_argument("teksti")
    komandat.add_parser("kryej", help="sheno si te kryer").add_argument("numri", type=int)
    komandat.add_parser("listo", help="shfaq detyrat")
    args = parser.parse_args()
    detyrat = lexo()

    if args.komanda == "shto":
        detyrat.append({"teksti": args.teksti, "kryer": False})
        ruaj(detyrat)
        print("U shtua.")
    elif args.komanda == "kryej":
        if not 1 <= args.numri <= len(detyrat):
            parser.error("nuk ekziston detyra me kete numer")
        detyrat[args.numri - 1]["kryer"] = True
        ruaj(detyrat)
        print("U kry.")
    else:
        for i, d in enumerate(detyrat, 1):
            print(f"{i}. [{'x' if d['kryer'] else ' '}] {d['teksti']}")
        if not detyrat:
            print("Nuk ka detyra.")


if __name__ == "__main__":
    main()
