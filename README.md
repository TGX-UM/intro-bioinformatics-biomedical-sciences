# Introduction to Bioinformatics for Biomedical Sciences

An open, CC BY 4.0 e-book that brings together the bioinformatics computer practicals of the
Biomedical Sciences bachelor at Maastricht University. Every practical runs in a web browser; no
installation or programming is needed.

Read it online: https://tgx-um.github.io/intro-bioinformatics-biomedical-sciences/

| Module | Course | Status |
|---|---|---|
| 1. Sequence alignment and BLAST | BBS1001 | Available |
| 2. Biological databases | BBS2002 | Available |
| 3. Cell signalling | BBS2042 | Planned |

## Building the book

The book is built with [TeachBooks](https://teachbooks.io) (Jupyter Book v1), the same setup
Maastricht University Press uses for its open textbooks. Every push to `main` is built and
published to GitHub Pages by `.github/workflows/call-deploy-book.yml`.

To build locally:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
teachbooks build book          # output in book/_build/html/index.html
```

## Adding a module

1. Create a folder under `book/` named after the module, with an `index.md` (course, time, what
   you will learn, background reading) and one page per assignment or case.
2. Put each question in an `exercise` block and its answer in a `solution` block with
   `:class: dropdown` (see `book/blast/` for examples). Note at the top of each page the date the
   answers were checked against the live resources.
3. Add the module as a new part in `book/_toc.yml` and to the module table in `book/intro.md`.
4. List every third-party figure or screenshot, with its licence, in `THIRD-PARTY.md`.
5. Tag and annotate the pages (next section).

## Annotating a page

**Tags** help readers move between pages that use the same database, tool or topic. Put them
right under the page title (on a practical page, inside its Materials box):

````markdown
```{tags} UniProt, dbSNP, genetic variants
```
````

Each tag gets its own page under "All tags". Use the names of databases and tools as the
databases spell them (`NCBI Gene`, `dbSNP`, `WikiPathways`), and reuse the existing topics
(`sequence alignment`, `homology`, `genes`, `genetic variants`, `human disease`, `proteins`,
`pathways`, `small molecules`, `identifiers`). A new topic also goes in `tags_badge_colors` in
`book/_config.yml`, so that it shows grey like the others.

**Materials box.** Each practical page opens with a `Materials` tip listing what goes with it:
lecture recording, background reading, reference-guide pages, data files, tools.

**Bioschemas metadata** makes the book findable in [TeSS](https://tess.elixir-europe.org),
[Taxila.nl](https://taxila.nl) and search engines. Give module pages, practicals, BLAST cases
and the two reference sections a `bioschemas:` block in their front matter; single assignment
pages do not need one. `book/_ext/bioschemas_jsonld.py` turns the block into JSON-LD
(Bioschemas TrainingMaterial 1.0) and lists the keys it understands. Example:

```yaml
---
bioschemas:
  description: "One or two sentences on what the page teaches and how."
  keywords: [UniProt, proteins]
  about: [topic_0078]            # EDAM topics: https://edamontology.github.io/edam-browser/
  teaches:
    - Describe a protein's function, location and structure in UniProt
  timeRequired: PT30M            # ISO 8601 duration
  learningResourceType: [exercise]
  isPartOf: databases/index      # page names, without .md
---
```

Authors default to the four editors; set `authors:` (keys of `bioschemas_people` in
`book/_config.yml`) for chapters written by others. Check a deployed page with the Bioschemas testing tool linked in the footer of
[TeSS](https://tess.elixir-europe.org). The build
also writes `sitemap.xml`, which TeSS uses to find the pages.

## Licence

Text and exercises: [CC BY 4.0](LICENSE). Third-party content keeps its own terms; see
[THIRD-PARTY.md](THIRD-PARTY.md).

Developed with an OpenUP grant from Maastricht University (2026–2027).
