# Text Cleaner & Stopword Remover

Este projeto é uma ferramenta essencial para o pré-processamento de textos em tarefas de Processamento de Linguagem Natural (NLP). O script automatiza a remoção de ruídos, pontuações e palavras que não agregam valor semântico (stopwords), preparando os dados para análises mais profundas.

## 🚀 Funcionalidades

O script realiza um pipeline de limpeza em quatro etapas principais:
1.  **Normalização:** Converte todo o texto para letras minúsculas.
2.  **Filtragem por Regex:** Remove pontuações, números isolados e caracteres especiais, mantendo apenas letras e acentuações da língua portuguesa.
3.  **Tokenização:** Divide o bloco de texto em uma lista de palavras individuais.
4.  **Remoção de Ruído:** Filtra automaticamente uma lista exaustiva de **Stopwords** (artigos, preposições, pronomes e conectivos) e remove palavras irrelevantes com menos de 3 caracteres.

## 🛠️ Tecnologias Utilizadas

*   **Python 3**
*   **Regex (`re`):** Para manipulação de padrões de texto e limpeza de caracteres.
*   **OS & Sys:** Para gerenciamento de arquivos de entrada/saída e integração via terminal.

## 📋 Pré-requisitos

Este projeto utiliza apenas bibliotecas nativas do Python, portanto, não é necessária a instalação de dependências externas. Basta ter o Python 3 instalado.

## 📂 Como Usar

Você pode executar o script via terminal passando os nomes dos arquivos como argumentos:

```bash
python seu_script.py arquivo_bruto.txt arquivo_limpo.txt
```

Ao final da execução, o script exibirá no console:

Quantidade de palavras antes da limpeza.

Quantidade de palavras após a limpeza.

Total de palavras descartadas no processo.

## 🏗️ Estrutura do Código
STOPWORDS: Um conjunto (set) otimizado contendo centenas de termos comuns que costumam ser removidos em análises de frequência ou modelos de IA.

limpar_texto: A função central que encapsula a lógica de processamento de strings.

I/O de Arquivos: O script lê o conteúdo original em UTF-8 e salva os tokens limpos em um novo arquivo, separados por espaços.
