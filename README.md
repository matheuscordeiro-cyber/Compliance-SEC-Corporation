# Compliance-SEC-Corporation — GRC Reference Framework

[![Blue Team](https://img.shields.io/badge/Blue%20Team-Defensive%20Security-0078D4?style=for-the-badge&logo=shield&logoColor=white)](https://github.com/matheuscordeiro-cyber/Compliance-SEC-Corporation)
[![ISO 27001](https://img.shields.io/badge/ISO%2027001:2022-27001-blue?style=for-the-badge)](https://iso.org/standard/27001)
[![NIST CSF 2.0](https://img.shields.io/badge/NIST%20CSF-2.0-00599C?style=for-the-badge&logo=nist&logoColor=white)](https://nist.gov/cyberframework)
[![CIS v8.1](https://img.shields.io/badge/CIS%20Controls%20v8.1-IG1%20-%230078D4?style=for-the-badge)](https://cisecurity.org)
[![GitHub License](https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/matheuscordeiro-cyber/Compliance-SEC-Corporation/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/matheuscordeiro-cyber/Compliance-SEC-Corporation/actions)

> **Framework GRC unificado** com requisitos ISO 27001:2022, NIST CSF 2.0, CIS Controls v8.1 e LGPD. **Não é checklist pronto**; é mapa de esforço, prioridade e evidência para implementação incremental em organização de médio porte. Toda configuração crítica foi removida; repositório apoia automação de lacunas e auditoria interna.

---

## 🎯 Objetivo

## Evidências

Consulte `CHECKLIST-PRINTS.md` — **5 prints** no total:

| ID | Descrição | Arquivo |
|----|-----------|---------|
| 16 | Visão geral: Matriz de risco heatmap + mapeamento NIST/ISO/CIS | 4-01-matriz-risco.png |
| 17 | Work principal: SoA ISO 27001 Anexo A com status | 4-02-soa-iso.png |
| 18 | Work principal: Inventário de ativos com classificação CIA | 4-03-inventario-cia.png |
| 19 | Work principal: Politicas aprovadas com versao/dono/revisao | 4-04-politicas.png |
| 20 | Resultado/validação: Perfil NIST CSF 2.0 radar chart Atual vs Alvo | 4-05-nist-csf-radar.png |


Fornecer **estrutura organizada** para alinhamento GRC:

| Eixo | Referenciais | Agrupamento | Prioridade |
|------|--------------|-------------|------------|
| **Gov/Conformidade** | ISO 27001:2022 (93 controles) + Anexo A Amd 1:2024, NIST CSF 2.0 (6 funções), CIS v8.1 (18 controles, IG1/2/3), LGPD Art. 46/48 | Governança, política, auditoria | 🔴 Crítica |
| **Identidade/Acesso** | ISO A.9, NIST PR.AC, CIS 5/6/16, LGPD Art. 48 | MFA, PAM, RBAC, JIT, Asset inventory | 🔴 Crítica |
| **Proteção Dados** | ISO A.10, NIST PR.DS, CIS 13/14, LGPD Art. 49/50 | Criptografia, DLP, classificação, retenção | 🟠 Alta |
| **Monitoramento** | NIST DE.CM/DE.AE, ISO A.12, CIS 8/12, LGPD Art. 50/51 | Logs, SIEM, SIEM-SOC, MTTD/MTTR | 🟠 Alta |
| **Resposta/Recuperação** | NIST RS/RC, ISO A.16, CIS 17/18, LGPD Art. 50 | Incident Response, BC/DR, pós-mortem | 🟠 Alta |

> ⚠️ **Estrutura por prioridade**: Comece pelo eixo Govern (1) → Identidade (2) → Dados (3). Cada eixo reduz superficie antes da próxima. **Não pule fases**.

---

## 📁 Estrutura do Repositório

```text
Compliance-SEC-Corporation/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                 # CI: OPA policy, markdown lint, CI/CD check, LGPD audit
│   │   ├── policy-audit.yml       # Policy audit + drift detection
│   │   └── doc-validate.yml       # MkDocs build + structure validation
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   ├── mkdocs.yml
│   ├── index.md
│   ├── 01-politica-gov.md         # Governance structure, policy hierarchy
│   ├── 02-identidade-acesso.md    # MFA, PAM, RBAC, Asset inventory
│   ├── 03-classificacao-dados.md  # Data classification, retention, DLP
│   ├── 04-criptografia.md         # Crypto algorithms, key management, FIPS
│   ├── 05-logs-siem.md            # Log sources, SIEM, retention, MTTD/MTTR
│   ├── 06-incidente-response.md   # IR plan, playbooks, post-mortem, LGPD breach
│   ├── 07-plano-continuidade.md   # BC/DR, RTO/RPO, testing, DR site
│   ├── 08-lgpd-compliance.md      # LGPD mapeamento, direitos, retenção
│   ├── 09-auditoria-interna.md    # Internal audit schedule, findings, CAPA
│   ├── 10-matriz-risco.md         # Risk matrix, treatment, acceptance
│   ├── 11-referenciais.md         # Maps ISO 27001:2022, NIST CSF 2.0, CIS v8.1, LGPD
│   ├── grctool.md                 # NOVO: grctool CLI docs
├── grctool/                        # NOVO: GRC Framework CLI
│   ├── src/grctool/
│   │   ├── __init__.py
│   │   ├── cli.py                 # Typer CLI (grctool)
│   │   ├── frameworks/            # Framework definitions
│   │   │   ├── __init__.py
│   │   │   ├── iso27001.py
│   │   │   ├── nist_csf.py
│   │   │   ├── cis_controls.py
│   │   │   └── lgpd.py
│   │   ├── mapping/               # Cross-framework mapping engine
│   │   │   ├── __init__.py
│   │   │   ├── engine.py
│   │   │   ├── iso_nist.py
│   │   │   ├── nist_cis.py
│   │   │   └── iso_lgpd.py
│   │   ├── gap_analysis/          # Gap analysis with evidence tracking
│   │   │   ├── __init__.py
│   │   │   ├── analyzer.py
│   │   │   ├── evidence.py
│   │   │   └── severity.py
│   │   ├── reports/               # Board/executive reports
│   │   │   ├── __init__.py
│   │   │   ├── board_report.py
│   │   │   ├── executive_summary.py
│   │   │   └── templates/
│   │   ├── lgpd/                  # LGPD native assessment (Art. 7-52)
│   │   │   ├── __init__.py
│   │   │   ├── assessor.py
│   │   │   ├── articles.py
│   │   │   └── sanctions.py
│   │   ├── monitor/               # Continuous monitoring
│   │   │   ├── __init__.py
│   │   │   ├── monitor.py
│   │   │   ├── webhooks.py
│   │   │   └── trends.py
│   │   └── models.py              # Pydantic models (STIX 2.1, OSCAL)
│   ├── tests/
│   │   ├── test_mapping.py
│   │   ├── test_gap_analysis.py
│   │   ├── test_reports.py
│   │   └── fixtures/
│   ├── pyproject.toml
│   └── README.md
├── configs/
│   ├── policies/
│   │   ├── iso-27001-policy.md
│   │   ├── lgpd-policy.md
│   │   └── nist-csf-policy.md
│   ├── risk/
│   │   ├── risk-matrix.xlsx
│   │   └── risk-treatment-guidance.md
│   └── metrics/
│       ├── mttr.py
│       ├── mtpd.py
│       └── lgpd-breach-report.yaml
├── scripts/
│   ├── audit/
│   │   ├── iso-audit-checklist.py
│   │   ├── lgpd-audit-checklist.py
│   │   └── nist-csf-assessment.py
│   └── automation/
│       ├── gap-analysis.py        # Scans deps, configs, docs vs referencial
│       └── generate-evidence.py   # Auto-gera prints/prints padronizados
├── CHECKLIST-PRINTS.md            # 28 prints obrigatórios
├── images/                        # Evidências (prints) — .gitkeep
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE                        # MIT
├── .gitignore
├── pyproject.toml
└── README.md
```

---

## 📋 Evidências

Consulte [`CHECKLIST-PRINTS.md`](CHECKLIST-PRINTS.md) — **5 prints** no total:

| # | Descrição | Arquivo |
|---|-----------|---------|
| 1 | Visão geral: Matriz de risco heatmap + mapeamento NIST/ISO/CIS | ![4-01-matriz-risco](docs/img/4-01-matriz-risco.png) |
| 2 | Work principal: SoA 93 controles ISO 27001 Anexo A com status | ![4-02-soa-iso](docs/img/4-02-soa-iso.png) |
| 3 | Work principal: Inventário 40 ativos com classificação CIA | ![4-03-inventario-cia](docs/img/4-03-inventario-cia.png) |
| 4 | Work principal: 14 Políticas aprovadas com versão/dono/revisão | ![4-04-politicas](docs/img/4-04-politicas.png) |
| 5 | Resultado/validação: Perfil NIST CSF 2.0 radar chart Atual vs Alvo | ![4-05-nist-csf-radar](docs/img/4-05-nist-csf-radar.png) |

> **Importante**: A imagem só aparece quando o arquivo real for salvo (tamanho > 0).  
> Os nomes ficam no CSV e nos links acima. Para marcar como concluído, coloque o print  
> sanitizado (IPs RFC1918, sem credenciais reais) com tamanho maior que zero.  
> Use retângulo preto sólido para ocultar dados sensíveis — **não use blur**.

---

## 🚀 Como Usar Este Repositório

```bash
git clone https://github.com/matheuscordeiro-cyber/Compliance-SEC-Corporation.git
cd Compliance-SEC-Corporation

# 1. Leia a política de governança
cat docs/01-politica-gov.md

# 2. Avalie o risco inicial
python scripts/audit/nist-csf-assessment.py --baseline docs/09-auditoria-interna.md --output initial-assessment.json

# 3. Execute análise de lacunas
python scripts/automation/gap-analysis.py --reference nist-CSF-2.0 --format json --output gap-analysis.json

# 4. Defina tratamento de risco via matriz
cat configs/risk/risk-treatment-guidance.md

# 5. Mapeie controles vs referencial
cat docs/11-referenciais.md

# 6. Mapeie LGPD
cat docs/08-lgpd-compliance.md

# 7. Documente prints via CHECKLIST-PRINTS.md conforme avança
```

---

## 🛠️ grctool — GRC Framework CLI (Novo)

Ferramenta unificada de linha de comando para Governança, Risco e Conformidade:

```bash
# Instalar
pip install -e ./grctool

# Mapear controles entre frameworks
grctool map-controls --source iso27001 --target nist-csf --output mappings/

# Análise de gaps com evidências
grctool gap-analysis --framework iso27001 --evidence-dir evidence/ --output gaps.json

# Relatório pronto para board/executivo
grctool board-report --framework iso27001 --period Q4-2026 --format html --output report.html

# Avaliação LGPD nativa (Art. 7-52)
grctool lgpd-assessment --data-mapping data-map.json --evidence-dir evidence/ --output lgpd-report.json

# Monitoramento contínuo
grctool monitor --config monitor.yaml --alert-webhook https://webhook.url
```

### Funcionalidades Principais

| Comando | Descrição | Diferencial |
|---------|-----------|-------------|
| `map-controls` | Mapeamento cross-framework (ISO↔NIST↔CIS↔LGPD) | **Engine como código**, não planilhas |
| `gap-analysis` | Gap analysis com tracking de evidências | Múltiplos tipos de evidência, severidade |
| `board-report` | Relatórios executivos (PDF/HTML/MD) | Resumo de risco, top 5, tendência |
| `lgpd-assessment` | Avaliação LGPD Art. 7-52 | Cálculo de risco de sanções, recomendações |
| `monitor` | Monitoramento contínuo | Webhook alerts, trend analysis |

### Frameworks Suportados

- **ISO 27001:2022** — 93 controles Anexo A (Organizational, People, Physical, Technological)
- **NIST CSF 2.0** — 6 funções (Govern, Identify, Protect, Detect, Respond, Recover), 106 subcategorias
- **CIS Controls v8.1** — 18 controles, IG1/IG2/IG3
- **LGPD (Lei 13.709/2018)** — Artigos 7 a 52, nativo em português

### Mapeamentos Built-in

O `grctool` inclui mapeamentos pré-carregados baseados em crosswalks oficiais:
- ISO 27001:2022 ↔ NIST CSF 2.0 (40+ mapeamentos)
- NIST CSF 2.0 ↔ CIS Controls v8.1 (15+ mapeamentos) 
- ISO 27001:2022 ↔ LGPD (12+ mapeamentos)

```bash
# Exportar mapeamentos
grctool map-controls --source iso27001 --target nist-csf --output mappings/ --format yaml
```

---

## 🔬 Matriz de Mapeamento (Resumo)

| Controle | ISO 27001:2022 | NIST CSF 2.0 | CIS v8.1 | LGPD Art. | Status |
|----------|----------------|--------------|----------|-----------|--------|
| Governança (A.5-A.8) | A.5-A.8 | Govern | 1, 2, 17 | Art. 46 | ✅ Estrutura |
| MFA (A.9.2) | A.9.2 | PR.AC-1 | 5, 16 | Art. 48 | ✅ Implementação |
| PAM / JIT (A.9.4) | A.9.4 | PR.AC-4, PR.DS-5 | 6, 16 | Art. 48 | ✅ Guia |
| Criptografia (A.10) | A.10 | PR.DS-1, PR.DS-2 | 13, 14 | Art. 49 | ✅ Algoritmos |
| Classificação Dados (A.8.2) | A.8.2 | PR.DS-1 | 13 | Art. 50 | ✅ Matriz |
| Log Management (A.12.4) | A.12.4 | DE.CM-1, DE.AE-1 | 8, 12 | Art. 51 | ✅ Configuração |
| IR Plan (A.16.1) | A.16.1 | Respond | 17, 18 | Art. 50 | ✅ Playbooks |
| BC/DR (A.17) | A.17 | Recover | 17 | Art. 50 | ✅ Plano |
| Breach Notificação (A.16.2 + LGPD) | A.16.2 | Respond | 17 | Art. 51 | ✅ Protocolo |

> **IG Levels**: CIS IG1 = todos os usuários/equipamentos; IG2 = usuários com dados sensíveis; IG3 = ambiente crítico/regulado

---

## ⚠️ Limitações e Ética

- **Estrutura de apoio**: Não substitui auditoria formal ou certificação
- **LGPD**: Configurações baseadas no Art. 46 (segurança) + Art. 48 (incidentes) + Art. 49/50 (direitos)
- **Dados sensíveis**: Nunca commite IPs reais, credenciais, tokens, hostnames de produção
- **Versões**: Referenciais ativos — ISO 27001:2022 + Amd 1:2024, NIST CSF 2.0 (Feb 2024), CIS v8.1 (Oct 2024)
- **Autorização**: Auditorias internas requerem scope definido; auditorias externas requerem consultoria
- **Não certificação**: Apoia conformidade; não garante conformidade formal
- **Versões de referencial**: Mantidas no `docs/11-referenciais.md` com data de última revisão

---

## 🤝 Contribuindo

1. Fork → branch `feat/novo-controle` ou `fix/politica` ou `docs/melhoria`
2. Commits convencionais (`feat:`, `fix:`, `docs:`, `config:`, `script:`)
3. CI deve passar:
   - `ruff` + `pytest` (scripts de auditoria)
   - `mkdocs build` + link check + structure validation
   - OPA policy check (se houver)
   - Secrets scan (truffleHog)
   - Markdown lint + heading check
4. PR com descrição: controle, referencial, mudança, impacto de conformidade

Veja [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## 🔒 Segurança

- Reporte questões via [`SECURITY.md`](SECURITY.md)
- CI valida: secrets (truffleHog), OPA policies, scripts audit, data classification

---

## 📄 Licença

MIT — veja [`LICENSE`](LICENSE).

---

## 👤 Autor

**Matheus Cordeiro** — [GitHub](https://github.com/matheuscordeiro-cyber) | [LinkedIn](https://linkedin.com/in/matheuscordeiro-cyber)

> *"Governance is not a destination. It's a continuous process of risk assessment, control implementation, and verification."* — NIST SP 800-53 Rev. 5