# Inventário de ativos — exemplo fictício

Os 40 registros abaixo são placeholders de cenário e precisam ser substituídos por descoberta e validação dos donos. CIA usa escala 1 (baixo) a 5 (muito alto).

| ID | Nome | Tipo | Dono | Localização | Classificação | Criticidade | CIA C/I/A | Dependências |
|---|---|---|---|---|---|---:|---|---|
| A001 | Tenant Microsoft 365 | SaaS | TI/Cloud | Nuvem | Confidencial | 5 | 5/5/4 | IdP, DNS, backup |
| A002 | Entra ID corporativo | Identidade | IAM | Nuvem | Restrita | 5 | 5/5/5 | MFA, endpoints, SaaS |
| A003 | ERP financeiro | Aplicação | Financeiro/TI | Nuvem | Confidencial | 5 | 4/5/5 | IdP, banco, cloud |
| A004 | CRM de clientes | Aplicação | Comercial | Nuvem | Confidencial | 5 | 4/4/4 | IdP, M365 |
| A005 | Service desk | Aplicação | Operações | Nuvem | Confidencial | 4 | 4/4/4 | IdP, e-mail |
| A006 | Repositório Git | Aplicação | Engenharia | Nuvem | Confidencial | 5 | 4/5/4 | SSO, CI/CD |
| A007 | Runner CI/CD | Servidor | Engenharia | Cloud produção | Restrita | 5 | 4/5/5 | Git, secrets, cloud |
| A008 | Cluster produção | Nuvem | CloudOps | Cloud produção | Restrita | 5 | 5/5/5 | IAM, KMS, monitoramento |
| A009 | Bucket backups imutáveis | Dados | CloudOps | Cloud secundária | Restrita | 5 | 5/5/5 | KMS, IAM |
| A010 | Data warehouse | Dados | BI | Cloud produção | Confidencial | 4 | 4/4/4 | CRM, ERP, IAM |
| A011 | Laptop executivo 01 | Endpoint | Diretoria | Remoto | Confidencial | 4 | 3/4/4 | IdP, EDR |
| A012 | Laptop financeiro 01 | Endpoint | Financeiro | Escritório A | Restrita | 5 | 4/5/4 | IdP, ERP |
| A013 | Laptop RH 01 | Endpoint | RH | Escritório B | Restrita | 5 | 5/5/3 | IdP, RHIS |
| A014 | Laptop engenharia 01 | Endpoint | Engenharia | Remoto | Confidencial | 4 | 3/5/4 | IdP, Git |
| A015 | Laptop atendimento 01 | Endpoint | Suporte | Escritório A | Confidencial | 4 | 4/4/4 | IdP, service desk |
| A016 | Laptop atendimento 02 | Endpoint | Suporte | Remoto | Confidencial | 3 | 3/3/3 | IdP, service desk |
| A017 | Estação SOC | Endpoint | Segurança | Escritório A | Restrita | 5 | 5/5/4 | SIEM, IdP |
| A018 | Servidor Wazuh | Servidor | Segurança | Cloud produção | Restrita | 5 | 4/5/4 | IAM, logs, backup |
| A019 | Firewall escritório A | Rede | Infra | Escritório A | Interna | 4 | 3/4/5 | WAN, VPN |
| A020 | Firewall escritório B | Rede | Infra | Escritório B | Interna | 4 | 3/4/5 | WAN, VPN |
| A021 | VPN corporativa | Rede | Infra | Nuvem | Restrita | 5 | 5/5/5 | IdP, MFA, firewall |
| A022 | DNS recursivo seguro | Rede | Infra | Cloud produção | Interna | 4 | 2/3/5 | Firewall, IdP |
| A023 | PKI e certificados | Identidade | Segurança | Cloud produção | Restrita | 5 | 5/5/4 | KMS, HSM |
| A024 | Cofre de segredos | Aplicação | Segurança | Cloud produção | Restrita | 5 | 5/5/4 | IAM, KMS |
| A025 | Serviço de e-mail | SaaS | TI | Nuvem | Confidencial | 5 | 4/5/5 | IdP, DNS, gateway |
| A026 | Gateway de e-mail | SaaS | Segurança | Nuvem | Confidencial | 4 | 3/4/4 | M365, DNS |
| A027 | MFA/FIDO2 tokens | Identidade | IAM | Escritório/Remoto | Restrita | 5 | 5/5/4 | Entra ID |
| A028 | Banco RH | Dados | RH/TI | Cloud produção | Restrita | 5 | 5/5/4 | RHIS, KMS |
| A029 | Banco CRM | Dados | Comercial/TI | Cloud produção | Confidencial | 5 | 4/5/4 | CRM, KMS |
| A030 | Logs de auditoria | Dados | Segurança | Cloud produção | Restrita | 5 | 4/5/4 | SIEM, storage imutável |
| A031 | Dados de clientes/contactos | Dados | DPO/Comercial | CRM | Confidencial | 5 | 5/5/4 | CRM, M365 |
| A032 | Dados de colaboradores | Dados | DPO/RH | RHIS | Restrita | 5 | 5/5/3 | RHIS, IdP |
| A033 | Contrato de telecom | Terceiro | Compras | Fornecedor | Interna | 3 | 2/3/3 | VPN, WAN |
| A034 | Provedor cloud primário | Terceiro | CloudOps | Nuvem | Restrita | 5 | 5/5/5 | A008,A009 |
| A035 | Provedor de folha | Terceiro | RH | Nuvem | Restrita | 4 | 4/4/4 | A032, IdP |
| A036 | Equipe de atendimento | Pessoas | Operações | Híbrido | Interna | 4 | 3/4/4 | A005,A025 |
| A037 | Administradores IAM | Pessoas | Segurança | Híbrido | Restrita | 5 | 5/5/5 | A002,A023 |
| A038 | Chaves KMS | Criptografia | CloudOps | Cloud produção | Restrita | 5 | 5/5/5 | A008,A009,A024 |
| A039 | Sala técnica escritório A | Instalação | Infra | Escritório A | Interna | 3 | 2/3/3 | A019,A018 |
| A040 | Plano de continuidade | Processo | Continuidade | Híbrido | Interna | 5 | 3/4/5 | A008,A009,A034 |
