<div align="center">

```
 ██████╗ ██████╗ ███╗   ██╗████████╗██████╗  ██████╗ ██╗     ███████╗    ██████╗  ██████╗  ████████╗    ████████╗██╗
██╔════╝██╔═══██╗████╗  ██║╚══██╔══╝██╔══██╗██╔═══██╗██║     ██╔════╝    ██╔══██╗██╔═══██╗ ╚══██╔══╝    ╚══██╔══╝██║
██║     ██║   ██║██╔██╗ ██║   ██║   ██████╔╝██║   ██║██║     █████╗      ██║  ██║██║   ██║    ██║           ██║   ██║
██║     ██║   ██║██║╚██╗██║   ██║   ██╔══██╗██║   ██║██║     ██╔══╝      ██║  ██║██║   ██║    ██║           ██║   ██║
╚██████╗╚██████╔╝██║ ╚████║   ██║   ██║  ██║╚██████╔╝███████╗███████╗    ██████╔╝╚██████╔╝    ██║           ██║   ██║
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚══════╝    ╚═════╝  ╚═════╝    ╚═╝           ╚═╝   ╚═╝
```

**Plataforma Corporativa de Governança e Controle Documental — Tecnologia da Informação**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/Licença-MIT-00c853?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Em%20Produção-00e5ff?style=for-the-badge)]()
[![Platform](https://img.shields.io/badge/Plataforma-Windows%20%7C%20Linux-0097a7?style=for-the-badge&logo=windows&logoColor=white)]()

<br/>

> **Controle de Documentação de TI** é uma plataforma corporativa full-stack para governança de ativos de software e procedimentos operacionais.
> Catálogo técnico homologado, métricas de conformidade em tempo real, inventário automatizado de instaladores e distribuição de ferramentas para técnicos de campo — tudo num portal web de arquitetura modular, extensível e pronto para integração com Confluence, Jira e Power BI.

<br/>

---

</div>

## 📋 Índice

- [Visão Geral](#-visão-geral)
- [Arquitetura do Sistema](#-arquitetura-do-sistema)
- [Stack Tecnológico](#-stack-tecnológico)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Módulos e Funcionalidades](#-módulos-e-funcionalidades)
- [API REST — Referência Completa](#-api-rest--referência-completa)
- [Schema de Dados](#-schema-de-dados)
- [Scripts de Automação](#-scripts-de-automação)
- [Ferramenta de Campo — Pendrive Técnico](#-ferramenta-de-campo--pendrive-técnico-mf)
- [Execução Local](#-execução-local)
- [Governança Documental](#-governança-documental)
- [Roadmap](#-roadmap)
- [Autor](#-autor)

---

## 🎯 Visão Geral

A plataforma resolve um problema crítico de governança em ambientes corporativos de TI: **a dispersão e desatualização da documentação técnica**. Ao centralizar num único portal o catálogo de softwares homologados, os procedimentos operacionais e as métricas de conformidade, a equipe de TI ganha rastreabilidade, controle de versão e visibilidade total sobre o ciclo de vida de cada ativo de software e processo.

**Três pilares do sistema:**

| Pilar | Propósito | Implementação |
|-------|-----------|--------------|
| 🗂️ **Catálogo de Softwares** | Inventário técnico oficial com versão homologada, owner, criticidade e passo a passo de instalação | `services/software_service.py` + `data/softwares.json` |
| 📄 **Procedimentos Operacionais** | Documentação estruturada de processos: onboarding, instalações, formatações e suporte | `services/doc_service.py` + `data/procedures.json` |
| 📊 **Dashboard de Governança** | KPIs em tempo real: cobertura documental, revisões vencidas, itens sem responsável e distribuição por categoria | `GET /api/dashboard` |

---

## 🏗️ Arquitetura do Sistema

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        CONTROLE-DOCUMENTACAO-TI                         │
│                                                                         │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                     CAMADA DE APRESENTAÇÃO                       │   │
│  │    HTML5 · CSS3 Vars · JavaScript ES2022 · Vanilla (SPA-like)   │   │
│  │    ┌─────────┐ ┌─────────────┐ ┌───────────────┐ ┌──────────┐  │   │
│  │    │Dashboard│ │ Cat.Software│ │Procedimentos  │ │  Modais  │  │   │
│  │    └────┬────┘ └──────┬──────┘ └───────┬───────┘ └────┬─────┘  │   │
│  └─────────┼─────────────┼────────────────┼──────────────┼─────────┘   │
│            │   fetch()   │  Promise.all() │              │             │
│  ┌─────────▼─────────────▼────────────────▼──────────────▼─────────┐   │
│  │                     CAMADA DE API — Flask                         │   │
│  │   GET /api/dashboard   GET /api/softwares   GET /api/procedures  │   │
│  │   POST /api/softwares  PUT /api/softwares/  DELETE /api/...      │   │
│  │   GET /api/softwares/metrics  GET /api/procedures/metrics        │   │
│  └─────────┬──────────────────────────────────────┬────────────────┘   │
│            │                                      │                     │
│  ┌─────────▼──────────┐              ┌────────────▼───────────┐        │
│  │  software_service  │              │     doc_service        │        │
│  │  ─────────────────  │              │  ──────────────────────│        │
│  │  get_all()         │              │  get_all()             │        │
│  │  get_by_id()       │              │  get_by_id()           │        │
│  │  get_metrics()     │              │  get_by_slug()         │        │
│  │  create/update/del │              │  get_metrics()         │        │
│  └─────────┬──────────┘              └────────────┬───────────┘        │
│            │                                      │                     │
│  ┌─────────▼──────────────────────────────────────▼───────────────┐    │
│  │                     CAMADA DE DADOS (JSON)                       │   │
│  │          data/softwares.json          data/procedures.json       │   │
│  │          [ migração futura → SQLite / PostgreSQL ]               │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                         │
│  ┌───────────────────────────────────────────────────────────────────┐  │
│  │                  SCRIPTS DE AUTOMAÇÃO (CLI)                        │  │
│  │   scan_repo.py ──► inventário de instaladores (CSV/JSON)          │  │
│  │   check_updates.py ──► GitHub API + sites manuais (atualizações)  │  │
│  └───────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🛠️ Stack Tecnológico

| Camada | Tecnologia | Versão | Função |
|--------|-----------|--------|--------|
| **Backend** | Python | 3.10+ | Runtime principal |
| **Web Framework** | Flask | 3.0.3 | API REST + renderização de templates |
| **CORS** | Flask-CORS | 4.0.1 | Permissões cross-origin para o frontend SPA |
| **HTTP Client** | Requests | 2.32.3 | Consulta à GitHub API (check_updates.py) |
| **Config** | python-dotenv | 1.0.1 | Gestão de variáveis de ambiente |
| **Frontend** | HTML5 + CSS3 | — | Portal web, design system com CSS custom properties |
| **Frontend JS** | JavaScript ES2022 | Vanilla | SPA-like sem framework, fetch API, state gerenciado |
| **Persistência** | JSON | — | Armazenamento atual (plano de migração: SQLite) |
| **Scripts** | Python CLI + PowerShell | — | Automação, inventário, diagnóstico de campo |
| **Distribuição** | GitHub Releases | — | Entrega de artefatos para técnicos de campo |
| **Versionamento** | Git / GitHub | — | CI, controle de versão, distribuição |

---

## 📁 Estrutura do Projeto

```
controle-documentacao-ti/
│
├── 🐍 app.py                          ← Entry point Flask — rotas da API REST e frontend
├── 📄 requirements.txt                ← Dependências Python (pip)
├── 🚫 .gitignore
│
├── 📂 services/                       ← Camada de serviços (lógica de negócio)
│   ├── __init__.py
│   ├── software_service.py            ← CRUD + métricas do catálogo de softwares
│   └── doc_service.py                 ← CRUD + métricas de procedimentos operacionais
│
├── 📂 data/                           ← Banco de dados JSON (persistência)
│   ├── softwares.json                 ← Catálogo de softwares homologados
│   └── procedures.json               ← Procedimentos operacionais documentados
│
├── 📂 templates/
│   └── index.html                     ← Portal SPA — shell HTML servido pelo Flask
│
├── 📂 static/
│   ├── css/style.css                  ← Design system: dark theme, CSS variables, componentes
│   └── js/app.js                      ← Toda lógica do frontend: state, navegação, modais, render
│
├── 📂 scripts/                        ← Automação CLI
│   ├── scan_repo.py                   ← Inventário de pastas de instaladores (CSV + JSON + MD5)
│   └── check_updates.py              ← Verificação de atualizações via GitHub API
│
├── 📄 confluence-template.md          ← Template padrão para publicação no Confluence
│
└── 📂 services/files/                 ← Artefatos distribuídos para técnicos de campo
    ├── gh400/                         ← Pacote GitHub v4.0.0 (HTA + PowerShell)
    ├── PendriveTecnicoMF-v4.0.0/     ← Toolkit completo do Pendrive Técnico MF
    ├── GitHub-v4.0.0.zip             ← Release compactado para distribuição
    └── PendriveTecnicoMF-v4.0.0.zip ← Release do pendrive para distribuição
```

---

## ⚡ Módulos e Funcionalidades

### 📊 Dashboard de Governança

Painel executivo com KPIs calculados em tempo real via `GET /api/dashboard`. Agrega métricas de softwares e procedimentos num resumo unificado.

**KPIs exibidos:**

| Indicador | Cálculo | Alerta |
|-----------|---------|--------|
| Softwares Cadastrados | `total` no catálogo | — |
| Cobertura Documental | `homologados / total × 100%` | < 80% |
| Revisões Pendentes | Items com `ultima_revisao + revisao_dias < hoje` | > 0 |
| Sem Responsável | Items com `owner` ausente ou nulo | > 0 |

---

### 🗂️ Catálogo de Softwares

Repositório centralizado de todos os softwares homologados pela TI. Cada entrada contém ficha técnica completa com procedimento de instalação passo a passo, configuração inicial e troubleshooting.

**Categorias suportadas:**

| Categoria | Slug | Descrição |
|-----------|------|-----------|
| Programas de Campo | `campo` | Softwares embarcados e de instrumentação de campo |
| Dev / Dados | `dados` | Ferramentas de desenvolvimento e gestão de banco de dados |
| Acesso Remoto | `acesso` | Soluções de suporte remoto e acesso seguro |
| Gerais | `gerais` | Softwares de produtividade e uso geral |
| Drivers | `drivers` | Drivers de dispositivo e dependências de sistema |

**Status de homologação:**

| Status | Significado | Exibição |
|--------|------------|---------|
| `homologado` | Versão aprovada e em uso official | 🟢 Verde |
| `validacao` | Em processo de teste e aprovação pela TI | 🟡 Âmbar |
| `obsoleto` | Descontinuado — mantido apenas como referência | 🔴 Vermelho |

---

### 📄 Procedimentos Operacionais

Biblioteca de processos documentados com estrutura hierárquica de etapas numeradas, pré-requisitos, pontos de atenção e escalonamento.

**Tipos de procedimentos:**

| Categoria | Exemplos |
|-----------|---------|
| `instalacoes` | VPN corporativa, S3 Browser, TeamViewer, Office 365, View Argonaut |
| `processos` | Onboarding de novos colaboradores, formatação de máquinas, atribuição de perfis |

---

## 🌐 API REST — Referência Completa

**Base URL:** `http://localhost:5000`

### Softwares

| Método | Endpoint | Descrição | Parâmetros Query |
|--------|----------|-----------|------------------|
| `GET` | `/api/softwares` | Lista todos os softwares | `categoria`, `status`, `q` (busca full-text) |
| `GET` | `/api/softwares/{id}` | Retorna software por ID | — |
| `POST` | `/api/softwares` | Cria novo software | Body JSON com `name` obrigatório |
| `PUT` | `/api/softwares/{id}` | Atualiza software existente | Body JSON completo |
| `DELETE` | `/api/softwares/{id}` | Remove software | — |
| `GET` | `/api/softwares/metrics` | Métricas e KPIs do catálogo | — |

### Procedimentos

| Método | Endpoint | Descrição | Parâmetros Query |
|--------|----------|-----------|------------------|
| `GET` | `/api/procedures` | Lista todos os procedimentos | `categoria`, `status`, `q` |
| `GET` | `/api/procedures/{id}` | Retorna procedimento por ID | — |
| `GET` | `/api/procedures/slug/{slug}` | Retorna procedimento por slug | — |
| `GET` | `/api/procedures/metrics` | Métricas dos procedimentos | — |

### Dashboard

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/api/dashboard` | Resumo executivo: métricas de softwares + procedimentos |

**Exemplo de resposta — `GET /api/dashboard`:**

```json
{
  "softwares": {
    "total": 12,
    "homologados": 10,
    "em_validacao": 1,
    "obsoletos": 1,
    "revisoes_pendentes": 2,
    "sem_owner": 0,
    "por_categoria": { "campo": 4, "dados": 3, "acesso": 3, "gerais": 2 }
  },
  "procedimentos": {
    "total": 8,
    "publicados": 6,
    "rascunhos": 1,
    "em_revisao": 1
  },
  "resumo": {
    "total_softwares": 12,
    "total_procedimentos": 8,
    "homologados": 10,
    "revisoes_pendentes": 3,
    "sem_owner": 0,
    "cobertura_pct": 83.3
  }
}
```

---

## 🗄️ Schema de Dados

### Software (`data/softwares.json`)

```json
{
  "id": 1,
  "abbr": "PC4",
  "name": "PC400",
  "cat": "campo",
  "catLabel": "Programas de Campo",
  "status": "homologado",
  "version": "4.2.1",
  "fabricante": "Coda Octopus",
  "finalidade": "Operação e comunicação com equipamentos embarcados",
  "os": "Windows 10/11",
  "criticidade": "Alta",
  "owner": "TI - Infraestrutura",
  "revisao_dias": 180,
  "ultima_revisao": "2025-07-07",
  "site": "https://www.coda-octopus.com",
  "repo_interno": "\\\\servidor\\Programas\\Campo\\PC400\\",
  "requisitos": ["Acesso administrativo local", "Porta USB disponível"],
  "dependencias": ["Driver USB CH340", "VC++ Redistributable 2019"],
  "instalacao": ["Passo 1...", "Passo 2...", "..."],
  "configuracao": ["Config 1...", "Config 2...", "..."],
  "troubleshooting": [
    { "problema": "Porta COM não reconhecida", "solucao": "Verificar driver CH340..." }
  ],
  "tags": ["campo", "comunicação", "hardware", "serial"]
}
```

### Procedimento (`data/procedures.json`)

```json
{
  "id": 1,
  "slug": "onboarding-colaborador",
  "titulo": "Onboarding de Novo Colaborador",
  "categoria": "processos",
  "catLabel": "Processos Internos",
  "status": "publicado",
  "criticidade": "Alta",
  "owner": "TI - Infraestrutura",
  "ultima_revisao": "2025-01-15",
  "revisao_dias": 365,
  "objetivo": "Configurar ambiente completo de trabalho para novos colaboradores",
  "escopo": "Aplicável a todos os setores que utilizam estação Windows corporativa",
  "prerequisitos": ["Computador formatado com Windows 11", "Acesso à rede corporativa"],
  "atencao": "Executar somente com perfil de administrador de domínio",
  "etapas": [
    {
      "ordem": 1,
      "titulo": "Configuração inicial do Windows",
      "passos": ["Passo 1...", "Passo 2..."]
    }
  ],
  "escalonamento": "Em caso de falha, acionar TI - Suporte N2",
  "tags": ["onboarding", "windows", "setup"]
}
```

---

## 🤖 Scripts de Automação

### `scan_repo.py` — Inventário de Instaladores

Varre recursivamente pastas de rede ou locais identificando instaladores por extensão, detectando versão pelo nome do arquivo, calculando hash MD5 parcial para identificação de duplicatas e classificando automaticamente por categoria via análise de caminho.

**Saídas suportadas:** CSV (`;` como delimitador, UTF-8-BOM para Excel) e JSON.

```bash
# Varredura de pasta de rede — saída CSV
python scan_repo.py --path "\\\\servidor\\Programas" --output data/inventario.csv

# Com exportação simultânea em JSON
python scan_repo.py --path "C:\\Programas" --output data/inventario.csv --json data/inventario.json
```

**Extensões detectadas como instaladores:** `.exe`, `.msi`, `.zip`, `.rar`, `.7z`, `.pkg`, `.dmg`, `.deb`, `.rpm`

**Categorização automática por caminho:**

| Padrão no caminho | Categoria atribuída |
|-------------------|---------------------|
| `campo` | `campo` |
| `dev`, `dados`, `data` | `dados` |
| `acesso`, `remoto` | `acesso` |
| `driver` | `drivers` |
| `arquiv`, `obsol`, `old` | `obsoleto` |
| (demais) | `gerais` |

**Exemplo de saída do relatório:**

```
==================================================
RELATÓRIO DE INVENTÁRIO
==================================================
Total de instaladores : 47
Tamanho total         : 12.4 GB

Por categoria:
  campo                12
  gerais               18
  acesso                9
  dados                 5
  drivers               3

Por extensão:
  .exe        31
  .msi        10
  .zip         6
==================================================
```

---

### `check_updates.py` — Verificação de Atualizações

Consulta a GitHub API para softwares com repositório público conhecido e gera alertas comparando a versão homologada cadastrada com a versão mais recente disponível. Para softwares sem API pública, informa o site oficial para verificação manual.

```bash
# Verificar todos os softwares cadastrados
python check_updates.py

# Verificar software específico pelo ID
python check_updates.py --id 2
```

**Fontes de atualização mapeadas:**

| Software | Método | Fonte |
|---------|--------|-------|
| DBeaver | GitHub API | `dbeaver/dbeaver` |
| Notepad++ | GitHub API | `notepad-plus-plus/notepad-plus-plus` |
| OpenCPN | GitHub API | `OpenCPN/OpenCPN` |
| S3 Browser | Verificação manual | `s3browser.com` |
| AnyDesk | Verificação manual | `anydesk.com` |
| HOBOware | Verificação manual | `onsetcomp.com` |

---

## 🛠️ Ferramenta de Campo — Pendrive Técnico MF

Distribuído junto ao repositório em `services/files/`, o **Pendrive Técnico MF** é um sistema autônomo de manutenção para técnicos de campo — desenvolvido em **HTA (HTML Application)** com engine **PowerShell**, projetado para operar 100% offline direto do pendrive.

### Arquitetura da Ferramenta

```
INDEX.hta  (HTA = HTML Application — Win32 nativo)
     │
     ├── Detecta ambiente: new ActiveXObject() → HTA local ou Browser demo
     │
     ├── Modo HTA → Shell.Application + WScript.Shell
     │       ├── Escreve diag_params.ini → ShellExecute diagnostico.ps1
     │       ├── Lê output em tempo real no terminal de log
     │       └── Acessa FileSystemObject, dados.ini, relatorios/
     │
     └── Modo Browser → interface completa em modo demonstração
```

### Scripts PowerShell — Módulos

| Script | Módulo | Funcionalidade |
|--------|--------|---------------|
| `diagnostico.ps1 v3.2` | Diagnóstico | Coleta WMI completa: CPU, RAM, Disco SMART, GPU, Rede, Bateria + Score A–F de hardware |
| `limpeza.bat` | Limpeza | Temp, Prefetch, Lixeira, SoftwareDistribution, cache DNS e de browsers |
| `rede.ps1` | Rede | 9 ferramentas: ping avançado, traceroute, DNS, varredura de portas, speed test |
| `drivers.ps1` | Drivers | Detecção de fabricante via WMI, abertura automática do site correto (Dell/HP/Lenovo/Asus) |
| `windows-update.ps1` | Win Update | PSWindowsUpdate: instalar tudo / só segurança / só Defender |
| `atualizar-github.ps1` | Atualização | Sync seletivo com o repositório — scripts e config, sem tools e relatórios |
| `historico.ps1` | Histórico | Log persistente de atendimentos com cliente, técnico, tipo e resultado |
| `reset-senha.ps1` | Segurança | Redefinição de hash de acesso do painel |
| `diagnostico.ps1` — **Score A–F** | Avaliação de Hardware | Pontuação objetiva para laudo técnico |

**Tabela de Score de Avaliação de Hardware:**

| Nota | Score / 75 | Diagnóstico | Ação recomendada |
|------|-----------|-------------|-----------------|
| **A** | 70 – 75 | Hardware excelente | Nenhuma intervenção necessária |
| **B** | 55 – 69 | Bom desempenho | Melhorias opcionais |
| **C** | 40 – 54 | Adequado para uso básico | Planejar upgrade em breve |
| **D** | 25 – 39 | Hardware defasado | Upgrade necessário |
| **F** | 0 – 24 | Estado crítico | Upgrade urgente |

> Os 75 pontos são distribuídos entre **RAM** (25 pts), **Disco — tipo e capacidade** (25 pts) e **Geração do CPU** (25 pts).

---

## 🚀 Execução Local

### Pré-requisitos

- Python **3.10+**
- pip
- Git

### 1. Clonar o repositório

```bash
git clone https://github.com/arsgoliveira/controle-documentacao-ti.git
cd controle-documentacao-ti
```

### 2. Criar ambiente virtual (recomendado)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Iniciar o servidor

```bash
python app.py
```

O servidor inicia em modo `debug` na porta `5000`, com CORS habilitado para desenvolvimento.

### 5. Acessar o portal

```
http://localhost:5000
```

### 6. Verificar a API

```bash
# Dashboard
curl http://localhost:5000/api/dashboard

# Catálogo de softwares
curl http://localhost:5000/api/softwares

# Filtrar por categoria
curl "http://localhost:5000/api/softwares?categoria=campo&status=homologado"

# Busca full-text
curl "http://localhost:5000/api/softwares?q=anydesk"
```

---

## 📏 Governança Documental

Cada ativo — software ou procedimento — deve obrigatoriamente possuir os seguintes atributos para ser considerado **compliant** na plataforma:

| Atributo | Tipo | Obrigatório | Descrição |
|----------|------|-------------|-----------|
| `owner` | string | ✅ | Responsável pela manutenção e revisão do documento |
| `criticidade` | enum | ✅ | `Alta` · `Média` · `Baixa` — impacto operacional |
| `revisao_dias` | int | ✅ | Periodicidade de revisão: `90`, `180` ou `365` dias |
| `ultima_revisao` | date | ✅ | Data da última revisão no formato `YYYY-MM-DD` |
| `version` | string | ✅ (software) | Versão oficial homologada pela TI |
| `status` | enum | ✅ | `homologado` · `validacao` · `obsoleto` |

O sistema calcula automaticamente, a cada requisição a `/api/softwares/metrics`, quais itens possuem `ultima_revisao + revisao_dias < hoje` e os lista como **revisões pendentes**, com o número de dias de atraso.

---

## 🗺️ Roadmap

### Q2 2026 — Infraestrutura

- [ ] **Migração JSON → SQLite** com Alembic para versionamento de schema
- [ ] **Autenticação corporativa** — LDAP / Active Directory (Flask-Login + ldap3)
- [ ] **Containerização** — Dockerfile + docker-compose para deploy padronizado

### Q3 2026 — Integrações

- [ ] **Integração Confluence API** — publicação automática de procedimentos como páginas wiki
- [ ] **Integração Jira Service Management** — abertura automática de tickets para revisões vencidas
- [ ] **Verificação automática de versão** — job agendado por software (GitHub API + scraping)

### Q4 2026 — Analytics & UX

- [ ] **Export CSV para Power BI** — endpoint dedicado com payload estruturado para dashboards executivos
- [ ] **Notificações de revisão por e-mail** — alertas automáticos para owners com prazo vencido
- [ ] **Upload de instaladores via interface** — integração com storage S3/Minio
- [ ] **Histórico de mudanças** — audit log de alterações em softwares e procedimentos

---

## 👤 Autor

<table>
<tr>
<td align="center" width="160">
  <br/>
  <strong>Antonio Oliveira</strong><br/>
  <sub>Técnico de Informática · TI Corporativo</sub><br/><br/>
  <sub>📍 Santos — SP</sub><br/>
  <sub>📞 (013) 97826-4067</sub><br/><br/>
  <a href="https://github.com/arsgoliveira">
    <img src="https://img.shields.io/badge/GitHub-arsgoliveira-181717?style=flat-square&logo=github" alt="GitHub"/>
  </a>
</td>
<td>

**MicroFast Informática**
Manutenção preventiva, suporte técnico e atendimento a domicílio — Santos/SP

**Hidromares by SGS**
Técnico de TI Externo · Domínio `AMR`
Infraestrutura, suporte N1/N2, gestão de ativos e documentação corporativa de TI

</td>
</tr>
</table>

---

<div align="center">

**Controle de Documentação de TI** · Hidromares · Tecnologia da Informação

`arsgoliveira/controle-documentacao-ti` &nbsp;·&nbsp; `Python + Flask + Vanilla JS` &nbsp;·&nbsp; `2026`

</div>
