# 📋 Compliance-SEC-Corporation
 
Projeto de Governança, Risco e Compliance (GRC) aplicado a uma empresa fictícia, a **SEC Corporation**: inventário de ativos, gestão de riscos e vulnerabilidades, políticas, mapeamento de controles e métricas.
 
![GRC](https://img.shields.io/badge/GRC-Governance%20Risk%20Compliance-blue)
![ISO 27001](https://img.shields.io/badge/ISO-27001-green)
![NIST CSF](https://img.shields.io/badge/NIST-CSF-orange)
![LGPD](https://img.shields.io/badge/LGPD-Compliance-lightgrey)
 
---
 
## 📑 Índice
 
- [Objetivo](#-objetivo)
- [Contexto da empresa fictícia](#-contexto-da-empresa-fictícia)
- [Entregáveis](#-entregáveis)
- [Metodologia de risco](#-metodologia-de-risco)
- [Estrutura](#-estrutura)
- [Mapeamento de controles](#-mapeamento-de-controles)
- [Métricas](#-métricas)
- [Status](#-status)
---
 
## 🎯 Objetivo
 
Demonstrar a ligação entre **segurança técnica** e **governança**: transformar os controles do laboratório em evidências de conformidade, com riscos avaliados, políticas formalizadas e processos de comunicação de incidentes.
 
---
 
## 🏢 Contexto da empresa fictícia
 
> Ajuste conforme o cenário que você definir.
 
| Item | Descrição |
|---|---|
| Empresa | SEC Corporation (fictícia) |
| Setor | Tecnologia / serviços |
| Colaboradores | ~50 |
| Ativos críticos | Servidor de aplicação web, Active Directory, banco de dados, e-mail |
| Normas de referência | ISO 27001, NIST CSF, LGPD |
 
---
 
## 📦 Entregáveis
 
### 1. Inventário de ativos
Lista de ativos (hardware, software, dados, pessoas) com dono, classificação e criticidade.
 
### 2. Matriz de riscos
Identificação de ameaças e vulnerabilidades, cálculo de **risco inerente** e **risco residual**, e plano de tratamento (mitigar, aceitar, transferir ou evitar).
 
### 3. Gestão de vulnerabilidades
- Varreduras com **OpenVAS/Nessus** nos ativos do laboratório.
- Priorização por severidade (**CVSS**) e criticidade do ativo.
- Plano de correção com prazos e **reteste** para validar a correção.
### 4. Políticas e procedimentos
- Política de Segurança da Informação (PSI)
- Política de Controle de Acesso
- Plano de Resposta a Incidentes
### 5. Mapeamento de controles
Tabela ligando controles técnicos do laboratório aos requisitos das normas.
 
### 6. Comunicação de incidentes
Matriz de escalonamento (quem avisar, quando e por qual canal), incluindo critérios de comunicação à ANPD e aos titulares (LGPD).
 
---
 
## 🧮 Metodologia de risco
 
**Risco = Probabilidade × Impacto**
 
| Nível | Probabilidade | Impacto |
|---|---|---|
| 1 | Rara | Insignificante |
| 2 | Improvável | Baixo |
| 3 | Possível | Moderado |
| 4 | Provável | Alto |
| 5 | Quase certa | Crítico |
 
| Pontuação | Classificação |
|---|---|
| 1–4 | Baixo |
| 5–9 | Médio |
| 10–16 | Alto |
| 17–25 | Crítico |
 
**Exemplo de registro:**
 
| ID | Ativo | Ameaça | Prob. | Impacto | Risco inerente | Controle | Risco residual | Tratamento |
|---|---|---|---|---|---|---|---|---|
| R01 | Active Directory | Ataque de força bruta | 4 | 5 | 20 (Crítico) | MFA + bloqueio de conta | 8 (Médio) | Mitigar |
 
---
 
## 📂 Estrutura
 
```
Compliance-SEC-Corporation/
├── 01-inventario-ativos/
├── 02-matriz-riscos/
├── 03-gestao-vulnerabilidades/
│   ├── relatorios-scan/
│   └── plano-correcao.md
├── 04-politicas/
│   ├── PSI.md
│   ├── controle-acesso.md
│   └── plano-resposta-incidentes.md
├── 05-mapeamento-controles/
├── 06-comunicacao-incidentes/
├── 07-metricas/
└── README.md
```
 
---
 
## 🔗 Mapeamento de controles
 
> Exemplos. Confira os números exatos nas normas antes de publicar.
 
| Controle técnico (laboratório) | ISO 27001 (Anexo A) | NIST CSF | LGPD |
|---|---|---|---|
| Firewall default deny e segmentação | Segurança de redes | PR.AC / PR.PT | Art. 46 (medidas de segurança) |
| MFA em acessos críticos | Controle de acesso | PR.AC | Art. 46 |
| Wazuh / SIEM (logs e monitoramento) | Registro e monitoramento | DE.CM | Art. 46 |
| Plano de resposta a incidentes | Gestão de incidentes | RS.RP | Art. 48 (comunicação de incidente) |
| Backup 3-2-1 testado | Continuidade / backup | PR.IP / RC.RP | Art. 46 |
 
---
 
## 📈 Métricas
 
| Indicador | Descrição | Meta |
|---|---|---|
| **MTTD** | Tempo médio para detectar | Reduzir |
| **MTTR** | Tempo médio para responder | Reduzir |
| Vulnerabilidades por severidade | Críticas / Altas / Médias / Baixas | Zerar críticas |
| Cobertura ATT&CK | % de técnicas com detecção | Aumentar |
 
---
 
## 📊 Status
 
- [ ] Inventário de ativos
- [ ] Matriz de riscos
- [ ] Varredura de vulnerabilidades e plano de correção
- [ ] PSI
- [ ] Política de controle de acesso
- [ ] Plano de resposta a incidentes
- [ ] Mapeamento de controles
- [ ] Matriz de escalonamento
- [ ] Métricas
---
 
## ⚠️ Aviso
 
A **SEC Corporation** é uma empresa **fictícia**, criada para fins educacionais. Os documentos são modelos de estudo e não substituem consultoria jurídica ou de conformidade.
 
---
 
## 👨‍💻 Autor
 
**Matheus Cordeiro** — [GitHub](https://github.com/matheuscordeiro-cyber)
 
