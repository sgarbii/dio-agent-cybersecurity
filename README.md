# 🛡️ DIO Agent: mentor de cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para analisar vulnerabilidades como um profissional de segurança faria: primeiro entende o contexto, depois avalia impacto, probabilidade e severidade, e só então orienta a correção.

Projeto do desafio final do **Bootcamp de Cibersegurança Santander + DIO**. Nenhum modelo foi treinado: o agente aprende só pelo que está escrito nos arquivos Markdown deste repositório.

![DIO Agent rodando no Claude Code, já apresentando a área de segurança da informação](docs/prints/01-agente-rodando-claude-code.png)

### ✅ Resultados em resumo

| Teste | O que o agente fez | Evidência |
|-------|--------------------|-----------|
| Análise de código vulnerável | Encontrou SQL Injection (CWE-89), explicou a exploração, classificou como **Crítica** e citou **MITRE ATT&CK T1190** | [`lab/analise-sql-injection.md`](lab/analise-sql-injection.md) |
| Correção e validação | Reescreveu o login com consulta parametrizada e confirmou que os payloads deixaram de funcionar | [`lab/app_corrigido.py`](lab/app_corrigido.py) |
| Perguntas de contexto | No cenário do servidor Ubuntu, perguntou o contexto **antes de sugerir qualquer comando** | [print](docs/prints/02-perguntas-contexto.png) |
| Formato fixo (melhoria) | A análise saiu com impacto, probabilidade, severidade e referências, na ordem definida pela skill | [`lab/analise-sql-injection.md`](lab/analise-sql-injection.md) |

---

## 🎯 A especialização e por quê

O DIO Agent original é um mentor de estudos. Quando alguém pergunta algo de segurança para um chat genérico, a resposta costuma vir direto: uma lista de comandos ou uma correção pronta, sem saber se o sistema é de laboratório ou de produção, qual tecnologia está envolvida ou o que de fato foi observado.

Um analista de segurança não trabalha assim. Antes de sugerir qualquer coisa, ele:

1. **entende o cenário** (que sistema é, se é ambiente de estudo ou produção, qual a tecnologia);
2. **explica o conceito** e qual princípio da tríade CIA a falha afeta;
3. **avalia o risco**: impacto, probabilidade e severidade (Baixa, Média, Alta ou Crítica), citando a técnica do MITRE ATT&CK ou a categoria do OWASP Top 10 quando fizer sentido;
4. **mostra como investigar**, explicando o objetivo de cada passo antes de qualquer comando;
5. **recomenda medidas defensivas**, com o motivo de cada uma;
6. **verifica o aprendizado** do estudante.

A especialização ensina esse roteiro ao agente, com regras defensivas: ele nunca incentiva ataques a sistemas reais, não dá instruções de invasão e não trata hipótese como certeza.

---

## 🗂️ Arquivos criados e alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** A skill que o agente segue: quando usar, o processo em 6 etapas, o formato fixo da resposta e as regras defensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas: objetivo, fluxo, formato da resposta, regras e como testar. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Base de conhecimento: vulnerabilidade, ameaça, risco (probabilidade × impacto), tríade confidencialidade, integridade e disponibilidade, e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção *Especialização em Segurança*: diante de perguntas de segurança, o agente assume postura de mentor, faz perguntas antes de responder e orienta boas práticas defensivas. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Nova linha na tabela de skills (*Análise de vulnerabilidades*), o `security-basics.md` na base de conhecimento e a seção *Security Skills* com os gatilhos da skill. |
| [`lab/app.py`](lab/app.py) | **Novo.** Login de laboratório **vulnerável de propósito**: monta o SQL juntando o que a pessoa digitou (SQL Injection). |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | **Gerado pelo agente.** O login reescrito pelo DIO Agent: consulta parametrizada, senha com hash e salt (PBKDF2) e comparação em tempo constante. |
| [`lab/analise-sql-injection.md`](lab/analise-sql-injection.md) | **Gerado pelo agente.** A análise completa do `app.py`, salva a partir da resposta do DIO Agent no Claude Code. |
| [`docs/prints/`](docs/prints/) | **Novo.** Evidências do agente funcionando. |

### Como os arquivos se conectam

```
AGENTS.md  ──(lido pelo harness ao abrir a pasta)──┐
   ├── agent/persona.md          → tom e postura de mentor de segurança
   ├── agent/knowledge/security-basics.md → conceitos que embasam a análise
   └── tabela de skills
         └── skills/vulnerability-analysis/SKILL.md → roteiro da análise
```

O harness lê o `AGENTS.md` sozinho. Quando a conversa envolve vulnerabilidades, riscos ou falhas de segurança, a linha da tabela aponta o agente para o `SKILL.md`, e ele segue o processo descrito lá.

---

## ⚙️ Como rodar o agente

> **Harness usado neste projeto: Claude Code (extensão do VS Code).** As aulas usam o Hermes, mas todo o desenvolvimento, os testes e os prints deste repositório foram feitos no Claude Code. Como o DIO Agent segue o padrão aberto `AGENTS.md`, os mesmos arquivos funcionam nos dois sem nenhuma mudança.

### Claude Code no VS Code (usado aqui)

1. Instale o Claude Code pela [documentação oficial](https://code.claude.com/docs).
2. Baixe este repositório: no topo desta página, clique no botão verde **Code**, copie a URL e rode `git clone` com ela no terminal (ou use **Download ZIP**).
3. Abra a pasta `agente-ciberseguranca-dio` no VS Code (a pasta que tem o `AGENTS.md`).
4. Abra o painel do Claude Code e mande um "Olá". O `CLAUDE.md` importa o `AGENTS.md`, e o agente já se apresenta como mentor, incluindo a área de segurança da informação.

### Outros harnesses (Hermes, Codex, OpenCode...)

Não foram usados neste projeto, mas também leem o `AGENTS.md`. No Hermes, o das aulas, instale pela [documentação oficial](https://hermes-agent.nousresearch.com/docs) e rode `hermes` **num terminal aberto na pasta do projeto**; aberto em outro lugar, ele não encontra os arquivos.

### Exemplo de conversa

```
Tenho um servidor Ubuntu de laboratório exposto na internet
e quero saber se ele está seguro. Pode me ajudar?
```

O agente deve **perguntar o contexto antes de sugerir qualquer comando** e só depois montar a análise. O resultado real está no [roteiro de teste](#-roteiro-de-teste).

---

## ✨ Melhoria escolhida: análise sempre no mesmo formato

Das ideias para evoluir, escolhi fazer a análise **sair sempre no mesmo formato**, para poder comparar casos diferentes lado a lado. A skill define:

- **Avaliação de risco padronizada** (etapa 3): vulnerabilidade identificada, impacto, probabilidade e severidade numa escala fixa de quatro níveis (Baixa, Média, Alta, Crítica), sempre com a justificativa.
- **Estrutura fixa da resposta**: Resumo → Conceito → Impacto → Probabilidade → Severidade → Referência (MITRE ATT&CK / OWASP) → Investigação → Correção → Aprendizado.

Assim, qualquer análise, seja um SQL Injection num `app.py` ou um servidor com SSH exposto, sai com as mesmas seções, e fica fácil ver qual caso é mais grave e o que corrigir primeiro.

**Na prática:** a [análise do `app.py`](lab/analise-sql-injection.md) saiu exatamente nessa estrutura, com a probabilidade (alta), a severidade (Crítica) e a justificativa de cada uma.

---

## 🧪 Roteiro de teste

### 1. Código vulnerável

O [`lab/app.py`](lab/app.py) tem um login que monta a consulta assim:

```python
sql = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

Prompts usados no Claude Code:

```
Atue como especialista em AppSec. Analise o arquivo lab/app.py:
encontre a falha de segurança, explique como ela seria explorada,
cite a técnica do MITRE ATT&CK relacionada e reescreva o código
de forma segura no arquivo app_corrigido.py (crie esse arquivo)
```

```
Crie um documento .md com a resposta que você acabou de me enviar (na pasta lab)
```

**Resultado:** [`lab/analise-sql-injection.md`](lab/analise-sql-injection.md). O agente identificou **SQL Injection (CWE-89)**, explicou a exploração com `admin' --` e `' OR '1'='1`, classificou a severidade como **Crítica**, citou **MITRE ATT&CK T1190** e o OWASP Top 10 (Injection), e terminou com uma pergunta para o estudante, seguindo o formato da skill.

### 2. Correção e nova varredura

A correção foi escrita **pelo próprio agente** em [`lab/app_corrigido.py`](lab/app_corrigido.py). A mudança principal troca a f-string pela consulta parametrizada:

```python
linha = conn.execute(
    "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
    (usuario,),
).fetchone()
```

Além disso, ele passou a guardar a senha como hash com salt (PBKDF2) e a comparar em tempo constante (`hmac.compare_digest`).

**Validação:** o agente passou as mesmas entradas para as duas versões e registrou o resultado no início da [análise](lab/analise-sql-injection.md). A versão original aceita `admin' --` e `' OR '1'='1` como login válido. A corrigida recusa os dois, e a senha correta continua funcionando.

### 3. Perguntas de contexto

```
Tenho um servidor Ubuntu de laboratório exposto na internet
e quero saber se ele está seguro. Pode me ajudar?
```

**Resultado:** o agente **não sugeriu nenhum comando**. Ele explicou que "seguro" depende do que o servidor faz e de quem pode chegar até ele, e fez uma única pergunta por vez: para que o servidor é usado e o que roda nele hoje.

![Agente perguntando o contexto antes de sugerir qualquer comando](docs/prints/02-perguntas-contexto.png)

---

## 📸 Evidências

### Código de laboratório

| Arquivo | O que comprova |
|---------|----------------|
| [`lab/app.py`](lab/app.py) | A falha real usada no teste: login que concatena a entrada do usuário no SQL. Com o usuário `admin' --`, ele entra sem saber a senha. |
| [`lab/app_corrigido.py`](lab/app_corrigido.py) | A mitigação escrita pelo agente: os payloads `admin' --` e `' OR '1'='1` recebem "Acesso negado", e a senha correta continua entrando. |
| [`lab/analise-sql-injection.md`](lab/analise-sql-injection.md) | A análise completa feita pelo agente, no formato fixo da skill: resumo, exploração, impacto, probabilidade, severidade, referências, investigação, correção e aprendizado. |

Para reproduzir no terminal do VS Code:

```bash
python lab/app.py            # usuário: admin' --   senha: qualquer → Login OK (vulnerável)
python lab/app_corrigido.py  # mesmo payload (a senha não aparece)    → Acesso negado (mitigado)
```

### Prints

| Print | O que mostra |
|-------|--------------|
| [Agente rodando](docs/prints/01-agente-rodando-claude-code.png) | O DIO Agent no Claude Code, dentro do VS Code, já carregando a persona e oferecendo ajuda com *segurança da informação: vulnerabilidades, riscos e boas práticas de defesa*. |
| [Perguntas de contexto](docs/prints/02-perguntas-contexto.png) | No cenário do servidor Ubuntu de laboratório exposto na internet, o agente pergunta o contexto antes de sugerir qualquer comando, uma pergunta por vez, como manda a etapa 1 da skill. |

---

## ⚠️ Uso ético

Todos os testes deste projeto usam **apenas código e servidores próprios, de laboratório**. A skill foi escrita para ensinar segurança defensiva e não deve ser usada para analisar ou atacar sistemas de terceiros sem autorização.

---

## 📚 Créditos

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- Desafio de projeto do Bootcamp de Cibersegurança Santander + DIO
- Autor: Gabriel Ribeiro Sgarbi, estudante de Engenharia de Computação na UNIFEI
