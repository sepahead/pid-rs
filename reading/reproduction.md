# Reproduce the web chapters, captions and large figures

Each study states what its data mean. A figure is one view of a calculation.
Making the same image again checks rendering. To verify the science, start with
the study linked below the figure. Follow its source revision, observation
units, data checks, computation and adverse examples. The [reading index](../READING_INDEX.md)
pairs each report with its scientific input. [All pictures](figures.md)

## Read or print

The [results](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) and
[foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) use short web chapters.
Each guide has **one** scientific text. Its input has repository-root links.
The web reader rebases each relative link and protects mathematical notation
from Markdown punctuation. A page number in the results always means the
physical page of the print edition.

- [Results input](../audit/formal/latex/mathematical-results-guide-current/print.md.in) and [printed results](../output/pdf/mathematical-results-guide-current.pdf).
- [Foundations input](../audit/formal/latex/mathematical-foundations/print.md.in) and [printed foundations](../output/pdf/mathematical-foundations-reader.pdf).
- [September input](../MATHEMATICAL_RESULTS_GUIDE_2026_09.md.in) and [September printing](../output/pdf/mathematical-results-guide.pdf). Preserve the earlier checks for this exact input.
- [November input](../MATHEMATICAL_FOUNDATIONS_2026_11.md.in). The [earlier print](https://github.com/sepahead/pid-rs/blob/1b8faa3af089abda6bdfdc55502ba9afeda09a5c/output/pdf/mathematical-foundations-reader.pdf) predates the corrections. [What changed](../MATHEMATICAL_RESULTS_GUIDE.md)

## Check a checkout

Record the output of `git rev-parse HEAD`. Use a clean checkout of that commit.
The following commands require Python 3.11 or later. They read the installed files.
They do not contact GitHub. Both modes must reject the same invalid examples.

```sh
python3 -IBS scripts/reader_pages.py --check
python3 -OIBS scripts/reader_pages.py --check
```

[Figure descriptions](figures.json) pair each drawing with one large image
and a study. [Image identities](rendered.tsv) list the image name, height in
pixels, file size in bytes and the SHA-256 digests of the source and image, in
that order. [Figure locations](locations.json) give the expected order in
each article. The entries marked `archive` refer to earlier evidence. Those
marked `print` are inputs whose exact wording or bytes belong to a separate
publication record. The [figure collection](figures.md) gives these drawings
a caption and a zoom link without changing the historical files.

The reader checks source and image identity, dimensions, opaque colour
channels, file structure, captions and button destinations. A button under
a figure opens the large image **on main**. For an exact older revision use
the local preview or its path in that revision, since main can change.
Browser zoom enlarges the picture. The gallery and large views have a
fixed light background. The root reader guide also offers a separate dark
vector drawing for each of its eight illustrations. Its button opens the
same light large view in both themes. Reproduce the dark drawings with
`python3 -IBS scripts/render-dark-readme-figures.py`. Repeat with
`--check` to compare all eight byte for byte.

## Repeat the four opening calculations

For the command and controller examples, use the [command check](../audit/research/wrist-command/REPLAY.md)
and [control check](../audit/research/spiking-readout/REPLAY.md).
For the three additional drawings of the two simulations,
[read the switch experiment](../audit/research/wrist-command/REPLAY.md#repeat-the-two-world-comparison).
The instructions distinguish recomputing from saved records, drawing
from totals and running the simulators. The three switching diagrams
share the same 80 runs.

The [light and motion example](../audit/research/result-map/ROOM.md) is constructed.
From the repository root run

```sh
for opt in -IBS -OIBS; do
  python3 "$opt" audit/research/result-map/room.py || exit 1
  python3 "$opt" audit/research/result-map/articles.py || exit 1
done
```

The first command reads the four pairs of counts in the script. It
derives and compares the stored table and drawing. To produce both
in a new directory add `--out PATH` to that command. The only other
drawing code it loads is the [shared vector writer](../audit/research/symmetric-response/figures/draw.py).
The second command checks the order, text, pictures and links of the
four articles against pages 246–330 in the print input. It cannot
establish the truth of a claim repeated in all formats.

## Recreate the large images

The published width is 2,304 pixels. The render used Linux on Arm64, the
[base system and build steps](Dockerfile), the [exact installed package
versions](packages.tsv), and the [supplied fonts](../audit/formal/latex/source-coupling-compression/fonts).
The renderer selects fonts explicitly. It uses librsvg for vector drawings,
Poppler for print figures, and Pillow to check and encode opaque red, green
and blue samples in PNG format. Source images with transparent areas use
white under the artwork. Use an empty, writable directory outside the
checkout for the result. Run from the repository root in a POSIX shell.

```sh
set -eu
work="$(mktemp -d)"
docker build --platform linux/arm64 --iidfile "$work/image" - < reading/Dockerfile
image="$(cat "$work/image")"
docker run --network=none --rm "$image" dpkg-query -W > "$work/packages.tsv"
cmp reading/packages.tsv "$work/packages.tsv"
docker run --network=none --cpus=3 --memory=1300m --rm --read-only \
  --cap-drop=ALL --security-opt=no-new-privileges --tmpfs /tmp:rw,noexec,size=300m \
  -v "$PWD:/src:ro" -v "$work:/out:rw" "$image" \
  python3 -IB /src/scripts/render-reader-figures.py --out /out/png > "$work/rendered.tsv"
cmp reading/rendered.tsv "$work/rendered.tsv"
diff -qr assets/figures "$work/png"
```

The base image is fixed by digest. Package mirrors change. A later build
can select different packages or fail to find the recorded versions.
The package comparison detects this before rendering. Use the specified
versions from an archive in that case. No permanent mirror is promised.
The two final comparisons require the same image identities and bytes.

## Update an illustration or guide

1. Correct the data, definitions or generator first. Record the original
   observation and check every conclusion that depends on it. If the
   numbers did not change, verify that directly.
2. Update the source image, its study, the caption, the location list
   and the relevant print input. Keep historical evidence at its own revision.
3. Render into two fresh directories. Compare them before installing any
   output. Inspect each revised image, source and caption. Check label
   positions, units and the meaning of all error limits.
4. Copy the reviewed images and their tab-separated record to the paths
   above. Run `python3 -IBS scripts/reader_pages.py --write` to regenerate
   the chapters and gallery and insert any missing registered buttons.
   Repeat the two checks above. A mismatched button is an error.
5. Build the foundations with `python3 -IBS scripts/build-reader-foundations.py --output /path/to/new.pdf`.
   For both guides follow the [print and reader checks](../scripts/README.md#reader-guide).
   Check all pages, captions and links. Review any change in the printed
   page numbers before updating references.
6. Rebuild any report that uses the Markdown as an input. An added web
   link can change a PDF identifier even when every printed character
   stays the same. In particular run the checks for
   [numerical assurance](../scripts/check-numerical-assurance-pdf.sh)
   and the [placement guide](../scripts/check-pid-sensor-placement-and-galadriel-guide-pdf.sh)
   with `--exact`. Read the [failed check and its repair](../audit/evidence/web-and-print-2026-12-27.md#a-pdf-can-look-correct-after-its-source-changes).
   Run the publication checks on the staged files, then check the rendered
   GitHub pages after publication.
