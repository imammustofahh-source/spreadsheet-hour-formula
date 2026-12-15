import os

TEXT = """CLEAN 999 EMAILS IN ONE CELL — trim/dedupe/sort/count.
FORMULA (paste in C2; list in A2:A1000; Sheets/Excel 365):
=LET(x,MAP(A2:A1000,LAMBDA(v,IF(v="","",LOWER(TRIM(v))))),y,FILTER(x,x<>""),v,FILTER(y,MAP(y,LAMBDA(v,ISNUMBER(SEARCH("@",v))))),z,SORT(UNIQUE(v)),VSTACK("KEEP "&ROWS(z)&" | DUPES "&(ROWS(v)-ROWS(z))&" | INVALID "&(ROWS(y)-ROWS(v)),z))
INPUT A2:A8: " Ana@X.com " | ana@x.com | ben@x.com | (blank) | "BEN@x.com " | cara@x.com | not-an-email
OUTPUT C2:C5:
KEEP 3 | DUPES 2 | INVALID 1
ana@x.com
ben@x.com
cara@x.com
USE WHEN: signup/CRM export -> send-ready list, zero manual cleanup.
CHECK: 1) Range really A2:A1000; extend both ends for more. 2) C3:C1000 empty, else #SPILL!. 3) At least one "@" row, else FILTER errors. 4) "Invalid" = no @ only; a@b passes, eyeball typos. 5) Numbers/dates in A drop as invalid. 6) Live: editing A updates C; Paste values to freeze. 7) Plus-tags (ana+news@x.com) = different people. 8) KEEP+DUPES+INVALID must equal filled rows.
"""


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
        probe = os.path.join(out, ".write_probe")
        with open(probe, "w") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out = os.path.join(os.getcwd(), "output")
        os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(path, len(TEXT))


if __name__ == "__main__":
    main()
