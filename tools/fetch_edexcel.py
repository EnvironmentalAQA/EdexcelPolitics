"""Download every public Pearson Edexcel A level Politics (9PL0) question paper, mark scheme and examiners' report into
official-papers/ (June 2019 to June 2025, October 2020 and October 2021; June 2026 is behind Pearson's secure login).

Papers (84 marks, 2 hours each): 01 UK Politics and Core Political Ideas; 02 UK Government and Optional Political Ideas;
3A Comparative Politics - USA; 3B Comparative Politics - Global Politics.  Clean names: EDX-9PL0-{01|02|3A|3B}-{QP|MS|ER}-{SERIES}.pdf
Usage: python tools/fetch_edexcel.py
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/pdf/A-Level/Politics/2017/Exam-materials/"
SPEC = "https://qualifications.pearson.com/content/dam/pdf/A%20Level/Geography/2016/Specification%20and%20sample%20assessments/A-level-Geography-Specification.pdf"
UA = {"User-Agent": "Mozilla/5.0"}
FILES = """
9pl0-3b-que-20250611 9pl0-3a-que-20250611 9pl0-02-que-20250606 9pl0-01-que-20250521 9pl0-3b-rms-20250814 9pl0-3a-rms-20250814 9pl0-02-rms-20250814 9pl0-01-rms-20250814 9pl0-3b-pef-20250814 9pl0-3a-pef-20250814 9pl0-02-pef-20250814 9pl0-01-pef-20250814
9pl0-3b-que-20240615 9pl0-3a-que-20240615 9pl0-02-que-20240606 9pl0-01-que-20240522 9pl0-3b-rms-20240815 9pl0-3a-rms-20240815 9pl0-02-rms-20240815 9pl0-01-rms-20240815 9pl0-3b-pef-20240815 9pl0-3a-pef-20240815 9pl0-02-pef-20240815 9pl0-01-pef-20240815
9pl0-3b-que-20230617 9pl0-3a-que-20230617 9pl0-02-que-20230608 9pl0-01-que-20230524 9pl0-3b-rms-20230817 9pl0-3a-rms-20230817 9pl0-02-rms-20230817 9pl0-01-rms-20230817 9pl0-3b-pef-20230817 9pl0-3a-pef-20230817 9pl0-02-pef-20230817 9pl0-01-pef-20230817
9pl0-3b-que-20220620 9pl0-3a-que-20220620 9pl0-02-que-20220610 9pl0-01-que-20220526 9pl0-3b-rms-20220818 9pl0-3a-rms-20220818 9pl0-02-rms-20220818 9pl0-01-rms-20220818 9pl0-3b-pef-20220818 9pl0-3a-pef-20220818 9pl0-02-pef-20220818 9pl0-01-pef-20220818
9PL0_3B_que_20211013 9PL0_3A_que_20211013 9PL0_02_que_20211008 9PL0_01_que_20211005 9PL0_3B_rms_20211216 9PL0_3A_rms_20211216 9PL0_02_rms_20211216 9PL0_01_rms_20211216 9PL0_3B_pef_20211216 9PL0_3A_pef_20211216 9PL0_02_pef_20211216 9PL0_01_pef_20211216
9PL0_3B_que_20201014 9PL0_3A_que_20201014 9PL0_02_que_20201009 9PL0_01_que_20201006 9PL0_3B_msc_20201217 9PL0_3A_msc_20201217 9PL0_02_msc_20201217 9PL0_01_msc_20201217 9PL0_3B_pef_20201217 9PL0_3A_pef_20201217 9PL0_02_pef_20201217 9PL0_01_pef_20201217
9PL0_3B_que_20190614 9PL0_3A_que_20190614 9PL0_02_que_20190607 9PL0_01_que_20190604 9PL0_3B_rms_20190815 9PL0_3A_rms_20190815 9PL0_02_rms_20190815 9PL0_01_rms_20190815 9PL0_3A_pef_20190815 9PL0_02_pef_20190815 9PL0_01_pef_20190815 9pl0-3b-pef-20190815
""".split()


def clean_name(f):
    m = re.match(r"9pl0[-_](01|02|3a|3b)[-_](que|rms|msc|pef)[-_](\d{4})(\d\d)\d\d$", f, re.I)
    if not m:
        return None
    paper, kind, year, month = m.group(1).upper(), m.group(2).lower(), m.group(3), int(m.group(4))
    kind = {"que": "QP", "rms": "MS", "msc": "MS", "pef": "ER"}[kind]
    if kind == "QP":
        series = ("OCT" if month in (10, 11) else "JUN") + year[2:]
    else:                                   # mark schemes and reports come out in August (June) or December (October)
        series = ("OCT" if month == 12 else "JUN") + year[2:]
    return f"EDX-9PL0-{paper}-{kind}-{series}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "url": BASE + f + ".pdf"} for f in FILES if clean_name(f)]
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
