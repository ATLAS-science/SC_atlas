"""Write the data of the workshops held together with SC, one small atlas per workshop.

A workshop with its own organizers and its own programme committee is a meeting of its own, so it gets a
galaxy of its own in the joint atlas (and a page of its own here). A workshop that was held only together
with SC has no repository of its own: it lives in a folder of this repository, for example pmbs/ for
PMBS, with its data in pmbs/data/ and its page in docs/pmbs/ (build: ATLAS_SUB=pmbs). Its editions say
`host: sc`, so in the joint atlas its galaxy lies inside the SC galaxy.

Not made here:
- workshops that also met with other conferences (VTDC, FTXS, ROSS, WORKS, WOLFHPC, DRBSD, IPDRM,
  SuperCompCloud, VHPC, Women in HPC, RISC-V for HPC, Interactive HPC, OpenSuCo, HMEM, SuperCheck):
  they get repositories of their own;
- workshops still to be checked (ATIP China HPC, MTAGS, GCE, DataCloud, DAAC, H2RC, HiPar, RESDIS, MEMO,
  RSE-HPC, CAFCW, Sustainable Supercomputing, SE-HER, ...);
- the International Workshop on Quantum Computing Software (qcsoft/): its papers of 2020-2022 were not in our dblp
  files, so it is made by tools/import_items.py from its own tables in qcsoft/data/sources/;
- workshops whose papers are in no bibliography yet (only talks known): for example the SC Workshop on
  Best Practices for HPC Training and Education and the Symposium on Quantitative Co-Design of
  Supercomputers.

Where the papers come from (all from dblp, like the SC atlas itself, see tools/import_dblp.py):
- 2007-2022: dblp keeps the workshop books under conf/sc/ with the workshop's name after the year
  (conf/sc/2013pmbs, conf/sc/2014llvm ...); four books hold more than one workshop and are split by
  their pages (the tables of contents of the books, read 2026-12-21):
  conf/sc/2012c (SC12 Companion, IEEE): the workshops in pages 1-1329, split by the headings of its table of
  contents (PDSW 1-53, UltraVis 166-231, IA3 232-272, HiPCNA-PG 273-354, PMBS 355-482, NDM 506-571,
  PyHPC 572-608, ScalA 609-651, DISCS 731-810, WHPCF 1147-1192 ...);
  conf/sc/2018espt (Springer LNCS 11027): ESPT 2017 pages 3-121, ESPT 2018 125-197, VPA 2017 201-230,
  VPA 2018 233-283; conf/sc/2019hust (Springer CCIS 1190): HUST 2019 pages 3-86 (then SE-HER and the
  Workshop on Interactive HPC, not here); conf/sc/2020hust (HUST/ProTools 2020): HUST pages 1-37,
  ProTools 38-88;
- 2018-2022: some workshop books are kept by dblp under the workshop's own name, outside conf/sc/
  (conf/pmbs-ws/2021, conf/sc-iaaa/2022 ..., see OTHER); conf/llvmhpc/2020 holds LLVM-HPC (pages 1-73)
  and HiPar (74-103);
- 2023-2025: one book "SC Workshops" a year (conf/sc/2023w ...); the workshop of every paper is in
  data/sources/sc-w-workshops.tsv, made from the workshop pages of the SC programmes.
Editions without papers in dblp (2018-2022) are listed from the SC programmes (LISTED below), so that the
gaps can be seen and filled later.

Run:  python3 tools/import_workshops.py --dblp dblp-sc-all.tsv --dblp dblp-sc-ws-other.tsv
          --books dblp-sc-proceedings.tsv --books dblp-sc-ws-other-proceedings.tsv
(the same TAB-separated dblp files as tools/import_dblp.py; they are not kept in this repository).
It writes, for every workshop, <id>/data/atlas.yaml, workshops.yaml, programs/<id><year>.txt and the dblp
ids of its people at the end of <id>/data/people.yaml.
"""
import argparse
import collections
import html
import pathlib
import re

import yaml

from import_dblp import FRONT, INVITED, KEYNOTE, PANEL, SUFFIX, clean_title, code, pages_of, read_tsv

REPO = pathlib.Path(__file__).resolve().parent.parent
MARK = "# dblp ids, written by tools/import_workshops.py (do not edit by hand below this line)"
CONTACT = "ZGFuaWxhLmdvcm9kZWNreUBnbWFpbC5jb20="
MONTHS = ("January|February|March|April|May|June|July|August|September|October|November|December|"
          "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec")
DATE = re.compile(rf"((?:\d{{1,2}}(?:\s*-\s*\d{{1,2}})?\s+(?:{MONTHS}),?\s+\d{{4}})|"
                  rf"(?:(?:{MONTHS})\s+\d{{1,2}}(?:\s*(?:-|and)\s*(?:(?:{MONTHS})\s+)?\d{{1,2}})?,\s*\d{{4}}))")
WORDS = ("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth "
         "fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth").split()

# Books with more than one workshop: (book, first page, last page) -> (workshop id, year, name of the part)
IN_BOOK = {
    ("conf/sc/2018espt", 3, 121): ("protools", 2017, "ESPT 2017"),
    ("conf/sc/2018espt", 125, 197): ("protools", 2018, "ESPT 2018"),
    ("conf/sc/2018espt", 201, 230): ("protools", 2017, "VPA 2017"),
    ("conf/sc/2018espt", 233, 283): ("protools", 2018, "VPA 2018"),
    ("conf/sc/2019hust", 3, 86): ("hust", 2019, "HUST 2019"),
    ("conf/sc/2019hust", 87, 204): (None, 2019, "SE-HER and WIHPC 2019"),
    ("conf/sc/2020hust", 1, 37): ("hust", 2020, "HUST 2020"),
    ("conf/sc/2020hust", 38, 88): ("protools", 2020, "ProTools 2020"),
    # LLVM-HPC 2020 and HiPar 2020 share one book; by their topics the compiler papers (pages 1-73) are
    # LLVM-HPC and the last three (74-103, parallel platforms and overlays) are HiPar (not here)
    ("conf/llvmhpc/2020", 1, 73): ("llvmhpc", 2020, "LLVM-HPC 2020"),
    ("conf/llvmhpc/2020", 74, 103): (None, 2020, "HiPar 2020"),
    # SC12 Companion (IEEE): the workshop papers are pages 1-1329, one workshop after another; the parts below
    # are the workshop headings of its table of contents (front matter pages v-xxxiv, read in IEEE Xplore
    # 2026-12-21). None = a workshop not shown here (WORKS and WOLFHPC have atlases of their own; the others
    # are not classified yet)
    ("conf/sc/2012c", 1, 53): ("pdsw", 2012, "PDSW 2012"),
    ("conf/sc/2012c", 54, 165): (None, 2012, "WORKS 2012"),
    ("conf/sc/2012c", 166, 231): ("ultravis", 2012, "UltraVis 2012"),
    ("conf/sc/2012c", 232, 272): ("ia3", 2012, "IA3 2012"),
    ("conf/sc/2012c", 273, 354): ("hipcnapg", 2012, "HiPCNA-PG 2012"),
    ("conf/sc/2012c", 355, 482): ("pmbs", 2012, "PMBS 2012"),
    ("conf/sc/2012c", 483, 505): (None, 2012, "Climate Knowledge Discovery Workshop 2012"),
    ("conf/sc/2012c", 506, 571): ("ndm", 2012, "NDM 2012"),
    ("conf/sc/2012c", 572, 608): ("pyhpc", 2012, "PyHPC 2012"),
    ("conf/sc/2012c", 609, 651): ("scalah", 2012, "ScalA 2012"),
    ("conf/sc/2012c", 652, 674): (None, 2012, "Preparing Applications for Exascale through Co-design 2012"),
    ("conf/sc/2012c", 675, 730): (None, 2012, "MuCoCoS 2012"),
    ("conf/sc/2012c", 731, 810): ("pdsw", 2012, "DISCS 2012"),
    ("conf/sc/2012c", 811, 847): (None, 2012, "Petascale Data Analytics 2012"),
    ("conf/sc/2012c", 848, 1050): (None, 2012, "Energy Efficient HPC (EE HPC WG) 2012"),
    ("conf/sc/2012c", 1051, 1115): (None, 2012, "DataCloud 2012"),
    ("conf/sc/2012c", 1116, 1146): (None, 2012, "WOLFHPC 2012"),
    ("conf/sc/2012c", 1147, 1192): ("whpcf", 2012, "WHPCF 2012"),
    ("conf/sc/2012c", 1193, 1243): (None, 2012, "Sustainable HPC Cloud 2012"),
    ("conf/sc/2012c", 1244, 1291): (None, 2012, "MTAGS 2012"),
    ("conf/sc/2012c", 1292, 1329): (None, 2012, "HPC Meets Databases 2012"),
}
# 2018-2022: some workshop books are kept by dblp outside conf/sc/, under the workshop's own name
# (conf/pmbs-ws/2021, conf/sc-iaaa/2022 ...): dblp venue -> workshop id (found 2026-12-21 by the titles
# "...@SC 2021" and the days and places of SC in the dblp list of proceedings)
OTHER = {"canopie-hpc": "canopiehpc", "correctness": "correctness", "eduhpc": "eduhpc", "espmm": "espm2",
         "exampi": "exampi", "hust-ws": "hust", "indis-ws": "indis", "isav-ws": "isav", "llvmhpc": "llvmhpc",
         "mchpc": "mchpc", "mlhpc-ws": "ai4s", "p3hpc-ws": "p3hpc", "pawatm-ws": "pawatm", "pdsw": "pdsw",
         "pmbs-ws": "pmbs", "protool-ws": "protools", "pyhpc-ws": "pyhpc", "sc-iaaa": "ia3", "scala-ws": "scalah",
         "waccpd-ws": "waccpd", "xloop-ws": "xloop"}
# Editions held at SC18-SC22 whose papers are not in dblp: workshop -> {year: own number or None}
# (the books found later under other dblp names, see OTHER, filled pdsw 2021-22, pmbs 2020-22, scalah 2020-21,
# ia3 2021-22, eduhpc 2021, exampi 2021-22, hust 2022, llvmhpc 2018, 2020-22, protools 2022, waccpd 2021-22,
# espm2 2021-22, indis 2021-22, isav 2022, ai4s 2021, pyhpc 2020, pawatm 2022, correctness 2021-22,
# mchpc 2021-22, xloop 2021, canopiehpc 2021-22)
LISTED = {
    "scalah": {2018: 9}, "eduhpc": {2022: None}, "exampi": {2018: None, 2019: None},
    "hust": {2018: 5, 2021: 8}, "ai4s": {2018: None}, "pyhpc": {2018: 8}, "pawatm": {2021: 4},
    "dls": {2018: None}, "xloop": {2022: 4}, "hpcsyspros": {y: None for y in range(2018, 2023)},
}
LISTED_WEB = {y: f"https://sc{y % 100}.supercomputing.org/proceedings/workshops/" for y in range(2018, 2023)}

# Workshops made of workshops with their own counts (PDSW + DISCS, ESPT + VPA = ProTools, MLHPC + AI4S): their
# printed numbers belong to the old names, so no number is written for them.
RENAMED = {"pdsw", "protools", "ai4s"}

S = collections.OrderedDict()


def series(wid, short, name, intro, dblp=()):
    S[wid] = {"short": short, "name": name, "intro": intro, "dblp": set(dblp)}


series('pdsw', 'PDSW (PDSW-DISCS)', 'International Parallel Data Systems Workshop (Petascale / Parallel Data Storage Workshop until 2015; joint PDSW-DISCS workshop with DISCS 2016-2018)',
       'a workshop on storing and moving the very large data of supercomputers. It began as the Petascale Data Storage Workshop, joined the DISCS workshop (Data-Intensive Scalable Computing Systems) as PDSW-DISCS in 2016-2018 and is the Parallel Data Systems Workshop since 2019; the DISCS papers of 2013-2015 are shown here too', ('discs', 'pdsw', 'pdswdiscs'))
series('pmbs', 'PMBS', 'International Workshop on Performance Modeling, Benchmarking and Simulation of High Performance Computer Systems',
       'a workshop on predicting, measuring and simulating how fast supercomputers and their programs run', ('pmbs',))
series('scalah', 'ScalAH (ScalA)', 'Workshop on Latest Advances in Scalable Algorithms for Large-Scale Heterogeneous Systems (… for Large-Scale Systems, ScalA, until 2021)',
       'a workshop on algorithms that stay fast on the largest (and now mixed, heterogeneous) computers; called ScalA until 2021', ('scala', 'scalah'))
series('ia3', 'IA3', 'Workshop on Irregular Applications: Architectures and Algorithms',
       'a workshop on programs with irregular data (graphs, sparse matrices) and the computers and algorithms for them', ('ia3',))
series('e2sc', 'E2SC', 'International Workshop on Energy Efficient Supercomputing',
       'a workshop on making supercomputers use less energy', ('e2sc',))
series('ndm', 'NDM', 'International Workshop on Network-Aware Data Management',
       'a workshop on managing large data with the network in mind', ('ndm',))
series('hipcnapg', 'HiPCNA-PG', 'International Workshop on High Performance Computing, Networking and Analytics for the Power Grid',
       'a workshop on supercomputing for the electric power grid', ('hipcnapg',))
series('sehpccse', 'SE-HPCCSE', 'International Workshop on Software Engineering for High Performance Computing in Computational Science and Engineering',
       'a workshop on software engineering for scientific programs on supercomputers', ('sehpccse',))
series('ultravis', 'UltraVis', 'International Workshop on Ultrascale Visualization',
       'a workshop on showing (visualizing) the huge data of supercomputer simulations', ('ultravis',))
series('cohpc', 'Co-HPC', 'International Workshop on Hardware-Software Co-Design for High Performance Computing',
       'a workshop on designing supercomputer hardware and software together', ('cohpc',))
series('eduhpc', 'EduHPC', 'Workshop on Education for High-Performance Computing',
       'a workshop on teaching parallel and high performance computing', ('eduhpc',))
series('exampi', 'ExaMPI', 'Workshop on Exascale MPI',
       'a workshop on MPI, the main way supercomputer programs send messages, at exascale', ('exampi',))
series('hptcdl', 'HPTCDL', 'Workshop for High Performance Technical Computing in Dynamic Languages',
       'a workshop on fast scientific computing in dynamic languages (Julia, Python, ...)', ('hptcdl',))
series('hust', 'HUST', 'International Workshop on HPC User Support Tools',
       'a workshop on tools that help the staff who support supercomputer users', ('hust',))
series('llvmhpc', 'LLVM-HPC', 'Workshop on the LLVM Compiler Infrastructure in HPC',
       'a workshop on the LLVM compiler toolkit for supercomputing', ('llvm',))
series('protools', 'ProTools (ESPT, VPA)', 'Workshop on Programming and Performance Visualization Tools (joined from the Extreme-Scale Programming Tools workshop ESPT and the Visual Performance Analysis workshop VPA in 2019)',
       'a workshop on tools that help write supercomputer programs and show where their time goes. It began in 2019 by joining two workshops, ESPT (Extreme-Scale Programming Tools) and VPA (Visual Performance Analysis); their papers are shown here too', ('espt', 'protool', 'vpa'))
series('waccpd', 'WACCPD', 'Workshop on Accelerator Programming using Directives',
       'a workshop on programming accelerators (GPUs) with directives such as OpenACC and OpenMP', ('waccpd',))
series('espm2', 'ESPM2', 'International Workshop on Extreme Scale Programming Models and Middleware',
       'a workshop on programming models and middleware for the largest computers', ('espm',))
series('indis', 'INDIS', 'International Workshop on Innovating the Network for Data-Intensive Science',
       'a workshop on networks for science that moves very large data', ('indis',))
series('isav', 'ISAV', 'Workshop on In Situ Infrastructures for Enabling Extreme-Scale Analysis and Visualization',
       'a workshop on analysing and visualizing data while the simulation still runs (in situ)', ('isav',))
series('ai4s', 'AI4S (MLHPC)', 'Workshop on Artificial Intelligence and Machine Learning for Scientific Applications (Workshop on Machine Learning in HPC Environments, MLHPC, until 2021)',
       'a workshop on machine learning for science on supercomputers. It began in 2015 as MLHPC (Machine Learning in HPC Environments); in 2020 MLHPC and the new AI4S met together, and AI4S goes on since 2022', ('ais', 'mlhpc', 'mlhpcai4s'))
series('pyhpc', 'PyHPC', 'Workshop on Python for High-Performance and Scientific Computing',
       'a workshop on Python for fast scientific computing', ('pyhpc',))
series('comhpc', 'COMHPC', 'International Workshop on Communication Optimizations in HPC',
       'a one-time workshop on faster communication between the parts of a supercomputer', ('comhpc',))
series('hpgdmp', 'HPGDMP', 'High Performance Graph Data Management and Processing Workshop',
       'a one-time workshop on storing and processing very large graphs', ('hpgdmp',))
series('pawatm', 'PAW-ATM (PAW)', 'Parallel Applications Workshop, Alternatives To MPI+X (PGAS Applications Workshop, PAW, until 2017)',
       'a workshop on parallel programs written without MPI (PGAS languages and others); called the PGAS Applications Workshop until 2017', ('paw', 'pawatm'))
series('correctness', 'Correctness', 'International Workshop on Software Correctness for HPC Applications',
       'a workshop on finding and avoiding errors in supercomputer programs', ('correctness',))
series('mchpc', 'MCHPC', 'Workshop on Memory Centric High Performance Computing',
       'a workshop on memory as the centre of supercomputer design and programming', ('mchpc',))
series('dls', 'DLS', 'Workshop on Deep Learning on Supercomputers',
       'a workshop on training deep neural networks on supercomputers', ('dls',))
series('p3hpc', 'P3HPC', 'International Workshop on Performance, Portability and Productivity in HPC',
       'a workshop on programs that run fast on many kinds of computers and are easy to write', ('p3hpc',))
series('urgenthpc', 'UrgentHPC', 'Workshop on HPC for Urgent Decision Making',
       'a workshop on supercomputing when decisions must be made fast (disasters, epidemics)', ('urgenthpc',))
series('xloop', 'XLOOP', 'Annual Workshop on Extreme-Scale Experiment-in-the-Loop Computing',
       'a workshop on joining large experiments (light sources, telescopes) with supercomputers while they run', ('xloop',))
series('canopiehpc', 'CANOPIE-HPC', 'International Workshop on Containers and New Orchestration Paradigms for Isolated Environments in HPC',
       'a workshop on containers on supercomputers', ('canopiehpc',))
series('pehc', 'PEHC', 'Workshop on Programming Environments for Heterogeneous Computing',
       'a one-time workshop on programming computers that mix different kinds of processors', ('pehc',))
series('rsdha', 'RSDHA', 'Redefining Scalability for Diversely Heterogeneous Architectures Workshop',
       'a workshop on scaling programs on computers with many different kinds of processors', ('rsdha',))
series('shpc', 'S-HPC', 'International Workshop on Cyber Security in High Performance Computing',
       'a workshop on the security of supercomputers', ('shpc',))
series('hprcta', 'HPRCTA', 'International Workshop on High-Performance Reconfigurable Computing Technology and Applications',
       'a workshop on supercomputing with reconfigurable chips (FPGAs)', ('hprcta',))
series('whpcf', 'WHPCF', 'Workshop on High Performance Computational Finance',
       'a workshop on supercomputing for finance', ('whpcf',))
series('photonics', 'PHOTONICS', 'Workshop on Photonics-Optics Technology Oriented Networking, Information and Computing Systems',
       'a one-time workshop on light-based (photonic) networks and computing', ('photonics',))
series('hpcsyspros', 'HPCSYSPROS', 'HPC Systems Professionals Workshop',
       'a workshop for the people who build and run supercomputers', ())
series('hppss', 'HPPSS', 'High Performance Python for Science at Scale',
       'a workshop on Python for science on supercomputers', ())
series('epsouq', 'EPSOUQ-HPC', 'Workshop on Enabling Predictive Science with Optimization and Uncertainty Quantification in HPC',
       'a workshop on optimization and uncertainty quantification for predictive science', ())
series('dhpc', 'D-HPC', 'Workshop on Democratizing High-Performance Computing',
       'a one-time workshop on opening supercomputing to more people', ())
series('eshps', 'ESHPS', 'International Workshop on the Environmental Sustainability of High-Performance Software',
       'a one-time workshop on the environmental footprint of supercomputer software', ())
series('shda', 'SHDA', 'Workshop on Software and Hardware Co-Design of Deep Learning Systems in Accelerators',
       'a one-time workshop on designing deep learning hardware and software together', ())
series('ai4dev', 'AI4DEV', 'AI Assisted Software Development for HPC',
       'a one-time workshop on using AI to help write supercomputer software', ())
series('mlg', 'ML with Graphs', 'Workshop on Machine Learning with Graphs in High Performance Computing Environments',
       'a workshop on machine learning on graphs with supercomputers', ())
series('hpctests', 'HPCTESTS', 'International Workshop on HPC Testing and Evaluation of Systems, Tools, and Software',
       'a workshop on testing supercomputers and their software', ())
series('cios', 'CIOS', 'Communication, I/O, and Storage at Scale on Next-Generation Platforms',
       'a one-time workshop on communication, input/output and storage on future supercomputers', ())
series('genaihpc', 'Frontiers in Generative AI', 'Frontiers in Generative AI for HPC Science and Engineering',
       'a one-time workshop on generative AI for science and engineering', ())
series('qhpcsw', 'Quantum-HPC Software Frameworks', 'International Workshop for Software Frameworks and Workload Management on Quantum-HPC Ecosystems',
       'a workshop on software for computers that join quantum and classical machines', ())
series('exhetai', 'ExHetAI', 'Extreme Heterogeneity and AI Convergence in HPC',
       'a one-time workshop on very mixed (heterogeneous) computers and AI', ())
series('memtsa', 'Memory Technologies', 'Workshop on Memory Technologies, Systems, and Applications',
       'a one-time workshop on memory technologies and systems', ())


def number(titles):
    """The workshop's own number as printed in the titles of its book ("8th", "Eighth"), if only one."""
    found = set()
    for t in titles:
        low = t.lower()
        m = re.search(r"\b(\d{1,2})(?:st|nd|rd|th)\b", low)
        if m:
            found.add(int(m.group(1)))
            continue
        for i, w in enumerate(WORDS):
            if re.search(r"\b" + w + r"\b", low):
                found.add(i + 1)
                break
    return found.pop() if len(found) == 1 else None


def which(f, by_suffix, scw):
    """(workshop id, year, part name or "") of a dblp record, or None."""
    m = re.match(r"conf/([a-z0-9-]+)/(\d{4})$", f[7])
    if m and m.group(1) in OTHER:
        first = pages_of(f[5])[0]
        for (book, a, b), (w, y, part) in IN_BOOK.items():
            if book == f[7] and a <= first <= b:
                return (w, y, part) if w else None
        return OTHER[m.group(1)], int(m.group(2)), ""
    m = re.match(r"conf/sc/(\d{4})([a-z][a-z0-9]*)$", f[7])
    if not m:
        return None
    year, suffix = int(m.group(1)), m.group(2)
    if suffix == "w":
        return (scw[f[1]], year, "") if f[1] in scw else None
    first = pages_of(f[5])[0]
    for (book, a, b), (w, y, part) in IN_BOOK.items():
        if book == f[7] and a <= first <= b:
            return (w, y, part) if w else None
    if suffix in by_suffix:
        return by_suffix[suffix], year, ""
    return None


def sc_editions():
    ws = yaml.safe_load((REPO / "data" / "workshops.yaml").read_text(encoding="utf-8"))
    return {w["year"]: re.sub(r"\s*\(as [^)]*\)", "", w["place"]) for w in ws}


def date_of(text, year):
    """The first date of that year in the text (a book title can name the days of two years)."""
    for m in DATE.findall(text or ""):
        if m.endswith(str(year)):
            return re.sub(r"\s+", " ", m).strip()
    return ""


def dblp_page(key):
    m = re.match(r"conf/([a-z0-9-]+)/\d{4}$", key)
    if m and m.group(1) in OTHER:          # a book kept under the workshop's own name
        return f"https://dblp.org/db/conf/{m.group(1)}/index.html"
    year, suffix = re.match(r"conf/sc/(\d{4})([a-z0-9]+)$", key).groups()
    return f"https://dblp.org/db/conf/sc/{'sc' + year + 'w' if suffix == 'w' else suffix + year}.html"


def kind(title, pages):
    for rx, k in ((KEYNOTE, "@keynote "), (PANEL, "@panel "), (INVITED, "@invited ")):
        if rx.search(title):
            return k, rx.sub("", title).strip(" -:") or title
    return "", title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", action="append", required=True)
    ap.add_argument("--books", action="append", default=[])
    args = ap.parse_args()
    books = {}
    for path in args.books:
        for f in read_tsv(path):
            books[f[0]] = f[2] if len(f) > 2 else ""
    by_suffix = {s: wid for wid, x in S.items() for s in x["dblp"]}
    scw = {}
    for line in (REPO / "data" / "sources" / "sc-w-workshops.tsv").read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            key, _, wid, _ = line.split("\t")
            scw[key] = wid
    recs = collections.defaultdict(list)
    parts = collections.defaultdict(set)
    seen_keys = set()
    for path in args.dblp:
        for f in read_tsv(path):
            f = f + [""] * (8 - len(f))
            if f[1] in seen_keys or f[2] == "Editorship":
                continue
            seen_keys.add(f[1])
            w = which(f, by_suffix, scw)
            if w and w[0] in S:
                recs[w[:2]].append(f)
                parts[w[:2]].add(w[2] or books.get(f[7], ""))
    places = sc_editions()
    total = 0
    for wid, s in S.items():
        sub = REPO / wid / "data"
        (sub / "programs").mkdir(parents=True, exist_ok=True)
        for old in (sub / "programs").glob("*.txt"):
            old.unlink()
        spellings = collections.defaultdict(collections.Counter)
        for (w, y), fs in recs.items():
            if w == wid:
                for f in fs:
                    for a in html.unescape(f[4]).split(";"):
                        name, _, pid = a.rpartition("#") if "#" in a else (a, "", "")
                        if pid:
                            spellings[pid][SUFFIX.sub("", name).strip()] += 1
        main_name = {p: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for p, c in spellings.items()}
        pid_of = {}

        def person(a):
            name, _, pid = a.rpartition("#") if "#" in a else (a, "", "")
            shown = SUFFIX.sub("", name).strip()
            if not pid:
                return shown
            full = f"{main_name[pid]} {code(pid)}"
            pid_of[full] = pid
            return f"{shown} {{{full}}}"

        years = sorted({y for (w, y) in recs if w == wid} | set(LISTED.get(wid, {})))
        eds = []
        for k, year in enumerate(years, start=1):
            fs = recs.get((wid, year), [])
            keys = sorted({f[7] for f in fs})
            titles = sorted(parts.get((wid, year), set()))
            num = None if wid in RENAMED else number(titles) if fs else LISTED.get(wid, {}).get(year)
            book_titles = [books.get(x, "") for x in keys]
            dates = date_of(" ".join(titles + book_titles), year)
            if keys:
                web = dblp_page(keys[0])
            else:
                web = LISTED_WEB.get(year, "")
            body, left, seen = [], [], set()
            for f in sorted(fs, key=lambda f: (f[7], pages_of(f[5])[0], f[1])):
                t = clean_title(f[3])
                people = [person(a) for a in html.unescape(f[4]).split(";") if a]
                if FRONT.search(t) or not people:
                    left.append(f"# front matter or no authors, left out: {t}")
                    continue
                tk = re.sub(r"[^a-z0-9]", "", t.lower())
                if tk in seen:
                    continue
                seen.add(tk)
                kd, t = kind(t, f[5])
                body.append(f"{kd}{t} | {'; '.join(people)}")
            prog = ""
            if body:
                prog = f"{wid}{year}.txt"
                label = s["short"].split(" (")[0]
                head = [f"# {label} {year}" + (f" (workshop no. {num})" if num else "") + f", held with SC {year}"]
                head.append("# source: https://dblp.org/ (" + ", ".join(keys) + "; dblp XML dump https://dblp.org/xml/"
                            " of 2026-12-04, read 2026-12-21)")
                if any(x.endswith("w") for x in keys):
                    head.append(f"# The papers are in the book of all SC Workshops {year}; the papers of this workshop are"
                                " listed in data/sources/sc-w-workshops.tsv.")
                named = [t for t in titles if t and t not in book_titles]
                if named:
                    head.append(f"# Part(s) of a book shared with other workshops, split by pages: {', '.join(named)}"
                                " (see tools/import_workshops.py).")
                head.append("# GAP: no sessions, session chairs or keynotes yet (programme not read).")
                (sub / "programs" / prog).write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
            eds.append({"n": k, "year": year, "num": num, "dates": dates, "place": places.get(year, ""),
                        "web": web, "program": prog, "checked": bool(dates and keys)})
        if not any(e["program"] for e in eds):
            print(f"{wid}: no papers, skipped")
            continue
        write_meta(wid, s, eds, sub)
        write_people(sub, pid_of)
        n = sum(1 for e in eds if e["program"])
        m = sum(len(recs.get((wid, e["year"]), [])) for e in eds)
        total += m
        print(f"{wid}: {n} of {len(eds)} editions with papers, {m} records")
    print(f"{len(S)} workshops, {total} records")


def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def write_meta(wid, s, eds, sub):
    short = s["short"]
    years = [e["year"] for e in eds]
    span = str(years[0]) if len(years) == 1 else f"{years[0]}-{years[-1]}"
    empty = [e["year"] for e in eds if not e["program"]]
    gaps = ""
    if empty:
        gaps = (f"the papers of the workshop{'s' if len(empty) > 1 else ''} of {', '.join(map(str, empty))} "
                "(they are not in dblp). ")
    gaps += "The programmes (sessions, session chairs, keynotes) of the workshops."
    atlas = (
        f"# Settings of the {short} atlas. The workshop was held only together with SC, so it has no repository\n"
        f"# of its own: it lives in the folder {wid}/ of the SC atlas, and its page is docs/{wid}/\n"
        f"# (build: ATLAS_SUB={wid}). Made by tools/import_workshops.py.\n"
        f"id: {wid}\n"
        f"short: {yaml.safe_dump(short, default_style='\"').strip()}\n"
        f"name: {yaml.safe_dump(s['name'], default_style='\"', width=1000).strip()}\n"
        "edition_word: workshop\n"
        "repo: https://github.com/ATLAS-science/SC_atlas\n"
        f"site: https://atlas-science.github.io/SC_atlas/{wid}/\n"
        "intro: >-\n"
        f"  Every circle is a person who gave a paper or a talk at {short.split(' (')[0]}, the {s['name'].split(' (')[0]}:\n"
        f"  {s['intro']}.\n"
        f"  It was held together with SC, the International Conference for High Performance Computing,\n"
        f"  Networking, Storage and Analysis ({span}), and has its own organizers and programme committee.\n"
        "  A line joins two people who wrote a paper together; a thicker line means more joint papers.\n"
        "  The papers and their authors come from dblp, which gives every author an id of their own.\n"
        "# e-mail for suggestions and corrections, coded (base64) so that robots do not collect it;\n"
        "# the page shows it only when the button \"Suggestions & corrections\" is pressed\n"
        f"contact_code: {CONTACT}\n"
        "gaps: >-\n"
        f"  Not complete yet: {gaps}\n"
        "talks_note: >-\n"
        "  Keynotes and invited talks are shown with a label and counted apart from the papers; turn them off\n"
        "  with the box “talks, panels and session chairs”.\n")
    (sub / "atlas.yaml").write_text(atlas, encoding="utf-8")
    lines = [f"# All {short} workshops, held together with SC (the International Conference for High Performance",
             "# Computing, Networking, Storage and Analysis), at the same place, in the SC week.",
             "#",
             "# n        entry number here (1, 2, 3...); the workshop's own number, where known, is in the comment",
             "# year     year it took place",
             "# dates    dates from the dblp record of its proceedings (for 2023-2025: the days of SC);",
             "#          \"\" = not known yet",
             "# place    city and country: the place of SC that year",
             "# web      the dblp page of the proceedings (or the SC programme page of the workshops)",
             "# program  the file in data/programs/ with its papers (\"\" = not in yet)",
             "# checked  true when the dates were read on the record of the proceedings",
             "# host     the conference it was held together with: always SC, so in the joint atlas its galaxy",
             "#          lies inside the SC galaxy",
             ""]
    for e in eds:
        lines.append("- {n: %d, year: %d, dates: \"%s\", place: \"%s\", web: \"%s\", program: \"%s\", checked: %s, host: sc}"
                     % (e["n"], e["year"], e["dates"], e["place"], e["web"], e["program"], str(e["checked"]).lower())
                     + (f"   # {ordinal(e['num'])} {short.split(' (')[0]}" if e["num"] else ""))
    (sub / "workshops.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_people(sub, pid_of):
    from atlas_lib import name_key
    path = sub / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else (
        "# Our own checked decisions about people. Read by tools/build_atlas.py.\n"
        "# Almost every person here is a dblp person (tools/import_workshops.py writes the dblp id of every\n"
        "# author), so write here only what dblp gets wrong.\n#\n"
        "# same:      these ids are ONE person\n# different: these ids are DIFFERENT people\n"
        "# info:      extra facts for one person\n\nsame: []\ndifferent: []\ninfo:\n")
    head = text.split(MARK)[0].rstrip() + "\n"
    used = set()
    for p in (sub / "programs").glob("*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(m.group(1))
    body = [f"  - {{id: {name_key(full)}, dblp: \"{pid}\"}}" for full, pid in sorted(pid_of.items(), key=lambda x: name_key(x[0]))
            if full in used]
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
