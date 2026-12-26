# Mini Lab TCE-GO (Batch + API REST + Web)

## Como rodar em 1 minuto
1. **Terminal 1 (API Python):**
   ```powershell
   cd E:\Projetos\mini-lab-tcego
   python api.py
   ```
2. **Navegador:** dê duplo clique em `index.html`, cadastre um processo e veja o `POST` + `GET`.
3. **Terminal 2 (Batch Python):**
   ```powershell
   cd E:\Projetos\mini-lab-tcego
   python batch.py
   ```
   Clique em **Atualizar Lista (GET)** no navegador e veja os itens enviados pelo batch!
4. **Opcional (API Java 17, sem Maven/Spring):**
   ```powershell
   cd E:\Projetos\mini-lab-tcego
   java ApiJava.java
   ```
   Abra `http://127.0.0.1:8001/processos` no navegador.
