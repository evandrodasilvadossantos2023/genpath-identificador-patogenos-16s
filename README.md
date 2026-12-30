<div align="justify">

# GenPath — Pathogen Identifier via 16S rRNA

**English** | [Português](README.pt-BR.md)

[![Academic use](https://img.shields.io/badge/use-academic-6e7781)](#10-known-limitations)
[![Biopython](https://img.shields.io/badge/Biopython-3776AB?logo=python&logoColor=white)](https://biopython.org)
[![Build](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/genpath-identificador-patogenos-16s/release.yml?label=build)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/actions/workflows/release.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25729685-1682D4)](https://doi.org/10.5281/zenodo.25729685)
[![Downloads](https://img.shields.io/github/downloads/evandrosantos-codes/genpath-identificador-patogenos-16s/total?label=downloads&color=2ea44f)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases)
[![fpdf2](https://img.shields.io/badge/fpdf2-B30B00?logo=adobeacrobatreader&logoColor=white)](https://py-pdf.github.io/fpdf2/)
[![Last commit](https://img.shields.io/github/last-commit/evandrosantos-codes/genpath-identificador-patogenos-16s?label=updated)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/commits/main)
[![License: all rights reserved](https://img.shields.io/badge/license-all%20rights%20reserved-lightgrey)](LICENSE)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org)
[![PySide6](https://img.shields.io/badge/PySide6-41CD52?logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Python](https://img.shields.io/badge/Python%203.10%E2%80%933.13-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![Release](https://img.shields.io/github/v/release/evandrosantos-codes/genpath-identificador-patogenos-16s?label=release&color=d5333b)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/genpath-identificador-patogenos-16s/tests.yml?label=tests)](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/actions/workflows/tests.yml)
A Python application that compares a bacterial DNA sequence (**16S rRNA** gene) against a local reference database, classifies the result by identity thresholds and produces a PDF report. It can be used through a **graphical interface (PySide6)** or the **command line**.

> ⚠️ **Warning:** educational and demonstration software. It is not validated for clinical use and does not replace laboratory methods, curated reference databases or professional assessment. The interface, messages and reports are in Portuguese.

![GenPath graphical interface](docs/screenshot.png)

---

## Download

Ready-to-run program, no Python needed — in [**Releases**](https://github.com/evandrosantos-codes/genpath-identificador-patogenos-16s/releases/latest):

| System | File | How to open |
|---|---|---|
| Windows 10/11 (64-bit) | `GenPath-Windows.exe` | Double click. If SmartScreen warns: **More info → Run anyway** |
| Linux (64-bit, glibc 2.35+) | `GenPath-Linux` | `chmod +x GenPath-Linux && ./GenPath-Linux` |
| macOS (Apple Silicon) | `GenPath-macOS-AppleSilicon.zip` | Unzip and open `GenPath.app` with right click → **Open** |
| macOS (Intel) | `GenPath-macOS-Intel.zip` | Same |

The executables are not digitally signed, so the system may ask for confirmation the first time (on recent macOS: **System Settings → Privacy & Security → Open Anyway**). They open the graphical interface; the command line is used from the source code. Reports and logs are saved in the `GenPath` folder inside your user folder.

---

## Contents

1. [Basic concepts](#1-basic-concepts)
2. [Features](#2-features)
3. [Installation](#3-installation)
4. [Usage](#4-usage)
5. [How the analysis works](#5-how-the-analysis-works)
6. [Architecture](#6-architecture)
7. [The code, file by file](#7-the-code-file-by-file)
8. [Reference database](#8-reference-database)
9. [Tests](#9-tests)
10. [Known limitations](#10-known-limitations)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. Basic concepts

- **16S rRNA:** a gene present in all bacteria, with highly conserved regions interleaved with variable ones. That combination makes it a useful taxonomic marker.
- **FASTA:** a text format in which each sequence starts with a header line (`>identifier description`) followed by the bases.
- **Alignment:** placing two sequences side by side, inserting *gaps* (`-`) where needed, to maximize a similarity score.
- **Identity:** percentage of equal positions in the aligned region.
- **Coverage:** how much of the shorter sequence was actually paired with the other.

## 2. Features

- Reads `.fasta`, `.fa`, `.fna` and `.txt` files, or a pasted sequence (with or without a FASTA header).
- Base validation (only `A`, `T`, `C`, `G`), with invalid ones highlighted in red in the interface.
- Semiglobal alignment against every reference in the database.
- Identity, coverage, score and approximate E-value.
- Taxonomic classification, **inconclusive** when the evidence is insufficient.
- Full base-by-base alignment view.
- PDF report export with a verification code.
- History of the last 10 diagnoses (current session only).
- Light and dark themes; drag-and-drop import.
- Analysis in a separate thread, so the window does not freeze.

## 3. Installation

**Requirement:** Python 3.10 to 3.13.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

| Dependency | Use in the project |
|---|---|
| `numpy` | Required by Biopython's aligner |
| `biopython` | FASTA reading and alignment (`PairwiseAligner`) |
| `fpdf2` | PDF report |
| `PySide6` | Graphical interface |

## 4. Usage

### 4.1 Graphical interface

```bash
python main.py
```

or `python main.py --gui`.

1. Click **Selecionar arquivo** (select file), drag the file onto the dotted area or paste the sequence into the viewer.
2. Click **Analisar** (analyze). What gets analyzed is always the text shown in the viewer.
3. Check the identity meter, the alignment and the preliminary summary.
4. Click **Exportar laudo PDF** (export PDF report).

The window has three panels: **A** (import and validation), **B** (comparative analysis) and **C** (report and history).

Meter colors:

| Color | Condition |
|---|---|
| Green | identity > 97% |
| Yellow | identity between 95% and 97% |
| Red | identity < 95% or inconclusive result |

### 4.2 Command line

```bash
python main.py --input data/sample_input.fasta --report output/laudo.pdf
```

| Option | Required | Default | Description |
|---|---|---|---|
| `--input` | yes | — | File with the sequence to analyze |
| `--db` | no | the project's `data/reference.fasta` | Reference FASTA database |
| `--report` | no | `output/laudo_genpath.pdf` | Output PDF |
| `--cli` | no | — | Explicitly selects command-line mode |

Output for the included sample (messages are in Portuguese):

```text
Diagnóstico concluído com sucesso.
Classificação: Espécie confirmada
Patógeno mais provável: Escherichia coli
Identidade: 100.0000%
Cobertura: 100.00%
Laudo gerado em: output/laudo.pdf
```

Exit codes (useful in scripts):

| Code | Meaning |
|---|---|
| 0 | Success |
| 1 | Invalid sequence or input file |
| 2 | Problem with the reference database (also used for invalid arguments) |
| 3 | PDF generation failed |
| 99 | Unexpected error |

## 5. How the analysis works

```text
input ──► extraction ──► validation ──► alignment against each reference
                                                    │
        PDF report ◄── classification ◄── choice of the best reference
```

### 5.1 Extraction and validation

The text is read as UTF-8 (with or without BOM). If it starts with `>`, it is treated as FASTA and only the sequence is used. More than one record in the same input is an error, so no sample is silently ignored. Spaces and line breaks are removed and letters are uppercased. Any character other than `A`, `T`, `C`, `G` is rejected. Sequences shorter than **100 bases** are not analyzed.

### 5.2 Semiglobal alignment

Uses Biopython's `PairwiseAligner` (global mode with free end gaps):

| Parameter | Value |
|---|---|
| Match | +2.0 |
| Mismatch | −1.0 |
| Gap opening | −5.0 |
| Gap extension | −0.5 |
| End gaps | 0.0 |

End gaps are not penalized because a sequencing read usually covers only part of the gene. Otherwise a correct fragment would be punished for the stretches it did not sequence. **Internal** gaps are still penalized.

When several alignments have the same score, the first one is used.

### 5.3 Metrics

**Identity**, computed over the overlapping region (from the first to the last column with bases in both sequences):

```text
identity = equal columns / columns in the region × 100
```

Internal gaps count as differences; end gaps are left out.

**Coverage:**

```text
coverage = columns with bases in both sequences / length of the shorter sequence × 100
```

Coverage prevents a small matching stretch from being treated as an identification.

**Approximate E-value** (Karlin-Altschul formula with fixed constants):

```text
E = K · m · n · e^(−λ · S)     with K = 0.041 and λ = 0.267
```

`m` and `n` are the sequence lengths and `S` is the score. It is a heuristic indicator: it is **not** comparable to BLAST's E-value, since the constants are not calibrated for this scoring scheme or database size.

### 5.4 Choosing the reference

References are ordered by: (1) having at least 80% coverage; (2) highest identity; (3) highest score.

### 5.5 Classification

Rules are evaluated in this order:

| Condition | Classification |
|---|---|
| Coverage < 80% | Inconclusive (insufficient coverage) |
| Two or more species tied in identity and score | Inconclusive (tie between species) |
| Identity ≥ 99% | Confirmed species |
| 97% ≤ identity < 99% | Probable species |
| 95% ≤ identity < 97% | Probable genus |
| Identity < 95% | Inconclusive genus |

In inconclusive cases, the name shown is only that of the **closest** reference, not an identification.

### 5.6 PDF report

Contains classification, genus, species, identity, coverage, E-value, score, reference record, usage note and a **verification code**: the first 16 characters of the SHA-256 of the results. The same result produces the same code. It is meant for checking and is **not a digital signature**: it neither authenticates the author nor protects the file against changes.

## 6. Architecture

The project is layered; the bioinformatics logic does not depend on the interface.

```text
.
├── main.py                     # Entry point (GUI or CLI)
├── requirements.txt
├── assets/dna_icon.svg         # Window icon
├── data/
│   ├── reference.fasta         # Reference database
│   └── sample_input.fasta      # Sample input
├── docs/                       # Requirements and screenshot
├── tests/test_genpath.py       # Automated tests
└── src/genpath/
    ├── paths.py                # Default paths
    ├── core/alignment.py       # Alignment and metrics
    ├── data/repository.py      # Database access
    ├── service/
    │   ├── diagnosis_service.py  # Classification rules
    │   └── report.py             # PDF report
    ├── utils/parser.py         # Reading and validation
    └── view/
        ├── cli.py              # Command line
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

## 7. The code, file by file

Identifiers in the code are partly in Portuguese and are kept as they are.

### `main.py`
Adds `src/` to the import path and picks the mode: with no arguments or with `--gui` it opens the interface; otherwise it passes the arguments to the CLI. `--gui` together with `--cli` is refused. Imports are done inside each branch, so the CLI does not load PySide6.

### `paths.py`
Defines `PROJECT_ROOT`, `DEFAULT_DATABASE`, `ICON_PATH` and `LOG_DIR` from the file's own location, so the program finds the database even when run from another folder.

### `utils/parser.py`
- `SequenceParsingError`: input error, with a message for the user.
- `validar_sequencia_dna(sequencia)`: normalizes and rejects an empty sequence or one with invalid bases (listing them).
- `detectar_bases_invalidas(sequencia)`: returns the invalid positions, used for highlighting.
- `extrair_sequencia(conteudo)`: accepts plain text or single-record FASTA.
- `carregar_sequencia_bruta(caminho)`: reads the file without validating, so the interface can show what is wrong.
- `carregar_sequencia_paciente(caminho)`: reads **and** validates.

### `data/repository.py`
- `ReferenceSequence`: immutable record with identifier, genus, species and sequence.
- `SequenceRepository`: abstract class with `get_references()`. Another data source (SQL database, API) can implement it without changing the diagnosis.
- `LocalFastaRepository`: reads the FASTA, extracts genus and species from the header and validates each sequence.
- `RepositoryError`: missing or empty file, or invalid sequence.

### `core/alignment.py`
- `AlignmentResult`: score, identity, coverage, E-value, number of columns and the three alignment lines.
- `GlobalAligner`: configures `PairwiseAligner`; `align(a, b)` returns an `AlignmentResult`.
- `_calcular_metricas`: identity and coverage as in section 5.3.
- `_calcular_evalue_aproximado`: heuristic formula.

### `service/diagnosis_service.py`
- Constants `MIN_SEQUENCE_LENGTH` (100) and `MIN_COVERAGE_PERCENT` (80).
- `DiagnosisService.diagnosticar(sequencia)`: checks the minimum length, aligns against all references, picks the best, detects ties and classifies. The repository and aligner are injected through the constructor, which eases testing.
- `_classificar_identidade`: thresholds from section 5.5.
- `DiagnosticResult`: consolidated result used by the CLI, the GUI and the PDF.

### `service/report.py`
`PdfReportGenerator.generate(resultado, caminho)` creates the destination folder if needed, builds the PDF and returns the path. Failures become `ReportGenerationError`.

### `view/cli.py`
`construir_parser()` defines the arguments; `run_cli(argv)` runs the flow, prints the summary and maps each exception to an exit code.

### `view/gui/app.py`
Creates the `QApplication` and main window, and logs errors to `logs/genpath_gui.log`.

### `view/gui/window.py` (View)
- `DropZoneFrame`: drag-and-drop area that emits the `fileDropped` signal.
- `AnalysisWorker`: runs the analysis in a `QThread` and returns the result through signals (`finished` / `failed`).
- `GenPathMainWindow`: builds the three panels, highlights invalid bases as you type, disables import while processing, clears the previous result on error (so a report that does not match the input cannot be exported) and applies themes.
- `_format_alignment`: splits the alignment into blocks shown in a monospaced font.

### `view/gui/controller.py` (Controller)
`GenPathGuiController` connects the interface to the services: loads the file preview, runs the diagnosis, keeps the history and exports the PDF.

### `view/gui/model.py` (Model)
`DiagnosticViewModel` (data shown), `HistoryItem` (history row) and `confidence_color()` (meter color).

## 8. Reference database

`data/reference.fasta` holds five short entries (about 260 bases): *Staphylococcus aureus*, *Klebsiella pneumoniae*, *Acinetobacter baumannii*, *Pseudomonas aeruginosa* and *Escherichia coli*.

**These are illustrative sequences, to demonstrate how the program works.** They have no accession numbers or documented provenance and must not be used to identify real samples. For serious use, replace them with complete, curated sequences from sources such as NCBI RefSeq (16S), SILVA or EzBioCloud, respecting each license.

Header format (genus and species are the 2nd and 3rd words):

```text
>ref_006 Enterococcus faecalis 16S_rRNA
AGAGTTTGATC...
```

To use another database without changing the original:

```bash
python main.py --input sample.fasta --db my_database.fasta
```

The graphical interface always uses `data/reference.fasta`.

## 9. Tests

```bash
python -m unittest discover -s tests -v
```

They cover: a partial fragment with no end-gap penalty, an internal gap reducing identity, identification of the sample input, rejection of a short sequence, low coverage, a tie between species, reading pasted FASTA, multiple records, PDF generation and CLI exit codes. The graphical interface has no automated tests.

### Building the executables

`.github/workflows/release.yml` uses PyInstaller on GitHub Actions to build the four packages. Each one is tested with `--selftest` (opens the window, analyzes the sample and generates the PDF) before being published. It runs when the version changes (or manually from the Actions tab); the version number comes from `__version__` in `src/genpath/__init__.py`.

---

## 10. Known limitations

- IUPAC ambiguity codes (`N`, `R`, `Y` etc.), common in Sanger sequencing, are rejected.
- The reverse complement strand is not tried: the sequence must be in the same orientation as the references.
- Alignment is done against each reference one at a time; it does not scale to databases with thousands of sequences (use BLAST or VSEARCH in that case).
- 16S rRNA does not separate some close species well (for example, *Escherichia coli* and *Shigella*).
- The identity, length and coverage thresholds are practical criteria, with no statistical validation in this project.
- The history is not saved when the program closes.

## 11. Troubleshooting

| Symptom | Likely cause and fix |
|---|---|
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r requirements.txt` |
| PowerShell blocks activation | `Set-ExecutionPolicy -Scope Process RemoteSigned` and activate again |
| "Bases inválidas encontradas" (invalid bases) | Remove characters other than `A`, `T`, `C`, `G` |
| "Sequência curta demais" (sequence too short) | Provide at least 100 bases |
| "Há N sequências na entrada" (N sequences in input) | Split the file into one sequence at a time |
| Inconclusive result | The species may not be in the database, or the read orientation/quality is inadequate |
| Interface error | Check `logs/genpath_gui.log` |

---

## Author

**Evandro Santos** — GenPath developer.

© 2026 Evandro Santos.

## License

Copyright (c) 2026 Evandro Santos. All rights reserved. See the terms in [LICENSE](LICENSE).

Executables built from this version on include Qt for Python (PySide6), distributed under the LGPL v3. Those published earlier were built with PyQt6 and follow the GPL v3.

</div>
