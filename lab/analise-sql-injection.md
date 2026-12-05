# Análise de vulnerabilidade: SQL Injection em `app.py`

Análise do arquivo [app.py](app.py) e da versão corrigida em [app_corrigido.py](app_corrigido.py).

Teste: as mesmas entradas foram passadas às duas versões. A original aceita as duas entradas maliciosas como login válido, e a corrigida recusa as duas. A senha correta continua funcionando:

| Entrada | `app.py` | `app_corrigido.py` |
|---|---|---|
| senha correta | ✅ entra | ✅ entra |
| senha errada | ❌ nega | ❌ nega |
| `admin' --` | ⚠️ **entra** | ❌ nega |
| senha `' OR '1'='1` | ⚠️ **entra** | ❌ nega |

## Resumo

A falha é **SQL Injection** (CWE-89), em [app.py:19](app.py#L19). O código monta o comando SQL colando o que a pessoa digitou direto no texto, com f-string. Assim, o banco não consegue separar o que é **comando** do que é **dado**.

## Como seria explorada

Pense num formulário em papel em que alguém escreve uma ordem nova no campo "nome". A pessoa digita:

- **Usuário:** `admin' --`

O SQL vira:

```sql
SELECT * FROM usuarios WHERE usuario = 'admin' --' AND senha = '...'
```

A aspa fecha o texto antes da hora. O `--` abre um comentário em SQL, então todo o resto é ignorado, inclusive a checagem da senha. Resultado: entra como `admin` sem saber a senha.

O payload `' OR '1'='1` no campo senha funciona por outro caminho. Ele deixa a condição do `WHERE` sempre verdadeira.

## Impacto e severidade

- **Impacto:** contorna a autenticação. Em versões mais completas do ataque, também dá para ler, alterar ou apagar dados. Isso fere **confidencialidade** e **integridade**, e pode chegar à **disponibilidade**.
- **Probabilidade:** alta. A técnica é muito conhecida, existem ferramentas automáticas para ela e não exige login.
- **Severidade: Crítica.** Junta exploração trivial, nenhum pré-requisito e impacto direto na conta de administrador.

## Referências

- **MITRE ATT&CK:** [T1190 – Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/). Essa técnica cobre a exploração de falhas em aplicações expostas, e o SQL Injection aparece nela como exemplo. Depois de entrar, o atacante age como um usuário legítimo, o que se aproxima de **T1078 – Valid Accounts**.
- **OWASP Top 10:** categoria **Injection**.

## Investigação (como um profissional acharia isso)

1. **Seguir a entrada do usuário** desde o `input()` até onde ela é usada. Aqui ela chega direto no `execute()`.
2. **Procurar padrões perigosos**: f-string, `+` ou `.format()` montando SQL. Ferramentas de análise estática (SAST), como o Bandit para Python, apontam isso sozinhas: regra B608.
3. **Testar no laboratório** com uma aspa simples (`'`). Se aparecer erro de sintaxe SQL, a entrada está chegando crua ao banco.

## Correção

O que mudou em [app_corrigido.py](app_corrigido.py) e por quê:

1. **Consulta parametrizada (`?`)**. É a correção principal. O valor vai separado do comando, então aspas e `--` viram texto comum. Escapar caracteres na mão não substitui isso.
2. **Senha com hash e salt (PBKDF2)**. O original guardava `S3nh@Forte` em texto puro. Se o banco vazasse, todas as senhas ficariam expostas.
3. **`hmac.compare_digest`**. Compara o hash sempre no mesmo tempo, para que o tempo de resposta não dê pistas.
4. **Hash calculado também quando o usuário não existe**. Assim fica mais difícil descobrir quais usuários existem pelo tempo de resposta.
5. **Limite de tamanho, `getpass` e mensagem genérica de erro**. São defesas extras, de baixo custo.

## Aprendizado

**Dado nunca vira código.** Sempre que a entrada do usuário entra num interpretador (SQL, shell, HTML), use o mecanismo que mantém dado e comando separados. Esse cuidado vale para toda a família de Injection, não só para SQL.

Para aprofundar, vale procurar na DIO Cursos e Desafios de Projeto de segurança de aplicações ou de Python com banco de dados.

## Para fixar

A correção principal foi trocar a f-string pelo `?`. Consegue explicar, com suas palavras, **por que** o `?` impede que o `admin' --` funcione?
