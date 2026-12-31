"""Recount the compatibility and merge observations at their recorded revisions."""

from collections import Counter
import csv
from hashlib import sha256
import io
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "audit/evidence"
EARLIER = "verification-and-packages-2026-12-30.tsv"
CURRENT = "interface-and-merge-checks-2026-12-31.tsv"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def rows(filename, digest):
    data = (FOLDER / filename).read_bytes()
    require(sha256(data).hexdigest() == digest, f"changed register {filename}")
    table = csv.DictReader(io.StringIO(data.decode()), delimiter="\t", strict=True)
    names = table.fieldnames
    require(names and len(set(names)) == len(names), "missing or duplicate column")
    out = list(table)
    require(len(out) == 112 and all(None not in row and all(row.values()) for row in out),
            "incomplete register")
    return out


def inspect(first, later):
    refs = {}
    seen = set()
    jobs = set()
    confirmed = set()
    commits = set()
    touched = set()
    heads = set()
    steps = Counter()
    scans = Counter()
    for before, current in zip(first, later, strict=True):
        key = (before["run"], before["attempt"])
        require(key not in seen and current["package_job"] not in jobs, "duplicate attempt")
        seen.add(key)
        jobs.add(current["package_job"])
        require(all(before[k] == current[k] for k in ("run", "attempt", "sha", "history_scan")),
                "earlier job disagrees")
        commit = current["sha"]
        if commit not in refs:
            parents = subprocess.check_output(
                ["git", "rev-list", "--parents", commit], cwd=ROOT, timeout=30
            ).decode().splitlines()
            merges = {line.split()[0] for line in parents if len(line.split()) >= 3}
            workflow = subprocess.check_output(
                ["git", "show", commit + ":.github/workflows/ci.yml"], cwd=ROOT, timeout=30
            )
            for field in (b"cargo-semver-checks --locked --version 0.49.0",
                          b"--release-type major", b'--log-opts="--all"'):
                require(field in workflow, "review the historical workflow")
            refs[commit] = (len(merges), int(commit in merges))
        count, head = refs[commit]
        require((str(count), str(head)) == (current["merge_count"], current["merge_head"]),
                "wrong ancestry")
        success = current["history_scan"] == "success"
        scans[current["history_scan"]] += 1
        if success:
            commits.add(commit)
            if count:
                scans["merges"] += 1
                touched.add(commit)
            if head:
                scans["heads"] += 1
                heads.add(current["run"])
        require(current["tool_version"] == "0.49.0", "version")
        outcome = current["package_conclusion"], current["semver_step"], current["log_status"]
        steps[outcome] += 1
        observed = current["log_status"] == "observed"
        require((current["checks"], current["skipped"]) ==
                (("0", "253") if observed else ("-", "-")), "inferred or wrong count")
        if observed:
            confirmed.add(commit)

    require(steps == Counter({("success", "success", "observed"): 70,
                              ("success", "success", "unavailable"): 40,
                              ("cancelled", "skipped", "unavailable"): 1,
                              ("cancelled", "absent", "unavailable"): 1})
            and len(confirmed) == 57 and len(seen) == 112, "package outcomes")
    require(scans == Counter(success=110, failure=1, absent=1, merges=95, heads=10)
            and (len(commits), len(touched), len(heads)) == (97, 82, 5), "merge outcomes")


def main():
    before = rows(EARLIER, "d61006f51bd81ef69d6279fe01a8907920e762869a75c3d5188e282ba5425872")
    current = rows(CURRENT, "fa65172963c4e31e99c97b5d9dc73c9988107ee087a0131a27ab029f6dc8ca69")
    inspect(before, current)
    for position, field, value, reason in (
        (0, "package_job", current[1]["package_job"], "duplicate attempt"),
        (0, "history_scan", "success", "earlier job disagrees"),
        (0, "merge_count", "0", "wrong ancestry"),
        (0, "checks", "253", "inferred or wrong count"),
        (0, "tool_version", "0.48.0", "version"),
        (1, "checks", "0", "inferred or wrong count"),
    ):
        changed = [dict(r) for r in current]
        require(changed[position][field] != value, "inactive test")
        changed[position][field] = value
        try:
            inspect(before, changed)
        except ValueError as error:
            require(str(error) == reason, "unexpected diagnostic")
        else:
            raise ValueError("altered row accepted")
    print("112 attempts and six changes checked. The 70 available logs record zero rules.")
    print("95 of 110 successful Git scans had merges in their known ancestry.")


if __name__ == "__main__":
    main()
