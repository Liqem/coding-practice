"""Create a new problem file from the template."""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "templates" / "problem_template.py"
ALGORITHMS = ROOT / "algorithms"


def build_parser():
    parser = argparse.ArgumentParser(
        description=(
            "Copy templates/problem_template.py to "
            "algorithms/<folder>/p<number>_<name>.py with the number, name "
            "and link filled in."
        ),
        epilog="Example: python new_problem.py 217 contains-duplicate arrays_hashing",
    )
    parser.add_argument("number", type=int, help="problem number, e.g. 217")
    parser.add_argument("slug", help="problem slug, e.g. contains-duplicate")
    parser.add_argument("folder", help="topic folder under algorithms/, e.g. arrays_hashing")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    slug = args.slug.strip().lower()

    topic_dir = ALGORITHMS / args.folder
    if not topic_dir.is_dir():
        known = ", ".join(sorted(p.name for p in ALGORITHMS.iterdir() if p.is_dir()))
        print(f"Error: unknown folder '{args.folder}'. Choose one of: {known}")
        return 1

    target = topic_dir / f"p{args.number:04d}_{slug.replace('-', '_')}.py"
    if target.exists():
        print(f"Error: {target.relative_to(ROOT).as_posix()} already exists, not overwriting")
        return 1

    text = TEMPLATE.read_text(encoding="utf-8")
    text = (
        text.replace("{{NUMBER}}", str(args.number))
        .replace("{{NAME}}", slug.replace("-", " ").title())
        .replace("{{LINK}}", f"https://leetcode.com/problems/{slug}/")
    )
    target.write_text(text, encoding="utf-8", newline="\n")
    print(target.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
