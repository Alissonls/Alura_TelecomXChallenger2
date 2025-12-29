import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def executar_eda():
    print("Carregando dados...")
    df = pd.read_csv("TelecomX_Cleaned.csv")
    
    # 1. Codificando o Churn (Evasão)
    print("Codificando Churn...")
    # O dataset já deve estar com 'Sim'/'Não' devido ao passo anterior
    df['ChurnBinario'] = df['Churn'].apply(lambda x: 1 if x == 'Sim' else 0)
    
    # 2. Engenharia de Features: NumServicos (Número de Serviços)
    # Lista de serviços para contar
    lista_servicos = ['PhoneService', 'MultipleLines', 'InternetService', 
                      'OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 
                      'TechSupport', 'StreamingTV', 'StreamingMovies']
    
    print("Calculando número de serviços por cliente...")
    
    # Função auxiliar para contar serviços ativos. 
    # Lógica: Se o valor for 'Yes' ou (para internet) diferente de 'No', conta como 1.
    def contar_servicos(linha):
        contagem = 0
        for servico in lista_servicos:
            valor = linha[servico]
            # Nota: As colunas de serviços continuam em Inglês ('Yes', 'No', etc)
            if valor == 'Yes' or (servico == 'InternetService' and valor != 'No'):
                contagem += 1
        return contagem

    df['NumServicos'] = df.apply(contar_servicos, axis=1)
    
    # 3. Análise de Correlação
    print("\nCorrelações calculadas com Churn:")
    features_numericas = ['tenure', 'Charges.Monthly', 'TotalCharges', 'NumServicos', 'ChurnBinario']
    matriz_corr = df[features_numericas].corr()
    print(matriz_corr['ChurnBinario'].sort_values(ascending=False))
    
    # 4. Visualizações
    
    # Mapa de Calor (Heatmap) da Correlação
    plt.figure(figsize=(10, 8))
    sns.heatmap(matriz_corr, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Matriz de Correlação')
    plt.tight_layout()
    plt.savefig('correlation_matrix.png')
    print("Salvo: correlation_matrix.png")
    
    # Boxplot: Cobranças Mensais vs Churn
    plt.figure(figsize=(8, 6))
    sns.boxplot(x='Churn', y='Charges.Monthly', data=df)
    plt.title('Cobranças Mensais vs Evasão (Churn)')
    plt.xlabel('Churn (Evasão)')
    plt.ylabel('Cobrança Mensal ($)')
    plt.savefig('churn_vs_charges_boxplot.png')
    print("Salvo: churn_vs_charges_boxplot.png")
    
    # Gráfico de Barras: Taxa de Churn por Número de Serviços
    plt.figure(figsize=(10, 6))
    sns.barplot(x='NumServicos', y='ChurnBinario', data=df, errorbar=None)
    plt.title('Taxa de Evasão por Número de Serviços')
    plt.xlabel('Número de Serviços Contratados')
    plt.ylabel('Taxa de Evasão')
    plt.savefig('churn_rate_by_services.png')
    print("Salvo: churn_rate_by_services.png")

if __name__ == "__main__":
    executar_eda()
