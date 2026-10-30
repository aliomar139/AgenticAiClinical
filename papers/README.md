# Paper library

For the current screening recommendations, open the [PRISMA paper groups](PRISMA/README.md): 87 provisional keeps, 25 recommended exclusions and four unclear reports. Each report has PDF and Markdown shortcuts; its original source files remain in the library.

Choose a group below to find a source paper. Each group separates PDFs from Markdown text.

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

Reviews help us choose features. Research papers help us test how well those features describe each study. A paper's current folder does not decide its final PRISMA inclusion or exclusion.

Git shares the selected review and clinical-example PDF/text pairs, plus the candidate and context texts already shared. Other review PDFs, excluded review texts, other-candidate PDFs/HTML and reference downloads stay local. The folder guides and [library list](library_manifest.json) describe the full local collection.

See [project progress](../README.md), [feature definitions](../research/feature_definitions.md), [review collection](../research/review_selection.md) and [initial feature test results](../research/feature_test_results.md).
