# Inteli - Instituto de Tecnologia e Liderança 

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="assets/logos/inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
</p>

# Fint-li

## Ceraza

## Integrantes: 
- <a href="https://www.linkedin.com/in/arthur-marques-5b1080346/">Arthur Marques de Almeida</a>
- <a href="https://www.linkedin.com/in/francisco-filho-87b243346">Francisco de Araújo Ferreira Filho</a>
- <a href="https://www.linkedin.com/in/guilhermeholandamarques/">Guilherme Holanda Marques</a> 
- <a href="https://www.linkedin.com/in/karolbarbosarocha/">Karol Rocha Barbosa</a> 
- <a href="https://www.linkedin.com/in/maria-vit%C3%B3ria-dos-santos/">Maria Vitória dos Santos</a>
- <a href="https://www.linkedin.com/in/mirela-bianchi-608601254/">Mirela Schneider Bianchi</a> 
- <a href="https://www.linkedin.com/in/viniciusciardi/">Vinícius Lucas Ciardi</a>

## Professores:
### Orientador(a) 
- <a href="https://www.linkedin.com/in/fabiana-martins-de-oliveira-8993b0b2/">Fabiana Martins de Oliveira</a>
### Instrutores
- <a href="https://www.linkedin.com/in/profclaudioandre/">Claudio Fernando André</a>
- <a href="https://www.linkedin.com/in/gui-cestari/">Guilherme Henrique de Oliveira Cestari</a> 
- <a href="https://www.linkedin.com/in/luciano-galdino-26191b36/">Luciano Galdino</a> 
- <a href="https://www.linkedin.com/in/natalia-k-37a62052/">Natalia Varela da Rocha Kloeckner</a>
- <a href="https://www.linkedin.com/in/rafaelwill/">Rafael Will Macedo de Araujo</a> 



## 📝 Descrição

A Finnet é uma empresa que atua há mais de 20 anos no modelo B2B, especializada em operações financeiras para outras empresas. Seu principal foco é otimizar processos como contas a pagar, contas a receber e fluxo de caixa. Entre seus produtos, destaca-se a plataforma Luna, voltada à gestão de cobranças e recebíveis.

Ao analisar os dados dos clientes que utilizam a Luna, a Finnet identificou altos índices de inadimplência, o que gerava impactos significativos, como redução do fluxo de caixa, imprevisibilidade organizacional e perda de competitividade. Para enfrentar esse desafio e agregar valor aos seus serviços, foi criada a Fint-li, uma solução inovadora baseada em machine learning para identificação de potenciais inadimplentes.

A Fint-li utiliza um modelo preditivo treinado com dados da plataforma Luna, aplicando aprendizagem supervisionada com o algoritmo de árvore de decisão Random Forest Regressor. O modelo analisa características do boleto emitido e do perfil do pagador, retornando a previsão de dias até o pagamento. A solução foi desenvolvida com base em uma análise de mercado robusta, que incluiu matriz SWOT, as cinco forças de Porter e o Canvas de proposta de valor. Com isso, a Fint-li oferece à Finnet uma ferramenta estratégica para antecipar riscos e melhorar a gestão de recebíveis.

<b>Link para vídeo demonstrativo:</b> <a href="https://inteli.edu.br">[Clique aqui para acessar o vídeo](https://www.youtube.com/watch?v=euvP6XJ_7Sg)</a>

---

## 📁 Estrutura de pastas

Abaixo está a descrição dos principais diretórios e arquivos que compõem a estrutura do projeto:

| Arquivo/Diretório | Descrição |
| :--- | :--- |
| **`documents/extras/dashboard/backend/`** | Contém o código da **API (FastAPI)**, incluindo o *endpoint* de previsão. É aqui que o modelo treinado (`modelo_artefatos.joblib`) deve ser movido para ser servido. |
| **`documents/extras/dashboard/frontend/`** | Contém o **código HTML, CSS e JavaScript** da interface de usuário que se conecta à API local. O arquivo principal a ser aberto é o `index.html`. |
| **`dados/`** | Contém os **dados brutos** e/ou dados pré-processados utilizados para o treinamento do modelo. |
| **`notebooks/`** | Contém todos os **Jupyter Notebooks** criados para a análise exploratória de dados (EDA), pré-processamento e desenvolvimento/treinamento do modelo. |
| **`.venv/`** | **Ambiente virtual** do Python, que contém todas as dependências isoladas do projeto. |
| **`assets/`** | Todas as imagens e mídias utilizadas nos notebooks e documentação. |
| **`documents/`** | Contém todos os documentos do projeto. |
| **`documents/extras/backend/requirements.txt`** | O arquivo que lista **todas as dependências** do Python, usadas tanto nos notebooks quanto no backend. |
| **`documents/extras/dashboard/treinar_e_salvar_modelo.py`** | O script principal usado para executar o pipeline de ML, treinar o modelo e salvar o artefato final (`modelo_artefatos.joblib`). |
| **`README.md`** | O arquivo que serve como guia e explicação geral sobre o projeto (o mesmo que você está lendo agora). |

---

## 💻 Execução dos projetos

Esta seção descreve os requisitos e os passos necessários para a execução dos notebooks e do Dashboard Preditivo Fint-li, que utiliza o algoritmo **Random Forest Regressor** para prever o prazo de pagamento de boletos e combater a inadimplência.

### Requisitos de Ambiente

Para executar qualquer parte deste projeto, você precisará dos seguintes softwares instalados:

1.  **Python:** Versão **3.11** (ou superior).
2.  **Git:** Para clonar o repositório.
3.  **VS Code:** (Visual Studio Code) com as extensões **Jupyter** e **Python** instaladas (para execução local).
4.  **Pré-requisito de Dados:** Os dados brutos do projeto devem estar em uma pasta chamada **`dados`** ou **`dados_novos`** na raiz do projeto.

### Dependências do Projeto

O projeto utiliza as seguintes bibliotecas, consolidadas no arquivo **`requirements.txt`**:

| Categoria | Bibliotecas Principais | Finalidade |
| :--- | :--- | :--- |
| **Análise e ML** | `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `joblib` | Manipulação de dados, treinamento de modelo, métricas e visualização. |
| **Backend (API)** | **`fastapi`**, **`uvicorn[standard]`**, **`pydantic`** | Criação e execução do servidor API que serve o modelo treinado. |

---

### 1. Execução Local (Notebooks e Dashboard)

A execução local é feita através de um ambiente virtual (`.venv`) para isolamento e correta gestão das dependências.

#### Passo 1: Configuração do Ambiente e Instalação de Dependências

1.  **Clone o Repositório:**
    ```bash
    git clone [https://github.com/Inteli-College/2025-2A-T18-IN03-G02.git](https://github.com/Inteli-College/2025-2A-T18-IN03-G02.git)
    cd 2025-2A-T18-IN03-G02
    ```
2.  **Crie e Ative o Ambiente Virtual (Python 3.11):**
    ```bash
    python3 -m venv .venv
    ```
    No macOS/Linux:
    ```bash
    source .venv/bin/activate
    ```
    No Windows (use no Prompt de Comando/PowerShell):
    ```bash
    .\.venv\Scripts\activate
    ```
3.  **Instale as Dependências:** Instale todas as bibliotecas a partir do arquivo de requisitos:
    ```bash
    pip install -r backend/requirements.txt
    ```

#### Passo 2: Execução dos Notebooks

Para rodar análises ou testes de modelos:

1.  **Abra o VS Code** na pasta do projeto.
2.  No notebook (`.ipynb`), **selecione o kernel/interpretador** correspondente ao ambiente virtual (`.venv`) ativado.
3.  Execute as células sequencialmente.

#### Passo 3: Execução do Dashboard Preditivo (Backend e Frontend)

Para rodar a solução completa (API + Interface Web):

##### 3.1 Treinamento e Salvar do Modelo

O modelo (`.joblib`) precisa ser gerado localmente:

1.  Execute o script de treinamento a partir da **raiz** do projeto (com o ambiente `.venv` ativo):
    ```bash
    python documents/extras/dashboard/treinar_e_salvar_modelo.py
    ```
    *Aguarde a execução. Ao final, o arquivo `modelo_artefatos.joblib` aparecerá na pasta raiz.*

##### 3.2 Início do Backend (API) e Dashboard

1.  **Mova o Artefato do Modelo:** Mova o arquivo `modelo_artefatos.joblib` que foi gerado para **dentro** da pasta **`extras/dashboard/backend`**.
2.  **Inicie a API (Backend):** Navegue até a pasta **`extras/dashboard/backend`** e inicie o servidor **Uvicorn**:
    ```bash
    cd extras/dashboard/backend
    uvicorn main:app --reload
    ```
    *O terminal deve exibir uma mensagem confirmando que o servidor está rodando em `http://127.0.0.1:8000`.*
3.  **Abra o Dashboard (Frontend):** Com o servidor do backend rodando (não feche a janela do terminal), navegue até a pasta **`extras/dashboard/frontend`** e abra o arquivo **`index.html`** em qualquer navegador.

O dashboard estará funcional e conectado à sua API local.

---

### 2. Execução em Nuvem (Google Colab)

A execução em nuvem é exclusiva para rodar os notebooks (`.ipynb`).

#### 1. Acesso, Clonagem e Salvamento

1.  **Acesse o Notebook:** Abra o arquivo `.ipynb` no GitHub e use a opção **"Open in Colab"**.

2.  **Aviso de Salvamento Crucial** ⚠️
    > Se o utilizador não salvar uma cópia do notebook no seu Google Drive próprio, **não será possível salvar as alterações** realizadas no arquivo. Recomendamos ir em **Arquivo (File)** $\rightarrow$ **Salvar uma Cópia no Drive (Save a Copy in Drive)**.

3.  **Instale as Dependências e Clone o Repositório:** Execute os seguintes comandos nas primeiras células para configurar a sessão:
    ```python
    # Instala bibliotecas necessárias para o Colab
    !pip install pandas scikit-learn matplotlib joblib

    # Clona o repositório para acesso aos dados
    !git clone [https://github.com/Inteli-College/2025-2A-T18-IN03-G02.git](https://github.com/Inteli-College/2025-2A-T18-IN03-G02.git)
    %cd 2025-2A-T18-IN03-G02
    ```

## 🗃 Histórico de lançamentos

### **0.1.0** – *16/08/2024*  
- **[Sprint 1]** Documentação, análise de mercado e entendimento do negócio.
    - Análise SWOT.
    - Value Proposition Canvas.
    - Matriz de Riscos.
    - Política de Privacidade.
    - 5 Forças de Porter.

### **0.2.0** – *30/08/2024*  
- **[Sprint 2]** Análise exploratória dos dados e levantamento de hipóteses iniciais.
    -  Identificação das colunas numéricas e categóricas.
    - Estatística descritiva das colunas.
    - Criação de 3 graficos para visualizar a relação entre variáveis escolhidas pelo grupo.

### **0.3.0** – *13/09/2024*  
- **[Sprint 3]** Preparação dos dados e desenvolvimento de um modelo preditivo preliminar.
    - proposta de features com a explicação completa da linha de raciocínio.
    - Apresentação das métricas relacionadas ao modelo.
    - Apresentação do primeiro modelo candidato(Gradient boost).

### **0.4.0** – *27/09/2024*  
- **[Sprint 4]** Comparação entre diferentes modelos preditivos para seleção da melhor abordagem.
    - Apresentação de 3 modelos(Gradient boost, random forest regressor e elastic Net).
    - Otimização de hiperparâmetros dos modelos.
    - Comparação das metricas dos modelos.

### **0.5.0** – *11/10/2024*  
- **[Sprint 5]** Lançamento da primeira versão do modelo preditivo, acompanhada de documentação completa.
    - Seleção final do modelo principal.
    - Melhorias na documentação final.

## 📋 Licença/License

Este projeto está licenciado sob a Creative Commons Attribution 4.0 International (CC BY 4.0). Isso permite que outras pessoas compartilhem e adaptem o conteúdo, desde que atribuam o devido crédito.
Atribuição: Grupo Ceraza / Solução Fint-li
<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1">
<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">Este projeto foi desenvolvido com base no <a property="dct:title" rel="cc:attributionURL" href="https://github.dev/Intelihub/Template_M3">MODELO GIT INTELI</a> by Inteli, licenciado sob <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>
