<div align="justify">

# Engenharia de Requisitos — GenPath

## 1. Escopo

O GenPath é um sistema de bioinformática para diagnóstico molecular baseado em sequências 16S rRNA, com foco em patógenos bacterianos de relevância clínica.

## 2. Requisitos Funcionais (RF)

- **RF01 - Upload de Sequência:** permitir upload de arquivos de DNA `.fasta` ou `.txt`.
- **RF02 - Pré-processamento:** validar integridade da sequência (somente bases A, T, C, G).
- **RF03 - Alinhamento Semiglobal:** comparar a sequência de entrada com o banco local (sem penalizar gaps nas pontas); o contrato de repositório permite adicionar outras fontes.
- **RF04 - Cálculo de Identidade:** calcular percentual de similaridade e *E-value* aproximado.
- **RF05 - Identificação Taxonômica:** classificar patógeno (Gênero e Espécie) por limiares de consenso.
- **RF06 - Geração de Relatório:** gerar laudo em PDF com diagnóstico molecular e notas clínicas.

## 3. Requisitos Não Funcionais (RNF)

- **RNF01 - Linguagem:** Python 3.x.
- **RNF02 - Desempenho:** alvo de até 10 segundos para sequência de até 1.500 pb (dependendo do hardware e tamanho do banco).
- **RNF03 - Modularidade:** separação de responsabilidades para troca de repositório sem impacto na lógica de diagnóstico.
- **RNF04 - Portabilidade:** execução em Windows, Linux e macOS via ambiente virtual.

## 4. Regras de Negócio

- Sequência com menos de **100 bases**: rejeitada.
- Cobertura **< 80%** ou empate entre espécies: **Inconclusivo**.
- Identidade **< 95%**: **Gênero inconclusivo**.
- Identidade **>= 95% e < 97%**: **Gênero provável**.
- Identidade **>= 97% e < 99%**: **Espécie provável**.
- Identidade **>= 99%**: **Espécie confirmada**.

## 5. Critérios de Qualidade de Código

- Princípios SOLID (ênfase em responsabilidade única).
- Clean Code (nomes claros, funções pequenas, baixa complexidade ciclomática).
- Tratamento de exceções para entrada inválida, leitura de banco e falhas operacionais.
- Docstrings em funções e classes públicas.
- Dependências fixadas em `requirements.txt`.

## 6. Casos de Uso Principais

1. Usuário informa arquivo de sequência e caminho do laudo.
2. Sistema valida formato e conteúdo da sequência.
3. Sistema compara a sequência contra banco de referência.
4. Sistema aplica classificação taxonômica.
5. Sistema gera laudo PDF.

</div>
