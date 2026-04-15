"""
scan_repo.py — Inventário automático de pastas de instaladores

Uso:
    python scripts/scan_repo.py --path "C:\\Programas" --output data/inventario.csv
    python scripts/scan_repo.py --path "\\\\servidor\\Programas" --output data/inventario.csv
"""

import os
import csv
import json
import argparse
import hashlib
from datetime import datetime
from pathlib import Path

EXTENSIONS_INSTALADORES = {'.exe', '.msi', '.zip', '.rar', '.7z', '.pkg', '.dmg', '.deb', '.rpm'}
EXTENSIONS_CONFIG = {'.ini', '.cfg', '.conf', '.xml', '.json', '.yaml', '.yml'}
EXTENSIONS_DOC = {'.pdf', '.docx', '.txt', '.md', '.html'}


def formatar_tamanho(bytes_size):
    if bytes_size < 1024:
        return f"{bytes_size} B"
    elif bytes_size < 1024 ** 2:
        return f"{bytes_size / 1024:.1f} KB"
    elif bytes_size < 1024 ** 3:
        return f"{bytes_size / 1024 ** 2:.1f} MB"
    else:
        return f"{bytes_size / 1024 ** 3:.1f} GB"


def extrair_versao_do_nome(nome):
    import re
    padrao = r'[_\-\s]v?(\d+[\.\d]+)'
    match = re.search(padrao, nome, re.IGNORECASE)
    return match.group(1) if match else ''


def identificar_categoria(caminho):
    caminho_lower = caminho.lower()
    if 'campo' in caminho_lower:
        return 'campo'
    elif 'dev' in caminho_lower or 'dados' in caminho_lower or 'data' in caminho_lower:
        return 'dados'
    elif 'acesso' in caminho_lower or 'remoto' in caminho_lower:
        return 'acesso'
    elif 'driver' in caminho_lower:
        return 'drivers'
    elif 'arquiv' in caminho_lower or 'obsol' in caminho_lower or 'old' in caminho_lower:
        return 'obsoleto'
    else:
        return 'gerais'


def calcular_md5(filepath, max_bytes=8192):
    try:
        h = hashlib.md5()
        with open(filepath, 'rb') as f:
            h.update(f.read(max_bytes))
        return h.hexdigest()
    except Exception:
        return ''


def escanear(root_path):
    root = Path(root_path)
    if not root.exists():
        print(f"[ERRO] Caminho não encontrado: {root_path}")
        return []

    resultado = []
    print(f"\n[SCAN] Iniciando varredura em: {root_path}")
    print(f"[SCAN] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith('.')]
        dir_rel = os.path.relpath(dirpath, root)
        categoria = identificar_categoria(dir_rel)
        partes = Path(dir_rel).parts
        software_pasta = partes[0] if partes else os.path.basename(dirpath)

        for filename in filenames:
            ext = Path(filename).suffix.lower()
            if ext not in EXTENSIONS_INSTALADORES:
                continue

            filepath = os.path.join(dirpath, filename)
            try:
                stat = os.stat(filepath)
                tamanho = stat.st_size
                data_mod = datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d')
            except Exception:
                tamanho = 0
                data_mod = ''

            versao = extrair_versao_do_nome(filename)
            md5 = calcular_md5(filepath) if tamanho < 500 * 1024 * 1024 else ''

            item = {
                'software': software_pasta,
                'arquivo': filename,
                'extensao': ext,
                'categoria': categoria,
                'caminho_relativo': os.path.join(dir_rel, filename),
                'caminho_completo': filepath,
                'tamanho': formatar_tamanho(tamanho),
                'tamanho_bytes': tamanho,
                'data_modificacao': data_mod,
                'versao_detectada': versao,
                'md5_parcial': md5,
                'tem_documentacao': '',
                'status_sugerido': 'obsoleto' if categoria == 'obsoleto' else 'a_validar',
                'observacoes': ''
            }
            resultado.append(item)
            print(f"  [+] {dir_rel} / {filename} ({formatar_tamanho(tamanho)})")

    print(f"\n[SCAN] Total encontrado: {len(resultado)} instalador(es)\n")
    return resultado


def exportar_csv(dados, output_path):
    if not dados:
        print("[AVISO] Nenhum item para exportar.")
        return

    campos = list(dados[0].keys())
    with open(output_path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=campos, delimiter=';')
        writer.writeheader()
        writer.writerows(dados)
    print(f"[OK] CSV exportado: {output_path}")


def exportar_json(dados, output_path):
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    print(f"[OK] JSON exportado: {output_path}")


def gerar_relatorio(dados):
    if not dados:
        return

    total = len(dados)
    por_categoria = {}
    por_ext = {}
    tamanho_total = 0

    for item in dados:
        cat = item['categoria']
        ext = item['extensao']
        por_categoria[cat] = por_categoria.get(cat, 0) + 1
        por_ext[ext] = por_ext.get(ext, 0) + 1
        tamanho_total += item.get('tamanho_bytes', 0)

    print("=" * 50)
    print("RELATÓRIO DE INVENTÁRIO")
    print("=" * 50)
    print(f"Total de instaladores : {total}")
    print(f"Tamanho total         : {formatar_tamanho(tamanho_total)}")
    print()
    print("Por categoria:")
    for cat, qtd in sorted(por_categoria.items(), key=lambda x: -x[1]):
        print(f"  {cat:<20} {qtd}")
    print()
    print("Por extensão:")
    for ext, qtd in sorted(por_ext.items(), key=lambda x: -x[1]):
        print(f"  {ext:<10} {qtd}")
    print("=" * 50)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Inventário de instaladores de softwares')
    parser.add_argument('--path', required=True, help='Caminho raiz da pasta de programas')
    parser.add_argument('--output', default='data/inventario.csv', help='Arquivo de saída CSV')
    parser.add_argument('--json', default='', help='Arquivo de saída JSON (opcional)')
    args = parser.parse_args()

    dados = escanear(args.path)
    gerar_relatorio(dados)
    exportar_csv(dados, args.output)
    if args.json:
        exportar_json(dados, args.json)
