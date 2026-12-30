<div align="justify">

# GenPath — Identificador de Patógenos via 16S rRNA

[English](README.md) | **Português**

[![Biopython](https://img.shields.io/badge/Biopython-3776AB?logo=python&logoColor=white)](https://biopython.org)
[![Compilação](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/genpath-identificador-patogenos-16s/release.yml?label=compila%C3%A7%C3%A3o)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/actions/workflows/release.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25729685-1682D4)](https://doi.org/10.5281/zenodo.25729685)
[![Downloads](https://img.shields.io/github/downloads/evandrosantos-codes/genpath-identificador-patogenos-16s/total?label=downloads&color=2ea44f)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases)
[![Finalidade acadêmica](https://img.shields.io/badge/finalidade-acad%C3%AAmica-6e7781)](#10-limitações-conhecidas)
[![fpdf2](https://img.shields.io/badge/fpdf2-B30B00?logo=adobeacrobatreader&logoColor=white)](https://py-pdf.github.io/fpdf2/)
[![Licença: direitos reservados](https://img.shields.io/badge/licen%C3%A7a-direitos%20reservados-lightgrey)](LICENSE)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org)
[![PySide6](https://img.shields.io/badge/PySide6-41CD52?logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Python](https://img.shields.io/badge/Python%203.10%E2%80%933.13-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![Testes](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/genpath-identificador-patogenos-16s/tests.yml?label=testes)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/actions/workflows/tests.yml)
[![Última atualização](https://img.shields.io/github/last-commit/evandrosantos-codes/genpath-identificador-patogenos-16s?label=atualizado)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/commits/main)
[![Versão](https://img.shields.io/github/v/release/evandrosantos-codes/genpath-identificador-patogenos-16s?label=vers%C3%A3o&color=d5333b)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases/latest)

Aplicação em Python que compara uma sequência de DNA bacteriano (gene **16S rRNA**) com um banco local de referências, classifica o resultado conforme limiares de identidade e gera um laudo em PDF. Pode ser usada por **interface gráfica (PySide6)** ou por **linha de comando**.

> ⚠️ **Aviso:** software educacional e de demonstração. Não é validado para uso clínico e não substitui métodos laboratoriais, curadoria de bancos de referência nem avaliação profissional.

![Interface gráfica do GenPath](docs/screenshot.png)

---

## Download

Programa pronto, sem instalar Python — em [**Releases**](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases/latest):

| Sistema | Arquivo | Como abrir |
|---|---|---|
| Windows 10/11 (64 bits) | `GenPath-Windows.exe` | Duplo clique. Se o SmartScreen avisar: **Mais informações → Executar assim mesmo** |
| Linux (64 bits, glibc 2.35+) | `GenPath-Linux` | `chmod +x GenPath-Linux && ./GenPath-Linux` |
| macOS (Apple Silicon) | `GenPath-macOS-AppleSilicon.zip` | Descompacte e abra `GenPath.app` com botão direito → **Abrir** |
| macOS (Intel) | `GenPath-macOS-Intel.zip` | Idem |

Os executáveis não têm assinatura digital, por isso o sistema pode pedir confirmação na primeira vez (no macOS recente: **Ajustes do Sistema → Privacidade e Segurança → Abrir Mesmo Assim**). Eles abrem a interface gráfica; a linha de comando é usada a partir do código-fonte. Laudos e logs são salvos na pasta `GenPath` dentro da sua pasta de usuário.

---

## Sumário

1. [Conceitos básicos](#1-conceitos-básicos)
2. [Funcionalidades](#2-funcionalidades)
3. [Instalação](#3-instalação)
4. [Como usar](#4-como-usar)
5. [Como a análise funciona](#5-como-a-análise-funciona)
6. [Arquitetura](#6-arquitetura)
7. [Explicação do código, arquivo por arquivo](#7-explicação-do-código-arquivo-por-arquivo)
8. [Banco de referência](#8-banco-de-referência)
9. [Testes](#9-testes)
10. [Limitações conhecidas](#10-limitações-conhecidas)
11. [Solução de problemas](#11-solução-de-problemas)

---

## 1. Conceitos básicos

- **16S rRNA:** gene presente em todas as bactérias, com regiões muito conservadas intercaladas por regiões variáveis. Essa combinação permite usá-lo como marcador taxonômico.
- **FASTA:** formato de texto em que cada sequência começa com uma linha de cabeçalho (`>identificador descrição`) seguida das bases.
- **Alinhamento:** processo de posicionar duas sequências lado a lado, inserindo *gaps* (`-`) quando necessário, para maximizar uma pontuação de semelhança.
- **Identidade:** percentual de posições iguais na região alinhada.
- **Cobertura:** quanto da menor sequência foi de fato pareado com a outra.

## 2. Funcionalidades

- Leitura de arquivos `.fasta`, `.fa`, `.fna` e `.txt`, ou colagem manual da sequência (com ou sem cabeçalho FASTA).
- Validação das bases (apenas `A`, `T`, `C`, `G`), com destaque em vermelho das inválidas na interface.
- Alinhamento semiglobal contra todas as referências do banco.
- Cálculo de identidade, cobertura, score e E-value aproximado.
- Classificação taxonômica, com resultado **inconclusivo** quando a evidência é insuficiente.
- Visualização do alinhamento completo, base a base.
- Exportação de laudo em PDF com código de verificação.
- Histórico dos 10 últimos diagnósticos (apenas durante a sessão).
- Temas claro e escuro; importação por arrastar e soltar.
- Análise em *thread* separada, para a janela não travar.

## 3. Instalação

**Requisito:** Python 3.10 a 3.13.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Linux ou macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

| Dependência | Uso no projeto |
|---|---|
| `numpy` | Exigido pelo alinhador do Biopython |
| `biopython` | Leitura de FASTA e alinhamento (`PairwiseAligner`) |
| `fpdf2` | Geração do laudo em PDF |
| `PySide6` | Interface gráfica |

## 4. Como usar

### 4.1 Interface gráfica

```bash
python main.py
```

ou `python main.py --gui`.

1. Clique em **Selecionar arquivo**, arraste o arquivo para a área pontilhada ou cole a sequência no visualizador.
2. Clique em **Analisar**. O que é analisado é sempre o texto exibido no visualizador.
3. Confira o medidor de identidade, o alinhamento e o resumo pré-laudo.
4. Clique em **Exportar laudo PDF**.

A janela tem três painéis: **A** (importação e validação), **B** (análise comparativa) e **C** (relatório e histórico).

Cores do medidor:

| Cor | Condição |
|---|---|
| Verde | identidade > 97% |
| Amarelo | identidade entre 95% e 97% |
| Vermelho | identidade < 95% ou resultado inconclusivo |

### 4.2 Linha de comando

```bash
python main.py --input data/sample_input.fasta --report output/laudo.pdf
```

| Opção | Obrigatória | Padrão | Descrição |
|---|---|---|---|
| `--input` | sim | — | Arquivo com a sequência a analisar |
| `--db` | não | `data/reference.fasta` do projeto | Banco FASTA de referência |
| `--report` | não | `output/laudo_genpath.pdf` | PDF de saída |
| `--cli` | não | — | Indica explicitamente o modo de linha de comando |

Saída para o exemplo incluído:

```text
Diagnóstico concluído com sucesso.
Classificação: Espécie confirmada
Patógeno mais provável: Escherichia coli
Identidade: 100.0000%
Cobertura: 100.00%
Laudo gerado em: output/laudo.pdf
```

Códigos de saída (úteis em scripts):

| Código | Significado |
|---|---|
| 0 | Sucesso |
| 1 | Sequência ou arquivo de entrada inválido |
| 2 | Problema no banco de referência (também usado para argumentos inválidos) |
| 3 | Falha ao gerar o PDF |
| 99 | Erro inesperado |

## 5. Como a análise funciona

```text
entrada ──► extração ──► validação ──► alinhamento com cada referência
                                                   │
        laudo PDF ◄── classificação ◄── escolha da melhor referência
```

### 5.1 Extração e validação

O texto é lido em UTF-8 (com ou sem BOM). Se começar com `>`, é interpretado como FASTA e só a sequência é aproveitada. Mais de um registro na mesma entrada gera erro, para que nenhuma amostra seja ignorada silenciosamente. Espaços e quebras de linha são removidos e as letras passam para maiúsculas. Qualquer caractere diferente de `A`, `T`, `C`, `G` é rejeitado. Sequências com menos de **100 bases** não são analisadas.

### 5.2 Alinhamento semiglobal

Usa o `PairwiseAligner` do Biopython (modo global com gaps terminais gratuitos):

| Parâmetro | Valor |
|---|---|
| Match | +2,0 |
| Mismatch | −1,0 |
| Abertura de gap | −5,0 |
| Extensão de gap | −0,5 |
| Gaps nas pontas | 0,0 |

Os gaps nas pontas não são penalizados porque uma leitura de sequenciamento costuma cobrir apenas parte do gene. Sem isso, um fragmento correto seria punido pelos trechos que não sequenciou. Gaps **internos** continuam penalizados.

Quando há vários alinhamentos com a mesma pontuação, é usado o primeiro.

### 5.3 Métricas

**Identidade**, calculada na região sobreposta (da primeira à última coluna com bases nas duas sequências):

```text
identidade = colunas iguais / colunas da região × 100
```

Gaps internos contam como diferença; gaps das pontas ficam fora.

**Cobertura:**

```text
cobertura = colunas com bases nas duas sequências / tamanho da menor sequência × 100
```

A cobertura impede que um pequeno trecho coincidente seja tratado como identificação.

**E-value aproximado** (fórmula de Karlin-Altschul com constantes fixas):

```text
E = K · m · n · e^(−λ · S)     com K = 0,041 e λ = 0,267
```

`m` e `n` são os tamanhos das sequências e `S` é o score. É um indicador heurístico: **não** é comparável ao E-value do BLAST, pois as constantes não são calibradas para este esquema de pontuação nem para o tamanho do banco.

### 5.4 Escolha da referência

As referências são ordenadas por: (1) ter cobertura mínima de 80%; (2) maior identidade; (3) maior score.

### 5.5 Classificação

As regras são avaliadas nesta ordem:

| Condição | Classificação |
|---|---|
| Cobertura < 80% | Inconclusivo (cobertura insuficiente) |
| Duas ou mais espécies empatadas em identidade e score | Inconclusivo (empate entre espécies) |
| Identidade ≥ 99% | Espécie confirmada |
| 97% ≤ identidade < 99% | Espécie provável |
| 95% ≤ identidade < 97% | Gênero provável |
| Identidade < 95% | Gênero inconclusivo |

Nos casos inconclusivos, o nome exibido é apenas o da referência **mais próxima**, não uma identificação.

### 5.6 Laudo PDF

Contém classificação, gênero, espécie, identidade, cobertura, E-value, score, registro de referência, nota de uso e um **código de verificação**: os 16 primeiros caracteres do SHA-256 dos resultados. O mesmo resultado gera o mesmo código. Ele serve para conferência e **não é uma assinatura digital**: não autentica o autor nem protege o arquivo contra alterações.

## 6. Arquitetura

O projeto é organizado em camadas; a lógica de bioinformática não depende da interface.

```text
.
├── main.py                     # Ponto de entrada (GUI ou CLI)
├── requirements.txt
├── assets/dna_icon.svg         # Ícone da janela
├── data/
│   ├── reference.fasta         # Banco de referência
│   └── sample_input.fasta      # Amostra de exemplo
├── docs/                       # Requisitos e captura de tela
├── tests/test_genpath.py       # Testes automatizados
└── src/genpath/
    ├── paths.py                # Caminhos padrão
    ├── core/alignment.py       # Alinhamento e métricas
    ├── data/repository.py      # Acesso ao banco
    ├── service/
    │   ├── diagnosis_service.py  # Regras de classificação
    │   └── report.py             # Laudo PDF
    ├── utils/parser.py         # Leitura e validação
    └── view/
        ├── cli.py              # Linha de comando
        └── gui/                # Interface (MVC)
            ├── app.py
            ├── window.py       # View
            ├── controller.py   # Controller
            └── model.py        # Model
```

```text
view (cli / gui) ──► service ──► core
                        │
                        └──────► data ──► utils
```

## 7. Explicação do código, arquivo por arquivo

### `main.py`
Adiciona `src/` ao caminho de importação e decide o modo: sem argumentos ou com `--gui`, abre a interface; caso contrário, repassa os argumentos à CLI. `--gui` junto com `--cli` é recusado. As importações são feitas dentro de cada ramo, então a CLI não carrega o PySide6.

### `paths.py`
Define `PROJECT_ROOT`, `DEFAULT_DATABASE`, `ICON_PATH` e `LOG_DIR` a partir da localização do próprio arquivo. Assim o programa encontra o banco mesmo quando executado de outra pasta.

### `utils/parser.py`
- `SequenceParsingError`: erro de entrada, com mensagem para o usuário.
- `validar_sequencia_dna(sequencia)`: normaliza e rejeita sequência vazia ou com bases inválidas (listando quais).
- `detectar_bases_invalidas(sequencia)`: devolve os índices inválidos, usados para o destaque visual.
- `extrair_sequencia(conteudo)`: aceita texto puro ou FASTA de um registro.
- `carregar_sequencia_bruta(caminho)`: lê o arquivo sem validar, para a interface mostrar o que há de errado.
- `carregar_sequencia_paciente(caminho)`: lê **e** valida.

### `data/repository.py`
- `ReferenceSequence`: dado imutável com identificador, gênero, espécie e sequência.
- `SequenceRepository`: classe abstrata com o método `get_references()`. Outra fonte de dados (banco SQL, API) pode ser criada implementando essa interface, sem mudar o diagnóstico.
- `LocalFastaRepository`: lê o FASTA, extrai gênero e espécie do cabeçalho e valida cada sequência.
- `RepositoryError`: arquivo ausente, vazio ou com sequência inválida.

### `core/alignment.py`
- `AlignmentResult`: score, identidade, cobertura, E-value, número de colunas e as três linhas do alinhamento.
- `GlobalAligner`: configura o `PairwiseAligner`; `align(a, b)` devolve um `AlignmentResult`.
- `_calcular_metricas`: identidade e cobertura conforme a seção 5.3.
- `_calcular_evalue_aproximado`: fórmula heurística.

### `service/diagnosis_service.py`
- Constantes `MIN_SEQUENCE_LENGTH` (100) e `MIN_COVERAGE_PERCENT` (80).
- `DiagnosisService.diagnosticar(sequencia)`: verifica o tamanho mínimo, alinha contra todas as referências, escolhe a melhor, detecta empates e classifica. Recebe o repositório e o alinhador no construtor (injeção de dependência), o que facilita testes.
- `_classificar_identidade`: limiares da seção 5.5.
- `DiagnosticResult`: resultado consolidado consumido pela CLI, pela GUI e pelo PDF.

### `service/report.py`
`PdfReportGenerator.generate(resultado, caminho)` cria a pasta de destino se preciso, monta o PDF e devolve o caminho. Falhas viram `ReportGenerationError`.

### `view/cli.py`
`construir_parser()` define os argumentos; `run_cli(argv)` executa o fluxo, imprime o resumo e traduz cada exceção em um código de saída.

### `view/gui/app.py`
Cria a `QApplication` e a janela principal, e grava erros em `logs/genpath_gui.log`.

### `view/gui/window.py` (View)
- `DropZoneFrame`: área de arrastar e soltar, que emite o sinal `fileDropped`.
- `AnalysisWorker`: executa a análise em uma `QThread` e devolve o resultado por sinais (`finished` / `failed`).
- `GenPathMainWindow`: monta os três painéis, destaca bases inválidas enquanto se digita, desabilita a importação durante o processamento, limpa o resultado anterior quando há erro (para não exportar um laudo que não corresponde à entrada) e aplica os temas.
- `_format_alignment`: divide o alinhamento em blocos, exibidos com fonte monoespaçada.

### `view/gui/controller.py` (Controller)
`GenPathGuiController` liga a interface aos serviços: carrega a prévia do arquivo, executa o diagnóstico, mantém o histórico e exporta o PDF.

### `view/gui/model.py` (Model)
`DiagnosticViewModel` (dados exibidos), `HistoryItem` (linha do histórico) e `confidence_color()` (cor do medidor).

## 8. Banco de referência

O arquivo `data/reference.fasta` traz cinco entradas curtas (cerca de 260 bases): *Staphylococcus aureus*, *Klebsiella pneumoniae*, *Acinetobacter baumannii*, *Pseudomonas aeruginosa* e *Escherichia coli*.

**São sequências ilustrativas, para demonstrar o funcionamento.** Não têm número de acesso nem procedência documentada e não devem ser usadas para identificar amostras reais. Para um uso sério, substitua-as por sequências completas e curadas de fontes como NCBI RefSeq (16S), SILVA ou EzBioCloud, respeitando a licença de cada uma.

Formato do cabeçalho (gênero e espécie são a 2ª e a 3ª palavras):

```text
>ref_006 Enterococcus faecalis 16S_rRNA
AGAGTTTGATC...
```

Para usar outro banco sem alterar o original:

```bash
python main.py --input amostra.fasta --db meu_banco.fasta
```

Na interface gráfica é usado sempre `data/reference.fasta`.

## 9. Testes

```bash
python -m unittest discover -s tests -v
```

Cobrem: fragmento parcial sem penalidade nas pontas, gap interno reduzindo a identidade, identificação da amostra de exemplo, rejeição de sequência curta, cobertura baixa, empate entre espécies, leitura de FASTA colado, múltiplos registros, geração do PDF e códigos de saída da CLI. A interface gráfica não tem testes automatizados.

### Geração dos executáveis

O arquivo `.github/workflows/release.yml` usa o PyInstaller no GitHub Actions para gerar os quatro pacotes. Cada um é testado com `--selftest` (abre a janela, analisa a amostra e gera o PDF) antes de ser publicado. A publicação ocorre quando a versão muda (ou manualmente na aba Actions); o número da versão vem de `__version__`, em `src/genpath/__init__.py`.

---

## 10. Limitações conhecidas

- Bases ambíguas da IUPAC (`N`, `R`, `Y` etc.), comuns em sequenciamento Sanger, são rejeitadas.
- A fita complementar reversa não é testada: a sequência deve estar na mesma orientação das referências.
- O alinhamento é feito contra cada referência, uma a uma; não escala para bancos com milhares de sequências (nesse caso, use BLAST ou VSEARCH).
- O 16S rRNA não separa bem algumas espécies próximas (por exemplo, *Escherichia coli* e *Shigella*).
- Os limiares de identidade, tamanho e cobertura são critérios práticos, sem validação estatística neste projeto.
- O histórico não é salvo ao fechar o programa.

## 11. Solução de problemas

| Sintoma | Causa provável e solução |
|---|---|
| `ModuleNotFoundError` | Ative o ambiente virtual e rode `pip install -r requirements.txt` |
| PowerShell bloqueia a ativação | `Set-ExecutionPolicy -Scope Process RemoteSigned` e ative novamente |
| "Bases inválidas encontradas" | Remova caracteres que não sejam `A`, `T`, `C`, `G` |
| "Sequência curta demais" | Envie ao menos 100 bases |
| "Há N sequências na entrada" | Separe o arquivo em uma sequência por vez |
| Resultado inconclusivo | A espécie pode não estar no banco, ou a orientação/qualidade da leitura é inadequada |
| Erro na interface | Consulte `logs/genpath_gui.log` |

---

## Autor

**Evandro Santos** — desenvolvedor do GenPath.

© 2026 Evandro Santos.

## Licença

Copyright (c) 2026 Evandro Santos. Todos os direitos reservados. Veja as condições em [LICENSE](LICENSE).

Os executáveis gerados a partir desta versão incluem o Qt for Python (PySide6), distribuído sob a LGPL v3. Os publicados antes foram feitos com PyQt6 e seguem a GPL v3.

</div>
