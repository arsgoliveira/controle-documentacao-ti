import argparse
import csv
import json
import re
from pathlib import Path


INSTALLER_EXTENSIONS = {".exe", ".msi", ".zip", ".rar", ".dll"}
VERSION_PATTERN = re.compile(r"(\d+(?:\.\d+){1,3})")


def extract_version(name):
    match = VERSION_PATTERN.search(name)
    return match.group(1) if match else ""


def scan_repository(root):
    rows = []

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in INSTALLER_EXTENSIONS:
            continue

        relative_parts = path.relative_to(root).parts
        category = relative_parts[0] if len(relative_parts) > 1 else "Sem categoria"
        software = relative_parts[1] if len(relative_parts) > 2 else path.parent.name

        rows.append(
            {
                "category": category,
                "software_folder": software,
                "filename": path.name,
                "extension": path.suffix.lower(),
                "version_hint": extract_version(path.name),
                "size_mb": round(path.stat().st_size / (1024 * 1024), 2),
                "relative_path": str(path.relative_to(root)),
            }
        )

    return rows


def write_json(rows, output):
    output.write_text(json.dumps(rows, ensure_ascii=False, indent=4), encoding="utf-8")


def write_csv(rows, output):
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "category",
                "software_folder",
                "filename",
                "extension",
                "version_hint",
                "size_mb",
                "relative_path",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(
        description="Gera inventário de instaladores a partir de um repositório local."
    )
    parser.add_argument("root", type=Path, help="Raiz da biblioteca de programas.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("inventario_programas.json"),
        help="Arquivo de saída.",
    )
    parser.add_argument(
        "--format",
        choices=("json", "csv"),
        default="json",
        help="Formato do inventário.",
    )
    args = parser.parse_args()

    rows = scan_repository(args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    if args.format == "csv":
        write_csv(rows, args.output)
    else:
        write_json(rows, args.output)

    print(f"{len(rows)} arquivos inventariados em {args.output}")


if __name__ == "__main__":
    main()
