"""
check_updates.py — Verificação de atualizações disponíveis para softwares cadastrados

Uso:
    python scripts/check_updates.py
    python scripts/check_updates.py --id 2
"""

import json
import argparse
import requests
from datetime import datetime
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / 'data' / 'softwares.json'


def load_softwares():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def check_github_releases(repo, version_atual):
    """Verifica releases no GitHub para softwares com repo público."""
    try:
        url = f"https://api.github.com/repos/{repo}/releases/latest"
        r = requests.get(url, timeout=10, headers={'Accept': 'application/vnd.github+json'})
        if r.status_code == 200:
            data = r.json()
            versao_nova = data.get('tag_name', '').lstrip('v')
            if versao_nova and versao_nova != version_atual:
                return {
                    'atualizacao_disponivel': True,
                    'versao_nova': versao_nova,
                    'url_release': data.get('html_url', ''),
                    'data_release': data.get('published_at', '')[:10]
                }
            return {'atualizacao_disponivel': False, 'versao_nova': versao_nova}
    except Exception as e:
        return {'erro': str(e)}
    return {}


REPOSITORIOS_CONHECIDOS = {
    'DBeaver':      'dbeaver/dbeaver',
    'Notepad++':    'notepad-plus-plus/notepad-plus-plus',
    'OpenCPN':      'OpenCPN/OpenCPN',
}

SITES_MANUAIS = {
    'PC400':          'https://www.coda-octopus.com',
    'S3 Browser':     'https://s3browser.com',
    'AnyDesk':        'https://anydesk.com/en/downloads/windows',
    'HOBOware':       'https://www.onsetcomp.com/products/software/hoboware',
    'SmartOne':       'https://www.globalstar.com',
    'CastAway CTD':   'https://www.sontek.com/castaway-ctd',
    'SonUtils':       'https://www.sontek.com',
}


def verificar_software(software):
    nome = software.get('name', '')
    versao_atual = software.get('version', '')
    resultado = {
        'id': software.get('id'),
        'nome': nome,
        'versao_atual': versao_atual,
        'status': software.get('status'),
        'verificado_em': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'metodo': '',
        'resultado': {}
    }

    if nome in REPOSITORIOS_CONHECIDOS:
        resultado['metodo'] = 'GitHub API'
        resultado['resultado'] = check_github_releases(REPOSITORIOS_CONHECIDOS[nome], versao_atual)
    elif nome in SITES_MANUAIS:
        resultado['metodo'] = 'Verificação manual recomendada'
        resultado['resultado'] = {
            'mensagem': 'Verificar manualmente no site oficial',
            'site': SITES_MANUAIS[nome]
        }
    else:
        resultado['metodo'] = 'Sem fonte automática cadastrada'
        resultado['resultado'] = {
            'mensagem': 'Cadastrar fonte de atualização no scripts/check_updates.py'
        }

    return resultado


def imprimir_resultado(r):
    print(f"\n{'─'*50}")
    print(f"  {r['nome']} (ID {r['id']})")
    print(f"  Versão atual : {r['versao_atual']}")
    print(f"  Método       : {r['metodo']}")
    res = r.get('resultado', {})
    if res.get('atualizacao_disponivel'):
        print(f"  [ATUALIZAÇÃO] Nova versão: {res.get('versao_nova')}")
        print(f"  Release     : {res.get('url_release')}")
        print(f"  Data        : {res.get('data_release')}")
    elif res.get('atualizacao_disponivel') is False:
        print(f"  [OK] Software atualizado (v{res.get('versao_nova', '?')})")
    elif res.get('mensagem'):
        print(f"  [INFO] {res.get('mensagem')}")
        if res.get('site'):
            print(f"  Site: {res.get('site')}")
    elif res.get('erro'):
        print(f"  [ERRO] {res.get('erro')}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Verifica atualizações disponíveis para softwares cadastrados')
    parser.add_argument('--id', type=int, help='ID do software específico (omitir para verificar todos)')
    args = parser.parse_args()

    softwares = load_softwares()
    if args.id:
        softwares = [s for s in softwares if s['id'] == args.id]

    print(f"\n{'='*50}")
    print("VERIFICAÇÃO DE ATUALIZAÇÕES")
    print(f"{'='*50}")
    print(f"Data/hora: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"Softwares a verificar: {len(softwares)}")

    for sw in softwares:
        r = verificar_software(sw)
        imprimir_resultado(r)

    print(f"\n{'='*50}\n")
