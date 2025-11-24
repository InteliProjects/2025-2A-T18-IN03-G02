import pandas as pd
import numpy as np
import glob
import re
import joblib
import os
from sklearn.ensemble import RandomForestRegressor

print("Iniciando o processo de treinamento e salvamento do modelo...")
print("Aplicando pré-processamento e engenharia de features...")

# AJUSTE DE CAMINHO: Agora sobe três níveis ('../../../') para encontrar as pastas de dados na raiz.
arquivos = glob.glob("../../../dados/*.csv")
if not arquivos:
    arquivos = glob.glob("../../../dados_novos/*.csv")
    if not arquivos:
        print("ERRO: Nenhum arquivo de dados encontrado. Verifique se a pasta 'dados' ou 'dados_novos' está na raiz do seu projeto.")
        exit()

# O restante do código permanece o mesmo
dfs = []
for arq in arquivos:
    df = pd.read_csv(arq, sep="\t", encoding="utf-8-sig", engine="python")
    nome_arquivo = re.search(r"- ([^-\s]+)\.csv$", arq, re.IGNORECASE)
    df["grupo"] = nome_arquivo.group(1) if nome_arquivo else "Desconhecido"
    dfs.append(df)
dados = pd.concat(dfs, ignore_index=True)

def cep_para_estado(cep):
    if pd.isna(cep) or str(cep).strip() in ['\\N', 'nan']: return None
    cep_str = ''.join(filter(str.isdigit, str(cep).strip()))
    if len(cep_str) < 5: return None
    cep_str = cep_str.zfill(8)
    mapeamento = {'01':'SP','02':'SP','03':'SP','04':'SP','05':'SP','06':'SP','07':'SP','08':'SP','09':'SP','10':'SP','11':'SP','12':'SP','13':'SP','14':'SP','15':'SP','16':'SP','17':'SP','18':'SP','19':'SP','20':'RJ','21':'RJ','22':'RJ','23':'RJ','24':'RJ','25':'RJ','26':'RJ','27':'RJ','28':'RJ','29':'ES','30':'MG','31':'MG','32':'MG','33':'MG','34':'MG','35':'MG','36':'MG','37':'MG','38':'MG','39':'MG','40':'BA','41':'BA','42':'BA','43':'BA','44':'BA','45':'BA','46':'BA','47':'BA','48':'SE','49':'SE','50':'PE','51':'PE','52':'PE','53':'PE','54':'PE','55':'PE','56':'PE','57':'AL','58':'PB','59':'RN','60':'CE','61':'CE','62':'CE','63':'CE','64':'PI','65':'MA','66':'PA','67':'PA','68':'AP','69':'AM','70':'DF','71':'DF','72':'DF','73':'GO','74':'GO','75':'GO','76':'TO','77':'TO','78':'MT','79':'MS','80':'PR','81':'PR','82':'PR','83':'PR','84':'PR','85':'PR','86':'PR','87':'PR','88':'SC','89':'SC','90':'RS','91':'RS','92':'RS','93':'RS','94':'RS','95':'RS','96':'RS','97':'RS','98':'RS','99':'RS'}
    return mapeamento.get(cep_str[:2], None)

dados['pagador_estado'] = dados['pagador_cep'].apply(cep_para_estado).fillna('Estado não informado')
dados = dados[dados['pagador_estado'] != 'Estado não informado'].copy()
dados = dados.replace(r'^\\N$', np.nan, regex=True)
dados['qtd_acessos_pagador'] = pd.to_numeric(dados['qtd_acessos_pagador'], errors='coerce').fillna(0)
for col in ['data_inclusao', 'data_vencto', 'dt_pagto']:
    dados[col] = pd.to_datetime(dados[col], errors='coerce')
dados_pagos = dados[dados["dt_pagto"].notnull()].copy()
dados_pagos['dias_de_atraso'] = (dados_pagos['dt_pagto'] - dados_pagos['data_vencto']).dt.days
dados_pagos = dados_pagos[dados_pagos['dt_pagto'].dt.year >= 2000].copy()
dados_pagos_final = dados_pagos[dados_pagos['dias_de_atraso'] > -90].copy()
q_low  = dados_pagos_final['dias_de_atraso'].quantile(0.01)
q_high = dados_pagos_final['dias_de_atraso'].quantile(0.99)
dados_pagos_final = dados_pagos_final[(dados_pagos_final['dias_de_atraso'] >= q_low) & (dados_pagos_final['dias_de_atraso'] <= q_high)].copy()
media_atraso_por_pagador = dados_pagos_final.groupby('pagador_inscricao_hash')['dias_de_atraso'].mean()
media_global = dados_pagos_final['dias_de_atraso'].mean()

print("Treinando o modelo Random Forest...")
dados_pagos_final['dias_para_vencimento'] = (dados_pagos_final['data_vencto'] - dados_pagos_final['data_inclusao']).dt.days
dados_pagos_final = pd.get_dummies(dados_pagos_final, columns=["grupo", "banco", "pagador_estado", "pagador_cnpjcpf"], prefix=["grupo", "banco", "pagador_estado", "pagador_cnpjcpf"])
dados_pagos_final['pagador_inscricao_hash_encoded'] = dados_pagos_final['pagador_inscricao_hash'].map(media_atraso_por_pagador).fillna(media_global)
all_possible_features = dados_pagos_final.columns
features_to_use = [f for f in all_possible_features if f.startswith(('vl_boleto', 'qtd_acessos_pagador', 'pagador_inscricao_hash_encoded', 'dias_para_vencimento', 'grupo_', 'banco_', 'pagador_estado_', 'pagador_cnpjcpf_'))]
target_log = np.log1p(dados_pagos_final['dias_de_atraso'].clip(lower=0))
X = dados_pagos_final[features_to_use]
y = target_log
final_model = RandomForestRegressor(n_estimators=100, max_depth=20, max_features='sqrt', min_samples_leaf=2, min_samples_split=2, random_state=42, n_jobs=-1)
final_model.fit(X, y)

print("Salvando o modelo e os artefatos necessários...")
artefatos = {
    'model': final_model,
    'target_encoding_map': media_atraso_por_pagador,
    'global_mean': media_global,
    'feature_names': X.columns.tolist()
}
caminho_saida = os.path.join('backend', 'modelo_artefatos.joblib')
joblib.dump(artefatos, caminho_saida)

print(f"\\nProcesso concluído! O arquivo foi salvo em: {caminho_saida}")