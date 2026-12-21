# SC Authors Atlas

**Open the atlas: https://zebozebo702.github.io/SC_atlas/**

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
  every such workshop gets an atlas of its own.
- **Programmes** (2018-2026): keynotes, invited and award talks, panels (moderator marked), tutorials and the
  paper sessions with their chairs, from the programme pages of each conference.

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
