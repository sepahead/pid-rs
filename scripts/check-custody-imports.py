"""Check both lazy-import syntax changes separately from the historical custody suite."""

import ast
from pathlib import Path
import runpy
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def main():
    require(sys.version_info >= (3, 15), "these syntax tests require Python 3.15 or later")
    suite = Path(__file__).with_name("check-lean-toolchain-custody-self-test.py")
    checks = runpy.run_path(str(suite))
    source = checks["CHECKER_SOURCE"]
    validate = checks["validate_production_qualify_executable_wiring"]
    project = checks["version_independent_ast_projection"]
    failure = checks["SelfTestError"]
    require(validate(source)["accepted"] is True, "original import check failed")
    count = 0
    for statement, kind in ((b"import argparse", ast.Import), (b"from pathlib import Path", ast.ImportFrom)):
        plain = b"\n" + statement + b"\n"
        change = b"\nlazy " + statement + b"\n"
        require(source.count(plain) == 1 and change not in source, "missing or repeated import")
        ordinary = ast.parse(plain).body[0]
        lazy = ast.parse(change).body[0]
        require(type(ordinary) is kind and type(lazy) is kind, "unexpected import")
        require(ordinary.is_lazy == 0 and lazy.is_lazy == 1, "wrong import flags")
        require(project(ordinary) != project(lazy), "lost lazy modifier")
        changed = source.replace(plain, change)
        require(changed != source and changed.count(change) == 1, "missing change")
        try:
            validate(changed)
        except failure as error:
            require(str(error) == "production checker normalized module AST closure drifted",
                    f"unrelated failure for {statement!r} ({error})")
            count += 1
        else:
            raise ValueError("lazy import passed as an ordinary import")
        for value in (False, 0.0, None, [], 2):
            ordinary.is_lazy = value
            try:
                project(ordinary)
            except failure as error:
                require(str(error) == "invalid import syntax flag", "unrelated flag failure")
                count += 1
            else:
                raise ValueError("invalid flag accepted")
    require(count == 12, "incomplete import tests")
    print("Ordinary imports passed. Rejected two lazy imports and ten invalid flags.")


if __name__ == "__main__":
    main()
