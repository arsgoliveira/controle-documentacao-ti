# Controle de Documentação de Tecnologia da Informação

Plataforma corporativa para controle, padronização, organização e governança da documentação de TI — com catálogo técnico de softwares, procedimentos operacionais, inventário de instaladores e métricas de conformidade documental.

---

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Backend | Python 3.10+ · Flask · Flask-CORS |
| Frontend | HTML5 · CSS3 · JavaScript (vanilla) |
| Dados | JSON (migração futura para SQLite) |
| Scripts | Python (automação e inventário) |
| Versionamento | GitHub |

---

## Estrutura do Projeto

```
controle-documentacao-ti/
├── backend/
│   ├── app.py                    # Servidor Flask — API REST
│   └── services/
│       ├── software_service.py   # Lógica do catálogo de softwares
│       └── doc_service.py        # Lógica de documentação e procedimentos
├── data/
│   ├── softwares.json            # Base de softwares homologados
│   └── procedures.json           # Procedimentos operacionais
├── frontend/
│   ├── templates/
│   │   └── index.html            # Portal principal
│   └── static/
│       ├── css/style.css         # Estilo corporativo
│       └── js/app.js             # Lógica do frontend
├── scripts/
│   ├── scan_repo.py              # Inventário de pastas de instaladores
│   └── check_updates.py          # Verificação de atualizações
├── docs/
│   └── confluence-template.md    # Template padrão para páginas Confluence
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Módulos

- **Dashboard** — métricas de cobertura, revisões pendentes, softwares sem owner
- **Catálogo de Softwares** — cards por categoria, busca, filtros, ficha técnica completa
- **Procedimentos Operacionais** — documentação de processos: onboarding, formatação, atribuição etc.
- **Instalações** — VPN, Amazon S3, TeamViewer, Office 365, View Argonaut e outros
- **Inventário** — scan automático de pastas de instaladores via script Python
- **Governança** — status, responsáveis, datas de revisão, criticidade

---

## Execução Local

### 1. Clonar o repositório

```bash
git clone https://github.com/arsgoliveira/controle-documentacao-ti.git
cd controle-documentacao-ti
```

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Iniciar o servidor

```bash
python backend/app.py
```

### 4. Acessar o portal

```
http://localhost:5000
```

---

## Scripts de Automação

### Inventário de pastas de instaladores

```bash
python scripts/scan_repo.py --path "\\servidor\Programas" --output data/inventario.csv
```

### Verificação de atualizações

```bash
python scripts/check_updates.py
```

---

## Categorias de Softwares

| Categoria | Descrição |
|-----------|-----------|
| `campo` | Programas utilizados pelos técnicos de campo |
| `dados` | Ferramentas de Dev e banco de dados |
| `acesso` | Soluções de acesso remoto e suporte |
| `gerais` | Softwares de uso geral |
| `drivers` | Drivers e dependências |

## Status de Documentos

| Status | Descrição |
|--------|-----------|
| `homologado` | Versão validada e aprovada pela TI |
| `validacao` | Em processo de teste e aprovação |
| `obsoleto` | Descontinuado — manter apenas para referência |

---

## Governança Documental

Cada software e procedimento deve conter:

- **Responsável (owner)** — profissional responsável pela manutenção
- **Criticidade** — Alta / Média / Baixa
- **Periodicidade de revisão** — 90 / 180 / 365 dias
- **Versão homologada** — versão oficial aprovada pela TI
- **Status** — Homologado / Em Validação / Obsoleto

---

## Roadmap

- [ ] Migração de JSON para SQLite
- [ ] Autenticação corporativa (LDAP/AD)
- [ ] Upload de instaladores via interface
- [ ] Verificação automática de atualização por software
- [ ] Integração com API do Confluence
- [ ] Integração com Jira Service Management
- [ ] Dashboard Power BI via export CSV
- [ ] Notificações de revisão por e-mail

---

**Hidromares · Tecnologia da Informação**
