import json
import os
from datetime import datetime, date

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'softwares.json')


def load_softwares():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_softwares(data):
    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_all(categoria=None, status=None, q=None):
    softwares = load_softwares()
    if categoria:
        softwares = [s for s in softwares if s.get('cat') == categoria]
    if status:
        softwares = [s for s in softwares if s.get('status') == status]
    if q:
        q = q.lower()
        softwares = [
            s for s in softwares
            if q in s.get('name', '').lower()
            or q in s.get('finalidade', '').lower()
            or q in s.get('fabricante', '').lower()
            or any(q in t for t in s.get('tags', []))
        ]
    return softwares


def get_by_id(software_id):
    softwares = load_softwares()
    return next((s for s in softwares if s['id'] == software_id), None)


def get_metrics():
    softwares = load_softwares()
    total = len(softwares)
    homologados = sum(1 for s in softwares if s.get('status') == 'homologado')
    em_validacao = sum(1 for s in softwares if s.get('status') == 'validacao')
    obsoletos = sum(1 for s in softwares if s.get('status') == 'obsoleto')

    revisoes_pendentes = []
    hoje = date.today()
    for s in softwares:
        ultima = s.get('ultima_revisao')
        prazo = s.get('revisao_dias', 365)
        if ultima:
            try:
                dt = datetime.strptime(ultima, '%Y-%m-%d').date()
                dias_passados = (hoje - dt).days
                if dias_passados >= prazo:
                    revisoes_pendentes.append({
                        'id': s['id'],
                        'name': s['name'],
                        'dias_vencido': dias_passados - prazo
                    })
            except Exception:
                pass

    sem_owner = sum(1 for s in softwares if not s.get('owner'))
    por_categoria = {}
    for s in softwares:
        cat = s.get('cat', 'outros')
        por_categoria[cat] = por_categoria.get(cat, 0) + 1

    return {
        'total': total,
        'homologados': homologados,
        'em_validacao': em_validacao,
        'obsoletos': obsoletos,
        'revisoes_pendentes': len(revisoes_pendentes),
        'itens_pendentes': revisoes_pendentes,
        'sem_owner': sem_owner,
        'por_categoria': por_categoria
    }


def create(data):
    softwares = load_softwares()
    new_id = max((s['id'] for s in softwares), default=0) + 1
    data['id'] = new_id
    data['ultima_revisao'] = date.today().isoformat()
    softwares.append(data)
    save_softwares(softwares)
    return data


def update(software_id, data):
    softwares = load_softwares()
    for i, s in enumerate(softwares):
        if s['id'] == software_id:
            data['id'] = software_id
            softwares[i] = data
            save_softwares(softwares)
            return data
    return None


def delete(software_id):
    softwares = load_softwares()
    softwares = [s for s in softwares if s['id'] != software_id]
    save_softwares(softwares)
    return True
