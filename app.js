/* app.js — Controle de Documentação de TI */

const API = '';

let state = {
  page: 'dashboard',
  softwares: [],
  procedures: [],
  metrics: {},
  catFilter: 'todos',
  searchQuery: ''
};

/* ─── Fetch helpers ─────────────────────────────────────────────── */
async function get(path) {
  const res = await fetch(API + path);
  return res.json();
}

/* ─── Bootstrap ─────────────────────────────────────────────────── */
async function init() {
  try {
    [state.softwares, state.procedures, state.metrics] = await Promise.all([
      get('/api/softwares'),
      get('/api/procedures'),
      get('/api/dashboard')
    ]);
  } catch {
    state.softwares = [];
    state.procedures = [];
    state.metrics = { resumo: {}, softwares: {}, procedimentos: {} };
  }
  renderPage();
}

/* ─── Navigation ─────────────────────────────────────────────────── */
function setPage(page, el) {
  state.page = page;
  state.catFilter = 'todos';
  state.searchQuery = '';
  document.getElementById('search-input').value = '';
  document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
  if (el) el.classList.add('active');
  document.getElementById('page-title').textContent = el ? el.dataset.label : page;
  renderPage();
}

function renderPage() {
  const c = document.getElementById('content');
  switch (state.page) {
    case 'dashboard':    c.innerHTML = renderDashboard(); break;
    case 'softwares':    c.innerHTML = renderSoftwares(); break;
    case 'campo':        c.innerHTML = renderSoftwares('campo'); break;
    case 'dados':        c.innerHTML = renderSoftwares('dados'); break;
    case 'acesso':       c.innerHTML = renderSoftwares('acesso'); break;
    case 'gerais':       c.innerHTML = renderSoftwares('gerais'); break;
    case 'processos':    c.innerHTML = renderProcedures('processos'); break;
    case 'instalacoes':  c.innerHTML = renderProcedures('instalacoes'); break;
    case 'docs':         c.innerHTML = renderProcedures(); break;
    default:             c.innerHTML = renderComingSoon(state.page); break;
  }
}

/* ─── Search ─────────────────────────────────────────────────────── */
document.getElementById('search-input').addEventListener('input', e => {
  state.searchQuery = e.target.value.toLowerCase();
  renderPage();
});

/* ─── Dashboard ──────────────────────────────────────────────────── */
function renderDashboard() {
  const s = state.metrics.resumo || {};
  const sw = state.metrics.softwares || {};
  const doc = state.metrics.procedimentos || {};

  const totalSW = sw.total || state.softwares.length;
  const homologados = sw.homologados || state.softwares.filter(x => x.status === 'homologado').length;
  const validacao = sw.em_validacao || state.softwares.filter(x => x.status === 'validacao').length;
  const totalProc = doc.total || state.procedures.length;
  const cob = totalSW ? Math.round(homologados / totalSW * 100) : 0;
  const revPend = sw.revisoes_pendentes || 0;
  const semOwner = sw.sem_owner || 0;

  const recentSW = state.softwares.slice(0, 5);
  const recentProc = state.procedures.slice(0, 5);

  return `
<div class="metrics-grid">
  <div class="metric-card">
    <div class="metric-label">Softwares Cadastrados</div>
    <div class="metric-value">${totalSW}</div>
    <div class="metric-sub">${homologados} homologados · ${validacao} em validação</div>
    <div class="metric-bar"><div class="metric-fill" style="width:${cob}%;background:var(--accent)"></div></div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Cobertura Documental</div>
    <div class="metric-value">${cob}%</div>
    <div class="metric-sub">${totalProc} procedimentos publicados</div>
    <div class="metric-bar"><div class="metric-fill" style="width:${cob}%;background:var(--green)"></div></div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Revisões Pendentes</div>
    <div class="metric-value">${revPend}</div>
    <div class="metric-sub">Documentos com prazo vencido ou próximo</div>
    <div class="metric-bar"><div class="metric-fill" style="width:${Math.min(revPend * 10, 100)}%;background:var(--amber)"></div></div>
  </div>
  <div class="metric-card">
    <div class="metric-label">Sem Responsável</div>
    <div class="metric-value">${semOwner}</div>
    <div class="metric-sub">Itens sem owner definido</div>
    <div class="metric-bar"><div class="metric-fill" style="width:${Math.min(semOwner * 10, 100)}%;background:var(--red)"></div></div>
  </div>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">
  <div>
    <div class="section-header"><div class="section-title">Softwares Recentes</div></div>
    ${recentSW.map(s => `
    <div class="proc-card" onclick="openSoftwareModal(${s.id})">
      <div class="card-icon" style="width:38px;height:38px;background:var(--bg3);border:1px solid var(--border2);border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700;color:var(--accent);font-family:var(--mono);flex-shrink:0">${s.abbr}</div>
      <div style="flex:1;min-width:0">
        <div class="proc-title">${s.name}</div>
        <div class="proc-obj" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${s.finalidade}</div>
      </div>
      <div class="proc-meta">
        ${statusBadge(s.status)}
        <div class="proc-owner">v${s.version}</div>
      </div>
    </div>`).join('')}
  </div>
  <div>
    <div class="section-header"><div class="section-title">Procedimentos</div></div>
    ${recentProc.map(p => `
    <div class="proc-card" onclick="openProcModal(${p.id})">
      <div class="proc-icon">${catIcon(p.categoria)}</div>
      <div style="flex:1;min-width:0">
        <div class="proc-title">${p.titulo}</div>
        <div class="proc-obj" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${p.objetivo || ''}</div>
      </div>
      <div class="proc-meta">
        ${criticidadeBadge(p.criticidade)}
        <div class="proc-owner">${p.owner || '—'}</div>
      </div>
    </div>`).join('')}
  </div>
</div>`;
}

/* ─── Softwares ──────────────────────────────────────────────────── */
function renderSoftwares(forceCat) {
  if (forceCat) state.catFilter = forceCat;
  const categorias = ['todos', 'campo', 'dados', 'acesso', 'gerais'];
  const q = state.searchQuery;

  let list = state.softwares.filter(s => {
    const matchCat = state.catFilter === 'todos' || s.cat === state.catFilter;
    const matchQ = !q
      || s.name.toLowerCase().includes(q)
      || s.finalidade.toLowerCase().includes(q)
      || s.fabricante.toLowerCase().includes(q)
      || (s.tags || []).some(t => t.includes(q));
    return matchCat && matchQ;
  });

  const filterBtns = categorias.map(c => `
    <button class="filter-btn ${state.catFilter === c ? 'active' : ''}"
      onclick="setCatFilter('${c}')">${c === 'todos' ? 'Todos' : c.charAt(0).toUpperCase() + c.slice(1)}</button>
  `).join('');

  const cards = list.length
    ? list.map(s => `
      <div class="sw-card" onclick="openSoftwareModal(${s.id})">
        <div class="card-top">
          <div class="card-icon">${s.abbr}</div>
          ${statusBadge(s.status)}
        </div>
        <div class="card-name">${s.name}</div>
        <div class="card-desc">${s.finalidade}</div>
        <div class="card-footer">
          <span class="card-version">v${s.version}</span>
          <span class="card-cat">${s.catLabel}</span>
        </div>
      </div>`).join('')
    : '<div class="empty"><div class="empty-icon">⬜</div><div class="empty-msg">Nenhum software encontrado</div></div>';

  return `
<div class="section-header">
  <div class="section-title">${list.length} software(s)</div>
  <div class="filters">${filterBtns}</div>
</div>
<div class="cards-grid">${cards}</div>`;
}

function setCatFilter(cat) {
  state.catFilter = cat;
  renderPage();
}

/* ─── Procedimentos ──────────────────────────────────────────────── */
function renderProcedures(forceCat) {
  const q = state.searchQuery;
  let list = state.procedures.filter(p => {
    const matchCat = !forceCat || p.categoria === forceCat;
    const matchQ = !q
      || p.titulo.toLowerCase().includes(q)
      || (p.objetivo || '').toLowerCase().includes(q)
      || (p.tags || []).some(t => t.includes(q));
    return matchCat && matchQ;
  });

  const items = list.length
    ? list.map(p => `
      <div class="proc-card" onclick="openProcModal(${p.id})">
        <div class="proc-icon">${catIcon(p.categoria)}</div>
        <div style="flex:1;min-width:0">
          <div class="proc-title">${p.titulo}</div>
          <div class="proc-obj">${truncate(p.objetivo || '', 90)}</div>
        </div>
        <div class="proc-meta">
          ${criticidadeBadge(p.criticidade)}
          <div class="proc-owner">${p.owner || '—'}</div>
        </div>
      </div>`).join('')
    : '<div class="empty"><div class="empty-icon">📄</div><div class="empty-msg">Nenhum procedimento encontrado</div></div>';

  return `
<div class="section-header">
  <div class="section-title">${list.length} procedimento(s)${forceCat ? ' — ' + forceCat : ''}</div>
</div>
${items}`;
}

/* ─── Software Modal ─────────────────────────────────────────────── */
function openSoftwareModal(id) {
  const s = state.softwares.find(x => x.id === id);
  if (!s) return;

  const instalacao = (s.instalacao || []).map((st, i) =>
    `<div class="step"><div class="step-n">${i+1}</div><div class="step-txt">${st}</div></div>`).join('');

  const configuracao = (s.configuracao || []).map((st, i) =>
    `<div class="step"><div class="step-n">${i+1}</div><div class="step-txt">${st}</div></div>`).join('');

  const troubles = (s.troubleshooting || []).map(t => `
    <div class="trouble">
      <div class="trouble-prob">⚠ ${t.problema}</div>
      <div class="trouble-sol">${t.solucao}</div>
    </div>`).join('');

  const reqs = (s.requisitos || []).map(r => `<span class="tag">${r}</span>`).join('');
  const deps = (s.dependencias || []).map(d => `<span class="tag">${d}</span>`).join('') || '<span style="font-size:12px;color:var(--text3)">Nenhuma dependência identificada</span>';
  const tags = (s.tags || []).map(t => `<span class="tag">${t}</span>`).join('');

  document.getElementById('modal-content').innerHTML = `
    <div class="modal-hdr">
      <div class="modal-icon-lg">${s.abbr}</div>
      <div style="flex:1">
        <div class="modal-title">${s.name}</div>
        <div class="modal-subtitle">${s.catLabel} · ${s.fabricante}</div>
      </div>
      <button class="modal-close" onclick="closeModal()">✕</button>
    </div>
    <div class="modal-body">
      <div class="fields-row">
        <div class="field"><div class="field-lbl">Status</div><div class="field-val">${statusBadge(s.status)}</div></div>
        <div class="field"><div class="field-lbl">Versão Homologada</div><div class="field-val mono">v${s.version}</div></div>
        <div class="field"><div class="field-lbl">Sistema Operacional</div><div class="field-val">${s.os}</div></div>
        <div class="field"><div class="field-lbl">Criticidade</div><div class="field-val">${criticidadeBadge(s.criticidade)}</div></div>
        <div class="field"><div class="field-lbl">Responsável</div><div class="field-val">${s.owner || '—'}</div></div>
        <div class="field"><div class="field-lbl">Última Revisão</div><div class="field-val">${s.ultima_revisao || '—'}</div></div>
      </div>

      <div class="block">
        <div class="block-lbl">Finalidade</div>
        <div style="font-size:13px;color:var(--text2);line-height:1.6">${s.finalidade}</div>
      </div>

      <div class="block">
        <div class="block-lbl">Repositório Interno</div>
        <div class="code-block">${s.repo_interno}</div>
      </div>

      <div class="block">
        <div class="block-lbl">Pré-requisitos</div>
        <div class="tags-wrap">${reqs}</div>
      </div>

      <div class="block">
        <div class="block-lbl">Dependências</div>
        <div class="tags-wrap">${deps}</div>
      </div>

      ${instalacao ? `<div class="block"><div class="block-lbl">Procedimento de Instalação</div><div class="steps">${instalacao}</div></div>` : ''}
      ${configuracao ? `<div class="block"><div class="block-lbl">Configuração Inicial</div><div class="steps">${configuracao}</div></div>` : ''}
      ${troubles ? `<div class="block"><div class="block-lbl">Troubleshooting</div><div class="troubles">${troubles}</div></div>` : ''}

      <div class="block">
        <div class="block-lbl">Tags</div>
        <div class="tags-wrap">${tags}</div>
      </div>

      <div class="block">
        <div class="block-lbl">Links e Recursos</div>
        <div class="action-btns">
          ${s.site && s.site !== '—' ? `<button class="action-btn" onclick="window.open('${s.site}','_blank')">🌐 Site Oficial</button>` : ''}
          <button class="action-btn" onclick="closeModal()">✕ Fechar</button>
        </div>
      </div>
    </div>`;

  document.getElementById('modal').classList.add('open');
}

/* ─── Procedure Modal ────────────────────────────────────────────── */
function openProcModal(id) {
  const p = state.procedures.find(x => x.id === id);
  if (!p) return;

  const etapas = (p.etapas || []).map((e, idx) => {
    const passos = (e.passos || []).map((ps, i) =>
      `<div class="step"><div class="step-n">${i+1}</div><div class="step-txt">${ps}</div></div>`).join('');
    return `
      <div class="block" style="margin-bottom:12px">
        <div style="font-size:12px;font-weight:600;color:var(--text);margin-bottom:8px;display:flex;align-items:center;gap:8px">
          <span style="width:22px;height:22px;border-radius:50%;background:rgba(79,142,247,.15);display:inline-flex;align-items:center;justify-content:center;font-size:10px;color:var(--accent);font-family:var(--mono)">${e.ordem}</span>
          ${e.titulo}
          ${e.link ? `<a href="#" style="font-size:11px;color:var(--accent);margin-left:4px" onclick="return false">→ Ver procedimento</a>` : ''}
        </div>
        ${passos ? `<div class="steps">${passos}</div>` : e.descricao ? `<div style="font-size:13px;color:var(--text2)">${e.descricao}</div>` : ''}
      </div>`;
  }).join('');

  const reqs = (p.prerequisitos || []).map(r => `<span class="tag">${r}</span>`).join('');
  const tags = (p.tags || []).map(t => `<span class="tag">${t}</span>`).join('');
  const atencao = p.atencao ? `<div class="alert-box"><strong>⚠ Atenção:</strong> ${p.atencao}</div>` : '';

  document.getElementById('modal-content').innerHTML = `
    <div class="modal-hdr">
      <div class="modal-icon-lg">${catIcon(p.categoria)}</div>
      <div style="flex:1">
        <div class="modal-title">${p.titulo}</div>
        <div class="modal-subtitle">${p.catLabel} · ${p.owner || '—'}</div>
      </div>
      <button class="modal-close" onclick="closeModal()">✕</button>
    </div>
    <div class="modal-body">
      <div class="fields-row">
        <div class="field"><div class="field-lbl">Status</div><div class="field-val">${docStatusBadge(p.status)}</div></div>
        <div class="field"><div class="field-lbl">Criticidade</div><div class="field-val">${criticidadeBadge(p.criticidade)}</div></div>
        <div class="field"><div class="field-lbl">Responsável</div><div class="field-val">${p.owner || '—'}</div></div>
        <div class="field"><div class="field-lbl">Última Revisão</div><div class="field-val">${p.ultima_revisao || '—'}</div></div>
      </div>

      <div class="block">
        <div class="block-lbl">Objetivo</div>
        <div style="font-size:13px;color:var(--text2);line-height:1.6">${p.objetivo || ''}</div>
      </div>

      ${p.escopo ? `<div class="block"><div class="block-lbl">Escopo</div><div style="font-size:13px;color:var(--text2);line-height:1.6">${p.escopo}</div></div>` : ''}
      ${reqs ? `<div class="block"><div class="block-lbl">Pré-requisitos</div><div class="tags-wrap">${reqs}</div></div>` : ''}
      ${atencao}

      ${etapas ? `<div class="block"><div class="block-lbl">Passo a Passo</div>${etapas}</div>` : ''}
      ${p.escalonamento ? `<div class="block"><div class="block-lbl">Escalonamento</div><div style="font-size:13px;color:var(--text2)">${p.escalonamento}</div></div>` : ''}

      <div class="block">
        <div class="block-lbl">Tags</div>
        <div class="tags-wrap">${tags}</div>
      </div>
    </div>`;

  document.getElementById('modal').classList.add('open');
}

function closeModal() {
  document.getElementById('modal').classList.remove('open');
}

document.getElementById('modal').addEventListener('click', e => {
  if (e.target === document.getElementById('modal')) closeModal();
});

/* ─── Helpers ────────────────────────────────────────────────────── */
function statusBadge(s) {
  if (s === 'homologado') return '<span class="badge badge-green"><span class="badge-dot"></span>Homologado</span>';
  if (s === 'validacao')  return '<span class="badge badge-amber"><span class="badge-dot"></span>Em Validação</span>';
  if (s === 'obsoleto')   return '<span class="badge badge-red"><span class="badge-dot"></span>Obsoleto</span>';
  return `<span class="badge badge-blue">${s}</span>`;
}

function docStatusBadge(s) {
  if (s === 'publicado') return '<span class="badge badge-green"><span class="badge-dot"></span>Publicado</span>';
  if (s === 'rascunho')  return '<span class="badge badge-amber"><span class="badge-dot"></span>Rascunho</span>';
  if (s === 'revisao')   return '<span class="badge badge-purple"><span class="badge-dot"></span>Em Revisão</span>';
  return `<span class="badge badge-blue">${s}</span>`;
}

function criticidadeBadge(c) {
  if (c === 'Alta')  return '<span class="badge badge-red">Alta</span>';
  if (c === 'Média') return '<span class="badge badge-amber">Média</span>';
  if (c === 'Baixa') return '<span class="badge badge-blue">Baixa</span>';
  return '';
}

function catIcon(cat) {
  const icons = { processos: '⚙', instalacoes: '💾', campo: '🌊', dados: '🗄', acesso: '🔐', gerais: '📦' };
  return icons[cat] || '📄';
}

function truncate(str, n) {
  return str.length > n ? str.slice(0, n) + '…' : str;
}

function renderComingSoon(page) {
  return `<div class="empty" style="padding-top:80px">
    <div class="empty-icon">🔧</div>
    <div class="empty-msg" style="font-size:15px;color:var(--text2);margin-bottom:8px">${page}</div>
    <div class="empty-msg">Módulo em desenvolvimento</div>
  </div>`;
}

/* ─── Start ──────────────────────────────────────────────────────── */
init();
