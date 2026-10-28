# Paper library

All current paper sources and local reference collections are grouped here. PDF and Markdown files are separated within each group.

```text
papers/
  reviews/
    selected/       pdf/  md/
    not_selected/   pdf/  md/
  non_reviews/
    clinical/       pdf/  md/
    other/          pdf/  md/  source/
  reference/
    professor/
    legacy/
    earlier_studies/
    duplicates/
    versions/
    imports/
```

| Group | Records | Meaning |
| --- | ---: | --- |
| [Selected reviews](reviews/selected/README.md) | 28 | 27 clinical-review candidates plus one historical non-LLM survey. |
| [Reviews not selected](reviews/not_selected/README.md) | 55 | Reference/context only; excluded review types do not contribute evidence. |
| [Clinical research examples](non_reviews/clinical/README.md) | 46 | Provisional examples used for feature testing; extraction is unfinished. |
| [Other candidates](non_reviews/other/README.md) | 20 | Other study types, methods and boundary cases; one HTML-only source. |

Clinical/other placement is not final PRISMA inclusion or exclusion. Reviews and original studies have different roles: reviews support feature selection; original studies test whether the questions can be filled consistently.

Git tracks selected review source pairs, the clinical-example source pairs, and the previously shared candidate/context Markdown texts. Non-selected review PDFs, excluded review texts, other-candidate PDFs/HTML and reference downloads remain local-only. Folder guides and [the machine-readable manifest](library_manifest.json) explain the complete local library.

See [project progress](../README.md), [feature definitions](../research/dimensions.md), [review collection](../research/review_collection.md) and [pilot results](../research/pilot_results.md).
