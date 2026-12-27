# Roteiro Prático de Questões FCC — `mini-lab-tcego`

> Levantamento consolidado das questões reais da **FCC (TCE-GO)** para praticar direto em `index.html`, `layout.css`, `api.py`, `batch.py` e `ApiJava.java`.

---

## Parte 1 — 8 Atividades Práticas de HTML5, CSS3 e Bootstrap 5

> **Ordem sugerida (20 min no total):** priorize primeiro **#1, #2, #3 e #7** — só esses 4 já cobrem **11 erros reais** das suas provas FCC!

1. **Seletor CSS3 de atributo + `:not()`** — *(`fcc_019` — **errou 4×**)*
   - Adicione 2 links no `index.html`:
     ```html
     <a href="https://tce.go.gov.br" target="_blank">Portal TCE-GO</a>
     <a href="https://exemplo.com" target="_blank" class="patrocinado">Anúncio</a>
     ```
   - No CSS, aplique:
     ```css
     a[target="_blank"]:not(.patrocinado) { background: #dbeafe; padding: 2px 6px; }
     ```
   - **Resultado esperado:** apenas o link do TCE-GO fica azul.

2. **Pseudo-elemento `::selection`** — *(`gran_q2654424` — **errou 2×**)*
   - Adicione no CSS:
     ```css
     ::selection { background: yellow; color: black; }
     ```
   - **Resultado esperado:** selecionar texto com o mouse destaca em amarelo. *(Atenção aos dois-pontos duplos `::`.)*

3. **Propriedade `overflow`** — *(`fcc_026` — **errou 2×**)*
   - Aplique `max-height: 110px; overflow: auto;` na `<ul id="lista">` e cadastre vários itens (ou rode `batch.py` 3×).
   - **Teste extra:** troque para `overflow: hidden` para ver o conteúdo sendo recortado.

4. **Flexbox + `position: sticky; top: 0` + `@media`** — *(`fcc_009` e `fcc_011` — já iniciado em `layout.css`)*
   - Crie uma `<div class="painel">` com 2 filhos lado a lado:
     ```css
     .painel { display: flex; flex-direction: row; gap: 12px; }
     .filtros { position: sticky; top: 0; background: #fff; }
     @media (max-width: 600px) { .painel { flex-direction: column; } }
     ```
   - Reduza a largura da janela para ver a mudança *mobile-first*.

5. **`<meta name="viewport">`** — *(`gran_q2580516` — **errou 1×**)*
   - No `<head>` do `index.html`, verifique `<meta name="viewport" content="width=device-width, initial-scale=1.0">`.
   - Aperte **`F12` → Ctrl+Shift+M** (modo celular), comente a linha e recarregue para comparar o efeito; depois descomente.

6. **HTML5 Semântico** — *(`fcc_008` — **errou 1×**)*
   - Estruture com `<header>` (`<h1>`), `<nav>` (links da atividade #1), `<main>` (lista/formulário) e `<footer>`.
   - **Regra FCC:** `<div>` só para agrupamento genérico/estilização.

7. **Bootstrap 5: `.container` + `.row` + `col-sm-3` / `col-sm-9`** — *(`gran_q2651289` **errou 3×** e `gran_q2654230` **errou 2×**)*
   - Teste o grid de 12 colunas:
     ```html
     <div class="container">
       <div class="row">
         <div class="col-sm-3">25% (3/12)</div>
         <div class="col-sm-9">75% (9/12)</div>
       </div>
     </div>
     ```
   - **Macete:** `25% = 3/12` (`col-sm-3`), `75% = 9/12` (`col-sm-9`) e `.container` é responsivo com largura fixa centralizada.

8. **Camadas com `z-index`** — *(`gran_q2475275` — já praticado!)*
   - Com duas caixas posicionadas (`position: relative/absolute`) sobrepostas, alterne `z-index: 1` e `z-index: 10` para ver qual fica por cima.

---

## Parte 2 — 2 Atividades Práticas de HTTP, REST e DOM

9. **Inspecionar HTTP Request/Response no `F12` → aba Network (Rede)** — *(`gran_q2576111`, `gran_q2475312`, `gran_q2538412`, `fcc_021` **errou 2×**)*
   - **Teste 1 (`POST`):** cadastre um processo → verifique `Method: POST`, `Status: 201 Created`, `Content-Type: application/json` e o payload JSON.
   - **Teste 2 (`404`):** acesse `http://127.0.0.1:8000/naoexiste` → observe o `404 Not Found` do `api.py`.
   - **Teste 3 (`GET` + `OPTIONS`):** clique em atualizar lista → observe `200 OK` e o preflight `OPTIONS` → `204 No Content`.
   - Reforce o conceito **stateless** (cada requisição carrega tudo que o servidor precisa).

10. **Manipulação de DOM + `for..in`** — *(`gran_q2654210`, `gran_q2538528`)*
    - No **Console (`F12`)**, rode:
      ```js
      document.getElementsByTagName("h1")[0].innerHTML = "TCE-GO — Dominado!";
      const p = { cod: "0001842", status: "OK" };
      for (let k in p) console.log(k, "=", p[k]);
      ```
    - Relembre também `document.getElementsByTagName("p")[1].innerHTML = "..."` (índice `1` = segundo parágrafo!).

---

## Parte 3 — Próximas Frentes de Treino (Maiores Erros FCC)

- **Desenvolvimento de Sistemas (1º maior gargalo — 48% acerto):** Java (`protected` × `default`, precedência, exceções), GraphQL (`!` Non-Null obrigatório, endpoint único, erro normalmente `HTTP 200` com `errors`), WebSockets (`101 Switching Protocols`, `readyState`), OAuth 2.0/JWT, Python e JavaScript.
- **SO, Redes & Nuvem (2º maior gargalo — 61% acerto):** Linux (`ls -i` inode × `ls -n` UID/GID, `nmcli`, `chmod`), PowerShell/AD, sub-redes IPv4 (`/26`: `.64` rede, `.65–.126` hosts, `.127` broadcast) e cabeçalho/escopos IPv6 (`Payload Length` exclui 40B, `0x0800` IPv4 × `0x86DD` IPv6, `FF02::/16` Link-Local × `FF08::/16` Organização).
- **DevOps & Containers:** `.gitlab-ci.yml`, Kustomize, Docker, Kubernetes (`Deployment → ReplicaSet`, `PostStart`/`PreStop`, `kubectl config use-context`, `etcd`, `kube-scheduler`, `HPA`, `kubelet`), SRE (`SLI → SLO → Error Budget → SLA`).
- **Banco de Dados (SQL ANSI na prática):** `SELECT`, `JOIN`, `GROUP BY`/`HAVING`, `EXISTS`/`IN`, `TRUNCATE` × `DELETE`, `ACID`, índices e modelagem conceitual (MER).

### Referências completas no workspace principal
- `E:\Backup_Usuario\Documents\Concurso TCE - GO 2026\.agents\skills\curar-questoes-perfil-fcc\references\perfil-banca-fcc.md`
- `E:\Backup_Usuario\Documents\Concurso TCE - GO 2026\.agents\skills\curar-questoes-perfil-fcc\references\mapa-lacunas-edital.md`
