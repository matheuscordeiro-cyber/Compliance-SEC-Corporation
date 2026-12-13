# Matriz de riscos — fictícia

Escala e scores são dados inventados para exercício; validar com donos e apetite aprovado. Inerente = probabilidade × impacto. Residual é hipótese após controles descritos, não medida real.

| ID | Ameaça/risco | Vulnerabilidade | Ativo | P | I | Severidade | Inerente | Controle existente | Residual | Tratamento | Responsável | Prazo |
|---|---|---|---|---:|---:|---|---:|---|---:|---|---|---|
| R01 | Ransomware em endpoint: Malware/criminoso | EDR desatualizado ou macro sem controle | A012 | 4 | 5 | Crítico | 20 | EDR, backup, MFA | 12 | Reduzir | Segurança | 2027-03-31 |
| R02 | Comprometimento de identidade cloud: Roubo de sessão/credencial | MFA incompleto e sessão longa | A002 | 4 | 5 | Crítico | 20 | MFA parcial, logs | 12 | Reduzir | IAM | 2027-02-28 |
| R03 | Exposição pública de bucket: Erro de configuração | Política permissiva e revisão incompleta | A009 | 3 | 5 | Alto | 15 | Block public access planejado | 8 | Reduzir | CloudOps | 2027-02-15 |
| R04 | Phishing de colaborador: Engenharia social | Treinamento irregular e filtro insuficiente | A025 | 4 | 4 | Alto | 16 | Gateway, awareness anual | 9 | Reduzir | Segurança | 2027-03-15 |
| R05 | Vazamento de dado de RH: Acesso indevido interno | Perfis amplos e logging incompleto | A032 | 3 | 5 | Alto | 15 | RBAC parcial, NDA | 8 | Reduzir | RH/DPO | 2027-04-30 |
| R06 | Indisponibilidade do provedor cloud: Falha regional/fornecedor | Dependência concentrada sem teste de recuperação | A034 | 3 | 5 | Alto | 15 | SLA, backup parcial | 8 | Mitigar | CloudOps | 2027-05-31 |
| R07 | Exfiltração por conta privilegiada: Abuso de privilégio | Contas permanentes e sem PAM | A037 | 3 | 5 | Alto | 15 | MFA, revisão semestral | 8 | Reduzir | IAM | 2027-04-15 |
| R08 | Vulnerabilidade crítica sem patch: Exploração de falha conhecida | Inventário e SLA de patch incompletos | A008 | 4 | 5 | Crítico | 20 | Scanner mensal | 12 | Reduzir | CloudOps | 2027-03-10 |
| R09 | Indisponibilidade de CRM: Ataque/erro operacional | Plano de continuidade sem ensaio | A004 | 3 | 4 | Alto | 12 | SLA e backup diário | 6 | Mitigar | Comercial/TI | 2027-06-30 |
| R10 | Perda de logs de auditoria: Erro/ator malicioso | Retenção e imutabilidade insuficientes | A030 | 3 | 4 | Alto | 12 | SIEM centralizado parcial | 6 | Reduzir | Segurança | 2027-04-01 |
| R11 | Abuso de acesso de fornecedor: Terceiro comprometido | Revisão de contrato e acesso temporário insuficientes | A035 | 3 | 5 | Alto | 15 | NDA e MFA fornecedor | 8 | Reduzir | Compras | 2027-05-15 |
| R12 | Roubo/perda de laptop remoto: Perda física | Criptografia/MDM não verificados em todos dispositivos | A014 | 3 | 4 | Alto | 12 | MDM parcial, bloqueio | 6 | Reduzir | TI Endpoint | 2027-02-28 |
| R13 | Falha de restauração de backup: Erro de cópia/corrupção | Teste de restore irregular | A009 | 3 | 5 | Alto | 15 | Cópias 3-2-1 parcialmente | 8 | Reduzir | CloudOps | 2027-03-31 |
| R14 | Conta de serviço comprometida: Segredo exposto | Rotação e vault coverage incompletos | A024 | 3 | 5 | Alto | 15 | Cofre para sistemas críticos | 8 | Reduzir | Engenharia | 2027-04-30 |
| R15 | Erro de deploy em produção: Mudança não aprovada | Segregação CI/CD insuficiente | A007 | 3 | 4 | Alto | 12 | Pull request, revisão parcial | 6 | Reduzir | Engenharia | 2027-04-15 |
| R16 | Ataque DDoS ao portal: Ataque de disponibilidade | Proteção de borda insuficiente | A008 | 3 | 4 | Alto | 12 | Rate limit básico | 6 | Mitigar | CloudOps | 2027-05-31 |
| R17 | Falha de MFA de contingência: Indisponibilidade/lockout | Procedimento break-glass não testado | A027 | 2 | 5 | Alto | 10 | Contas de emergência lacradas | 4 | Reduzir | IAM | 2027-02-15 |
| R18 | Uso indevido de dado de cliente: Acesso excessivo | Classificação/retenção não aplicada | A031 | 3 | 5 | Alto | 15 | Termos e RBAC parcial | 8 | Reduzir | DPO/Comercial | 2027-04-30 |
| R19 | Vazamento por e-mail incorreto: Erro humano | DLP e confirmação de destinatário não configurados | A025 | 3 | 4 | Alto | 12 | Gateway e treinamento | 6 | Reduzir | TI | 2027-05-15 |
| R20 | Comprometimento de runner CI/CD: Supply chain | Runner persistente com permissão ampla | A007 | 3 | 5 | Alto | 15 | Isolamento parcial | 8 | Reduzir | Engenharia | 2027-04-30 |
| R21 | Abuso de DNS/túnel: Ameaça externa | Filtragem e análise DNS incompletas | A022 | 3 | 3 | Médio | 9 | Resolvedor central | 4 | Reduzir | Infra | 2027-05-01 |
| R22 | Exposição de chave criptográfica: Erro de gestão | Rotação e segregação HSM/KMS insuficientes | A038 | 2 | 5 | Alto | 10 | KMS e ACL | 4 | Reduzir | CloudOps | 2027-04-30 |
| R23 | Indisponibilidade de VPN: Falha técnica/ataque | Ponto único e capacidade sem teste | A021 | 3 | 4 | Alto | 12 | Alta disponibilidade parcial | 6 | Mitigar | Infra | 2027-06-30 |
| R24 | Acesso indevido de ex-colaborador: Falha de offboarding | Revogação manual não automatizada | A002 | 3 | 5 | Alto | 15 | Checklist RH/TI | 8 | Reduzir | RH/IAM | 2027-02-28 |
| R25 | Descarte inadequado de mídia: Erro/roubo | Ciclo de vida de mídia não formalizado | A039 | 2 | 4 | Médio | 8 | Criptografia de disco | 3 | Reduzir | Infra | 2027-06-30 |
| R26 | Fraude em pagamento: Engenharia social/abuso | Dupla aprovação não aplicada a todos fluxos | A003 | 3 | 5 | Alto | 15 | Limites e conciliação | 8 | Reduzir | Financeiro | 2027-03-31 |
| R27 | Falha de sincronização de horário: Erro de configuração | Fontes NTP divergentes | A030 | 2 | 3 | Médio | 6 | NTP cloud | 2 | Reduzir | Infra | 2027-02-15 |
| R28 | Violação de privacidade em analytics: Uso secundário incompatível | Base legal/transparência não revisadas | A010 | 2 | 4 | Médio | 8 | DPO consultado por demanda | 3 | Reduzir | DPO/BI | 2027-06-30 |
| R29 | Incidente físico em sala técnica: Incêndio/água/acesso | Monitoramento e contingência limitados | A039 | 2 | 4 | Médio | 8 | Controle de acesso | 3 | Mitigar | Facilities | 2027-05-31 |
| R30 | Ataque a fornecedor crítico: Supply chain cloud | Avaliação de segurança periódica insuficiente | A034 | 3 | 5 | Alto | 15 | SLA e due diligence inicial | 8 | Reduzir | Compras/Segurança | 2027-06-30 |
