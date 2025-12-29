# Telecom X - Análise de Evasão de Clientes (Churn) 📊

Este projeto faz parte de um desafio de Data Science para analisar a evasão de clientes (Churn) da empresa fictícia **Telecom X**. O objetivo é coletar, limpar e explorar os dados para identificar padrões que levam os clientes a cancelarem seus contratos.

## 🛠️ Tecnologias Utilizadas
- **Python 3.11**
- **Pandas**: Manipulação e análise de dados.
- **Requests**: Coleta de dados via API.
- **Matplotlib & Seaborn**: Visualização de dados.

## 📁 Estrutura do Projeto
- `data_loader.py`: Script responsável por:
    - Baixar os dados brutos (JSON) da API.
    - Achatar colunas aninhadas (ETL).
    - Limpar e traduzir os dados.
    - Salvar o arquivo processado `TelecomX_Cleaned.csv`.
- `eda_analysis.py`: Script de Análise Exploratória de Dados (EDA) que:
    - Calcula correlações.
    - Gera gráficos de insights (salvos como PNG).
- `requirements.txt`: Lista de dependências do projeto.

## 🚀 Como Executar

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Carregue e processe os dados:**
   ```bash
   python data_loader.py
   ```
   *Isso gerará o arquivo `TelecomX_Cleaned.csv`.*

3. **Execute a análise exploratória:**
   ```bash
   python eda_analysis.py
   ```
   *Isso gerará os gráficos de análise (imagens PNG).*

## 📈 Principais Insights Encontrados

Após a análise dos dados, descobrirmos que:

1.  **Fidelidade (Tenure):** Existe uma forte correlação negativa (**-0.346**) entre o tempo de contrato e a evasão. Clientes novos têm muito mais chance de sair.
2.  **Preço (Cobranças):** Clientes com faturas mensais mais altas tendem a cancelar mais o serviço (correlação positiva **+0.189**).
3.  **Serviços:** A simples quantidade de serviços contratados tem pouco impacto direto na decisão de churn.

---
*Desenvolvido como parte do Challenger Data Science Alura.*
