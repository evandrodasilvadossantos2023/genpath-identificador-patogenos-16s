<div align="justify">

# Requisitos de Design e Usabilidade (GUI) — GenPath

## 1. Requisitos GUI

- **GUI01 - Layout Dashboard:** tela principal com visão geral, atalho para upload e tabela de últimos diagnósticos.
- **GUI02 - Identidade Visual Científica:** tema claro com tons sóbrios de azul/cinza/branco e contraste adequado.
- **GUI03 - Feedback de Processamento:** barra de progresso indeterminada durante alinhamento genômico.
- **GUI04 - Responsividade:** uso de `QSplitter` e layouts flexíveis para adaptação de resolução.
- **GUI05 - Modo Escuro:** alternância de tema claro/escuro em tempo real.
- **GUI06 - Logs de Erro:** erros de processamento registrados em `logs/genpath_gui.log` e exibidos com mensagem clara.

## 2. Estrutura de Telas

### A. Importação e Validação

- Dropzone para arrastar/soltar `.fasta` ou `.txt`.
- Botão de seleção de arquivo.
- Visualizador de sequência em modo que aceita colagem manual, com destaque de caracteres inválidos.

### B. Painel de Análise Comparativa

- Visualização de alinhamento (`Amostra x Referência`).
- Medidor de identidade (0-100%).
- Cores de confiança:
  - **Verde:** identidade > 97%
  - **Amarelo:** identidade entre 95% e 97%
  - **Vermelho:** identidade < 95%

### C. Central de Relatórios

- Preview textual do laudo (patógeno, score, identidade, referência).
- Exportação para PDF com código de verificação (hash SHA-256).

## 3. Modularização MVC

- **View:** `src/genpath/view/gui/window.py`
- **Controller:** `src/genpath/view/gui/controller.py`
- **Model:** `src/genpath/view/gui/model.py`

A lógica bioinformática permanece isolada no Core/Service/Data.

## 4. Execução

```bash
python main.py --gui
```

</div>
