
# DIO Agent - Especialização em Análise de Vulnerabilidades

## Sobre o projeto

Este projeto consiste na evolução do DIO Agent, adicionando uma especialização em Segurança da Informação e Análise de Vulnerabilidades.

O objetivo é permitir que o agente analise códigos e sistemas, identifique possíveis falhas de segurança, avalie riscos e recomende medidas de correção.

## Especialização desenvolvida

Foi criada a skill `vulnerability-analysis`, responsável por orientar o agente durante análises de segurança.

Principais funcionalidades:

- Identificação de possíveis vulnerabilidades.
- Análise de SQL Injection e XSS.
- Avaliação de falhas de autenticação.
- Identificação de exposição de informações sensíveis.
- Classificação de riscos por severidade.
- Recomendações de correção e prevenção.

## Arquivos criados

- `skills/vulnerability-analysis/SKILL.md`: instruções e processo de análise de vulnerabilidades.
- `skills/vulnerability-analysis/README.md`: documentação da especialização.
- `agent/knowledge/security-basics.md`: conceitos fundamentais de segurança da informação.

## Arquivos modificados

- `agent/persona.md`: inclusão de orientações sobre segurança e análise de vulnerabilidades.
- `AGENTS.md`: registro da nova skill na tabela de habilidades disponíveis.

## Testes realizados

A especialização foi testada utilizando o Hermes Agent.

### Teste de contexto e autorização

O agente solicitou informações sobre:
- Aplicação que seria analisada.
- Ambiente de execução.
- Objetivo da análise.
- Autorização para realizar os testes.

### Teste de análise de código

Foi realizada uma análise estática de `agent/knowledge/app.py`.

O agente identificou pontos de atenção relacionados à proteção do banco SQLite e à ausência de limitação de tentativas de login.

Também reconheceu controles positivos, como:
- Consultas SQL parametrizadas.
- Hash de senhas com PBKDF2-HMAC-SHA256.
- Salt aleatório.
- Comparação segura de hashes.

A análise não encontrou evidências de SQL Injection ou armazenamento de senhas em texto claro no código analisado.

### Aplicação da skill

O Hermes leu explicitamente o arquivo `SKILL.md` e reorganizou a análise seguindo o formato definido na especialização:

1. Resumo.
2. Vulnerabilidades.
3. Evidências.
4. Riscos.
5. Correções.
6. Validação.

## Melhoria implementada

A principal melhoria foi adicionar um fluxo estruturado de análise de vulnerabilidades.

O agente passou a priorizar a compreensão do ambiente e a confirmação de autorização antes de sugerir comandos ou testes, além de apresentar evidências e recomendações defensivas.

## Como executar

1. Instale e configure o Hermes Agent.
2. Clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
hermes
```

5. Solicite uma análise de vulnerabilidades e informe o contexto do ambiente.

## Tecnologias e ferramentas

- Python
- Hermes Agent
- Markdown
- Git e GitHub
- SQLite

## Objetivo educacional

Projeto desenvolvido para fins de aprendizado em Segurança da Informação, análise de código e desenvolvimento seguro.
