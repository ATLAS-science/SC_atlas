# SC Authors Atlas

**Open the atlas: https://atlas-science.github.io/SC_atlas/**

A map of the people of **SC, the International Conference for High Performance Computing, Networking,
Storage and Analysis**: the largest yearly meeting on supercomputers, the machines with many thousands of
processors that simulate weather, stars and molecules and train large AI models.

- Every circle is a person who wrote a paper at SC.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's SC papers and co-authors.
Type a name or a word of a title in the search box.

## One conference, two names

ACM and IEEE have held the conference every November since 1988 (in 1995 in December). Until 1996 it was
called **Supercomputing** (Supercomputing '88 in Orlando was the first). From 1997 its short name is **SC**
(SC97, SC98, ...); from 2010 its full name is "Conference for High Performance Computing, Networking,
Storage and Analysis". The count never stopped: the 1st conference was in 1988 and SC26 (Chicago, 2026)
is the 39th. So the atlas shows it as one conference, labelled "SC (Supercomputing)"; for the years up to
1996 the old name is written next to the place in the list of meetings.

## What is inside

The papers of every SC from 1988 to 2026. The papers of SC26 (2026) are taken from its programme, because
the proceedings are not yet in dblp, Crossref or OpenAlex.
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

- **Papers**: the papers of the proceedings, with the Gordon Bell Prize finalists and (2011) the State of
  the Practice reports.
- **Posters**: the posters of the companion volumes of 2011 and 2012, the posters and ACM Student Research
  Competition of 2006, and the short reproducibility reports of 2025 are counted as **posters**.
- **Talks**: keynotes, invited talks and award lectures, panels, tutorials and Birds of a Feather sessions
  printed in the proceedings are shown with a label and counted apart from the papers. In 2006 the
  proceedings hold the whole programme; its parts are told apart by record number (see
  `tools/import_dblp.py`).
- **Workshops**: dblp keeps many workshops held together with SC (PDSW, PMBS, WORKS, ...) under the name SC
  too. They have their own organizers and programme committees, so they are not counted as SC papers here:
  every such workshop is an atlas of its own (see below).
- **Programmes** (2018-2026): keynotes, invited and award talks, panels (moderator marked), tutorials and the
  paper sessions with their chairs, from the programme pages of each conference.

## Workshops held together with SC

Every workshop with its own organizers and programme committee that was held only together with SC has a
small atlas of its own, in a folder of this repository (data in `<folder>/data/`, page in `docs/<folder>/`,
built with `ATLAS_SUB=<folder> python3 tools/build_atlas.py`). The data are written by
`tools/import_workshops.py` from dblp: the workshop books of 2007-2022 (books that hold more than one, such as the SC12 Companion,
workshop are split by their pages) and the books of all SC Workshops of 2023-2025, whose papers are given to
their workshops by the workshop pages of the SC programmes (`data/sources/sc-w-workshops.tsv`). In the joint
atlas of all conferences each workshop is a galaxy of its own inside the SC galaxy.
Workshops that also met with other conferences (VTDC, FTXS, ROSS, WORKS and others) get atlases of their own
in other repositories.

| Workshop | Full name | Years | Folder |
|---|---|---|---|
| [HPRCTA](https://atlas-science.github.io/SC_atlas/hprcta/) | International Workshop on High-Performance Reconfigurable Computing Technology and Applications | 2007-2010 | [`hprcta/`](hprcta/) |
| [PDSW (PDSW-DISCS)](https://atlas-science.github.io/SC_atlas/pdsw/) | International Parallel Data Systems Workshop (Petascale / Parallel Data Storage Workshop until 2015; joint PDSW-DISCS workshop with DISCS 2016-2018) | 2007-2025 | [`pdsw/`](pdsw/) |
| [WHPCF](https://atlas-science.github.io/SC_atlas/whpcf/) | Workshop on High Performance Computational Finance | 2009-2015 | [`whpcf/`](whpcf/) |
| [IA3](https://atlas-science.github.io/SC_atlas/ia3/) | Workshop on Irregular Applications: Architectures and Algorithms | 2011-2025 | [`ia3/`](ia3/) |
| [ScalAH (ScalA)](https://atlas-science.github.io/SC_atlas/scalah/) | Workshop on Latest Advances in Scalable Algorithms for Large-Scale Heterogeneous Systems (… for Large-Scale Systems, ScalA, until 2021) | 2011-2025 | [`scalah/`](scalah/) |
| [E2SC](https://atlas-science.github.io/SC_atlas/e2sc/) | International Workshop on Energy Efficient Supercomputing | 2013-2017 | [`e2sc/`](e2sc/) |
| [HiPCNA-PG](https://atlas-science.github.io/SC_atlas/hipcnapg/) | International Workshop on High Performance Computing, Networking and Analytics for the Power Grid | 2013 | [`hipcnapg/`](hipcnapg/) |
| [NDM](https://atlas-science.github.io/SC_atlas/ndm/) | International Workshop on Network-Aware Data Management | 2013-2015 | [`ndm/`](ndm/) |
| [PMBS](https://atlas-science.github.io/SC_atlas/pmbs/) | International Workshop on Performance Modeling, Benchmarking and Simulation of High Performance Computer Systems | 2013-2025 | [`pmbs/`](pmbs/) |
| [SE-HPCCSE](https://atlas-science.github.io/SC_atlas/sehpccse/) | International Workshop on Software Engineering for High Performance Computing in Computational Science and Engineering | 2013-2016 | [`sehpccse/`](sehpccse/) |
| [UltraVis](https://atlas-science.github.io/SC_atlas/ultravis/) | International Workshop on Ultrascale Visualization | 2013 | [`ultravis/`](ultravis/) |
| [Co-HPC](https://atlas-science.github.io/SC_atlas/cohpc/) | International Workshop on Hardware-Software Co-Design for High Performance Computing | 2014-2015 | [`cohpc/`](cohpc/) |
| [EduHPC](https://atlas-science.github.io/SC_atlas/eduhpc/) | Workshop on Education for High-Performance Computing | 2014-2025 | [`eduhpc/`](eduhpc/) |
| [ExaMPI](https://atlas-science.github.io/SC_atlas/exampi/) | Workshop on Exascale MPI | 2014-2025 | [`exampi/`](exampi/) |
| [HPTCDL](https://atlas-science.github.io/SC_atlas/hptcdl/) | Workshop for High Performance Technical Computing in Dynamic Languages | 2014 | [`hptcdl/`](hptcdl/) |
| [HUST](https://atlas-science.github.io/SC_atlas/hust/) | International Workshop on HPC User Support Tools | 2014-2025 | [`hust/`](hust/) |
| [LLVM-HPC](https://atlas-science.github.io/SC_atlas/llvmhpc/) | Workshop on the LLVM Compiler Infrastructure in HPC | 2014-2025 | [`llvmhpc/`](llvmhpc/) |
| [ProTools (ESPT, VPA)](https://atlas-science.github.io/SC_atlas/protools/) | Workshop on Programming and Performance Visualization Tools (joined from the Extreme-Scale Programming Tools workshop ESPT and the Visual Performance Analysis workshop VPA in 2019) | 2014-2025 | [`protools/`](protools/) |
| [WACCPD](https://atlas-science.github.io/SC_atlas/waccpd/) | Workshop on Accelerator Programming using Directives | 2014-2025 | [`waccpd/`](waccpd/) |
| [AI4S (MLHPC)](https://atlas-science.github.io/SC_atlas/ai4s/) | Workshop on Artificial Intelligence and Machine Learning for Scientific Applications (Workshop on Machine Learning in HPC Environments, MLHPC, until 2021) | 2015-2025 | [`ai4s/`](ai4s/) |
| [ESPM2](https://atlas-science.github.io/SC_atlas/espm2/) | International Workshop on Extreme Scale Programming Models and Middleware | 2015-2022 | [`espm2/`](espm2/) |
| [INDIS](https://atlas-science.github.io/SC_atlas/indis/) | International Workshop on Innovating the Network for Data-Intensive Science | 2015-2025 | [`indis/`](indis/) |
| [ISAV](https://atlas-science.github.io/SC_atlas/isav/) | Workshop on In Situ Infrastructures for Enabling Extreme-Scale Analysis and Visualization | 2015-2025 | [`isav/`](isav/) |
| [PyHPC](https://atlas-science.github.io/SC_atlas/pyhpc/) | Workshop on Python for High-Performance and Scientific Computing | 2015-2020 | [`pyhpc/`](pyhpc/) |
| [COMHPC](https://atlas-science.github.io/SC_atlas/comhpc/) | International Workshop on Communication Optimizations in HPC | 2016 | [`comhpc/`](comhpc/) |
| [HPGDMP](https://atlas-science.github.io/SC_atlas/hpgdmp/) | High Performance Graph Data Management and Processing Workshop | 2016 | [`hpgdmp/`](hpgdmp/) |
| [PAW-ATM (PAW)](https://atlas-science.github.io/SC_atlas/pawatm/) | Parallel Applications Workshop, Alternatives To MPI+X (PGAS Applications Workshop, PAW, until 2017) | 2016-2025 | [`pawatm/`](pawatm/) |
| [Correctness](https://atlas-science.github.io/SC_atlas/correctness/) | International Workshop on Software Correctness for HPC Applications | 2017-2025 | [`correctness/`](correctness/) |
| [MCHPC](https://atlas-science.github.io/SC_atlas/mchpc/) | Workshop on Memory Centric High Performance Computing | 2017-2022 | [`mchpc/`](mchpc/) |
| [DLS](https://atlas-science.github.io/SC_atlas/dls/) | Workshop on Deep Learning on Supercomputers | 2018-2020 | [`dls/`](dls/) |
| [HPCSYSPROS](https://atlas-science.github.io/SC_atlas/hpcsyspros/) | HPC Systems Professionals Workshop | 2018-2023 | [`hpcsyspros/`](hpcsyspros/) |
| [P3HPC](https://atlas-science.github.io/SC_atlas/p3hpc/) | International Workshop on Performance, Portability and Productivity in HPC | 2019-2025 | [`p3hpc/`](p3hpc/) |
| [PHOTONICS](https://atlas-science.github.io/SC_atlas/photonics/) | Workshop on Photonics-Optics Technology Oriented Networking, Information and Computing Systems | 2019 | [`photonics/`](photonics/) |
| [UrgentHPC](https://atlas-science.github.io/SC_atlas/urgenthpc/) | Workshop on HPC for Urgent Decision Making | 2019-2021 | [`urgenthpc/`](urgenthpc/) |
| [XLOOP](https://atlas-science.github.io/SC_atlas/xloop/) | Annual Workshop on Extreme-Scale Experiment-in-the-Loop Computing | 2019-2025 | [`xloop/`](xloop/) |
| [CANOPIE-HPC](https://atlas-science.github.io/SC_atlas/canopiehpc/) | International Workshop on Containers and New Orchestration Paradigms for Isolated Environments in HPC | 2020-2025 | [`canopiehpc/`](canopiehpc/) |
| [PEHC](https://atlas-science.github.io/SC_atlas/pehc/) | Workshop on Programming Environments for Heterogeneous Computing | 2021 | [`pehc/`](pehc/) |
| [RSDHA](https://atlas-science.github.io/SC_atlas/rsdha/) | Redefining Scalability for Diversely Heterogeneous Architectures Workshop | 2021-2023 | [`rsdha/`](rsdha/) |
| [S-HPC](https://atlas-science.github.io/SC_atlas/shpc/) | International Workshop on Cyber Security in High Performance Computing | 2022-2025 | [`shpc/`](shpc/) |
| [AI4DEV](https://atlas-science.github.io/SC_atlas/ai4dev/) | AI Assisted Software Development for HPC | 2023 | [`ai4dev/`](ai4dev/) |
| [D-HPC](https://atlas-science.github.io/SC_atlas/dhpc/) | Workshop on Democratizing High-Performance Computing | 2023 | [`dhpc/`](dhpc/) |
| [EPSOUQ-HPC](https://atlas-science.github.io/SC_atlas/epsouq/) | Workshop on Enabling Predictive Science with Optimization and Uncertainty Quantification in HPC | 2023-2024 | [`epsouq/`](epsouq/) |
| [ESHPS](https://atlas-science.github.io/SC_atlas/eshps/) | International Workshop on the Environmental Sustainability of High-Performance Software | 2023 | [`eshps/`](eshps/) |
| [HPCTESTS](https://atlas-science.github.io/SC_atlas/hpctests/) | International Workshop on HPC Testing and Evaluation of Systems, Tools, and Software | 2023-2025 | [`hpctests/`](hpctests/) |
| [HPPSS](https://atlas-science.github.io/SC_atlas/hppss/) | High Performance Python for Science at Scale | 2023 | [`hppss/`](hppss/) |
| [ML with Graphs](https://atlas-science.github.io/SC_atlas/mlg/) | Workshop on Machine Learning with Graphs in High Performance Computing Environments | 2023-2024 | [`mlg/`](mlg/) |
| [Memory Technologies](https://atlas-science.github.io/SC_atlas/memtsa/) | Workshop on Memory Technologies, Systems, and Applications | 2023 | [`memtsa/`](memtsa/) |
| [SHDA](https://atlas-science.github.io/SC_atlas/shda/) | Workshop on Software and Hardware Co-Design of Deep Learning Systems in Accelerators | 2023 | [`shda/`](shda/) |
| [CIOS](https://atlas-science.github.io/SC_atlas/cios/) | Communication, I/O, and Storage at Scale on Next-Generation Platforms | 2024 | [`cios/`](cios/) |
| [ExHetAI](https://atlas-science.github.io/SC_atlas/exhetai/) | Extreme Heterogeneity and AI Convergence in HPC | 2025 | [`exhetai/`](exhetai/) |
| [Frontiers in Generative AI](https://atlas-science.github.io/SC_atlas/genaihpc/) | Frontiers in Generative AI for HPC Science and Engineering | 2025 | [`genaihpc/`](genaihpc/) |
| [Quantum Computing Software](https://atlas-science.github.io/SC_atlas/qcsoft/) | International Workshop on Quantum Computing Software (QCS; not the ACM SIGARCH conference of the same letters) | 2020-2023 | [`qcsoft/`](qcsoft/) |
| [Quantum-HPC Software Frameworks](https://atlas-science.github.io/SC_atlas/qhpcsw/) | International Workshop for Software Frameworks and Workload Management on Quantum-HPC Ecosystems | 2025 | [`qhpcsw/`](qhpcsw/) |

## Where the data come from

- [OpenAlex](https://openalex.org/): every year of dblp was compared with all works whose DOI belongs to
  the proceedings of that year (2026-12-21); 51 works that dblp lacks (most of them the second volume of
  Supercomputing '88) are added from `data/sources/openalex-extra.tsv`.
- Programme pages: sc18-sc23.supercomputing.org and sc24-sc26.conference-program.com.
- [dblp](https://dblp.org/db/conf/sc/), the computer science bibliography (its XML dump of 2026-12-04):
  every paper with its authors, and a person id for every author, so two people with the same name stay two
  circles. `tools/import_dblp.py` writes `data/programs/sc<year>.txt` from it.
- The list of the conferences, with dates and places: [`data/workshops.yaml`](data/workshops.yaml).

## How it is built

```
pip install -r requirements.txt
python3 tools/check_atlas.py && python3 tools/build_atlas.py
```

The page `docs/index.html` and the tools are the same in every conference atlas (format:
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md)). The build also writes `docs/exchange.json`, which the joint
atlas of all conferences reads.
