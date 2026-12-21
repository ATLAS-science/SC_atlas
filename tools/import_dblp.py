"""Write the programme files of the SC atlas from dblp.

SC is the International Conference for High Performance Computing, Networking, Storage and Analysis,
held every November since 1988 by ACM and IEEE. Until 1996 it was called "Supercomputing '88" ...
"Supercomputing '95"; from 1997 its short name is SC (SC97, SC98, ...), and from 2010 its full name is
"Conference for High Performance Computing, Networking, Storage and Analysis". The count runs on:
the first conference, Supercomputing '88, was in 1988, so the n-th conference is held in 1987 + n.

The papers are not copied by hand: they come from dblp, which lists every paper with its authors and
gives every author a *dblp person id* ("pid"). Two people with the same name have different pids
(dblp prints them "Gang Li 0015", "Gang Li 0001"), so the pid tells people apart better than the name.

Input file (made once from the dblp XML dump https://dblp.org/xml/; it is not kept in this repository):
  dblp tsv   one line per dblp record, TAB-separated: year, dblp key, dblp type, title, authors, pages,
             doi, crossref (the dblp key of the book). Authors are "Name#pid" joined by ";".
             Records of conf/sc/ (https://dblp.org/db/conf/sc/).
Which books are SC itself:
  conf/sc/<year>   the proceedings, 1988-2025;
  conf/sc/2011s    the "State of the Practice" reports of SC11 (papers of SC);
  conf/sc/2011c    the companion of SC11: posters (counted as posters);
  conf/sc/2012c    the companion of SC12: pages 1-1329 hold papers of the workshops held with SC12 (left
                   out here: they belong to the workshops), then posters and their abstracts (pages
                   1330-1554, posters), the Scientific Visualization Showcase (1555-1593, posters), the
                   Network Research Exhibition (1594-1635, talks) and the texts of invited talks (1636-).
dblp keeps the workshops held with SC under the same name (conf/sc/2013pmbs ...): they are left out here.
In 2006 the proceedings (DVD) hold the whole programme; the record numbers show its parts: 1-44 Birds of
a Feather sessions (talks), 45-50 Gordon Bell finalists (papers), 51-66 Masterworks (invited talks),
67-73 panels, 74-127 papers, 128-192 posters and the ACM Student Research Competition (posters),
193-201 Scatter/Gather, keynote, awards lectures and invited speakers, 202-227 tutorials (talks),
228-237 workshops (left out: they belong to the workshops), 238-239 awards video, 240-247 Bandwidth
Challenge, 248-299 Exhibitor Forum and other short talks, 300-319 SC Global, 320-322 receptions (left
out), 323-325 Storage Challenge (talks).

Kinds: titles that say "panel" or "roundtable" are panels, "keynote" is a keynote, award and prize
lectures and "(abstract)" texts are invited talks, a "mini symposium" is a talk. The short
"Reproducibility Report for SC25 Paper ..." texts of 2025 are counted as posters (they are not papers of
the technical programme).

Works that dblp lacks: data/sources/openalex-extra.tsv has the same columns plus a ninth one, the kind
("" paper, "keynote", "invited", "panel"); its key column is "openalex:<doi>". These are works of the
proceedings found by the check of every year against OpenAlex (https://api.openalex.org/, all works whose
DOI belongs to the proceedings of the year; read 2026-12-21): authors are joined to dblp people by name
(pid empty when no single dblp person fits).

Run:  python3 tools/import_dblp.py --dblp dblp-sc-all.tsv
It writes data/programs/sc<year>.txt and the dblp ids of all people at the end of data/people.yaml
(after the line "# dblp ids, written by tools/import_dblp.py").

How a person is written in a programme file: "Gang Li {Gang Li Dblpgcxccffyfb}".
The page shows the name as dblp prints it, without the number ("Gang Li").
The part in braces is the person's id: the name plus the dblp pid written in letters
(digits 0-9 -> a-j, "/" -> x, "-" -> y). So every dblp person is exactly one circle.
"""
import argparse
import collections
import html
import pathlib
import re

from atlas_lib import DATA, PROGRAMS, config, name_key, title_key

MARK = "# dblp ids, written by tools/import_dblp.py (do not edit by hand below this line)"
CONF = config()["id"]
SHORT = config()["short"]
SUFFIX = re.compile(r"\s+\d{4}$")          # dblp homonym number: "Gang Li 0015"
BOOK = re.compile(r"^conf/sc/(\d{4})(s|c)?$")
FRONT = re.compile(r"^(foreword|preface|front matter|message from|session details|"
                   r"organizing committee|program committee|author index|invited talks$)", re.I)
PANEL = re.compile(r"\(panel\)|^panel\b\s*:?\s*|panel discussion|\bpanel\.?$|\(round ?table( session)?\)", re.I)
KEYNOTE = re.compile(r"^keynote( speech| address| talk)?\s*[:-]?\s*", re.I)
INVITED = re.compile(r"\baward\b|prize lectures|\(abstract\)", re.I)
MINI = re.compile(r"\(mini ?symposium\)", re.I)
REPRO = re.compile(r"^reproducibility report for sc\d\d paper", re.I)
POSTER_LABEL = re.compile(r"^(acm src poster|electronic poster|poster|abstract)\s*:\s*", re.I)
# SC06: parts of the programme by record number (see above)
SC06 = [(1, 44, "@talk ", "Birds of a Feather"), (45, 50, "", "Gordon Bell Prize finalists"),
        (51, 66, "@invited ", "Masterworks"), (67, 73, "@panel ", "Panels"), (74, 127, "", None),
        (128, 192, "poster", "Posters and ACM Student Research Competition"),
        (193, 194, "@talk ", "Scatter/Gather"), (195, 195, "@keynote ", "Keynote"),
        (196, 201, "@invited ", "Invited speakers and awards lectures"), (202, 227, "@talk ", "Tutorials"),
        (228, 237, None, None), (238, 239, "@talk ", "Awards video"), (240, 247, "@talk ", "Bandwidth Challenge"),
        (248, 299, "@talk ", "Exhibitor Forum"), (300, 319, "@talk ", "SC Global"), (320, 322, None, None),
        (323, 325, "@talk ", "Storage Challenge")]
SC06_ZERO = "@keynote "     # record 0 of 2006 is the keynote speech
SC12C = [(1, 1329, None, None), (1330, 1554, "poster", "Posters"),
         (1555, 1593, "poster", "Posters: Scientific Visualization Showcase"),
         (1594, 1635, "@talk ", "Network Research Exhibition"), (1636, 10 ** 6, "@invited ", "Invited talks")]


def code(pid):
    out = []
    for c in pid.lower():
        if c.isdigit():
            out.append("abcdefghij"[int(c)])
        elif c.isalpha():
            out.append(c)
        elif c == "/":
            out.append("x")
        else:
            out.append("y")
    return "Dblp" + "".join(out)


def clean_title(t):
    t = html.unescape(t).strip().replace("|", "/")
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\s+", " ", t)
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t and t[:1] in "@#":
        t = "\u200b" + t     # a title may not start like a command or a comment
    return t


def pages_of(pages):
    """(first page, number of pages); pages may be "12-15", "127-" or "3"; for ACM article numbers
    ("49:1-49:5") the first "page" is the article number (49)."""
    p = (pages or "").strip()
    m = re.match(r"(\d+):(\d+)\s*-\s*\d+:(\d+)$", p)
    if m:
        return int(m.group(1)), int(m.group(3)) - int(m.group(2)) + 1
    m = re.match(r"(?:\d+:)?(\d+)\s*-\s*(?:\d+:)?(\d+)$", p)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return a, (b - a + 1 if b >= a else 99)
    m = re.match(r"(?:\d+:)?(\d+)", p)
    return (int(m.group(1)), 1 if re.fullmatch(r"\d+", p) else 99) if m else (10 ** 6, 99)


def read_tsv(path):
    return [l.split("\t") for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]




def part(table, first):
    for lo, hi, kind, session in table:
        if lo <= first <= hi:
            return kind, session
    return "", None


def classify(f):
    """(kind, session, title) of one dblp record; kind None = left out (not SC itself);
    kind "poster" = a poster, "" = a paper, "@..." = a talk, keynote, panel ..."""
    year, book, title, pages = int(f[0]), f[7], clean_title(f[3]), f[5]
    first = pages_of(pages)[0]
    if len(f) > 8 and f[8]:
        return "@" + f[8] + " ", None, title
    if book == "conf/sc/2012c":
        kind, session = part(SC12C, first)
        if kind == "poster":
            title = POSTER_LABEL.sub("", title)
        return kind, session, title
    if book == "conf/sc/2011c":
        return "poster", "Posters", POSTER_LABEL.sub("", title)
    if book == "conf/sc/2011s":
        return "", "State of the Practice", title
    if year == 2006:
        session = None
        if " - " in title:
            session, title = title.split(" - ", 1)
        if first == 0:
            return SC06_ZERO, "Keynote", KEYNOTE.sub("", title)
        kind, part_name = part(SC06, first)
        if kind == "" and part_name is None:
            return "", session, title          # a paper in its session
        if kind is None:
            return None, None, title
        return kind, (part_name if kind != "" or part_name else session), title
    if REPRO.search(title):
        return "poster", "Posters: reproducibility reports", title
    if PANEL.search(title):
        return "@panel ", None, PANEL.sub("", title).strip(" -:") or title
    if KEYNOTE.search(title):
        return "@keynote ", None, KEYNOTE.sub("", title).strip(" -:") or title
    if MINI.search(title):
        return "@talk ", None, MINI.sub("", title).strip(" -:") or title
    if INVITED.search(title):
        return "@invited ", None, title
    return "", None, title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", required=True)
    args = ap.parse_args()
    lines = []
    extra = DATA / "sources" / "openalex-extra.tsv"
    added = collections.Counter()
    for f in read_tsv(extra) if extra.exists() else []:
        added[int(f[0])] += 1
    for f in read_tsv(args.dblp) + (read_tsv(extra) if extra.exists() else []):
        f = f + [""] * (8 - len(f))
        if BOOK.match(f[7]):
            lines.append(f)
    spellings = collections.defaultdict(collections.Counter)
    for f in lines:
        for a in html.unescape(f[4]).split(";"):
            if a:
                name, _, pid = a.rpartition("#")
                if pid:
                    spellings[pid][SUFFIX.sub("", name).strip()] += 1
    main_name = {pid: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for pid, c in spellings.items()}
    pid_of = {}

    def person(a):
        name, _, pid = a.rpartition("#")
        shown = SUFFIX.sub("", name).strip()
        if not pid:
            return shown
        full = f"{main_name[pid]} {code(pid)}"
        pid_of[name_key(full)] = pid
        return f"{shown} {{{full}}}"

    by_year = collections.defaultdict(list)
    for f in lines:
        by_year[int(BOOK.match(f[7]).group(1))].append(f)
    for year in sorted(by_year):
        recs = by_year[year]
        books = sorted({f[7] for f in recs})
        old = "Supercomputing '" + str(year)[2:] if year <= 1996 else "SC" + str(year)[2:]
        head = [f"# {SHORT} {year} ({old})",
                "# source: https://dblp.org/db/conf/sc/ (" + ", ".join(books) + ")",
                "#   (dblp XML dump https://dblp.org/xml/ of 2026-12-04, read 2026-12-20)"]
        if added[year]:
            head.append(f"# source: OpenAlex https://api.openalex.org/ (read 2026-12-21): {added[year]} works of the"
                        " proceedings that dblp lacks (data/sources/openalex-extra.tsv)")
        head += [
                "# All papers of the proceedings, in the order of their first pages (record numbers)."]
        if year == 2006:
            head.append("# The proceedings of 2006 hold the whole programme; its parts are told apart by record"
                        " number (see tools/import_dblp.py). The workshop texts are left out here.")
        if year == 2012:
            head.append("# The SC12 companion (conf/sc/2012c) also holds the papers of the workshops held with SC12"
                        " (pages 1-1329); they are left out here.")
        head.append("# GAP: no sessions or session chairs (the proceedings list the papers only).")
        body, left, seen, ws_left = [], [], set(), 0
        groups = collections.OrderedDict()
        for f in sorted(recs, key=lambda f: (f[7] != f"conf/sc/{year}", pages_of(f[5])[0], f[1])):
            key, typ, authors = f[1], f[2], f[4]
            if typ == "Editorship":
                continue
            kind, session, title = classify(f)
            people = [person(a) for a in html.unescape(authors).split(";") if a]
            if kind is None:
                if f[7] == "conf/sc/2012c":
                    ws_left += 1
                else:
                    left.append(f"# not SC itself (a workshop or an event), left out: {title}")
                continue
            if FRONT.search(title):
                left.append(f"# front matter, not a paper: {title}")
                continue
            if not people:
                left.append(f"# no authors, left out: {title}")
                continue
            tk = title_key(title)
            if tk in seen:
                left.append(f"# listed twice, kept once: {title}")
                continue
            seen.add(tk)
            line = f"{'' if kind == 'poster' else kind}{title} | {'; '.join(people)}"
            if kind == "poster":
                session = session or "Posters"
            groups.setdefault(session, []).append(line)
        if ws_left:
            left.append(f"# {ws_left} papers of the workshops held with SC12 (companion pages 1-1329) left out")
        for session, items in groups.items():
            if session is None:
                body += items
        for session, items in groups.items():
            if session is not None:
                body += [f"@session {session} |"] + items
        (PROGRAMS / f"{CONF}{year}.txt").write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
        n = sum(1 for l in body if not l.startswith("@session"))
        print(f"{CONF}{year}.txt: {n} items, {len(left)} left out")
    # dblp ids of every person in every programme file
    path = DATA / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    head = text.split(MARK)[0].rstrip() + "\n\n"
    old = {}
    for m in re.finditer(r"- \{id: (name:[a-z0-9-]+), dblp: \"([^\"]+)\"\}", text.split(MARK)[1] if MARK in text else ""):
        old[m.group(1)] = m.group(2)
    old.update(pid_of)
    used = set()
    for p in PROGRAMS.glob(f"{CONF}*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(name_key(m.group(1)))
    body = [f"  - {{id: {k}, dblp: \"{old[k]}\"}}" for k in sorted(used) if k in old]
    if "info:" not in head:
        head += "info:\n"
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"people.yaml: {len(body)} dblp ids")


if __name__ == "__main__":
    main()
