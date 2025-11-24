import joblib
import pandas as pd
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from fastapi.middleware.cors import CORSMiddleware

# --- 1. INICIALIZAÇÃO DA API E CARREGAMENTO DO MODELO ---

app = FastAPI(title="API de Previsão de Inadimplência - Finnet/Inteli", version="1.0.0")

# Configuração do CORS para permitir que o frontend (rodando em file://) acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos
    allow_headers=["*"],  # Permite todos os headers
)

try:
    artefatos = joblib.load("modelo_artefatos.joblib")
    model = artefatos['model']
    target_encoding_map = artefatos['target_encoding_map']
    global_mean = artefatos['global_mean']
    feature_names = artefatos['feature_names']
    print("Modelo e artefatos carregados com sucesso.")
except FileNotFoundError:
    print("ERRO: 'modelo_artefatos.joblib' não encontrado. Execute 'treinar_e_salvar_modelo.py' primeiro.")
    model = None

# --- 2. DEFINIÇÃO DOS TIPOS DE DADOS DE ENTRADA ---

class BoletoInput(BaseModel):
    vl_boleto: float
    data_emissao: date
    data_vencto: date
    pagador_inscricao_hash: str
    grupo: str
    banco: str

# --- 3. CRIAÇÃO DO ENDPOINT DE PREVISÃO ---

@app.post("/prever_atraso")
async def prever_atraso(boleto_input: BoletoInput):
    if not model:
        return {"error": "Modelo não carregado."}

    # --- 4. ENGENHARIA DE FEATURES EM TEMPO REAL ---
    dados = pd.DataFrame([boleto_input.dict()])
    dados['data_emissao'] = pd.to_datetime(dados['data_emissao'])
    dados['data_vencto'] = pd.to_datetime(dados['data_vencto'])

    # a. Criar 'dias_para_vencimento' a partir das datas
    dados['dias_para_vencimento'] = (dados['data_vencto'] - dados['data_emissao']).dt.days
    
    # b. Target Encoding
    dados['pagador_inscricao_hash_encoded'] = dados['pagador_inscricao_hash'].map(target_encoding_map).fillna(global_mean)
    
    # c. One-Hot Encoding para 'grupo' e 'banco'
    dados = pd.get_dummies(dados, columns=['grupo', 'banco'])

    # d. Adicionar colunas faltantes e garantir a ordem correta
    X_para_previsao = pd.DataFrame(columns=feature_names)
    X_para_previsao = pd.concat([X_para_previsao, dados], ignore_index=True, sort=False).fillna(0)
    X_para_previsao = X_para_previsao[feature_names]

    # --- 5. EXECUÇÃO DA PREVISÃO ---
    previsao_log = model.predict(X_para_previsao)[0]
    previsao_dias = np.expm1(previsao_log)
    
    # --- 6. APLICAÇÃO DAS REGRAS DE NEGÓCIO ---
    recomendacoes = []
    if previsao_dias <= 1:
        recomendacoes.append("Baixo risco: Nenhuma ação de cobrança ativa necessária.")
    elif previsao_dias <= 7:
        recomendacoes.append("Risco moderado: Enviar lembrete 3 dias antes do vencimento.")
        recomendacoes.append("Sugerir opções de negociação via portal.")
    else:
        recomendacoes.append("Alto risco: Contato telefônico proativo 1 dia antes do vencimento.")
        recomendacoes.append("Prioridade máxima para a equipe de cobrança.")

    # --- 7. RETORNO DA RESPOSTA PARA O FRONTEND ---
    return {
        "predictedDelay": round(previsao_dias, 2),
        "impacts": { # Nota: Análise de impacto (SHAP) mockada para simplicidade
            "Histórico do Pagador": 0.6,
            "Prazo do Boleto": 0.25,
            "Valor": 0.15
        },
        "recommendations": recomendacoes
    }

@app.get("/")
def read_root():
    return {"status": "API de Previsão da Finnet no ar!"}