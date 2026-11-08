---
bioschemas:
  description: "An open curriculum of browser-based bioinformatics practicals for bachelor Biomedical Sciences students: sequence alignment and BLAST, biological databases, and pathways and cell signalling. No installation and no programming required."
  keywords: [bioinformatics, BLAST, sequence alignment, biological databases, Ensembl, NCBI Gene, UniProt, dbSNP, ClinVar, OMIM, WikiPathways, ChEBI, PubChem, pathways, undergraduate teaching, open educational resource]
  about: [topic_0091, topic_3344, topic_0080, topic_0199, topic_0078, topic_0602]
  learningResourceType: [e-book]
  hasPart: [blast/index, databases/index]
  extra:
    isBasedOn:
      "@type": LearningResource
      name: "Protein and DNA Sequence alignment: finding and comparing sequences"
      url: "https://github.com/BiGCAT-UM/BLAST-OER"
      license: "https://creativecommons.org/licenses/by/4.0/"
    contributor:
      - {"@type": Person, name: Chris Evelo, identifier: "https://orcid.org/0000-0002-5301-3142"}
      - {"@type": Person, name: Friederike Ehrhart, identifier: "https://orcid.org/0000-0002-7770-620X"}
    funder:
      "@type": Organization
      name: "Maastricht University Library, OpenUP programme"
---
(intro)=
# Introduction to Bioinformatics for Biomedical Sciences

Biomedical Sciences students at Maastricht University meet bioinformatics in a series of computer
practicals spread across several courses: running sequence searches, querying biological
databases, and exploring pathways and cell signalling. This book brings those practicals together
in one place, with a shared structure, so that you can see how they connect and come back to them
later.

Every practical runs in a web browser. You do not need to install software or write code.

## Modules

| Module | Course | Topic | Status |
|---|---|---|---|
| [1. Sequence alignment and BLAST](blast/index.md) | BBS1001 | Background chapters on sequence comparison and scoring; pairwise alignment, BLASTp, BLASTx and BLASTn on four real cases | Available |
| [2. Biological databases](databases/index.md) | BBS2002 | A reference guide to the databases; OMIM, WikiPathways, Ensembl, NCBI Gene, ChEBI, PubChem, UniProt, dbSNP and ClinVar on real genes and variants (IGF-1, APC, TP53, LMNA, APOE) | Available |
| 3. Cell signalling | BBS2042 | Pathways and cell signalling | Planned |

## How to use this book

Each module opens with what you will learn, how long it takes, and any background reading. The
exercises follow, one page per assignment or case. Under each question there is a collapsed
**Solution** block. Try the question first, then open the solution to check your answer.

Online databases change. Every answer was checked against the live resource on the date shown at
the top of the page, and your numbers may differ slightly if the database has been updated since.
If something no longer matches, please [open an issue](https://github.com/TGX-UM/intro-bioinformatics-biomedical-sciences/issues).

## Licence and reuse

The text and exercises are licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/):
you may reuse and adapt them, including in your own teaching, provided you credit the authors.
Screenshots and figures from third parties keep their own licence, which is stated in each
caption and listed in `THIRD-PARTY.md` in the
[source repository](https://github.com/TGX-UM/intro-bioinformatics-biomedical-sciences).

## Acknowledgement

This book is developed with an [OpenUP](https://library.maastrichtuniversity.nl/resources/open-educational-resources/)
grant from Maastricht University (2026–2027).
