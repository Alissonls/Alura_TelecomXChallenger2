import requests
import pandas as pd
import json

def carregar_dados():
    url = "https://raw.githubusercontent.com/ingridcristh/challenge2-data-science/main/TelecomX_Data.json"
    print(f"Buscando dados de {url}...")
    
    try:
        resposta = requests.get(url)
        resposta.raise_for_status() # Verifica erros HTTP
        
        dados = resposta.json()
        print("Dados obtidos com sucesso!")
        
        df = pd.DataFrame(dados)
        print("Dados convertidos para DataFrame!")
        
        return df
    
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar dados: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Erro ao processar JSON: {e}")
        return None
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None

def processar_dados(df):
    print("Iniciando processamento dos dados...")
    
    # Achatando colunas aninhadas
    colunas_aninhadas = ['customer', 'phone', 'internet', 'account']
    
    for col in colunas_aninhadas:
        print(f"Achatando coluna: {col}")
        # Normalizar a coluna JSON/dict
        normalizado = pd.json_normalize(df[col])
        # Juntar com o dataframe original
        df = df.join(normalizado)
        # Remover a coluna aninhada original
        df = df.drop(columns=[col])
        
    print("Colunas achatadas.")
    print("Colunas disponíveis:", df.columns.tolist())
    
    # Verificar se 'TotalCharges' existe ou tentar encontrar um nome aninhado
    coluna_total_charges = None
    if 'TotalCharges' in df.columns:
        coluna_total_charges = 'TotalCharges'
    elif 'Charges.Total' in df.columns: # Hipótese: pode estar aninhado em 'Charges' -> 'Total'
        coluna_total_charges = 'Charges.Total'
    
    if coluna_total_charges:
        print(f"Convertendo {coluna_total_charges} para numérico...")
        df[coluna_total_charges] = pd.to_numeric(df[coluna_total_charges], errors='coerce')
        
        # Renomear para TotalCharges limpo se necessário
        if coluna_total_charges != 'TotalCharges':
            df.rename(columns={coluna_total_charges: 'TotalCharges'}, inplace=True)

        cobrancas_nulas = df['TotalCharges'].isnull().sum()
        if cobrancas_nulas > 0:
            print(f"Encontradas {cobrancas_nulas} linhas com TotalCharges nulo após conversão.")
            df = df.dropna(subset=['TotalCharges'])
            print(f"Linhas com TotalCharges nulo removidas.")
    else:
        print("AVISO: Coluna 'TotalCharges' não encontrada! Verifique os nomes das colunas.")
    
    # Traduzir valores de Churn para PT-BR
    if 'Churn' in df.columns:
        print("Traduzindo valores de Churn para Português...")
        df['Churn'] = df['Churn'].map({'Yes': 'Sim', 'No': 'Não'})
        
    return df

if __name__ == "__main__":
    df = carregar_dados()
    if df is not None:
        print("\nFormato do DataFrame Original:", df.shape)
        
        df_limpo = processar_dados(df)
        
        print("\nFormato do DataFrame Limpo:", df_limpo.shape)
        print("\nPrimeiras 5 linhas do DataFrame Limpo:")
        print(df_limpo.head())
        print("\nInformações do DataFrame Limpo:")
        print(df_limpo.info())
        
        # Salvar para CSV
        arquivo_saida = "TelecomX_Cleaned.csv"
        df_limpo.to_csv(arquivo_saida, index=False)
        print(f"\nDados salvos em {arquivo_saida}")
