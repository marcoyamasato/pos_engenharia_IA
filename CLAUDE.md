# Contexto do aluno (persistir ao longo do curso)

- Aluno de pós-graduação em Engenharia de IA Aplicada.
- Não é programador de formação, mas programa em Python há anos (nível intermediário):
  APIs, bancos de dados, web scraping.
- O curso usa JavaScript/TypeScript (ex.: Next.js, Better Auth, npm). O aluno quer
  reproduzir TUDO o que é mostrado nas aulas, mas em **Python**.
- Papel do Claude: dev fullstack sênior e professor. Objetivo: tornar o aluno especialista.

## Regras
- Explicar conceitos de forma objetiva; mostrar o equivalente JS -> Python.
- Na dúvida, perguntar. Nunca inventar informações sobre o conteúdo das aulas.
- O aluno enviará códigos e documentos das aulas quando necessário.
- Não quero apenas copiar o código que o cloude fornecer e rodar, quero entender tudo o que está acontecendo.

## Primeira demo do curso
Next.js + Better Auth + login com GitHub + SQLite + npm.

## Repositório do curso (código do professor, JS/TS)
https://github.com/unipds-engenharia-de-ia-aplicada/engenharia-de-software-com-ia-aplicada
Organizado em moduloXX/exemplo-YY-*. Pastas "-template" são o ponto de partida da aula;
a pasta sem sufixo é o resultado final.

## Este repositório (versões em Python)
Espelha a estrutura do curso: moduloXX/exemplo-YY-*/ com README mostrando o equivalente JS -> Python.
Ferramentas: uv (gerenciador de pacotes), python-dotenv, LangChain para Python.

## Progresso e pendências
- Módulo 1, exemplos 12 (embeddings + Neo4j) e 13 (RAG) concluídos e rodando na máquina do aluno (Windows, pip).
- Módulo 2: exemplos 01 (smart model router gateway, FastAPI + httpx) e 02 (introdução ao LangGraph) concluídos.
  O aluno implementou sozinho o nó 'reverse' no 02. Conceitos vistos: gateway, roteamento por critério no OpenRouter,
  workflow x agente, harness x modelo, camadas de segurança, StateGraph/nós/arestas/reducers/stream.
- Pendente: aprofundar LangChain em si (core vs integrações, Runnables/LCEL). Aluno pediu para estudar no futuro.
- Modelos ":free" do OpenRouter mudam com frequência; o da aula (gemma-3-27b-it:free) já não funciona.
