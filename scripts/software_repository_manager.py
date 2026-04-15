import argparse
import json
import shutil
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlretrieve


CATALOG_PATH = Path(__file__).resolve().parents[1] / "data" / "catalog.json"


def load_catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def slugify(value):
    return (
        value.lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("/", "_")
    )


def find_software(slug):
    for item in load_catalog():
        if item["slug"] == slug:
            return item
    raise SystemExit(f"Software '{slug}' não encontrado em {CATALOG_PATH}")


def build_structure(root, software):
    category_dir = root / slugify(software["category"])
    software_dir = category_dir / slugify(software["name"])
    current_dir = software_dir / "Atual"
    archive_dir = software_dir / "Versoes_Anteriores"
    docs_dir = software_dir / "Documentacao"
    staging_dir = software_dir / "Staging"
    metadata_dir = software_dir / "Metadata"

    for directory in [current_dir, archive_dir, docs_dir, staging_dir, metadata_dir]:
        directory.mkdir(parents=True, exist_ok=True)

    return {
        "software_dir": software_dir,
        "current_dir": current_dir,
        "archive_dir": archive_dir,
        "docs_dir": docs_dir,
        "staging_dir": staging_dir,
        "metadata_dir": metadata_dir,
    }


def write_readme(paths, software):
    readme_path = paths["software_dir"] / "README.md"
    readme_content = f"""# {software['name']}

## Descrição
{software['purpose']}

## Categoria
{software['category']}

## Versão homologada
{software['homologated_version']}

## Owner
{software['owner']} ({software['owner_area']})

## Fonte oficial
{software.get('official_site') or 'Distribuição controlada internamente'}

## Download de referência
{software.get('download_url') or 'Realizado a partir de fonte controlada'}

## Estrutura da pasta
- Atual: instalador homologado vigente
- Versoes_Anteriores: cópias arquivadas antes de novas promoções
- Documentacao: material complementar e evidências
- Staging: área temporária para validação de nova versão
- Metadata: arquivos de apoio e inventário
"""
    readme_path.write_text(readme_content, encoding="utf-8")
    return readme_path


def archive_current(paths):
    current_files = [path for path in paths["current_dir"].iterdir() if path.is_file()]
    if not current_files:
        return None

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archive_target = paths["archive_dir"] / timestamp
    archive_target.mkdir(parents=True, exist_ok=True)

    for file_path in current_files:
        shutil.move(str(file_path), str(archive_target / file_path.name))

    return archive_target


def infer_filename(download_url, software):
    parsed = urlparse(download_url)
    filename = Path(parsed.path).name
    return filename or software["installer_filename"]


def download_latest(paths, software, source_url):
    download_url = source_url or software.get("download_url")
    if not download_url:
        raise SystemExit(
            "Este software não possui URL automática cadastrada. "
            "Informe --source-url para baixar manualmente."
        )

    archive_target = archive_current(paths)
    filename = infer_filename(download_url, software)
    destination = paths["current_dir"] / filename
    urlretrieve(download_url, destination)
    return destination, archive_target


def print_plan(paths, software):
    print(f"Software: {software['name']}")
    print(f"Categoria: {software['category']}")
    print(f"Versão homologada: {software['homologated_version']}")
    print(f"Site do desenvolvedor: {software.get('official_site') or 'Fonte controlada internamente'}")
    print(f"Download de referência: {software.get('download_url') or 'Manual'}")
    print(f"Pasta atual: {paths['current_dir']}")
    print(f"Pasta de arquivo: {paths['archive_dir']}")
    print(f"Pasta de documentação: {paths['docs_dir']}")


def main():
    parser = argparse.ArgumentParser(
        description="Organiza a estrutura física de softwares e prepara atualização com arquivamento."
    )
    parser.add_argument("slug", help="Slug do software cadastrado no catálogo.")
    parser.add_argument(
        "--root",
        type=Path,
        required=True,
        help="Raiz da biblioteca de programas.",
    )
    parser.add_argument(
        "--action",
        choices=("plan", "prepare", "download"),
        default="plan",
        help="Ação a executar.",
    )
    parser.add_argument(
        "--source-url",
        help="URL manual para download da nova versão.",
    )
    args = parser.parse_args()

    software = find_software(args.slug)
    paths = build_structure(args.root, software)

    if args.action == "prepare":
        readme_path = write_readme(paths, software)
        print_plan(paths, software)
        print(f"README técnico criado em: {readme_path}")
        return

    if args.action == "download":
        write_readme(paths, software)
        destination, archive_target = download_latest(paths, software, args.source_url)
        print_plan(paths, software)
        if archive_target:
            print(f"Versão anterior arquivada em: {archive_target}")
        print(f"Nova versão baixada em: {destination}")
        return

    print_plan(paths, software)


if __name__ == "__main__":
    main()
