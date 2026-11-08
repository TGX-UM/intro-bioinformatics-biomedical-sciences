---
bioschemas:
  description: "Practical on genes, pathways and compounds: follow IGF-1 through OMIM, WikiPathways and Ensembl, place it in the PI3K-Akt-mTOR pathway, look up compounds in ChEBI and PubChem, and study a growth gene of your choice in NCBI Gene."
  keywords: [IGF1, OMIM, WikiPathways, Ensembl, ChEBI, PubChem, NCBI Gene, pathways, compounds]
  about: [topic_0602, topic_0622, topic_2258]
  teaches:
    - Find which diseases a gene is linked to, and which variants cause them, in OMIM
    - Read a pathway diagram in WikiPathways and place a gene, protein or metabolite in its biological context
    - Look up a small molecule and its biological roles in ChEBI and PubChem
    - Describe a gene's location, transcripts, homologues and phenotypes in Ensembl and NCBI Gene
  timeRequired: PT3H
  learningResourceType: [exercise]
  isPartOf: databases/index
  hasPart: [databases/genes-pathways/a1-omim, databases/genes-pathways/a2-wikipathways, databases/genes-pathways/a3-ensembl, databases/genes-pathways/a4-pi3k-pathway, databases/genes-pathways/a5-compound, databases/genes-pathways/a6-ncbi-gene, databases/genes-pathways/extra-cert1]
---
(db-p1)=
# Practical 1: Genes, pathways and compounds

*Total time: about 3 hours.*

:::{admonition} Materials
:class: tip
- **Introductory lecture:** below (recording to follow).
- **Videos and readings:** three introductions, listed under *Before you start*.
- **Reference guide:** [OMIM](../guide/omim.md), [WikiPathways](../guide/wikipathways.md),
  [Ensembl](../guide/ensembl.md), [ChEBI](../guide/chebi.md), [PubChem](../guide/pubchem.md),
  [NCBI Gene](../guide/ncbi-gene.md).

```{tags} OMIM, WikiPathways, Ensembl, ChEBI, PubChem, NCBI Gene, genes, pathways, small molecules
```
:::

Growth is regulated by many molecular interactions, and Insulin-like Growth Factor 1 (IGF-1)
plays a central role in development, growth and muscle and bone biology. In this practical you
follow IGF-1 through a disease database (OMIM), a pathway database (WikiPathways) and a genomic
database (Ensembl). Then you place it in a second pathway, look up compounds in two chemical
databases (ChEBI and PubChem), and study a growth-related gene of your choice in NCBI Gene.

## Introductory lecture

:::{note}
A short recording of the introductory lecture will be added here.
:::

<!-- Lecture recording: replace the note above with the embed, for example
:::{iframe} https://www.youtube.com/embed/<video-id>
:width: 100%
Introductory lecture: genes, pathways and compounds.
:::
-->

## Before you start

Watch or read these introductions. Not every database in this practical has one, and not
everything they show is used in the assignments.

1. NCBI: <https://www.youtube.com/watch?v=paeAAGzckYQ> (7:28)
2. Ensembl: work through the Ensembl section of EMBL-EBI's *Introductory bioinformatics*
   pathway, <https://www.ebi.ac.uk/training/online/courses/introductory-bioinformatics-pathway/>.
   This replaces the old Ensembl video, which shows the website as it was before the 2026
   rebuild.
3. A short overview of the types of biological database and why they matter: EMBL-EBI's
   *Bioinformatics for the terrified*,
   <https://www.ebi.ac.uk/training/online/courses/bioinformatics-terrified/>.

Keep the [Reference guide](../guide/index.md) open while you work.

## Assignments

| Assignment | Topic | Databases | Time |
|---|---|---|---|
| [1](a1-omim.md) | Genetic variants in the IGF1 gene | OMIM | 30 min |
| [2](a2-wikipathways.md) | IGF-1 in the pubertal growth spurt | WikiPathways | 30 min |
| [3](a3-ensembl.md) | The IGF1 gene: location, transcripts, homologues | Ensembl | 30 min |
| [4](a4-pi3k-pathway.md) | IGF-1 in the PI3K-Akt-mTOR pathway | WikiPathways, ChEBI, PubChem | 20 min |
| [5](a5-compound.md) | A compound of your choice | WikiPathways, ChEBI, PubChem | 15 min |
| [6](a6-ncbi-gene.md) | A growth gene of your choice | NCBI Gene | 30 min |
| [Additional practice](extra-cert1.md) | Sphingolipid metabolism and CERT1 | WikiPathways, OMIM, Ensembl, NCBI Gene | |

(db-p1-versions)=
## Versions

Assignments 5 and 6 come in **three versions**. Choose one version and work through it. If you
have time left, or later to practise, do one of the other versions as well. At the end, compare
your results with someone who chose a different version, or with a second version of your own.

| | **Version A** | **Version B** | **Version C** |
|---|---|---|---|
| **Theme** | Hormones, growth and sexual development | Cardiac and skeletal muscle | Bone growth |
| **Compound (assignment 5)** | Estrogens, in [WP4194](https://www.wikipathways.org/pathways/WP4194.html) Hormonal control of pubertal growth spurt | Creatine, in [WP5190](https://www.wikipathways.org/pathways/WP5190.html) Creatine pathway | Calcitriol, in [WP1531](https://www.wikipathways.org/pathways/WP1531.html) Vitamin D metabolism |
| **Gene (assignment 6)** | IGF1, <https://www.ncbi.nlm.nih.gov/gene/3479> | MSTN, <https://www.ncbi.nlm.nih.gov/gene/2660> | FGFR3, <https://www.ncbi.nlm.nih.gov/gene/2261> |
