## Descrição

<!-- Descreva claramente o que este PR faz e por quê -->

## Tipo de Mudança

- [ ] Bug fix (correção que não quebra compatibilidade)
- [ ] Nova feature (funcionalidade que não quebra compatibilidade)
- [ ] Breaking change (correção/feature que quebra compatibilidade)
- [ ] Documentação
- [ ] Refatoração / Limpeza
- [ ] CI / Build / Testes

## Checklist

- [ ] Título segue Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`)
- [ ] Commits são atômicos e claros
- [ ] CI passa localmente (Sigma, YARA, links, secrets)
- [ ] Documentação atualizada (README, docs/, comentários)
- [ ] Prints adicionados em `images/` e `CHECKLIST-PRINTS.md` atualizado (se aplicável)
- [ ] **Nenhum segredo** comitado (chaves, tokens, IPs públicos, credenciais)
- [ ] IPs de exemplo são RFC1918 (192.168.x.x, 10.x.x.x, 172.16-31.x.x)
- [ ] Dados sensíveis mascarados em logs/prints

## Testes Realizados

<!-- Descreva como testou: comandos, validações, ambiente -->

## Evidências (Prints)

<!-- Referencie prints em `images/` se aplicável -->

## Issues Relacionadas

Closes #<!-- issue number -->

---

**Revisores**: Por favor, verifiquem:
- [ ] Lógica correta e sem regressões
- [ ] Configurações seguras (deny-by-default, least privilege)
- [ ] Regras Sigma/YARA compilam e têm IDs únicos
- [ ] Documentação reflete a mudança