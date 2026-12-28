# Can we check every page with both text readers?

**Sepehr Mahmoudian · 27 December 2026.** This is a retrospective
portability check of the [240-page guide at 1b8faa3a](https://github.com/sepahead/pid-rs/blob/1b8faa3af089abda6bdfdc55502ba9afeda09a5c/output/pdf/mathematical-results-guide-current.pdf).
For the 245-page edition see [the later reading](web-and-print-2026-12-27.md).
See the [application review](../research/result-map/APPLICATIONS.md) for the next edition.
It gives no independent mathematical or empirical evidence.

## Bound before changing the reader

The PDF digest must remain
`8ae27fe3d545ed862f1c568e8b91396f60a7d1766b02918fa6db85fb1acb060b`.
Read 240 pages with `pdftotext -layout`. Split at form feeds. Replace
runs of whitespace within a page by a single space. On the first pass
Poppler 26.06.0 on macOS and 24.02.0 on Ubuntu 24.04 agreed on 237 pages.
The Ubuntu check used arm64 package `24.02.0-1ubuntu9.11` in container
image `ubuntu@sha256:541f4bc68ba6724c7bbf055e3f8e9fd1be134f690a5521a22e7904249ed82f09`.
This is a local check. A hosted run may have a different architecture
and package revision.

The three different pages were inspected at 116 dots per inch before
changing the reader. The printed labels and mathematics were unchanged.

* Page 46 puts the value 0.04494 in the light and motion panel on the
  left. The other panel reports 0.222 and 5,738. The readers append
  the first value before or after the second panel's last row.
* Page 118 uses a bar over the observed frequency for a message, both in
  the definition and in the entropy formula. The two versions place the
  bar in different positions in the text stream.
* Page 170 sums over indices outside the lower set. The negation stroke,
  order relation and subscript occur in different orders in the stream.

Reject dropping the affected pages, accepting one short phrase per page,
sorting tokens, ignoring operators, trusting only the page count, trusting
only a digest, changing the mathematical notation, choosing the preferred
operating system, mixing variants within a page or accepting any output
from a named tool. Keep the existing phrases where applicable and compare
each full page to its exact recorded reading. Permit one specific second
ordering on each of the three pages only. Keep the PDF digest, metadata,
font, reference, destination and source checks. The check must reject a
changed last digit, a missing bar, the wrong relation, a partial change
and added text. Test the actual 240 pages from each reader and each
rejection in both Python modes. Revisit only on examination of a new
rendering and the actual text of a new reader.

## Result

The [reader](../../scripts/build-current-mathematical-results-guide.py)
compares whole documents. Only two complete readings are permitted.
The profile tests the earlier surviving phrases on both. The first
control for added text stopped at a setup error. The date appears twice
on page 1. We changed its selector to `for December 2026` so that the
control modifies one location. The reader then checked both observed
documents in ordinary and optimized CPython 3.15.0. All the navigation
checks also ran on each reading. All sixteen changes failed at the text
comparison. These include the wrong win count on page 137, a change to
only one of the two barred expressions on page 118 and mixing pages
from the two readings. The result gives no evidence that other reader
versions agree.

The source has 506 links and images with 321 distinct destinations.
The earlier check expected 505 and stopped after a second reference
to the imaging review. We compared all 506 destinations in order
with the list obtained by traversing the Pandoc JSON document. The
additional reference occurs on page 137. The set of destinations is
unchanged. A previous pattern ended the DOI with parentheses at the
first closing parenthesis. The revised check balances the parentheses
and rejects six malformed cases. Check the [reviewed edition](../formal/latex/mathematical-results-guide-current/edition.json)
and verify the [printing procedure](../../scripts/README.md#reader-guide)
before changing this contract.
