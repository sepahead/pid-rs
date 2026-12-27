"""Compare the publication readers on an authenticated project archive only."""
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import sys


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def observe(root, roster, version, destination):
    import pypdf
    from pypdf.generic import IndirectObject, NullObject, TextStringObject

    require(pypdf.__version__ == version, "wrong reader")
    require(version in ("7.4.2", "6.21.4"), "reader")
    require({p.relative_to(root).as_posix() for p in root.rglob("*.pdf")} == set(roster), "archive roster")

    def atom(obj):
        if isinstance(obj, IndirectObject):
            return ["ref", obj.idnum, obj.generation]
        if obj is None or isinstance(obj, NullObject):
            return None
        if isinstance(obj, list):
            return [atom(item) for item in obj]
        if isinstance(obj, dict):
            return [[str(k), atom(v)] for k, v in obj.items()]
        if isinstance(obj, bytes):
            return ["bytes", obj.hex()]
        if isinstance(obj, TextStringObject):
            return ["str", str(obj)]
        return [type(obj).__name__, str(obj)]

    def ids(obj):
        return [bytes(v.original_bytes if isinstance(v, TextStringObject) else v).hex() for v in obj]

    output = {}
    for i, (name, (digest, expected_pages)) in enumerate(sorted(roster.items()), 1):
        content = (root / name).read_bytes()
        require(sha(content) == digest, name)
        reader = pypdf.PdfReader(io.BytesIO(content), strict=True)
        require(len(reader.pages) == expected_pages > 0, "page count " + name)
        record = {"sha256": digest, "ids": ids(reader.trailer.get("/ID", [])),
                  "meta": atom(reader.metadata), "pages": []}
        output[name] = record
        for page in reader.pages:
            annotations = []
            for item in page.get("/Annots", []):
                annotation = item.get_object()
                annotations.append([atom(annotation.get(key)) for key in
                                    ("/Subtype", "/Rect", "/Dest", "/A")] +
                                   [atom(annotation["/A"]) if "/A" in annotation else None])
            record["pages"].append({
                "boxes": [atom(box) for box in (page.mediabox, page.cropbox, page.trimbox, page.bleedbox, page.artbox)],
                "rotation": page.rotation, "annotations": annotations, "text": page.extract_text(),
            })

        def outline(seq, level):
            for dest in seq:
                if isinstance(dest, list):
                    yield from outline(dest, level+1)
                else:
                    yield [level, dest.title, reader.get_destination_page_number(dest), atom(dest.dest_array)]

        record["destinations"] = [[key, reader.get_destination_page_number(dest), atom(dest.dest_array)]
                                  for key, dest in reader.named_destinations.items()]
        record["outline"] = list(outline(reader.outline, 0))
        print(version, i, name, len(record["pages"]), flush=True)
        reader.close()
    require(len(output) == len(roster) > 0, "empty reader output")
    with destination.open("x", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=True, indent=1)
        file.write("\n")


def compare(a, b, roster):
    require(set(a) == set(b) == set(roster) and roster, "incomplete inputs")
    count = Counter()
    for path in a:
        x, y = a[path], b[path]
        for r in (x, y):
            require(r["sha256"] == roster[path][0] and len(r["pages"]) == roster[path][1], "subject")
        count["files"] += 1
        for key in ("ids", "meta", "destinations", "outline"):
            if x[key] != y[key]:
                count["changed_" + key] += 1
                print(path, key)
            count[key] += len(x[key] or [])
        for i, (p, q) in enumerate(zip(x["pages"], y["pages"], strict=True), 1):
            count["pages"] += 1
            count["annotations"] += len(p["annotations"])
            for key in ("boxes", "rotation", "annotations"):
                if p[key] != q[key]:
                    count["changed_" + key] += 1
                    print(path, i, key)
            s, t = p["text"], q["text"]
            case = "identical" if s == t else ("same_words" if s.split() == t.split()
                    else ("spacing" if "".join(s.split()) == "".join(t.split()) else "characters"))
            if case != "identical":
                print(path, i, case)
            count[case] += 1
    print(json.dumps(count, sort_keys=True))
    require(count["pages"] == sum(record[1] for record in roster.values()), "total")
    require(count["characters"] == 0 and not any(k.startswith("changed_") for k in count), "differences")


def read(path):
    return json.loads(Path(path).read_bytes())


if __name__ == "__main__":
    task, roster_path, *args = sys.argv[1:]
    require(sha(Path(roster_path).read_bytes()) == "d511444206a5688c595ec27e4bf64b9113aa77778be5b57d0a66a882599bf720", "expected archive")
    rows = read(roster_path)
    if task == "read":
        folder, reader_version, out = args
        observe(Path(folder), rows, reader_version, Path(out))
    elif task == "compare":
        old, new = args
        compare(read(old), read(new), rows)
    else:
        raise ValueError("use read or compare")
