import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, jsonify, request, render_template, abort
from flask_cors import CORS

from services import software_service, doc_service

app = Flask(
    __name__,
    template_folder=os.path.join(os.path.dirname(__file__), '..', 'frontend', 'templates'),
    static_folder=os.path.join(os.path.dirname(__file__), '..', 'frontend', 'static'),
)
CORS(app)


# ─── Frontend ───────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


# ─── Softwares ───────────────────────────────────────────────────────────────

@app.route('/api/softwares', methods=['GET'])
def get_softwares():
    categoria = request.args.get('categoria')
    status = request.args.get('status')
    q = request.args.get('q')
    return jsonify(software_service.get_all(categoria=categoria, status=status, q=q))


@app.route('/api/softwares/<int:software_id>', methods=['GET'])
def get_software(software_id):
    item = software_service.get_by_id(software_id)
    if not item:
        abort(404, description='Software não encontrado')
    return jsonify(item)


@app.route('/api/softwares', methods=['POST'])
def create_software():
    data = request.get_json()
    if not data or not data.get('name'):
        abort(400, description='Campo "name" é obrigatório')
    return jsonify(software_service.create(data)), 201


@app.route('/api/softwares/<int:software_id>', methods=['PUT'])
def update_software(software_id):
    data = request.get_json()
    result = software_service.update(software_id, data)
    if not result:
        abort(404, description='Software não encontrado')
    return jsonify(result)


@app.route('/api/softwares/<int:software_id>', methods=['DELETE'])
def delete_software(software_id):
    software_service.delete(software_id)
    return jsonify({'message': 'Removido com sucesso'})


# ─── Métricas de softwares ───────────────────────────────────────────────────

@app.route('/api/softwares/metrics', methods=['GET'])
def software_metrics():
    return jsonify(software_service.get_metrics())


# ─── Procedimentos ───────────────────────────────────────────────────────────

@app.route('/api/procedures', methods=['GET'])
def get_procedures():
    categoria = request.args.get('categoria')
    status = request.args.get('status')
    q = request.args.get('q')
    return jsonify(doc_service.get_all(categoria=categoria, status=status, q=q))


@app.route('/api/procedures/<int:proc_id>', methods=['GET'])
def get_procedure(proc_id):
    item = doc_service.get_by_id(proc_id)
    if not item:
        abort(404, description='Procedimento não encontrado')
    return jsonify(item)


@app.route('/api/procedures/slug/<slug>', methods=['GET'])
def get_procedure_by_slug(slug):
    item = doc_service.get_by_slug(slug)
    if not item:
        abort(404, description='Procedimento não encontrado')
    return jsonify(item)


@app.route('/api/procedures/metrics', methods=['GET'])
def procedure_metrics():
    return jsonify(doc_service.get_metrics())


# ─── Dashboard ───────────────────────────────────────────────────────────────

@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    sw = software_service.get_metrics()
    doc = doc_service.get_metrics()
    return jsonify({
        'softwares': sw,
        'procedimentos': doc,
        'resumo': {
            'total_softwares': sw['total'],
            'total_procedimentos': doc['total'],
            'homologados': sw['homologados'],
            'revisoes_pendentes': sw['revisoes_pendentes'] + doc['revisoes_pendentes'],
            'sem_owner': sw['sem_owner'],
            'cobertura_pct': round((sw['homologados'] / sw['total'] * 100) if sw['total'] else 0, 1)
        }
    })


# ─── Erros ───────────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': str(e)}), 404


@app.errorhandler(400)
def bad_request(e):
    return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
