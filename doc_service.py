import json
import os
from datetime import datetime, date

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'procedures.json')


def load_procedures():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_procedures(data):
    with open(DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def get_all(categoria=None, status=None, q=None):
    procedures = load_procedures()
    if categoria:
        procedures = [p for p in procedures if p.get('categoria') == categoria]
    if status:
        procedures = [p for p in procedures if p.get('status') == status]
    if q:
        q = q.lower()
        procedures = [
            p for p in procedures
            if q in p.get('titulo', '').lower()
            or q in p.get('objetivo', '').lower()
            or any(q in t for t in p.get('tags', []))
        ]
    return procedures


def get_by_id(proc_id):
    procedures = load_procedures()
    return next((p for p in procedures if p['id'] == proc_id), None)


def get_by_slug(slug):
    procedures = load_procedures()
    return next((p for p in procedures if p.get('slug') == slug), None)


def get_metrics():
    procedures = load_procedures()
    total = len(procedures)
    publicados = sum(1 for p in procedures if p.get('status') == 'publicado')
    rascunhos = sum(1 for p in procedures if p.get('status') == 'rascunho')
    revisao = sum(1 for p in procedures if p.get('status') == 'revisao')

    hoje = date.today()
    revisoes_pendentes = []
    for p in procedures:
        ultima = p.get('ultima_revisao')
        prazo = p.get('revisao_dias', 365)
        if ultima:
            try:
                dt = datetime.strptime(ultima, '%Y-%m-%d').date()
                dias_passados = (hoje - dt).days
                if dias_passados >= prazo:
                    revisoes_pendentes.append({
                        'id': p['id'],
                        'titulo': p['titulo'],
                        'dias_vencido': dias_passados - prazo
                    })
            except Exception:
                pass

    por_categoria = {}
    for p in procedures:
        cat = p.get('categoria', 'outros')
        por_categoria[cat] = por_categoria.get(cat, 0) + 1

    return {
        'total': total,
        'publicados': publicados,
        'rascunhos': rascunhos,
        'em_revisao': revisao,
        'revisoes_pendentes': len(revisoes_pendentes),
        'itens_pendentes': revisoes_pendentes,
        'por_categoria': por_categoria
    }
