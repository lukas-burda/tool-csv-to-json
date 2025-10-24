# 📄 CSV to JSON Converter

Um script Python simples e eficiente para converter arquivos CSV em formato JSON, com suporte para processamento em lote e argumentos de linha de comando.

## 🚀 Características

- ✅ **Conversão individual**: Converte um arquivo CSV específico
- ✅ **Processamento em lote**: Processa todos os CSVs de uma pasta
- ✅ **Interface de linha de comando**: Fácil de usar via terminal
- ✅ **Tratamento de erros**: Validação robusta de arquivos
- ✅ **Suporte a caracteres especiais**: Encoding UTF-8 com `ensure_ascii=False`
- ✅ **Pasta de saída customizada**: Controle total sobre onde salvar os JSONs
- ✅ **Feedback visual**: Mensagens claras com emojis e status

## 📋 Pré-requisitos

- Python 3.6 ou superior
- Bibliotecas padrão do Python (csv, json, os, glob, argparse, pathlib)

## 🔧 Instalação

1. Clone ou baixe o arquivo `csv-to-json.py`
2. Certifique-se de que o Python está instalado e configurado no PATH
3. Não são necessárias dependências externas!

## 📖 Como Usar

### Sintaxe Básica

```bash
python csv-to-json.py [ARQUIVO_OU_PASTA] [OPÇÕES]
```

### Opções Disponíveis

| Opção | Descrição | Exemplo |
|-------|-----------|---------|
| `arquivo.csv` | Arquivo CSV específico para converter | `python csv-to-json.py dados.csv` |
| `--folder` ou `-f` | Pasta contendo arquivos CSV | `python csv-to-json.py -f pasta_csvs` |
| `--output` ou `-o` | Pasta de saída para arquivos JSON | `python csv-to-json.py -f csvs -o jsons` |
| `--verbose` ou `-v` | Mostrar informações detalhadas | `python csv-to-json.py -f . -v` |
| `--help` ou `-h` | Mostrar ajuda completa | `python csv-to-json.py --help` |

## 💡 Exemplos de Uso

### 1. Converter um arquivo específico

```bash
# Converte dados.csv para dados.json na mesma pasta
python csv-to-json.py dados.csv
```

### 2. Converter todos os CSVs de uma pasta

```bash
# Converte todos os CSVs da pasta "csv_files"
python csv-to-json.py --folder csv_files

# Versão curta
python csv-to-json.py -f csv_files
```

### 3. Converter com pasta de saída específica

```bash
# Converte todos os CSVs de "csv_files" e salva em "json_output"
python csv-to-json.py --folder csv_files --output json_output

# Versão curta
python csv-to-json.py -f csv_files -o json_output
```

### 4. Converter arquivo com nome de saída customizado

```bash
# Converte dados.csv para resultado_final.json
python csv-to-json.py dados.csv --output resultado_final.json
```

### 5. Converter todos os CSVs da pasta atual

```bash
# Converte todos os CSVs da pasta atual
python csv-to-json.py --folder .

# Com informações detalhadas
python csv-to-json.py -f . -v
```

### 6. Modo verbose (detalhado)

```bash
# Mostra informações detalhadas durante o processamento
python csv-to-json.py --folder csv_files --verbose
```

## 📁 Estrutura de Arquivos

### Entrada (CSV)
```csv
nome,idade,cidade
João,25,São Paulo
Maria,30,Rio de Janeiro
Pedro,22,Belo Horizonte
```

### Saída (JSON)
```json
[
    {
        "nome": "João",
        "idade": "25",
        "cidade": "São Paulo"
    },
    {
        "nome": "Maria",
        "idade": "30",
        "cidade": "Rio de Janeiro"
    },
    {
        "nome": "Pedro",
        "idade": "22",
        "cidade": "Belo Horizonte"
    }
]
```

## ⚠️ Observações Importantes

### Formato CSV
- O script usa a primeira linha como cabeçalho (nomes das colunas)
- Suporta encoding UTF-8
- Funciona com separadores padrão (vírgula)

### Nomes dos Arquivos de Saída
- **Arquivo único**: `arquivo.csv` → `arquivo.json`
- **Pasta**: Mantém o nome original, apenas muda a extensão
- **Customizado**: Use `--output nome_personalizado.json`

### Tratamento de Erros
- ✅ Verifica se arquivos/pastas existem
- ✅ Valida se é um arquivo CSV válido
- ✅ Cria pastas de saída automaticamente
- ✅ Mostra contador de sucessos/falhas

## 🔍 Exemplos Práticos

### Cenário 1: Converter dados de vendas
```bash
# Você tem uma pasta com vários CSVs de vendas mensais
python csv-to-json.py -f vendas_2024 -o json_vendas
```

### Cenário 2: Processar dados de clientes
```bash
# Converter arquivo específico de clientes
python csv-to-json.py clientes.csv --output clientes_final.json
```

### Cenário 3: Processar pasta atual
```bash
# Converter todos os CSVs da pasta atual
python csv-to-json.py -f . -v
```

## 🐛 Solução de Problemas

### Erro: "Arquivo não encontrado"
```bash
❌ Erro: Arquivo 'dados.csv' não encontrado!
```
**Solução**: Verifique se o arquivo existe e o caminho está correto.

### Erro: "Não é um arquivo CSV"
```bash
❌ Erro: 'arquivo.txt' não é um arquivo CSV!
```
**Solução**: Certifique-se de que o arquivo tem extensão `.csv`.

### Erro: "Pasta não encontrada"
```bash
❌ Erro: Pasta 'pasta_csvs' não encontrada!
```
**Solução**: Verifique se a pasta existe e o caminho está correto.

## 📊 Saída do Script

### Sucesso
```
📁 Encontrados 3 arquivos CSV na pasta: csv_files
✅ Convertido: csv_files/vendas_jan.csv -> csv_files/vendas_jan.json
✅ Convertido: csv_files/vendas_fev.csv -> csv_files/vendas_fev.json
✅ Convertido: csv_files/vendas_mar.csv -> csv_files/vendas_mar.json

📊 Resumo: 3/3 arquivos convertidos com sucesso!
🎉 Sucesso! Todos os 3 arquivos foram convertidos!
```

### Com Erros
```
📁 Encontrados 3 arquivos CSV na pasta: csv_files
✅ Convertido: csv_files/vendas_jan.csv -> csv_files/vendas_jan.json
❌ Erro ao converter csv_files/vendas_fev.csv: [Errno 2] No such file or directory
✅ Convertido: csv_files/vendas_mar.csv -> csv_files/vendas_mar.json

📊 Resumo: 2/3 arquivos convertidos com sucesso!
⚠️  2/3 arquivos convertidos com sucesso.
```

## 🤝 Contribuição

Sinta-se à vontade para:
- Reportar bugs
- Sugerir melhorias
- Adicionar novas funcionalidades
- Melhorar a documentação

## 📄 Licença

Este projeto é de código aberto e pode ser usado livremente para fins pessoais e comerciais.

---

**Desenvolvido com ❤️ para facilitar a conversão de dados CSV para JSON**
