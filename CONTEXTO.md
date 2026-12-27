# Contexto do Projeto — `mini-lab-tcego`

> Arquivo de transferência de contexto para continuar este laboratório em um novo chat sem perder o histórico do que já foi feito.

## 1. Objetivo
Mini laboratório prático local para **ver o código funcionando na prática** e depois **reproduzir de cabeça**, focado na prova objetiva e discursiva da banca **FCC — TCE-GO (TI Geral)**:
- **HTML5 & CSS3** (seletores, Flexbox, Grid, posicionamento, `z-index`, `overflow`)
- **JavaScript / Fetch API** (requisições assíncronas `GET`/`POST`, JSON, CORS)
- **Python** (API HTTP local + rotina *batch*)
- **Java** (estrutura mínima de API/POO)
- **Integração Web × Batch** (comunicação prática entre front-end, API e script batch)

## 2. Arquivos em `E:\Projetos\mini-lab-tcego`
| Arquivo | Função |
|---|---|
| `LEIAME.md` | Guia rápido inicial do laboratório |
| `api.py` | API HTTP local em Python (recebe/serve dados e integra com o front-end) |
| `batch.py` | Script batch em Python para exercitar comunicação batch × API/web |
| `ApiJava.java` | Exemplo mínimo em Java para leitura e treino de estrutura/sintaxe |
| `index.html` | Front-end web que envia/recebe dados via `fetch` para a API local |
| `layout.css` | Folha de estilos comentada linha a linha (prática de HTML/CSS padrão FCC) |
| `CONTEXTO.md` | Resumo de transferência de contexto entre chats |
| `ROTEIRO_QUESTOES_FCC.md` | Levantamento das 10 atividades práticas FCC (HTML/CSS/Bootstrap/HTTP/DOM) + próximas frentes de erro |
| `.gitignore` | Ignora artefatos locais (ex.: `__pycache__/`) |

## 3. O que já foi feito e corrigido
1. **Estrutura mínima criada** em `E:\Projetos\mini-lab-tcego` integrando front-end web, API Python, rotina batch e exemplo Java.
2. **Bug `TypeError: Failed to fetch` corrigido** no envio do formulário (`index.html` → `api.py`):
   - Removido corpo `{}` de resposta HTTP `204` em `api.py`;
   - Adicionado cabeçalho CORS `Access-Control-Allow-Private-Network: true`;
   - Adicionada rota `GET /` em `api.py` e ajuste correspondente em `index.html`.
3. **Treino de HTML/CSS concluído (com base em questões FCC):**
   - `layout.css` comentado **linha a linha** explicando cada propriedade;
   - Prática de criação de painel com 2 filhos lado a lado usando **Flexbox** / **Grid**;
   - Explicação prática de como alternar camadas/caixas usando **`z-index`**.
4. **Commit local realizado no Git.**

## 4. Status do Git
- **Commit local:** `03bc4aa`
- **Remoto configurado:** `https://github.com/Wandersonav/mini-lab-tcego.git`
- **Pendência:** ao tentar `git push`, o GitHub retornou `Repository not found` porque o repositório vazio ainda precisa ser criado na conta `Wandersonav`. Assim que criado, executar:
  ```powershell
  cd E:\Projetos\mini-lab-tcego
  git push -u origin main
  ```
- **Nota:** após criar este `CONTEXTO.md`, se quiser versioná-lo, basta fazer `git add CONTEXTO.md` e `git commit -m "docs: adicionar CONTEXTO.md"`.

## 5. Sugestão de próximos passos para treinar no novo chat
1. **JavaScript & Fetch API** (leitura/escrita de JSON, `async/await`, `try/catch`, status HTTP `200`/`201`/`204`/`400`/`404`).
2. **Python & API** (rotas, dicionários, tratamento de exceções, leitura de arquivos, comunicação batch × API).
3. **Java & POO** (modificadores de acesso, herança, coleções, exceções, padrões básicos cobrados pela FCC).
4. **SQL / Docker / Kubernetes / CLI** (exercícios rápidos de comandos e sintaxe de cabeça).

## 6. Como iniciar o novo chat
Abra `E:\Projetos\mini-lab-tcego` (ou informe o caminho) e envie:
> Leia o `CONTEXTO.md`, o `ROTEIRO_QUESTOES_FCC.md` e os arquivos de `E:\Projetos\mini-lab-tcego`. Vamos continuar meu treino prático de cabeça para a prova FCC do TCE-GO a partir do próximo passo.
