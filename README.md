# 📊 Gerenciador de Dados e Relatórios Automatizados em Python

Este projeto é um script de automação em Python desenvolvido para processar arquivos de dados (`.csv`), executar cálculos financeiros/estruturais e gerar relatórios consolidados em formato `.txt`.

## 🚀 Tecnologias e Conceitos Utilizados
- **Linguagem:** Python 3
- **Manipulação de Arquivos:** Leitura (`csv.DictReader`) e escrita de arquivos (`open`).
- **Estrutura de Dados:** Dicionários para agregação de dados e listas.
- **Lógica e Tratamento de Erros:** Estruturas de decisão, repetição e blocos `try/except`.

## ⚙️ Como Funciona
1. O script lê o arquivo `dados.csv`.
2. Calcula o faturamento total e a quantidade total de itens vendidos.
3. Agrupa o faturamento por categoria de produtos.
4. Exporta o arquivo `relatorio_resumo.txt` com as informações formatadas.

## 💻 Como Executar

1. Clone este repositório:
   ```bash
   git clone https://github.com/MatheusBelthodo/gerenciador-relatorios-python.git
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd gerenciador-relatorios-python
   ```
3. Execute o script Python:
   ```bash
   python processador.py
   ```

---
Desenvolvido por **Matheus Ferreira Belthodo**
