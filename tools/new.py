"""Open a new project from a template and add it to the appropriate index."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKS = {"replication": "replications", "study": "studies"}
MARKER = "\n\n<!-- end:index -->"


def create(root: Path, kind: str, slug: str, title: str, data: bool = False) -> Path:
    """Create only a new project. Do not replace existing notes."""
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 90:
        raise ValueError("Use up to 90 lowercase letters, digits and separating hyphens.")
    if re.fullmatch(r"con|prn|aux|nul|com[0-9]|lpt[0-9]", slug):
        raise ValueError("Choose a portable folder name.")
    title = title.strip()
    if not title or not title.isprintable():
        raise ValueError("Supply a single line of text for the title.")
    safe_title = re.sub(r"([\\|\[\]<>`*_])", r"\\\1", title)
    folder = root / TRACKS[kind]
    project = folder / slug
    index = folder / "README.md"
    original = index.read_text(encoding="utf-8")
    if original.count(MARKER) != 1:
        raise ValueError("The collection index needs exactly one end:index marker.")
    if project.exists() or f"]({slug}/README.md)" in original:
        raise FileExistsError(f"Project or index entry already exists for {slug}.")
    row = f"\n| [{safe_title}]({slug}/README.md) | Design | Pending |"
    updated = original.replace(MARKER, row + MARKER)
    files = {"README.md": kind}
    if data:
        files["DATA.md"] = "data"
    docs = {name: (root / "templates" / f"{template}.md").read_text(encoding="utf-8")
            .replace("{{title}}", safe_title) for name, template in files.items()}
    project.mkdir()
    for name, contents in docs.items():
        (project / name).write_text(contents, encoding="utf-8", newline="\n")
    index.write_text(updated, encoding="utf-8", newline="\n")
    return project


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=TRACKS)
    parser.add_argument("slug", help="Short folder name in lower-case with hyphens")
    parser.add_argument("title", help="Project title in quotes")
    parser.add_argument("--data", action="store_true", help="Include a data record")
    args = parser.parse_args()
    try:
        path = create(ROOT, args.kind, args.slug, args.title, args.data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print("Created", path.relative_to(ROOT).as_posix(), "and updated the collection index.")


if __name__ == "__main__":
    main()
