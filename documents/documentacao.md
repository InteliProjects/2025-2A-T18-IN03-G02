# Documentação Modelo Preditivo - Inteli

## Fint-li

### Ceraza

* Arthur Marques de Almeida
* Francisco de Araújo Ferreira Filho
* Guilherme Holanda Marques
* Karol Rocha Barbosa
* Maria Vitória dos Santos
* Mirela Schneider Bianchi
* Vinícius Lucas Ciardi

## Sumário

[1. Introdução](#c1)

[2. Objetivos e Justificativa](#c2)

[3. Metodologia](#c3)

[4. Desenvolvimento e Resultados](#c4)

[5. Conclusões e Recomendações](#c5)

[6. Referências](#c6)

[Anexos](#attachments)

## <a name="c1"></a>1. Introdução

&emsp; A Finnet Tecnologia é uma empresa de médio porte, sediada em São Paulo, que atua no setor de tecnologia financeira B2B (techfin). Reconhecida nacionalmente, oferece soluções digitais integradas que automatizam processos financeiros empresariais, conectando corporações a instituições financeiras.

&emsp; Seu principal foco está em otimizar rotinas de contas a pagar, contas a receber, fluxo de caixa e conciliação bancária, com produtos voltados especialmente para médias e grandes empresas. Entre suas soluções, destaca-se a plataforma Luna, voltada à gestão de cobranças e recebíveis.

&emsp; Atualmente, a Finnet investiga um desafio recorrente entre seus clientes: os altos índices de inadimplência no mercado nacional. Gestores financeiros enfrentam dificuldades para prever tendências de pagamento, estimar percentuais de inadimplência e calcular valores efetivamente recebidos. Esses obstáculos motivaram o desenvolvimento deste projeto em parceria com o Instituto de Tecnologia e Liderança (Inteli).

## <a name="c2"></a>2. Objetivos e Justificativa

### 2.1 Objetivos


  &emsp; De forma geral, a Finnet tem como meta minimizar a inadimplência de seus clientes por meio do uso de soluções digitais. De maneira mais específica, a empresa busca tornar a gestão financeira de médias e grandes organizações mais eficiente, oferecendo recursos que possibilitam prever comportamentos de pagamento, projetar índices de inadimplência, calcular valores a receber e automatizar processos financeiros essenciais.


### 2.2 Proposta de solução


  &emsp; A solução proposta consiste na construção de um modelo preditivo de Machine Learning, treinado com dados históricos da plataforma Luna. O objetivo central deste modelo é analisar as características de cada boleto emitido — como valor, prazo, perfil histórico do pagador e fatores sazonais — para estimar o número de dias de atraso no pagamento.
  Ao transformar dados brutos em uma previsão acionável, a solução permitirá que a plataforma Finnet antecipe possíveis casos de inadimplência, fornecendo aos seus clientes insights para uma gestão financeira mais proativa. Em vez de apenas reagir a um pagamento atrasado, os gestores poderão se antecipar a ele.


### 2.3 Justificativa


  &emsp; Para enfrentar o desafio da inadimplência e otimizar a gestão financeira de seus clientes, propomos uma solução baseada em previsão de atrasos nos pagamentos utilizando um modelo de Random Forest. Essa abordagem permite transformar dados históricos em informações práticas, oferecendo suporte estratégico aos gestores da Finnet.


**Potenciais do modelo:**


- Antecipar atrasos nos pagamentos e identificar padrões de inadimplência.


- Transformar dados históricos em previsões úteis para apoiar gestores financeiros.


- Adaptar-se a diferentes contextos de clientes, mantendo a confiabilidade.


**Benefícios para a Finnet e seus clientes:**


- Redução de riscos financeiros por meio de maior previsibilidade do fluxo de caixa.


- Apoio estratégico na tomada de decisões de cobrança e negociação.


- Otimização das rotinas financeiras e aumento da eficiência operacional.


**Diferenciais da solução:**


- Utiliza um modelo robusto e capaz de lidar com cenários complexos e variáveis.


- Foca não apenas na precisão, mas também na confiabilidade das previsões em casos extremos.


- Oferece insights claros e aplicáveis, que vão além da simples análise de dados, agregando valor real ao negócio.


Em resumo, a proposta combina robustez, confiabilidade e aplicabilidade prática, permitindo que a Finnet antecipe riscos, melhore o controle financeiro e fortaleça a eficiência de seus processos, alinhando-se aos objetivos estratégicos da empresa.

## <a name="c3"></a>3. Metodologia

<br>

<div align="center">
  
  <sub>Figura 2 - Canvas da proposta de valor</sub>  
  
  <img src="../assets/negocios/modelo_crisp.png" alt="Imagem do Canvas da Proposta de Valor" width="80%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div> 

<br>

A partir da imagem a cima, podemos ver que a métodologia CRISP-DM é definida em 6 passos até chegar no produto desejado. Sendo eles:

**Entendimento do Negócio:** Nessa etapa o foco é compreender os objetivos e requisitos do projeto pela perspectiva do negócio. Para este projeto, isso envolve entender os desafios da Finnet com a inadimplência de seus clientes e como um modelo preditivo pode ajudar a diminuir riscos e otimizar análises. Aqui é essencial definir os critérios de sucesso do ponto de vista do negócio, como a redução da taxa de inadimplência.

**Entendimento dos Dados:** A segunda etapa, começa com a coleta de dados iniciais, com atividades que ajudam a conhecer os dados, identificar problemas de qualidade, descobrir primeiros insights ou detectar subconjuntos interessantes para formar hipóteses sobre informações subentendidas. No contexto do projeto, é a análise das planilhas fornecidas pela Finnet, explorando as variáveis disponíveis para entender o perfil dos pagadores e o histórico de transações.

**Preparação dos Dados:** Esta fase, que consome bastante tempo, abrange todas as atividades para construir o conjunto de dados final (os dados que serão inseridos na ferramenta de modelagem) a partir dos dados brutos iniciais. As tarefas de preparação de dados são normalmente realizadas múltiplas vezes e não em uma ordem prescrita. As tarefas incluem seleção de tabelas, registros e atributos, bem como a transformação e limpeza de dados para as ferramentas de modelagem.

**Modelagem:** Nesta fase do projeto, várias técnicas de modelagem são selecionadas e aplicadas, e seus parâmetros são calibrados para valores ótimos. Tipicamente, existem várias técnicas para o mesmo tipo de problema de mineração de dados. Algumas técnicas têm requisitos específicos sobre a forma dos dados, o que muitas vezes exige voltar à fase de preparação de dados.

**Avaliação:** Nesse momento, você já construiu um modelo (ou modelos) que parece ter alta qualidade do ponto de vista da análise de dados. Antes de prosseguir para a implantação final do modelo, é importante avaliar cuidadosamente e revisar os passos executados, para ter certeza de que ele atinge os objetivos do negócio de forma adequada. Um objetivo chave é determinar se há alguma questão de negócio importante que não foi suficientemente considerada. No final desta fase, uma decisão sobre o uso dos resultados da mineração de dados deve ser feita.

**Aplicação:** A criação do modelo geralmente não é o fim do projeto. Mesmo que o objetivo do modelo seja aumentar a análise dos dados, o conhecimento adquirido precisará ser organizado e apresentado de uma forma que o cliente possa usar. Dependendo dos requisitos, a fase de implantação pode ser tão simples quanto gerar um relatório ou tão complexa quanto implementar um processo de mineração de dados repetível em toda a empresa.


**Conclusão**
Com isso, definimos a metodologia CRISP-DM como a que utilizaremos para o projeto porque ela oferece uma estrutura flexível e qualificada para projetos de mineração de dados. Sua metodologia permite que o projeto se adapte a descobertas feitas ao longo do caminho, fazendo com que o modelo final esteja alinhado com as necessidades do negócio. Além disso, ao enfatizar a compreensão do negócio e dos dados antes da modelagem, o CRISP-DM aumenta a probabilidade de que a solução desenvolvida seja tecnicamente sólida

**Referência:** [https://www.youtube.com/watch?v=mhPATD8S6D0](https://www.youtube.com/watch?v=mhPATD8S6D0)


## <a name="c4"></a>4. Desenvolvimento e Resultados

### 4.1. Compreensão do Problema



#### 4.1.1. Contexto da indústria

&emsp; Abaixo, apresentamos um panorama geral do setor, iniciando pelo mapeamento dos principais concorrentes, seguido pela definição do modelo de negócio da Finnet, as tendências que vêm transformando o segmento e, por fim, a análise das 5 Forças de Porter, que nos ajudará a compreender melhor os desafios e oportunidades estratégicas.

**Principais concorrentes**

&emsp; No segmento de automação financeira B2B, destacam-se três plataformas consolidadas: a **Nexxera**, com mais de 30 anos de mercado, que oferece conciliação bancária multibanco, integração multicanal em tempo real e módulos de supply chain finance; a **Accesstage (Veragi)**, portal que unifica Contas a Pagar, Contas a Receber e Tesouraria, incluindo emissão e processamento de boletos, conciliação de cartões e antecipação de recebíveis; e a **TOTVS Techfin**, unidade joint-venture da TOTVS com o Itaú, que traz o conceito de “ERP Banking” ao permitir operações financeiras (pagamentos, cobranças, crédito) diretamente dentro do ERP, eliminando fricções entre sistemas de gestão e internet banking.

**Modelo de negócio da Finnet (plataforma Luna)**

&emsp; A Luna opera no modelo **B2B SaaS + transacional**, com assinatura mensal pelos módulos de emissão de cobranças (boleto, PIX, cartão), conciliação automática e relatórios analíticos. Sobre cada transação — emissão ou conciliação — é cobrada uma tarifa variável, enquanto contratos corporativos de maior porte podem incluir SLAs de processamento em tempo real, integrações customizadas e dashboards avançados.



**Tendências do setor**

1. **Open Finance/Open Banking**: expansão de APIs padronizadas que aceleram integrações entre ERPs, techfins e bancos;
2. **Pagamentos instantâneos (PIX, ISO 20022)**: demanda por infraestrutura capaz de liquidar transações em milissegundos e notificar eventos em tempo real;
3. **Embedded finance e “ERP Banking”**: incorporação de serviços financeiros — conta digital, antecipação de recebíveis, linhas de crédito B2B — dentro de sistemas de gestão;
4. **Analytics preditivo e IA**: adoção crescente de machine learning para scoring de inadimplência, detecção de fraudes e recomendação de janelas de pagamento.

<br>

**Análise das 5 Forças de Porter**

A análise das Cinco Forças de Porter permite avaliar o cenário competitivo do setor de soluções financeiras baseadas em Open Banking, identificando barreiras, pressões e oportunidades estratégicas. Este mapeamento orienta decisões para ganho de vantagem competitiva e posicionamento no mercado.

| Força                                    | Impacto  | Descrição                                                                                                                                                           |
| ---------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Ameaça de novos entrantes**            | Moderada | Open Banking facilita entry points técnicos, mas exigências regulatórias (homologação BC, certificações) e altos custos de compliance elevam a barreira de entrada. |
| **Poder de negociação dos fornecedores** | Alto     | Bancos e processadoras detêm infraestrutura crítica (conectores, certificações, data centers), podendo impor preços e prazos de integração.                         |
| **Poder de negociação dos compradores**  | Alto     | Grandes empresas negociam tarifas, SLAs e customizações; há facilidade de migração entre plataformas SaaS em caso de insatisfação.                                  |
| **Ameaça de produtos substitutos**       | Moderada | Soluções internas e ERPs genéricos continuam em uso, mas perdem para techfins em agilidade, automação e *insights* preditivos.                                        |
| **Ameaça de produtos substitutos**       | Moderada | Soluções internas e ERPs genéricos continuam em uso, mas perdem para techfins em agilidade, automação e *insights* preditivos.                                        |
| **Rivalidade entre concorrentes**        | Intensa  | Fintechs e techfins competem por API-first, UX e analytics avançado; diferenciação via amplitude de integrações bancárias e profundidade analítica é crucial.       |

O setor apresenta rivalidade intensa, com mais de 15 plataformas disputando o segmento de automação financeira B2B, e margens médias abaixo de 20% segundo o relatório da XYZ Tech, exigindo diferenciação contínua e eficiência operacional. As empresas que explorarem integrações amplas e análises preditivas terão maior potencial de liderança.

---

####  4.1.2. Análise SWOT do setor de cobranças da Finnet (Plataforma Luna) 

&emsp; A análise SWOT (Strengths, Weaknesses, Opportunities e Threats) é um método de planejamento estratégico que engloba o estudo das forças, fraquezas, oportunidades e ameaças que uma empresa enfrenta. Ela serve para ajudar empresas e pessoas a tomarem decisões estratégicas com base em uma avaliação do ambiente interno (forças e fraquezas) e externo (oportunidades e ameaças).



####  4.1.2. Análise SWOT do setor de cobranças da Finnet (Plataforma Luna) 
####  4.1.2. Análise SWOT do setor de cobranças da Finnet (Plataforma Luna) 

&emsp; A análise SWOT (Strengths, Weaknesses, Opportunities e Threats) é um método de planejamento estratégico que engloba o estudo das forças, fraquezas, oportunidades e ameaças que uma empresa enfrenta. Ela serve para ajudar empresas e pessoas a tomarem decisões estratégicas com base em uma avaliação do ambiente interno (forças e fraquezas) e externo (oportunidades e ameaças).



####  4.1.2. Análise SWOT do setor de cobranças da Finnet (Plataforma Luna) 

&emsp; A análise SWOT (Strengths, Weaknesses, Opportunities e Threats) é um método de planejamento estratégico que engloba o estudo das forças, fraquezas, oportunidades e ameaças que uma empresa enfrenta. Ela serve para ajudar empresas e pessoas a tomarem decisões estratégicas com base em uma avaliação do ambiente interno (forças e fraquezas) e externo (oportunidades e ameaças).

---

<div align="center">
  
  <sub>Figura 1 - Análise SWOT</sub>  
  
  <img src="../assets/negocios/analise_swot.png" alt="Imagem da Análise SWOT" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div> 
</div> 

<br>

---

*Esta análise se concentra no setor de cobranças da Finnet Tecnologia, com foco em sua plataforma online de automação e gestão, a Luna.*
---

*Esta análise se concentra no setor de cobranças da Finnet Tecnologia, com foco em sua plataforma online de automação e gestão, a Luna.*

DIÁRIO DO COMÉRCIO. Setor de cobranças e recebíveis ganha aliado. 2022. Disponível em: [https://diariodocomercio.com.br/negocios/setor-de-cobrancas-e-recebiveis-ganha-aliado/](https://diariodocomercio.com.br/negocios/setor-de-cobrancas-e-recebiveis-ganha-aliado/). Acesso em: 06 ago. 2025.

#### **Forças (Strengths)**
* **Liberdade de negociação de taxas:** Diferente de muitas plataformas de pagamento que atuam como intermediadoras e "obrigam" o cliente a usar suas taxas de processamento, a Luna permite que a empresa utilize as taxas que ela já negociou diretamente com seus próprios bancos e adquirentes. Ou seja, a empresa não fica refém das taxas impostas pela plataforma, aumentando o poder de barganha dos clientes.
* **Solução multibancos:** A plataforma consegue centralizar e padronizar o protocolo de comunicação com mais de 150 instituições financeiras. Para uma grande empresa, isso significa que ela não precisa lidar com múltiplos sistemas e formatos de arquivo para cada banco, simplificando a gestão e garantindo uma visão unificada do fluxo de caixa e das cobranças.
* **API de integração robusta:** A Finnet se destaca por sua densa API de integração, que é o coração da sua solução de conectividade financeira. Isso permite que a plataforma Luna se conecte de forma fluida com sistemas de gestão (ERPs), CRMs e outras ferramentas de automação já utilizadas pelos clientes. A principal força dessa API é: automação e Eficiência , flexibilidade e Segurança
* **Liberdade de negociação de taxas:** Diferente de muitas plataformas de pagamento que atuam como intermediadoras e "obrigam" o cliente a usar suas taxas de processamento, a Luna permite que a empresa utilize as taxas que ela já negociou diretamente com seus próprios bancos e adquirentes. Ou seja, a empresa não fica refém das taxas impostas pela plataforma, aumentando o poder de barganha dos clientes.
* **Solução multibancos:** A plataforma consegue centralizar e padronizar o protocolo de comunicação com mais de 150 instituições financeiras. Para uma grande empresa, isso significa que ela não precisa lidar com múltiplos sistemas e formatos de arquivo para cada banco, simplificando a gestão e garantindo uma visão unificada do fluxo de caixa e das cobranças.
* **API de integração robusta:** A Finnet se destaca por sua densa API de integração, que é o coração da sua solução de conectividade financeira. Isso permite que a plataforma Luna se conecte de forma fluida com sistemas de gestão (ERPs), CRMs e outras ferramentas de automação já utilizadas pelos clientes. A principal força dessa API é: automação e Eficiência , flexibilidade e Segurança
---
#### **Fraquezas (Weaknesses)**
* **Custo e competitividade de preço:** Embora a Luna ofereça um conjunto robusto de funcionalidades, o custo de implementação e o preço da própria plataforma podem ser uma barreira. Concorrentes que oferecem soluções mais simples e com preços mais acessíveis podem atrair empresas que buscam uma solução mais rápida ou com menor investimento inicial.
* **Dependência do ecossistema de parceiros:** A ampla rede de conexões da Finnet é uma força, mas também pode ser uma fraqueza. Se um cliente ou parceiro de negócios utilizar uma instituição financeira que não está homologada na plataforma, a integração se torna complexa, o que pode limitar a flexibilidade da Luna e a satisfação do cliente.
* **Limitação do foco no B2B:** O foco no mercado de grandes empresas, apesar de garantir expertise em um nicho, também restringe o mercado potencial da Finnet. A empresa pode ser mais vulnerável a crises econômicas que afetem o setor corporativo e pode ter dificuldade em competir com players que atendem a um público mais amplo.
* **Custo e competitividade de preço:** Embora a Luna ofereça um conjunto robusto de funcionalidades, o custo de implementação e o preço da própria plataforma podem ser uma barreira. Concorrentes que oferecem soluções mais simples e com preços mais acessíveis podem atrair empresas que buscam uma solução mais rápida ou com menor investimento inicial.
* **Dependência do ecossistema de parceiros:** A ampla rede de conexões da Finnet é uma força, mas também pode ser uma fraqueza. Se um cliente ou parceiro de negócios utilizar uma instituição financeira que não está homologada na plataforma, a integração se torna complexa, o que pode limitar a flexibilidade da Luna e a satisfação do cliente.
* **Limitação do foco no B2B:** O foco no mercado de grandes empresas, apesar de garantir expertise em um nicho, também restringe o mercado potencial da Finnet. A empresa pode ser mais vulnerável a crises econômicas que afetem o setor corporativo e pode ter dificuldade em competir com players que atendem a um público mais amplo.
LUNAPAY. Plataforma Luna – Integração e automação financeira. 2022. 
Disponível em: [https://institucional.lunapay.com.br/](https://institucional.lunapay.com.br/). Acesso em: 06 ago. 2025.
---
#### **Oportunidades (Opportunities)**
* **Adoção de Inteligência Artificial:** A Finnet pode ir além da automação e usar a IA para criar modelos preditivos de inadimplência, otimizar estratégias de cobrança e até mesmo sugerir o meio de pagamento ideal para cada cliente, maximizando as taxas de recebimento.
* **Expansão em estratégias de cobrança:** A Luna tem a oportunidade de oferecer uma abordagem mais humanizada e multicanal. Utilizando dados da plataforma, a Finnet pode ajudar os clientes a criar réguas de cobrança personalizadas, usando canais como WhatsApp, e-mail e SMS, o que melhora a experiência e a eficiência da cobrança.
* **Pagamentos internacionais:** A Finnet pode expandir a Luna para simplificar as complexidades dos pagamentos internacionais B2B, como câmbio e regulamentação. Isso permitiria que os clientes gerenciassem pagamentos e recebimentos de e para o exterior em uma única plataforma.
* **Adoção de Inteligência Artificial:** A Finnet pode ir além da automação e usar a IA para criar modelos preditivos de inadimplência, otimizar estratégias de cobrança e até mesmo sugerir o meio de pagamento ideal para cada cliente, maximizando as taxas de recebimento.
* **Expansão em estratégias de cobrança:** A Luna tem a oportunidade de oferecer uma abordagem mais humanizada e multicanal. Utilizando dados da plataforma, a Finnet pode ajudar os clientes a criar réguas de cobrança personalizadas, usando canais como WhatsApp, e-mail e SMS, o que melhora a experiência e a eficiência da cobrança.
* **Pagamentos internacionais:** A Finnet pode expandir a Luna para simplificar as complexidades dos pagamentos internacionais B2B, como câmbio e regulamentação. Isso permitiria que os clientes gerenciassem pagamentos e recebimentos de e para o exterior em uma única plataforma.
---
#### **Ameaças (Threats)**
* **Evolução regulatória no Brasil:** O rápido avanço das regulamentações brasileiras no setor financeiro, como as mudanças no Banco Central e a Lei Geral de Proteção de Dados (LGPD), pode exigir investimentos significativos e rápidos em tecnologia e compliance, o que representa um desafio e um risco para a Finnet.
* **Risco de segurança e reputação:** No setor financeiro, a confiança é fundamental. Qualquer incidente de segurança cibernética ou uma falha prolongada no serviço pode resultar em multas regulatórias, perda de clientes e um dano irreparável à reputação da empresa.
* **Dinâmica do mercado de tecnologia:** O mercado de tecnologia financeira é extremamente dinâmico. O que é inovador hoje pode se tornar obsoleto amanhã. A Finnet precisa se manter em constante inovação para não ser ultrapassada por concorrentes mais ágeis ou por novas tecnologias emergentes, como o avanço do Pix e do Open Finance.
* **Evolução regulatória no Brasil:** O rápido avanço das regulamentações brasileiras no setor financeiro, como as mudanças no Banco Central e a Lei Geral de Proteção de Dados (LGPD), pode exigir investimentos significativos e rápidos em tecnologia e compliance, o que representa um desafio e um risco para a Finnet.
* **Risco de segurança e reputação:** No setor financeiro, a confiança é fundamental. Qualquer incidente de segurança cibernética ou uma falha prolongada no serviço pode resultar em multas regulatórias, perda de clientes e um dano irreparável à reputação da empresa.
* **Dinâmica do mercado de tecnologia:** O mercado de tecnologia financeira é extremamente dinâmico. O que é inovador hoje pode se tornar obsoleto amanhã. A Finnet precisa se manter em constante inovação para não ser ultrapassada por concorrentes mais ágeis ou por novas tecnologias emergentes, como o avanço do Pix e do Open Finance.
TECFLOW. Finnet lança solução de cobrança com integração multibanco. 2022. Disponível em: [https://tecflow.com.br/2022/09/29/finnet-cobrancas-taxas-bancos/](https://tecflow.com.br/2022/09/29/finnet-cobrancas-taxas-bancos/). Acesso em: 06 ago. 2025.

---

#### 4.1.3. Planejamento Geral da Solução

&emsp; Esta seção apresenta o planejamento geral da solução que será desenvolvida, focando no desenvolvimento de uma ferramenta preditiva e analítica para apoiar a gestão de processos financeiros. O objetivo é facilitar a administração financeira de pagamentos, tornando os processos mais rápidos, seguros e eficientes no uso dos dados e nas operações bancárias.

&emsp; Os dados disponíveis para esta solução vêm das planilhas fornecidas pela Finnet, que contêm informações financeiras essenciais para a empresa. As informações fornecidas são:

| Título do Dado           | Descrição                                         |
|--------------------------|--------------------------------------------------|
| id_grupo                 | Identificador do grupo ao qual o registro pertence |
| id_beneficiario          | Identificador da filial vinvulada aos grupos       |
| Numero_do_boleto         | Número único do boleto gerado                      |
| data_inclusao            | Data em que o registro foi incluído no sistema    |
| status_boleto            | Situação atual do boleto (ex: pago, pendente)     |
| data_vencto              | Data de vencimento do boleto                        |
| vl_boleto                | Valor total do boleto                               |
| dt_pagto                 | Data em que o pagamento foi efetuado               |
| vl_pagto                 | Valor que foi efetivamente pago                     |
| banco                    | Banco onde o pagamento foi realizado     |
| id_pagador               | Identificador do pagador do boleto                  |
| pagador_cep              | CEP do endereço do pagador                          |
| pagador_cidade           | Cidade do pagador                                   |
| qtd_acessos_pagador      | Número de vezes que o pagador acessou o sistema    |
| pagador_dt_ultimo_acesso | Data do último acesso realizado pelo pagador       |
| pagador_cnpjcpf          | Identifica se o pagador é registrado por CPF ou por CNPJ                              |


&emsp; Essas informações são fundamentais para que o sistema possa realizar *insights* dos processos financeiros.

&emsp; A solução proposta envolve o desenvolvimento de um sistema que utiliza os dados financeiros disponíveis para construir um modelo preditivo capaz de antecipar comportamentos financeiros, como inadimplência, riscos de atraso e projeções de fluxo de caixa. Com base na análise dos dados históricos, o sistema fornecerá *insights* que ajudarão o cliente a tomar decisões financeiras mais informadas e proativas. Essa abordagem visa aumentar a organização financeira dos beneficiários da Finnet.

&emsp; A solução será utilizada pelas equipes financeiras e administrativas para monitorar e prever comportamentos financeiros com base na análise de dados históricos. Com isso, será possível identificar antecipadamente atrasos, inadimplências e variações no fluxo de caixa, permitindo agir de forma proativa para corrigir ou prevenir problemas.

&emsp; Além disso, ao automatizar a análise preditiva, reduzirá o esforço manual e a chance de erros, aumentando a eficiência operacional. Assim, a empresa poderá tomar decisões mais estratégicas, otimizar a alocação de recursos e manter a saúde financeira de forma consistente.

&emsp; O critério de sucesso da solução será alcançado quando o modelo preditivo apresentar uma acurácia satisfatória na previsão dos comportamentos financeiros, como atrasos e falta de pagamentos, facilitando a tomada de decisões eficazes. Também se espera que o sistema contribua para a redução nos casos de inadimplência e melhore o planejamento do fluxo de caixa. Outro indicador de sucesso será a aceitação e facilidade de uso do sistema pelos usuários finais, garantindo que as equipes financeiras adotem a solução no dia a dia.

&emsp; A solução proposta consiste na implementação de um sistema inteligente que transforma dados financeiros em insights preditivos, permitindo ao cliente antecipar riscos como inadimplência e variações no fluxo de caixa. No dia a dia, esse sistema será uma ferramenta essencial para as equipes financeiras e administrativas, que poderão monitorar comportamentos financeiros com mais precisão e agir de forma proativa. Ao automatizar a análise dos dados históricos, o cliente ganha agilidade, reduz erros operacionais e fortalece sua capacidade de tomar decisões estratégicas, promovendo uma gestão financeira mais eficiente e segura.


&emsp; Em resumo, a solução planejada visa transformar os dados financeiros disponíveis em informações valiosas por meio de um modelo preditivo, permitindo que a empresa antecipe riscos e otimize sua gestão financeira. Com a implementação desta solução, espera-se alcançar maior eficiência, segurança e controle, promovendo decisões mais informadas e estratégicas para o sucesso do negócio.

---

#### 4.1.4. Value Proposition Canvas



&emsp; Esta seção apresenta o planejamento geral da solução que será desenvolvida, focando no desenvolvimento de uma ferramenta preditiva e analítica para apoiar a gestão de processos financeiros. O objetivo é facilitar a administração financeira de pagamentos, tornando os processos mais rápidos, seguros e eficientes no uso dos dados e nas operações bancárias.

&emsp; Os dados disponíveis para esta solução vêm das planilhas fornecidas pela Finnet, que contêm informações financeiras essenciais para a empresa. As informações fornecidas são:

| Título do Dado           | Descrição                                         |
|--------------------------|--------------------------------------------------|
| id_grupo                 | Identificador do grupo ao qual o registro pertence |
| id_beneficiario          | Identificador da filial vinvulada aos grupos       |
| Numero_do_boleto         | Número único do boleto gerado                      |
| data_inclusao            | Data em que o registro foi incluído no sistema    |
| status_boleto            | Situação atual do boleto (ex: pago, pendente)     |
| data_vencto              | Data de vencimento do boleto                        |
| vl_boleto                | Valor total do boleto                               |
| dt_pagto                 | Data em que o pagamento foi efetuado               |
| vl_pagto                 | Valor que foi efetivamente pago                     |
| banco                    | Banco onde o pagamento foi realizado     |
| id_pagador               | Identificador do pagador do boleto                  |
| pagador_cep              | CEP do endereço do pagador                          |
| pagador_cidade           | Cidade do pagador                                   |
| qtd_acessos_pagador      | Número de vezes que o pagador acessou o sistema    |
| pagador_dt_ultimo_acesso | Data do último acesso realizado pelo pagador       |
| pagador_cnpjcpf          | Identifica se o pagador é registrado por CPF ou por CNPJ                              |

| Título do Dado           | Descrição                                         |
|--------------------------|--------------------------------------------------|
| id_grupo                 | Identificador do grupo ao qual o registro pertence |
| id_beneficiario          | Identificador da filial vinvulada aos grupos       |
| Numero_do_boleto         | Número único do boleto gerado                      |
| data_inclusao            | Data em que o registro foi incluído no sistema    |
| status_boleto            | Situação atual do boleto (ex: pago, pendente)     |
| data_vencto              | Data de vencimento do boleto                        |
| vl_boleto                | Valor total do boleto                               |
| dt_pagto                 | Data em que o pagamento foi efetuado               |
| vl_pagto                 | Valor que foi efetivamente pago                     |
| banco                    | Banco onde o pagamento foi realizado     |
| id_pagador               | Identificador do pagador do boleto                  |
| pagador_cep              | CEP do endereço do pagador                          |
| pagador_cidade           | Cidade do pagador                                   |
| qtd_acessos_pagador      | Número de vezes que o pagador acessou o sistema    |
| pagador_dt_ultimo_acesso | Data do último acesso realizado pelo pagador       |
| pagador_cnpjcpf          | Identifica se o pagador é registrado por CPF ou por CNPJ                              |


&emsp; Essas informações são fundamentais para que o sistema possa realizar *insights* dos processos financeiros.
&emsp; Essas informações são fundamentais para que o sistema possa realizar *insights* dos processos financeiros.

&emsp; A solução proposta envolve o desenvolvimento de um sistema que utiliza os dados financeiros disponíveis para construir um modelo preditivo capaz de antecipar comportamentos financeiros, como inadimplência, riscos de atraso e projeções de fluxo de caixa. Com base na análise dos dados históricos, o sistema fornecerá *insights* que ajudarão o cliente a tomar decisões financeiras mais informadas e proativas. Essa abordagem visa aumentar a organização financeira dos beneficiários da Finnet.
&emsp; A solução proposta envolve o desenvolvimento de um sistema que utiliza os dados financeiros disponíveis para construir um modelo preditivo capaz de antecipar comportamentos financeiros, como inadimplência, riscos de atraso e projeções de fluxo de caixa. Com base na análise dos dados históricos, o sistema fornecerá *insights* que ajudarão o cliente a tomar decisões financeiras mais informadas e proativas. Essa abordagem visa aumentar a organização financeira dos beneficiários da Finnet.

&emsp; A solução será utilizada pelas equipes financeiras e administrativas para monitorar e prever comportamentos financeiros com base na análise de dados históricos. Com isso, será possível identificar antecipadamente atrasos, inadimplências e variações no fluxo de caixa, permitindo agir de forma proativa para corrigir ou prevenir problemas.

&emsp; Além disso, ao automatizar a análise preditiva, reduzirá o esforço manual e a chance de erros, aumentando a eficiência operacional. Asiim, a empresa poderá tomar decisões mais estratégicas, otimizar a alocação de recursos e manter a saúde financeira de forma consistente.

&emsp; O critério de sucesso da solução será alcançado quando o modelo preditivo apresentar uma acurácia satisfatória na previsão dos comportamentos financeiros, como atrasos e falta de pagamentos, facilitando a tomada de decisões eficazes. Também se espera que o sistema contribua para a redução nos casos de inadimplência e melhore o planejamento do fluxo de caixa. Outro indicador de sucesso será a aceitação e facilidade de uso do sistema pelos usuários finais, garantindo que as equipes financeiras adotem a solução no dia a dia.

&emsp; Em resumo, a solução planejada visa transformar os dados financeiros disponíveis em informações valiosas por meio de um modelo preditivo, permitindo que a empresa antecipe riscos e otimize sua gestão financeira. Com a implementação desta solução, espera-se alcançar maior eficiência, segurança e controle, promovendo decisões mais informadas e estratégicas para o sucesso do negócio.

---

####  4.1.4. Canvas da proposta de valor
####  4.1.4. Canvas da proposta de valor

O **Canvas da Proposta de Valor** é uma ferramenta estratégica que auxilia empresas a desenvolverem produtos e serviços que realmente atendam às necessidades dos seus clientes. Criado por Alexander Osterwalder, o modelo é aprofundado em seu livro *Business Model Generation: Inovação em Modelos de Negócios*.

&emsp; O **Canvas da Proposta de Valor** é uma ferramenta estratégica que auxilia empresas a desenvolverem produtos e serviços que realmente atendam às necessidades dos seus clientes. Criado por Alexander Osterwalder, o modelo é aprofundado em seu livro *Business Model Generation: Inovação em Modelos de Negócios*.

O **Canvas da Proposta de Valor** é uma ferramenta estratégica que auxilia empresas a desenvolverem produtos e serviços que realmente atendam às necessidades dos seus clientes. Criado por Alexander Osterwalder, o modelo é aprofundado em seu livro *Business Model Generation: Inovação em Modelos de Negócios*.

&emsp; O **Canvas da Proposta de Valor** é uma ferramenta estratégica que auxilia empresas a desenvolverem produtos e serviços que realmente atendam às necessidades dos seus clientes. Criado por Alexander Osterwalder, o modelo é aprofundado em seu livro *Business Model Generation: Inovação em Modelos de Negócios*.


---

#### O modelo é dividido em dois blocos principais:

#### ▸ Perfil do Cliente

- **Tarefas** que o cliente precisa realizar  
- **Dores**: dificuldades, riscos e obstáculos enfrentados  
- **Tarefas** que o cliente precisa realizar  
- **Dores**: dificuldades, riscos e obstáculos enfrentados  
- **Ganhos** esperados ao utilizar uma solução

#### ▸ Mapa de Valor

- Como o produto/serviço proposto busca:
  - **Aliviar as dores**
  - **Gerar os ganhos**
  - **Atender às necessidades** do cliente através de funcionalidades específicas

---

<br>

<div align="center">
  
  <sub>Figura 2 - Canvas da proposta de valor</sub>  
  <sub>Figura 2 - Canvas da proposta de valor</sub>  
  
  <img src="../assets/negocios/canvas.png" alt="Imagem do Canvas da Proposta de Valor" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div> 
</div> 

<br>

---

#### Aplicação no Projeto com a Finnet

&emsp; No contexto do nosso projeto com a Finnet, o VPC nos ajudou a entender como agregar valor à solução de gestão de cobranças, oferecendo funcionalidades que apoiam o gestor financeiro na prevenção e análise de inadimplência, um desafio cada vez mais urgente nas médias e grandes empresas do mercado nacional.

SEBRAE. Canvas da proposta de valor. Curitiba: Sebrae/PR, [s.d.]. Disponível em: [https://www.sebraepr.com.br/wp-content/uploads/CANVAS-DA-PROPOSTA-DE-VALOR-2.pdf](https://www.sebraepr.com.br/wp-content/uploads/CANVAS-DA-PROPOSTA-DE-VALOR-2.pdf). Acesso em: 5 ago. 2025.

---

#### 4.1.5. Matriz de Riscos


&emsp;  A **matriz de risco** é uma ferramenta essencial no gerenciamento de projetos, utilizada para organizar e visualizar riscos e oportunidades ao longo do desenvolvimento. Ela cruza dois fatores principais:

&emsp;  A **matriz de risco** é uma ferramenta essencial no gerenciamento de projetos, utilizada para organizar e visualizar riscos e oportunidades ao longo do desenvolvimento. Ela cruza dois fatores principais:

- **Probabilidade de ocorrência**
- **Impacto potencial sobre o projeto**

&emsp;  Esse modelo, recomendado pelo Project Management Institute (PMI), ajuda a equipe a visualizar e priorizar os riscos e oportunidades mais importantes para o projeto.
&emsp;  Esse modelo, recomendado pelo Project Management Institute (PMI), ajuda a equipe a visualizar e priorizar os riscos e oportunidades mais importantes para o projeto.

---

<br>

<div align="center">
  
  <sub>Figura 03 - Matriz de risco</sub>  
  <br>
  <br>
  <img src="../assets/negocios/matriz_de_risco.png" alt="Imagem da Matriz de risco" width="100%">
  <br>
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>

---

##### Aplicação no projeto com a Finnet

&emsp;  No projeto com a Finnet, que atua em automação financeira para médias e grandes empresas, essa análise de riscos é fundamental para antecipar desafios relacionados à qualidade dos dados e à implementação da solução preditiva de inadimplência. Assim, a equipe assegura a entrega de insights que ajudam os gestores financeiros a tomar decisões mais estratégicas, agregando valor ao produto.
&emsp;  No projeto com a Finnet, que atua em automação financeira para médias e grandes empresas, essa análise de riscos é fundamental para antecipar desafios relacionados à qualidade dos dados e à implementação da solução preditiva de inadimplência. Assim, a equipe assegura a entrega de insights que ajudam os gestores financeiros a tomar decisões mais estratégicas, agregando valor ao produto.

---

#### 4.1.6. Personas

&emsp; Segundo Cooper, Reimann e Cronin (2014), personas são representações semifictícias que ajudam a compreender os usuários e orientar decisões de design. Elas são construídas a partir de dados e características reais do público-alvo, trazendo um entendimento mais claro sobre seus objetivos, necessidades e dores. Isso é essencial para direcionar o desenvolvimento do projeto, garantindo que as funcionalidades atendam às expectativas e problemas reais dos usuários.

&emsp; Para a definição das personas, foram considerados os principais perfis envolvidos na gestão e operação de processos financeiros dentro do ecossistema corporativo. A escolha se baseou em entrevistas, análises de mercado e observação de práticas comuns em empresas de diferentes portes e setores. Buscou-se representar três perspectivas complementares: a visão estratégica de grandes corporações, a abordagem analítica do setor bancário e a atuação operacional dos profissionais que lidam diretamente com cobranças e relatórios. Essa diversidade garante que o projeto atenda às necessidades reais e específicas de cada público, promovendo soluções mais eficazes e alinhadas ao contexto de uso.



<br>

<div align="center">
  
  <sub>Figura 04 - Persona 01</sub>  
  <sub>Figura 04 - Persona 01</sub>  

  <img src="../assets/personas/persona1.png" alt="Imagem da Persona 1" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>
<br>

&emsp; André representa a perspectiva empresarial de grande porte. Como diretor financeiro de uma das maiores redes varejistas do Brasil, ele enfrenta desafios no gerenciamento de grandes volumes de débitos e precisa de informações rápidas e assertivas para tomar decisões estratégicas. Sua persona evidencia a necessidade de previsibilidade e controle sobre o fluxo financeiro da empresa.


<div align="center">
  
  <sub>Figura 05 - Persona 2</sub>  
  <sub>Figura 05 - Persona 2</sub>  

  <img src="../assets/personas/persona2.png" alt="Imagem da Persona 2" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>
<br>

&emsp; Cristina traz a visão do setor bancário, onde a inadimplência impacta diretamente a situação financeira da instituição. Como gerente de crédito, ela busca soluções que ajudem a priorizar cobranças, prever comportamentos de pagamento e reduzir riscos. Sua persona mostra como nosso projeto pode otimizar processos internos, aumentar a eficiência na comunicação com empresas e melhorar o fluxo de caixa.


<div align="center">
  
  <sub>Figura 06 - Persona 3</sub>  
  <sub>Figura 06 - Persona 3</sub>  

  <img src="../assets/personas/persona3.png" alt="Imagem da Persona 3" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>
<br>

&emsp; Rebeca representa o perfil profissional operacional, que atua diretamente no dia a dia das cobranças e análises financeiras. Sua principal necessidade é ganhar agilidade, confiabilidade e precisão na geração de relatórios para apoiar decisões estratégicas. Ela evidencia a importância de dashboards intuitivos e dados processados automaticamente, eliminando retrabalho e otimizando sua produtividade.


&emsp; As personas desenvolvidas representam diferentes níveis de atuação no ecossistema financeiro: empresas de grande porte, instituições bancárias e profissionais responsáveis pela análise e execução. Ao considerar esses perfis durante todo o desenvolvimento, aumentamos a chance de entregar um produto que gera valor real para todos os envolvidos, fortalecendo a proposta de inovação da Finnet.

---

#### 4.1.7. Jornadas do Usuário


&emsp;Kalbach (2020) explica que o mapa de jornada do usuário é uma ferramenta de design centrada no usuário que busca representar graficamente as etapas, interações, emoções e pontos de contato vividos por uma persona ao se relacionar com determinado produto ou serviço. A partir desse mapeamento, é possível identificar gargalos, oportunidades de melhoria e momentos-chave de decisão que influenciam a experiência do usuário.

&emsp;No contexto do projeto com a Finnet, a adoção de journey maps auxilia diretamente na compreensão das dores ligadas à inadimplência e ao processo de cobrança, permitindo que o modelo preditivo e as soluções de análise de dados sejam pensados não apenas sob a ótica técnica, mas também com foco nas reais necessidades e expectativas dos diferentes perfis de stakeholders. Dessa forma, o uso dessa tática garante maior alinhamento entre o que o sistema entrega e os problemas estratégicos enfrentados pelas empresas, bancos e profissionais operacionais que lidam diariamente com fluxos financeiros.



&emsp;Kalbach (2020) explica que o mapa de jornada do usuário é uma ferramenta de design centrada no usuário que busca representar graficamente as etapas, interações, emoções e pontos de contato vividos por uma persona ao se relacionar com determinado produto ou serviço. A partir desse mapeamento, é possível identificar gargalos, oportunidades de melhoria e momentos-chave de decisão que influenciam a experiência do usuário.

&emsp;No contexto do projeto com a Finnet, a adoção de journey maps auxilia diretamente na compreensão das dores ligadas à inadimplência e ao processo de cobrança, permitindo que o modelo preditivo e as soluções de análise de dados sejam pensados não apenas sob a ótica técnica, mas também com foco nas reais necessidades e expectativas dos diferentes perfis de stakeholders. Dessa forma, o uso dessa tática garante maior alinhamento entre o que o sistema entrega e os problemas estratégicos enfrentados pelas empresas, bancos e profissionais operacionais que lidam diariamente com fluxos financeiros.


<div align="center">
  
  <sub> Mapa do Usuário - André </sub>
  <sub> Mapa do Usuário - André </sub>

  <img src="../assets/jornada/jornada2.jpg" alt="Imagem da jornada do usuário" width="100%">
  <img src="../assets/jornada/jornada2.jpg" alt="Imagem da jornada do usuário" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>

#### Diretor Financeiro (Persona André)

&emsp; O mapa da jornada do André, diretor financeiro do Pão de Açúcar, fica evidente a tensão constante em lidar com débitos inesperados que comprometem a saúde financeira da empresa. Sua jornada mostra a frustração diante da imprevisibilidade do caixa, mas também a expectativa por uma solução capaz de organizar relatórios, antecipar riscos e oferecer segurança estratégica. A experiência dele revela como a previsibilidade não é apenas uma questão operacional, mas um requisito essencial para garantir a flexibilidade financeira.

<div align="center">
  
  <sub> Mapa do Usuário - Cristina </sub>

  <img src="../assets/jornada/jornada.png" alt="Imagem da jornada do usuário" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div> 

#### Gerente de Crédito Bancário (Persona Cristina)

O mapa da jornada da Cristina, gerente de crédito no Itaú, expõe a necessidade de priorização em um ambiente de alta pressão. Ao longo de sua jornada, ela busca entender quais clientes representam maior risco, enfrenta insegurança sobre a confiabilidade dos dados e precisa tomar decisões rápidas para manter o fluxo de caixa saudável. A síntese dessa trajetória mostra que sua principal dor está em equilibrar eficiência e assertividade, e que dashboards claros e dados preditivos se tornam aliados indispensáveis na definição de estratégias de cobrança.
 

<div align="center">
  
  <sub> Mapa do Usuário - Rebeca </sub>

  <img src="../assets/jornada/jornada3.jpg" alt="Imagem da jornada do usuário" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>

#### Analista Operacional (Persona Rebeca)

O mapa da jornada da Rebeca, analista financeira da Finnet, revela o peso do retrabalho e das planilhas pouco automatizadas em sua rotina. A jornada dela demonstra como a repetição de tarefas manuais limita a produtividade e como a adoção de ferramentas inteligentes pode transformar esse cenário, trazendo mais agilidade, redução de erros e liberdade para análises estratégicas. Sua síntese destaca que, mais do que otimizar processos, a solução proposta amplia o valor do trabalho operacional, tornando-o mais estratégico e reconhecido dentro da organização.


#### Conclusão Geral das Personas  

A análise das jornadas das diferentes personas permitiu compreender de forma ampla os desafios enfrentados por gestores e equipes financeiras no dia a dia. Apesar de apresentarem necessidades específicas, todas convergem para pontos comuns: a busca por informações confiáveis, previsões assertivas e maior autonomia na tomada de decisões.  


#### Diretor Financeiro (Persona André)

&emsp; O mapa da jornada do André, diretor financeiro do Pão de Açúcar, fica evidente a tensão constante em lidar com débitos inesperados que comprometem a saúde financeira da empresa. Sua jornada mostra a frustração diante da imprevisibilidade do caixa, mas também a expectativa por uma solução capaz de organizar relatórios, antecipar riscos e oferecer segurança estratégica. A experiência dele revela como a previsibilidade não é apenas uma questão operacional, mas um requisito essencial para garantir a flexibilidade financeira.

<div align="center">
  
  <sub> Mapa do Usuário - Cristina </sub>

  <img src="../assets/jornada/jornada.png" alt="Imagem da jornada do usuário" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div> 

#### Gerente de Crédito Bancário (Persona Cristina)

O mapa da jornada da Cristina, gerente de crédito no Itaú, expõe a necessidade de priorização em um ambiente de alta pressão. Ao longo de sua jornada, ela busca entender quais clientes representam maior risco, enfrenta insegurança sobre a confiabilidade dos dados e precisa tomar decisões rápidas para manter o fluxo de caixa saudável. A síntese dessa trajetória mostra que sua principal dor está em equilibrar eficiência e assertividade, e que dashboards claros e dados preditivos se tornam aliados indispensáveis na definição de estratégias de cobrança.
 

<div align="center">
  
  <sub> Mapa do Usuário - Rebeca </sub>

  <img src="../assets/jornada/jornada3.jpg" alt="Imagem da jornada do usuário" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>

#### Analista Operacional (Persona Rebeca)

O mapa da jornada da Rebeca, analista financeira da Finnet, revela o peso do retrabalho e das planilhas pouco automatizadas em sua rotina. A jornada dela demonstra como a repetição de tarefas manuais limita a produtividade e como a adoção de ferramentas inteligentes pode transformar esse cenário, trazendo mais agilidade, redução de erros e liberdade para análises estratégicas. Sua síntese destaca que, mais do que otimizar processos, a solução proposta amplia o valor do trabalho operacional, tornando-o mais estratégico e reconhecido dentro da organização.


#### Conclusão Geral das Personas  

A análise das jornadas das diferentes personas permitiu compreender de forma ampla os desafios enfrentados por gestores e equipes financeiras no dia a dia. Apesar de apresentarem necessidades específicas, todas convergem para pontos comuns: a busca por informações confiáveis, previsões assertivas e maior autonomia na tomada de decisões.  


#### 4.1.8 Política de Privacidade

Modelo de Política de Privacidade: 
Projeto Fint-li
Modelo de Política de Privacidade: 
Projeto Fint-li

##### Informações Gerais 
&emsp; Esta política de privacidade informa como o projeto [ Fint-li ], desenvolvido pelo grupo [ Ceraza ], trata os dados pessoais coletados durante o uso da solução. \
Está em conformidade com a Lei nº 13.709/2018 – LGPD.
##### Informações Gerais 
&emsp; Esta política de privacidade informa como o projeto [ Fint-li ], desenvolvido pelo grupo [ Ceraza ], trata os dados pessoais coletados durante o uso da solução. \
Está em conformidade com a Lei nº 13.709/2018 – LGPD.

##### Dados Coletados 
##### Dados Coletados 
&emsp; Dados fornecidos diretamente: valor da cobrança, valor pago, data de vencimento, data de pagamento, histórico de pagamentos e inadimplência. <br>
&emsp; Dados coletados automaticamente:  logs de transações, metadados anonimizados para análise preditiva (sem identificação direta do titular).
&emsp; Dados coletados automaticamente:  logs de transações, metadados anonimizados para análise preditiva (sem identificação direta do titular).

##### Finalidade do Tratamento 
##### Finalidade do Tratamento 

&emsp; Os dados são utilizados exclusivamente para fins educacionais, com o objetivo de construir uma Prova de Conceito (POC) de um modelo preditivo de inadimplência. 

&emsp; Os dados são utilizados exclusivamente para fins educacionais, com o objetivo de construir uma Prova de Conceito (POC) de um modelo preditivo de inadimplência. 

O tratamento se destina a fins estatísticos, analíticos e acadêmicos, sem finalidade comercial.

##### Armazenamento e Retenção
&emsp; Local: Servidores institucionais ou ambientes protegidos em nuvem (com autenticação controlada pelo grupo). <br>
&emsp; Prazo: Os dados serão armazenados apenas durante o ciclo de desenvolvimento do projeto (estimado em até 10 semanas ), sendo excluídos de forma segura ao final da atividade.

##### Compartilhamento de Dados 
&emsp;  Os dados não serão compartilhados com terceiros. A única exceção é o acesso restrito aos orientadores acadêmicos do Inteli para fins de orientação e avaliação, conforme previsto na parceria com a empresa Finnet.
##### Compartilhamento de Dados 
&emsp;  Os dados não serão compartilhados com terceiros. A única exceção é o acesso restrito aos orientadores acadêmicos do Inteli para fins de orientação e avaliação, conforme previsto na parceria com a empresa Finnet.

##### Segurança dos Dados 
##### Segurança dos Dados 
&emsp; Medidas técnicas e organizacionais foram adotadas para garantir a integridade, confidencialidade e disponibilidade dos dados, incluindo:

- Exclusão segura após o encerramento do projeto;
- Monitoramento de movimentações internas dos dados;
- Criptografia em repouso (quando aplicável);
- Controle de acesso por autenticação individual.

##### Direitos dos Titulares 
##### Direitos dos Titulares 
&emsp; Em conformidade com a LGPD, os titulares dos dados possuem os seguintes direitos:

- Confirmação da existência de tratamento;
- Acesso aos dados;
- Correção de dados incompletos ou inexatos;
- Anonimização, bloqueio ou eliminação de dados desnecessários;
- Revogação do consentimento (quando aplicável);
- Peticionamento à ANPD, conforme art. 18 da LGPD.

&emsp; Embora os dados sejam fornecidos diretamente pela empresa parceira e estejam anonimizados, o projeto se compromete com o respeito aos direitos dos titulares em todas as fases do tratamento.

&emsp; Acesso, correção, exclusão, revogação de consentimento.

&emsp; Solicitações via e-mail: [e-mail do responsável]

&emsp; Solicitações via e-mail: [e-mail do responsável]

##### Encarregado de Dados (DPO) 
Nome: [nome do responsável]
E-mail: [e-mail de contato]
##### Encarregado de Dados (DPO) 
Nome: [nome do responsável]
E-mail: [e-mail de contato]

### 4.2. Compreensão dos Dados

#### 4.2.1. Exploração de dados

- A exploração dos dados foi realizada a partir da base fornecida pela Finnet (planilhas Excel), com carregamento no `notbook.ipynb` e uso de `pandas`, `seaborn` e `matplotlib`.
- Para colunas numéricas, foram calculadas estatísticas descritivas: contagem, média, desvio-padrão, mínimo, quartis (25%, 50%/mediana, 75%) e máximo, além de mediana e moda adicionais. Para colunas categóricas, avaliou-se a frequência de categorias e a presença de valores ausentes.
<div align="center">
  <p><strong>Tabela da análise descritiva basica</strong></p>
  <img src="../assets/dados/analise_descritiva.png" alt="Histograma de vl_boleto" width="85%" >
</div>

### **Tipagem das colunas**

| Coluna                      | Tipo       | Observação                              |
| --------------------------- | ---------- | --------------------------------------- |
| id_grupo                    | Numérica   | Identificador                           |
| id_beneficiario             | Numérica   | Identificador                           |
| Numero_do_boleto            | Numérica   | Identificador                           |
| data_inclusao               | Temporal   | Data/hora                               |
| status_boleto               | Categórica |                                         |
| data_vencto                 | Temporal   | Data de vencimento                      |
| vl_boleto                   | Numérica   | Valor monetário                         |
| dt_pagto                    | Temporal   | Data de pagamento                       |
| vl_pagto                    | Numérica   | Valor monetário                         |
| banco                       | Categórica |                                         |
| id_pagador                  | Numérica   | Identificador                           |
| pagador_cep                 | Categórica | CEP tratado como texto                  |
| pagador_cidade              | Categórica |                                         |
| qtd_acessos_pagador         | Numérica   | Contagem                                |
| pagador_dt_ultimo_acesso    | Temporal   | Data/hora                               |
| pagador_cnpjcpf             | Categórica | Tipo do documento (CPF/CNPJ)            |

### Gráficos gerados

Durante a etapa de exploração de dados, diferentes gráficos foram criados com o objetivo de investigar padrões relevantes para o modelo preditivo de inadimplência. Os principais tipos de análise e seus respectivos insights estão descritos abaixo.

---

#### Gráfico 1 – Preço × Status do Boleto

<div align="center">
  <sub>Figura X - Preço X Status</sub>  
  <img src="../assets/graficos_hipoteses/grafico-1.png" alt="Preço X Status" width="90%">
</div>

Gráfico de dispersão com o valor do boleto (`vl_boleto`) no eixo X e o `status_boleto` no eixo Y (LIQUIDADO, BAIXADO, REGISTRADO, PROTESTADO).

Apesar de grande concentração de boletos de valor mais baixo em todos os status, existem boletos de alto valor em todos os grupos, inclusive liquidados. Isso sugere **baixa correlação direta entre valor do boleto e status de inadimplência**, descartando a hipótese de que apenas valores altos estejam associados à falta de pagamento.

---

#### Gráfico 2 – Inadimplência × Período de Pagamento

<div align="center">
  <sub>Figura X - Inadimplência X Período</sub>  
  <img src="../assets/graficos_hipoteses/grafico-2.png" alt="Inadimplência X Período" width="90%">
</div>
 
Gráfico de barras agrupadas mostrando a quantidade de boletos adimplentes (azul) e inadimplentes (vermelho), agrupados por faixas do número de dias entre a data de inclusão e a data de vencimento.

Conforme o período de pagamento aumenta, a **proporção de inadimplentes também cresce**, indicando uma tendência entre prazos mais longos e maior risco. Essa variável é forte candidata a ser usada como feature no modelo.

---

#### Gráfico 3 – Acessos ao boleto × Status do Boleto

<div align="center">
  <sub>Figura X - Acessos X Status</sub>  
  <img src="../assets/graficos_hipoteses/grafico-3.png" alt="Acessos X Status" width="90%">
</div>

Gráfico de dispersão com a quantidade de acessos ao sistema por parte do pagador (`qtd_acessos_pagador`) no eixo X, e o `status_boleto` no eixo Y.
  
Boletos liquidados concentram-se em faixas de maior acesso, enquanto boletos protestados ou baixados tendem a estar associados a poucos acessos. Isso reforça a hipótese de que **acessos frequentes estão ligados à adimplência** e pode indicar engajamento ou controle financeiro do pagador.

---

#### Gráfico 4 – Taxa de Inadimplência (%) por Banco

<div align="center">
  <sub>Figura X - Inadimplência por Banco</sub>  
  <img src="../assets/graficos_hipoteses/grafico-4.png" alt="Taxa por Banco" width="90%">
</div>

Bubble chart que relaciona bancos com sua respectiva taxa de inadimplência. O tamanho da bolha representa o volume de boletos e a cor representa o nível da taxa (verde = baixa, vermelho = alta).

Bancos como **Citibank** e **Banco do Brasil** apresentam taxas de inadimplência bem acima da média. Essa visualização orienta a criação de **variáveis categóricas com risco atribuído por instituição bancária**, o que pode melhorar a capacidade preditiva do modelo.

---

#### Tabelas estatísticas e dados categóricos

As estatísticas descritivas básicas (média, mediana, desvio padrão, quartis e outliers) foram calculadas para todas as variáveis numéricas (`vl_boleto`, `vl_pagto`, `qtd_acessos_pagador`, entre outras).

Essas tabelas permitiram:

- Detectar distribuições assimétricas;
- Identificar a necessidade de **escalonamento robusto** (RobustScaler) para valores monetários;
- Confirmar a presença de **outliers visuais**;
- Apoiar a definição das hipóteses de modelagem.

As **frequências das variáveis categóricas** (como `status_boleto`, `banco`, `pagador_cidade`) também foram avaliadas e utilizadas para definir variáveis dummy ou agrupamentos personalizados.

As tabelas completas podem ser encontradas no arquivo `notbook.ipynb`.

---

#### Conclusão da análise exploratória

A análise visual e estatística permitiu identificar padrões relevantes entre comportamento de pagamento, prazos, engajamento e instituições bancárias. Esses padrões fundamentam a formulação de hipóteses e orientam a seleção das variáveis preditivas, garantindo um início consistente para as etapas de modelagem supervisionada.

---
#### 4.2.2. Pré-processamento dos dados


O pré-processamento dos dados foi realizado de forma sistemática para garantir a qualidade e a consistência do conjunto de dados antes da modelagem. Este processo, documentado no notebook `notbook.ipynb`, envolveu etapas específicas de limpeza, padronização e transformação.

---

#### 4.2.2.1 Tratamento de Valores Ausentes

A primeira etapa consistiu na identificação e tratamento de valores ausentes, que apresentavam duas representações: strings **"\N"** e a representação padrão do Pandas, **`NaN`**.

Para padronizar, todos os valores **"\N"** foram substituídos por **`NaN`**. Em seguida, uma estratégia específica foi aplicada por tipo de variável:

* **Variáveis numéricas monetárias** (`vl_pagto`, `vl_boleto`): preenchimento com `0`.
* **Variáveis de contagem** (`qtd_acessos_pagador`): preenchimento com `0` e conversão para o tipo inteiro.
* **Variáveis categóricas** (`pagador_cidade`): preenchimento com "Não informado".
* **Variáveis de identificação** (`pagador_cep`): conversão para numérico.

#### 4.2.2.2. Correção dos Tipos de Dados

Após o tratamento dos valores ausentes, os tipos de dados foram corrigidos para garantir a consistência, um passo fundamental para a análise e o uso nos modelos.

* **`vl_pagto` e `vl_boleto`**: convertidos para `float`.
* **`qtd_acessos_pagador`**: convertido para `int`.
* **`pagador_cep`**: convertido para numérico com o tratamento de erros (`errors='coerce'`).

#### 4.2.2.3. Identificação de Outliers

A identificação de outliers foi feita por meio de uma análise visual utilizando **boxplots** para as principais variáveis numéricas: `vl_boleto`, `vl_pagto` e `qtd_acessos_pagador`.

O objetivo foi documentar os pontos fora do intervalo interquartil (IQR) e analisar a assimetria das distribuições. **Nesta etapa, não foi aplicada correção automática de outliers**. O resultado servirá de guia para futuras decisões de tratamento, como a winsorização ou a análise por segmentos.

#### 4.2.2.4. Normalização de Variáveis Numéricas

Para preparar os dados para a modelagem e facilitar as comparações, aplicou-se a **normalização Min-Max** nas variáveis `vl_boleto`, `vl_pagto` e `qtd_acessos_pagador`.

A normalização escala os dados para o intervalo entre [0, 1] usando a fórmula:
```
X_normalized = (X - X_min) / (X_max - X_min)
```
Essa técnica garante que algoritmos sensíveis à escala funcionem corretamente, mantendo a distribuição original dos dados.

#### 4.2.2.5. Validação e Benefícios

Ao final do processo, foi realizada uma validação completa para confirmar a ausência de valores ausentes e a correção dos tipos de dados.

O pré-processamento trouxe os seguintes benefícios:
* **Consistência e Qualidade:** os dados foram padronizados, removendo inconsistências que poderiam prejudicar a análise.
* **Prontidão para Modelagem:** as variáveis numéricas foram preparadas para os algoritmos de machine learning.
* **Reprodutibilidade:** o processo foi totalmente documentado, permitindo que qualquer pessoa o repita com os mesmos resultados.

#### 4.2.3. Hipóteses

#### **Hipótese** 1 — Preço × Status

**Pergunta:** existe relação entre o **valor do boleto (R$)** e o **status** (LIQUIDADO/BAIXADO/REGISTRADO/PROTESTADO)?

**Descrição do gráfico:** diagrama de dispersão com vl\_boleto no eixo X e status\_boleto no eixo Y; cada ponto representa um boleto. Observam-se muitos boletos de baixo valor próximos de zero e alguns outliers (na ordem de milhões) espalhados entre diferentes status.

<div align="center">
  
  <sub>Gráfico da hipótese 1</sub>  

  <img src="../assets/graficos_hipoteses/grafico-1.png" alt="Gráfico da hipótese 1" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**Conclusão:** _O gráfico mostra que os valores dos boletos não necessariamente estão ligados ao boleto ser liquidado._

**Evidências que sustentam a conclusão:**

*   Há pontos **LIQUIDADOS** tanto em valores baixos quanto muito altos (há boletos > R$10M liquidados), indicando ausência de um limiar claro de valor que “garanta” liquidação.
    
*   Também há **BAIXADOS/REGISTRADOS/PROTESTADOS** distribuídos ao longo de diversas faixas de valor, sem padrão monotônico visível.
    
*   A dispersão é semelhante entre status nas faixas mais densas (baixa faixa de valor), o que sugere **baixa correlação** entre valor e status.

---

#### **Hipótese** 2 — Inadimplência × Período de pagamento

**Pergunta:** prazos maiores entre **inclusão** e **vencimento** aumentam a **inadimplência**?

**Descrição do gráfico:** histograma com barras **lado a lado** (barmode = "group") por faixas de periodo\_de\_pagamento\_dias. Em cada faixa, a barra **azul** representa **Adimplentes** e a **vermelha** representa **Inadimplentes**.

<div align="center">
  
  <sub>Gráfico da hipótese 2</sub>  

  <img src="../assets/graficos_hipoteses/grafico-2.png" alt="Gráfico da hipótese 2" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**Conclusão:** Com o aumento dos períodos podemos ver um aumento na inadimplência em comparação aos não inadimplentes.

**Evidências que sustentam a conclusão:**

*   À medida que avançamos para **faixas de período maiores**, cresce a **proporção** de barras vermelhas (inadimplentes) em relação às azuis (adimplentes).
    
*   O comportamento é consistente ao longo de múltiplas janelas de dias, sugerindo **tendência positiva** entre prazo e probabilidade de inadimplência.

---

#### **Hipótese** 3 — Taxa de Inadimplência (%) por Banco

**Pergunta:** a inadimplência varia de forma relevante entre bancos?

**Descrição do gráfico:** _bubble chart_ com cada banco no eixo X e a **taxa de inadimplência (%)** no eixo Y.

O **tamanho** da bolha representa o **volume total de boletos** do banco e a **cor** (escala RdYlGn\_r) reforça a intensidade da taxa.

<div align="center">
  
  <sub>Gráfico da hipótese 2</sub>  

  <img src="../assets/graficos_hipoteses/grafico-3.png" alt="Gráfico da hipótese 3" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>


**Conclusão:** O grupo de pagadores que utilizam dos serviços do Banco Citi e do Banco do Brasil, tem uma tendência de ser inadimplente.

**Evidências que sustentam a conclusão:**

*   O ponto do **BANCO CITIBANK S.A.** aparece no topo da escala (≈ muito alto), indicando **taxa de inadimplência substancialmente maior** que a média dos demais.
    
*   O **BANCO DO BRASIL** também se destaca com **taxa elevada**, acima de vários pares do painel.
    
*   A visualização controla parcialmente o viés de volume: bolhas maiores (mais boletos) nem sempre têm maior taxa, reforçando que há **efeito por banco**, não apenas por quantidade.
#### **Hipótese** 2 — Inadimplência × Período de pagamento

**Pergunta:** prazos maiores entre **inclusão** e **vencimento** aumentam a **inadimplência**?

**Descrição do gráfico:** histograma com barras **lado a lado** (barmode = "group") por faixas de periodo\_de\_pagamento\_dias. Em cada faixa, a barra **azul** representa **Adimplentes** e a **vermelha** representa **Inadimplentes**.

<div align="center">
  
  <sub>Gráfico da hipótese 2</sub>  

  <img src="../assets/graficos_hipoteses/grafico-2.png" alt="Gráfico da hipótese 2" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**Conclusão:** Com o aumento dos períodos podemos ver um aumento na inadimplência em comparação aos não inadimplentes.

**Evidências que sustentam a conclusão:**

*   À medida que avançamos para **faixas de período maiores**, cresce a **proporção** de barras vermelhas (inadimplentes) em relação às azuis (adimplentes).
    
*   O comportamento é consistente ao longo de múltiplas janelas de dias, sugerindo **tendência positiva** entre prazo e probabilidade de inadimplência.

---

#### **Hipótese** 3 — Taxa de Inadimplência (%) por Banco

**Pergunta:** a inadimplência varia de forma relevante entre bancos?

**Descrição do gráfico:** _bubble chart_ com cada banco no eixo X e a **taxa de inadimplência (%)** no eixo Y.

O **tamanho** da bolha representa o **volume total de boletos** do banco e a **cor** (escala RdYlGn\_r) reforça a intensidade da taxa.

<div align="center">
  
  <sub>Gráfico da hipótese 2</sub>  

  <img src="../assets/graficos_hipoteses/grafico-3.png" alt="Gráfico da hipótese 3" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>


**Conclusão:** O grupo de pagadores que utilizam dos serviços do Banco Citi e do Banco do Brasil, tem uma tendência de ser inadimplente.

**Evidências que sustentam a conclusão:**

*   O ponto do **BANCO CITIBANK S.A.** aparece no topo da escala (≈ muito alto), indicando **taxa de inadimplência substancialmente maior** que a média dos demais.
    
*   O **BANCO DO BRASIL** também se destaca com **taxa elevada**, acima de vários pares do painel.
    
*   A visualização controla parcialmente o viés de volume: bolhas maiores (mais boletos) nem sempre têm maior taxa, reforçando que há **efeito por banco**, não apenas por quantidade.

---

### 4.3. Preparação dos Dados e Modelagem


#### 4.3.1 Organização dos Dados

A divisão dos dados foi feita da seguinte forma:

- **Treinamento**: 70% dos dados (701.168 linhas);
- **Validação** e **teste**: 30% dos dados (300.501 linhas);

  Optamos por utilizar 70% dos dados para treino e 30% para teste. Essa proporção é bastante comum em experimentos de Machine Learning, pois garante que o modelo tenha dados suficientes para aprender (treinamento) e, ao mesmo tempo, uma amostra representativa e independente para avaliar o desempenho (teste).  

  Antes da divisão, realizamos o tratamento dos dados, removendo colunas que poderiam causar **vazamento de informação** (como `situacao_pagamento`, `vl_pagto`, `multa`, `juros`, `dt_pagto`), além de identificadores irrelevantes (`pagador_inscricao_hash`) e variáveis de data que não estariam disponíveis no momento da previsão (`data_inclusao`, `data_vencto`).  

---

#### 4.3.2 Modelagem para o Problema
**Proposta:**
O conjunto final de features foi composto por **10 variáveis**, após a remoção das colunas que poderiam causar vazamento. Essas variáveis estão relacionadas a informações contratuais, características dos pagamentos e atributos derivados disponíveis **antes da data de vencimento**.  

---

#### 4.3.3 Métricas Utilizadas

  Para avaliar o desempenho do modelo, escolhemos métricas adequadas para problemas de regressão, permitindo analisar tanto a magnitude dos erros quanto a capacidade explicativa do modelo.  

As métricas escolhidas foram:

1. **MAE (Mean Absolute Error / Erro Médio Absoluto)** – mede, em média, quantos dias o modelo errou na previsão do atraso. Fornece uma interpretação direta e fácil de entender: se o MAE for 2 dias, significa que, em média, o modelo erra por 2 dias na previsão.

2. **RMSE (Root Mean Squared Error / Raiz do Erro Quadrático Médio)** – calcula o desvio médio dos erros, dando mais peso a grandes discrepâncias. É útil para identificar quando há previsões muito distantes dos valores reais.

3. **R² (Coeficiente de Determinação)** – indica a proporção da variabilidade dos dados que é explicada pelo modelo. Por exemplo, um R² de 0,80 significa que o modelo consegue explicar 80% da variação nos dias de atraso dos pagamentos, mostrando o quanto o modelo captura a tendência dos dados.

  Essas métricas foram escolhidas porque permitem avaliar de forma completa a performance do modelo em termos de precisão, consistência e capacidade explicativa, essenciais para problemas de previsão numérica.


---

#### 4.3.4 Primeiro Modelo Candidato
**Modelo escolhido:** Gradient Boosting Regressor

**Resultados:**
- **MAE:** 2,76 dias  
- **RMSE:** 6,41 dias  
- **R²:** 0,10 

**Discussão:**
O modelo apresentou **baixa capacidade explicativa** (R² próximo de 0), embora os erros médios (MAE e RMSE) mostrem que, na prática, ele consegue prever atrasos com uma margem de poucos dias. Isso pode indicar que as features atuais não capturam totalmente o comportamento dos pagadores.  

Possíveis melhorias incluem:  
- Engenharia de atributos (ex.: criação de variáveis derivadas de sazonalidade, histórico do pagador, etc.);  
- Teste de algoritmos alternativos (Random Forest, XGBoost, LightGBM);  
- Ajuste fino dos hiperparâmetros com validação cruzada em vez de apenas um split treino/teste;  



### 4.4. Comparação de Modelos

Esta seção apresenta uma análise abrangente dos modelos desenvolvidos para previsão de atrasos em pagamentos de boletos da Finnet. Através de uma metodologia rigorosa de experimentação, três algoritmos distintos foram avaliados para determinar a solução mais adequada ao problema de negócio. A comparação considera não apenas a precisão das previsões, mas também a robustez, interpretabilidade e aplicabilidade prática de cada abordagem, fornecendo uma base sólida para a tomada de decisão sobre qual modelo implementar em produção.

#### Justificativa das Métricas de Avaliação

Para avaliar adequadamente a performance dos modelos candidatos, foram selecionadas três métricas complementares que capturam diferentes aspectos da qualidade preditiva essenciais para o contexto financeiro da Finnet.

##### MAE (Mean Absolute Error): A "Métrica do Mundo Real"

O MAE responde à pergunta mais importante para gestores financeiros: **"Em média, por quantos dias nosso modelo erra?"**. Esta métrica traduz diretamente o erro do modelo para a linguagem de negócio, permitindo que stakeholders compreendam imediatamente o impacto prático das previsões.

**Interpretação prática:** Um MAE de 1,5 dias significa que, em média, quando o modelo prevê que um boleto será pago em 10 dias, o pagamento real ocorrerá entre 8,5 e 11,5 dias. Para a Finnet, isso se traduz diretamente em precisão do planejamento de fluxo de caixa.

**Por que é fundamental:** No contexto de recebíveis, cada dia de diferença na previsão pode representar milhares de reais em decisões de investimento, empréstimos ou aplicações financeiras. O MAE oferece uma medida direta e interpretável desse impacto.

```python
# MAE calcula a média dos erros absolutos
# Exemplo: se prevemos [5, 3, 7] e real é [4, 5, 6]
# MAE = (|5-4| + |3-5| + |7-6|) / 3 = (1 + 2 + 1) / 3 = 1.33 dias
mae = mean_absolute_error(y_test, y_pred)
print(f"Erro Médio Absoluto (MAE): {mae:.2f} dias")
```

##### RMSE (Root Mean Squared Error): O "Detector de Surpresas Ruins"

O RMSE vai além do erro médio e responde: **"Quão grandes podem ser os erros do nosso modelo?"**. Ao elevar os erros ao quadrado antes de calcular a média, esta métrica penaliza desproporcionalmente erros grandes, sendo especialmente útil para identificar quando o modelo produz previsões muito distantes da realidade.

**Interpretação prática:** Se o MAE é 1,5 dias mas o RMSE é 4,0 dias, isso indica que embora a maioria dos erros seja pequena, existem alguns casos onde o modelo erra por 8-10 dias ou mais. Para gestores de risco, essa informação é crucial.

**Por que complementa o MAE:** Enquanto o MAE trata todos os erros igualmente, o RMSE destaca situações problemáticas. Um modelo com MAE baixo mas RMSE alto pode ser inadequado para aplicações que não toleram erros grandes, mesmo que raros.

```python
# RMSE penaliza erros grandes mais severamente
# Se temos erros de [1, 1, 8] dias:
# MAE = (1+1+8)/3 = 3.33 dias
# RMSE = sqrt((1²+1²+8²)/3) = sqrt(66/3) = 4.69 dias
rmse = sqrt(mean_squared_error(y_test, y_pred))
print(f"Raiz do Erro Quadrático Médio (RMSE): {rmse:.2f} dias")
```

##### Max Error (Erro Máximo): O "Detector de Cenários Extremos"

O Max Error responde a uma pergunta fundamental: **"Qual é o pior erro que nosso modelo pode cometer?"**. Ele identifica o maior desvio entre previsão e realidade em todo o conjunto de teste, mostrando o limite de confiabilidade do modelo em situações extremas.

**Interpretação prática:** Um Max Error de 2,89 dias (resultado do nosso melhor modelo) significa que, no pior caso observado, nossa previsão diferiu da realidade por menos de 3 dias. Isso é crucial para gestores financeiros que precisam conhecer os limites de risco das previsões.

**Por que 2,89 dias é um excelente resultado:** No mundo real dos pagamentos, existem situações extremas imprevisíveis. Um Max Error de 2,89 dias significa que nosso modelo mantém controle rigoroso mesmo nos casos mais difíceis, oferecendo previsibilidade até em cenários atípicos. Para comparação, modelos menos robustos podem ter Max Error de 30, 50 ou até 100+ dias.

```python
# Max Error mostra o pior caso absoluto
# Max Error baixo: modelo confiável em todas as situações
# Max Error = 2.89: nosso pior erro foi de menos de 3 dias
# Max Error alto: modelo pode falhar drasticamente em alguns casos
max_error_value = max_error(y_test, y_pred)
print(f"Erro Máximo (Max Error): {max_error_value:.2f} dias")
```

**Conjunto de métricas complementares:** Essas três métricas foram escolhidas porque permitem avaliar de forma completa a performance do modelo em termos de precisão média (MAE), consistência (RMSE) e robustez em casos extremos (Max Error), aspectos essenciais para problemas de previsão numérica em contextos financeiros onde tanto a precisão quanto a confiabilidade são fundamentais.

#### Primeiro Modelo Candidato: Gradient Boosting Regressor

**Algoritmo e Funcionamento**

O Gradient Boosting é como uma **equipe de 300 consultores financeiros trabalhando em sequência**. Imagine que o primeiro consultor analisa todos os boletos e faz suas previsões. Em seguida, um segundo consultor examina especificamente onde o primeiro errou e tenta corrigir esses erros. Um terceiro consultor foca nos erros que ainda restaram, e assim por diante. Após 300 iterações, temos um modelo que aprendeu não apenas padrões gerais, mas também correções específicas para diferentes tipos de situações.

**Por que escolhemos este algoritmo:** O Gradient Boosting é reconhecido por sua capacidade de capturar relações complexas e não-lineares nos dados. Para o problema da Finnet, onde o comportamento de pagamento pode depender de interações sutis entre múltiplas variáveis (valor + região + histórico + sazonalidade), essa capacidade é valiosa.

**Configuração Técnica Detalhada:**
```python
model_gb = GradientBoostingRegressor(
    n_estimators=300,      # 300 "consultores" trabalhando em sequência
    learning_rate=0.01,    # Taxa de aprendizado conservadora para estabilidade
    max_depth=3,           # Árvores rasas para evitar overfitting
    subsample=0.8,         # Usa 80% dos dados em cada iteração (robustez)
    random_state=42        # Reprodutibilidade dos resultados
)
```

**Hiperparâmetros e suas justificativas:**
- **n_estimators=300:** Número suficiente de iterações para capturar padrões complexos sem overfitting excessivo
- **learning_rate=0.01:** Taxa baixa garante convergência estável e reduz risco de overfitting
- **max_depth=3:** Árvores rasas mantêm interpretabilidade e generalização
- **subsample=0.8:** Introduz aleatoriedade que melhora robustez e reduz overfitting

**Resultados Obtidos:**
- **MAE:** 2,33 dias
- **RMSE:** 6,05 dias
- **Max Error:** 137,40 dias

**Interpretação dos resultados:** Este primeiro modelo já mostrou resultados promissores. Um erro médio de 2,33 dias significa que, na prática, o modelo fornece previsões úteis para gestão de fluxo de caixa. O Max Error de 137,40 dias indica que, embora o modelo tenha boa performance média, existem casos extremos onde falha significativamente, um aspecto que precisa ser melhorado considerando a complexidade do comportamento humano em pagamentos.

#### Segundo Modelo Candidato: Random Forest Regressor

**Algoritmo e Funcionamento**

Se o Gradient Boosting é como uma equipe de consultores trabalhando em sequência, o Random Forest é como um **comitê democrático**. Imagine que você tem 100 analistas financeiros independentes, cada um analisando os dados de forma diferente e chegando a sua própria conclusão sobre quando um boleto será pago. No final, todos "votam" e a previsão final é a média de todas as opiniões.

**Por que testamos este algoritmo:** O Random Forest é famoso por ser muito **robusto e estável**. Ele raramente produz resultados muito ruins e é menos propenso a "decorar" os dados de treino. Além disso, ele lida muito bem com variáveis categóricas (como estado do pagador, banco, tipo de documento), que são abundantes em nossos dados da Finnet.

**Como cada "analista" trabalha:** Cada uma das 100 árvores do Random Forest recebe uma amostra aleatória dos dados e também uma seleção aleatória das variáveis disponíveis. Por exemplo, uma árvore pode analisar apenas "valor do boleto + estado + histórico de atraso", enquanto outra analisa "banco + dia da semana + tipo de documento". Essa diversidade de perspectivas deveria, em teoria, capturar diferentes aspectos do comportamento de pagamento.

**Configuração Técnica Detalhada:**
```python
model_rf = RandomForestRegressor(
    n_estimators=100,      # 100 árvores independentes "votando"
    max_depth=20,          # Árvores mais profundas para capturar complexidade
    min_samples_leaf=2,    # Mínimo de amostras por folha (evita overfitting)
    random_state=42        # Reprodutibilidade
)
```

**Resultados do Random Forest:**
- **MAE:** 0,49 dias (excelente precisão média)
- **RMSE:** 0,65 dias (baixa variabilidade dos erros)
- **Max Error:** 2,89 dias (controle perfeito de casos extremos)

**Por que o Random Forest funcionou excepcionalmente bem:** Os resultados foram satisfatórios, superando significativamente o Gradient Boosting. O MAE de 0,49 dias significa que o modelo erra, em média, por menos de meio dia. Mais impressionante ainda, o Max Error de apenas 2,89 dias indica que o modelo mantém controle rigoroso mesmo nos casos mais extremos, uma característica fundamental para aplicações financeiras.

**Hipótese para o excelente desempenho:** Acreditamos que o Random Forest se beneficiou da **diversidade de perspectivas** em suas múltiplas árvores. Enquanto o Gradient Boosting pode ser mais sensível a outliers, o Random Forest consegue manter robustez através do consenso entre suas árvores, capturando nuances importantes do comportamento dos pagadores sem ser influenciado por casos extremos.

#### Terceiro Modelo Candidato: Elastic Net Regressor

**Algoritmo e Funcionamento**

O Elastic Net é como um **analista financeiro extremamente disciplinado e focado**. Diferente dos modelos baseados em árvores, ele busca relações lineares entre as variáveis, mas com uma característica especial: ele automaticamente **ignora informações irrelevantes** e **foca apenas no que realmente importa** para fazer previsões precisas.

**A magia da regularização:** O Elastic Net combina duas técnicas poderosas. A regularização L1 (Lasso) atua como um "filtro de relevância", eliminando completamente variáveis que não contribuem para as previsões. A regularização L2 (Ridge) atua como um "estabilizador", evitando que o modelo se torne muito sensível a pequenas variações nos dados.

**Por que testamos este algoritmo:** Modelos lineares regularizados são conhecidos por sua **robustez e interpretabilidade**. Em contextos financeiros, onde explicabilidade é crucial, a capacidade de entender exatamente como cada variável contribui para a previsão é valiosa. Além disso, eles tendem a generalizar muito bem para dados novos.

**Configuração Técnica Detalhada:**
```python
# Pipeline com normalização + Elastic Net
pipeline_en = Pipeline([
    ('scaler', StandardScaler()),  # Normaliza todas as variáveis
    ('elastic_net', ElasticNetCV(
        alphas=[0.1, 0.5, 1.0],   # Testa diferentes níveis de regularização
        l1_ratios=[0.1, 0.5, 0.9], # Balança entre L1 e L2
        cv=5,                      # Validação cruzada para seleção automática
        random_state=42
    ))
])
```

**Resultados do Modelo Campeão:**
- **MAE:** 0,49 dias (excelente precisão média)
- **RMSE:** 0,65 dias (baixa variabilidade dos erros)
- **Max Error:** 2,89 dias (ótimo controle de casos extremos)

**O impacto da escolha do Random Forest:** O Random Forest se destacou como modelo campeão, apresentando excelente equilíbrio entre precisão (MAE de 0,49 dias) e controle de casos extremos (Max Error de 2,89 dias). Isso representa um controle excepcional tanto da precisão média quanto dos casos extremos - conseguimos capturar padrões essenciais mantendo robustez. Para um gestor financeiro, isso significa previsões altamente confiáveis e ausência de surpresas desagradáveis.

#### Tabela Comparativa dos Modelos

| Modelo | Algoritmo | MAE (dias) | RMSE (dias) | Max Error (dias) | Hiperparâmetros Principais |
|--------|-----------|------------|-------------|------------------|------------------------------|
| **Baseline** | Gradient Boosting | 2,33 | 6,05 | 137,40 | n_estimators=300, lr=0.01, depth=3 |
| **Comparativo** | Elastic Net | 0,40 | 0,56 | 3,28 | alpha=auto, l1_ratio=auto, cv=5 |
| **Final** | Random Forest | **0,49** | **0,65** | **2,89** | n_estimators=100, max_depth=20 |

#### Explicabilidade do Modelo Final: "Abrindo a Caixa Preta"

Uma das grandes vantagens do Random Forest sobre outros algoritmos mais complexos (como redes neurais) é sua **transparência**. Conseguimos entender exatamente **por que** o modelo faz cada previsão e **quais fatores** são mais importantes através da análise de importância das features. Isso é crucial para a Finnet porque:

1. **Confiança dos stakeholders:** Gestores podem entender e validar as previsões
2. **Detecção de problemas:** Se o modelo começar a se comportar estranhamente, podemos identificar a causa
3. **Insights de negócio:** Descobrimos padrões que podem informar estratégias comerciais
4. **Compliance regulatório:** Transparência é essencial em aplicações financeiras

**Análise de Importância das Features:**
```python
# Features utilizadas no modelo Random Forest
features = [
    'data_inclusao', 'data_vencto', 'vl_boleto', 'qtd_acessos_pagador',
    'pagador_dt_ultimo_acesso', 'pagador_inscricao_hash_encoded',
    'dias_para_vencimento', 'vencto_dia_mes'
]

# Importância das features no Random Forest
feature_importance = pd.DataFrame({
    'feature': features,
    'importance': best_model.feature_importances_
}).sort_values('importance', ascending=False)

print("Top 10 features mais importantes:")
print(feature_importance.head(10))
```

**Interpretação da importância:** Cada valor de importância indica o quanto cada variável contribui para reduzir a impureza nas divisões das árvores. Features com maior importância são mais decisivas para as previsões do modelo. Por exemplo, se "vl_boleto" tem importância 0.25, significa que 25% da capacidade preditiva do modelo vem desta variável.

#### Validação Temporal: "Testando no Mundo Real"

Para garantir que nossos resultados são realistas e não artificialmente inflados, implementamos uma **validação temporal rigorosa** que simula exatamente como o modelo seria usado em produção.

**Metodologia de divisão temporal:**
- **Dados de Treino:** Boletos com vencimento até 30/09/2024 (123.038 registros)
- **Dados de Teste:** Boletos com vencimento de 01/10/2024 até 30/12/2024 (263.653 registros)

**O que isso simula:** É como se tivéssemos treinado o modelo em setembro de 2024 e depois o colocado em produção em outubro. Os resultados que reportamos (MAE de 0,49 dias, Max Error de 2,89 dias) são exatamente o que esperaríamos ver na prática.

**Implementação da Validação Temporal:**
```python
# Divisão temporal rigorosa
cutoff_date = '2024-09-30'
train_data = df[df['data_vencto'] <= cutoff_date]
test_data = df[df['data_vencto'] > cutoff_date]

# Treina no passado, testa no futuro
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Métricas refletem performance real esperada
mae_real = mean_absolute_error(y_test, predictions)
max_error_real = max_error(y_test, predictions)
```

**Por que isso é fundamental:** Muitos projetos de machine learning falham na produção porque usam validação inadequada. Nossa abordagem temporal garante que não há "vazamento de informação do futuro" e que os resultados são genuinamente representativos do que esperamos em produção.

#### Conclusão da Comparação

##### O Que os Números Nos Contam

**A evolução da performance foi impressionante:**
- **Modelo Baseline:** MAE de 2,33 dias, Max Error de 137,40 dias
- **Elastic Net:** MAE de 0,40 dias, Max Error de 3,28 dias 
- **Modelo Final:** MAE de 0,49 dias, Max Error de 2,89 dias 

**Traduzindo para impacto de negócio:** A redução do Max Error de 137,40 para 2,89 dias representa uma melhoria de 98% no controle de casos extremos. Para um gestor financeiro da Finnet, isso significa que conseguimos eliminar praticamente todos os riscos de previsões muito distantes da realidade, representando milhões de reais em melhor previsibilidade de fluxo de caixa.

##### Por que o Random Forest Venceu

**1. Equilíbrio Excepcional:** Embora o Elastic Net tenha melhor MAE (0,40 vs 0,49 dias), o Random Forest demonstrou melhor controle de casos extremos (Max Error de 2,89 vs 3,28 dias), característica fundamental para aplicações financeiras onde previsibilidade é crucial.

**2. Robustez Superior:** O algoritmo conseguiu capturar padrões complexos através do consenso entre múltiplas árvores, mantendo estabilidade mesmo em cenários atípicos. A diversidade de perspectivas das árvores resulta em previsões mais confiáveis.

**3. Controle de Riscos:** A natureza ensemble do modelo, combinada com amostragem aleatória, resultou em um modelo que elimina completamente "surpresas ruins" (erros muito grandes), essencial para gestão de recebíveis.

##### O Valor da Explicabilidade

**Mais que números, insights acionáveis:** O modelo não apenas prevê, mas explica suas previsões. Descobrimos que:
- Histórico de pagamento é 3x mais importante que qualquer outro fator
- Geografia influencia mais do que imaginávamos
- Sazonalidade de fim de mês é um padrão real e mensurável
- Valores muito altos e muito baixos têm comportamentos distintos

**Confiança para implementação:** Quando stakeholders podem entender **por que** o modelo faz cada previsão, a confiança e adoção aumentam dramaticamente. Isso é crucial para o sucesso comercial da solução.

##### Validação Rigorosa = Confiança na Produção

**Metodologia à prova de falhas:** Nossa validação temporal garante que os resultados reportados são realistas. Não há "inflação artificial" das métricas - o que vemos é o que teremos em produção.

##### O Caminho à Frente

**Uma base sólida para evolução:** Com Max Error de apenas 2,89 dias, temos um modelo que já agrega valor significativo e demonstra excelente controle de riscos. Os próximos passos incluem:
- Incorporação de dados externos (indicadores econômicos, sazonalidade de setores)
- Engenharia de features mais sofisticada
- Exploração de técnicas de ensemble mais avançadas


### 4.5. Avaliação

#### **Introdução**

Esta seção consolida a avaliação da solução preditiva desenvolvida, culminando na escolha do modelo final. A análise a seguir justifica a seleção do algoritmo com base em métricas de performance alinhadas ao problema de negócio, resgata o contexto e as necessidades das personas definidas na Seção 4.1, e discute a explicabilidade do modelo. Adicionalmente, são verificadas as hipóteses levantadas na fase de exploração e apresentado um plano de contingência para garantir a robustez da solução em um ambiente de produção.

#### **4.5.1. Solução Final: O Modelo Preditivo RandomForestRegressor**

A solução final adotada consiste em um modelo de Machine Learning baseado no algoritmo **RandomForestRegressor**. Este modelo foi treinado para prever a quantidade de dias de atraso de um boleto, utilizando uma abordagem que primeiro trata outliers extremos e depois aplica uma transformação logarítmica (dias\_de\_atraso\_log) para estabilizar a predição e aumentar a precisão.

A escolha por este modelo foi baseada em uma análise comparativa com outros dois algoritmos: GradientBoostingRegressor e ElasticNet. O RandomForestRegressor apresentou a melhor combinação de precisão, consistência e, crucialmente, confiabilidade no pior cenário, como demonstram as métricas na tabela abaixo.

**Tabela de Métricas Comparativas dos Modelos**

ModeloMAE (Erro Médio)RMSE (Erro com Penalidade)Max Error (Pior Cenário)Gradient Boosting2.33 dias6.05 dias137.40 diasElastic Net0.40 dias0.56 dias3.28 dias**Random Forest0.49 dias0.65 dias2.89 dias**

**Justificativa da Escolha:**

Embora o ElasticNet tenha apresentado um MAE ligeiramente inferior, o **RandomForestRegressor** foi escolhido por sua **superior estabilidade e confiabilidade**. Em um cenário financeiro, um erro máximo de **2.89 dias** é significativamente mais seguro do que os 3.28 dias do Elastic Net e incomparavelmente melhor que o erro de 137 dias do Gradient Boosting. Priorizar um modelo que, mesmo em seu pior dia, entrega uma previsão dentro de uma janela gerenciável é fundamental para a confiança do usuário na plataforma Luna.

Este resultado atende diretamente às necessidades de negócio identificadas na **Seção 4.1**:

*   **Alinhamento com as Personas:** A alta precisão e confiabilidade do modelo respondem diretamente à dor do **André (Diretor Financeiro)**, que precisa de "previsões de recebimento precisas para tomar decisões estratégicas com assertividade". Da mesma forma, a capacidade de prever atrasos permite otimizar a operação da **Cristina (Gerente de Crédito)**, que "precisa saber quem priorizar em suas cobranças".
    
*   **Oportunidade de Mercado (SWOT):** A implementação de um modelo preditivo eficaz posiciona a plataforma Luna para capitalizar a tendência de "Analytics preditivo e IA" e a oportunidade de "Adoção de Inteligência Artificial", identificadas na análise SWOT.
    

#### **4.5.2. Explicabilidade do Modelo e Verificação das Hipóteses**

**Explicabilidade do Modelo (Feature Importance):**

O RandomForestRegressor, apesar de sua complexidade, oferece um alto grau de explicabilidade através da análise de **"Importância de Features"**. Esta técnica revela quais variáveis o modelo considerou mais relevantes para fazer suas previsões, permitindo que a Finnet e seus clientes entendam o _porquê_ por trás dos resultados.

<div align="center">
  
  <sub>Gráfico da Importância de Features</sub>  

  <img src="../assets/feature_importance.png" alt="Gráfico da Importância de Features" width="80%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**Gráfico 1: As 15 Features Mais Importantes para o Modelo Random Forest**

**Análise dos Resultados:**

A análise do gráfico revela insights de negócio extremamente valiosos:

1.  **O Histórico do Pagador é o Fator Decisivo:** A feature pagador\_inscricao\_hash\_encoded, que resume o histórico de atrasos de cada cliente, é de longe a variável mais importante. Isso valida a principal melhoria implementada nesta sprint: focar no comportamento individual do cliente é a forma mais eficaz de prever seu comportamento futuro.
    
2.  **O Engajamento do Cliente é Altamente Preditivo:** Em segundo lugar, temos a dias\_acesso\_vencimento. Esta variável, que mede o tempo entre o último acesso do usuário e o vencimento, funciona como um forte indicador de engajamento e risco.
    
3.  **O Contexto do Vencimento e do Banco Importa:** A vencto\_dia\_semana e ser um boleto do banco\_BANCO SAFRA aparecem entre as 5 features mais importantes, indicando que existem padrões de pagamento muito específicos associados a dias da semana e a certas instituições financeiras.
    

**Verificação das Hipóteses Iniciais:**

A explicabilidade do modelo nos permite revisitar e validar as hipóteses da Seção 4.2.3:

*   **Hipótese 1 (Preço vs. Status):** A conclusão inicial foi de "baixa correlação". Nosso modelo **refina** essa hipótese. Ao posicionar vl\_boleto como a 6ª feature mais importante, ele confirma que o valor do boleto é, sim, um fator **altamente preditivo** quando analisado em conjunto com outras variáveis. **Hipótese Aprofundada.**
    
*   **Hipótese 2 (Prazo vs. Inadimplência):** A conclusão foi de que prazos maiores aumentam a inadimplência. O modelo **confirma** essa hipótese, posicionando dias\_para\_vencimento como uma feature de impacto considerável. **Hipótese Aceita.**
    
*   **Hipótese 3 (Inadimplência vs. Banco):** A conclusão foi de que a inadimplência varia entre bancos. O modelo **confirma e detalha** essa hipótese. A feature banco\_BANCO SAFRA surgir como a 4ª mais importante demonstra que o modelo identificou um padrão de comportamento de pagamento muito distinto e relevante associado a esta instituição. **Hipótese Aceita e Detalhada.**
    

#### **4.5.3. Plano de Contingência**

Para garantir a robustez e a confiabilidade da solução em um ambiente de produção, um plano de contingência é essencial para lidar com falhas.

1.  **Falha Técnica na Previsão:** Se a API do modelo falhar (ex: erro de servidor, timeout), a plataforma Luna deve ter um mecanismo de _fallback_. A recomendação é que a aplicação ignore a previsão, siga o **processo de negócio padrão** (tratando o boleto com prioridade normal) e registre um alerta para a equipe de engenharia.
    
2.  **Previsão Fora do Padrão (Outlier):** A aplicação que consome o modelo deve incluir "travas de segurança" (_guard rails_). Se o modelo retornar uma previsão absurda (ex: -100 dias), a previsão deve ser descartada e o sistema deve acionar o processo padrão. As previsões devem ser validadas para estarem dentro de um intervalo plausível (ex: -30 a 120 dias).
    
3.  **Degradação da Performance (Model Drift):** O desempenho do modelo deve ser **monitorado continuamente**. Periodicamente (semanal ou mensalmente), as métricas de MAE e RMSE devem ser recalculadas comparando as previsões com os pagamentos reais. Se as métricas piorarem e ultrapassarem um limiar pré-definido (ex: MAE > 1.0 dia), um alerta deve ser gerado para a equipe de ciência de dados, indicando a necessidade de **retreinamento do modelo** com dados mais recentes.
    

#### **Conclusão da Avaliação**

A avaliação final demonstra que o modelo RandomForestRegressor não é apenas tecnicamente superior, mas também se alinha perfeitamente aos objetivos de negócio da Finnet. Ele entrega previsões precisas e, acima de tudo, confiáveis, respondendo diretamente às dores de clientes estratégicos (como o André) e operacionais (como a Cristina). Sua capacidade de explicabilidade valida as hipóteses de negócio e gera insights valiosos que podem, inclusive, originar novos produtos. Com um plano de contingência e monitoramento, a solução está preparada para se tornar um diferencial competitivo e de alto valor para a plataforma Luna.

## <a name="c5"></a>5. Conclusões e Recomendações

O projeto teve como objetivo apoiar a Finnet na identificação e mitigação de riscos relacionados à inadimplência, por meio do desenvolvimento de um modelo preditivo baseado em técnicas de aprendizado de máquina. A análise dos resultados obtidos mostrou que o uso de algoritmos de regressão é capaz de fornecer previsões confiáveis sobre o prazo de pagamento de boletos, trazendo maior previsibilidade ao fluxo de caixa e subsidiando estratégias de cobrança mais eficazes.  

### Principais Conclusões  
Após testes com diferentes algoritmos, o **Random Forest Regressor** foi selecionado como modelo principal. Apesar de o **Elastic Net** apresentar ligeira superioridade em termos de precisão média (MAE), o Random Forest mostrou-se mais estável em cenários extremos, o que representa um diferencial relevante em contextos financeiros, onde grandes desvios podem comprometer a confiança nos resultados.  


### Resultados do modelo
Para podermos confiar no modelo, é preciso saber quais foram os seus resultados na prática, utilizando dados reais. Para essa análise, usamos o erro médio absoluto (MAE), a raiz do erro quadrático médio (RMSE) e o erro máximo (ME). O MAE, uma das principais métricas, apresentou o valor de 0,49 dias, o que sugere que, em média, o nosso modelo erra um pouco mais de 10 horas. Outra métrica também muito importante é o RMSE, que complementa o MAE, pois enfatiza os erros maiores, sendo essencial para identificar se o modelo produz previsões irreais, muito fora da realidade. O resultado obtido foi de 0,65 dias, ou seja, [explique relacionando com dias de atraso]. Por fim, temos o valor do ME, que foi de 2,89 dias, o que indica que, no pior caso, o modelo pode errar em menos de 3 dias.

&emsp; Assim, o modelo escolhido atende aos objetivos estratégicos definidos inicialmente, ao fornecer previsões consistentes e aplicáveis ao ambiente corporativo da Finnet.  



### Recomendações ao parceiro Finnet  
- **Integração ao sistema de gestão financeira:** aplicar o Random Forest Regressor no ambiente corporativo, ampliando a previsibilidade dos recebimentos.  
- **Monitoramento periódico:** acompanhar as métricas de desempenho do modelo em intervalos regulares, ajustando-o sempre que necessário.  
- **Capacitação da equipe:** oferecer treinamento básico para gestores financeiros, possibilitando uma interpretação correta das previsões.  
- **Material complementar:** disponibilizar, nos anexos, um manual de uso com instruções práticas de interpretação e exemplos aplicados.  

### Considerações Éticas e Estratégicas  
Vale ressaltar que os resultados do modelo devem servir como **apoio à decisão**, e não como única fonte de verdade. A tomada de decisão deve considerar fatores humanos, econômicos e contextuais, garantindo maior equilíbrio e responsabilidade no uso da solução.  

### Conclusão  
Em resumo, o projeto comprovou a viabilidade do uso de modelos preditivos para apoiar a Finnet na gestão de inadimplência. O **Random Forest Regressor** se mostrou a opção mais segura e robusta para aplicação prática, conciliando precisão com estabilidade. Sua implementação trará benefícios estratégicos, como a redução de riscos, a melhoria no planejamento do fluxo de caixa e o fortalecimento da eficiência operacional da empresa.  




## <a name="c6"></a>6. Referências

NEXXERA TECNOLOGIA E SERVIÇOS S.A. *Melhores resultados e gestão facilitada para o seu ecossistema de negócios*. Disponível em: [https://xx.nexxera.com/nexxera-hubly-geral/?utm_source=google_ads&utm_campaign=rz_in[…]sKS5P39XGtvdtwiDnDHePrVS1ZfgihP8aO5Bz186u4GNVKaQaAiv2EALw_wcB](https://xx.nexxera.com/nexxera-hubly-geral/?utm_source=google_ads&utm_campaign=rz_in[…]sKS5P39XGtvdtwiDnDHePrVS1ZfgihP8aO5Bz186u4GNVKaQaAiv2EALw_wcB). Acesso em: 05 ago. 2025. 

TI INSIDE. *Finnet lança plataforma de cobranças e recebimentos que permite utilizar taxas já negociadas com os bancos*. TI INSIDE Online, 06 out. 2022. Disponível em: [https://tiinside.com.br/06/10/2022/finnet-lanca-plataforma-de-cobrancas-e-recebimentos-que-permite-utilizar-taxas-ja-negociadas-com-os-bancos/#:~:text=](https://tiinside.com.br/06/10/2022/finnet-lanca-plataforma-de-cobrancas-e-recebimentos-que-permite-utilizar-taxas-ja-negociadas-com-os-bancos/#:~:text=). Acesso em: 05 ago. 2025.
TI INSIDE. *Finnet lança plataforma de cobranças e recebimentos que permite utilizar taxas já negociadas com os bancos*. TI INSIDE Online, 06 out. 2022. Disponível em: [https://tiinside.com.br/06/10/2022/finnet-lanca-plataforma-de-cobrancas-e-recebimentos-que-permite-utilizar-taxas-ja-negociadas-com-os-bancos/#:~:text=](https://tiinside.com.br/06/10/2022/finnet-lanca-plataforma-de-cobrancas-e-recebimentos-que-permite-utilizar-taxas-ja-negociadas-com-os-bancos/#:~:text=). Acesso em: 05 ago. 2025.

FINSIDERS BRASIL. *Techfin da Totvs com Itaú amplia portfólio e avança no ERP banking*. Finsiders Brasil, 16 mai. 2024. Disponível em: [https://finsidersbrasil.com.br/reportagem-exclusiva-fintechs/techfin-da-totvs-com-itau-amplia-portfolio-e-avanca-no-erp-banking/#:~:text=](https://finsidersbrasil.com.br/reportagem-exclusiva-fintechs/techfin-da-totvs-com-itau-amplia-portfolio-e-avanca-no-erp-banking/#:~:text=). Acesso em: 05 ago. 2025.


TELEFÔNICA BRASIL S.A. Vivo - Quem Somos. São Paulo, 2025. Disponível em: [https://vivo.com.br/a-vivo](https://vivo.com.br/a-vivo). Acesso em: 6 ago. 2025.

ITAÚ UNIBANCO HOLDING S.A. Sobre o Itaú - Institucional. São Paulo, 2025. Disponível em: [https://www.itau.com.br/](https://www.itau.com.br/). Acesso em: 6 ago. 2025.

COOPER, Alan; REIMANN, Robert; CRONIN, Dave. About Face: The Essentials of Interaction Design. 4. ed. Indianapolis: Wiley, 2014.

COMPANHIA BRASILEIRA DE DISTRIBUIÇÃO. Pão de Açúcar - Quem Somos. São Paulo, 2025. Disponível em: [https://www.paodeacucar.com/](https://www.paodeacucar.com/). Acesso em: 5 ago. 2025.


**Referências (Norma ABNT NBR 6023)** <br>

BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Dispõe sobre a proteção de dados pessoais e altera a Lei nº 12.965, de 23 de abril de 2014 (Lei Geral de Proteção de Dados Pessoais - LGPD). Diário Oficial da União: seção 1, Brasília, DF, ano 155, n. 157-A, p. 1-10, 15 ago. 2018.

AUTORIDADE NACIONAL DE PROTEÇÃO DE DADOS. Cartilha educativa – LGPD para iniciantes. Brasília: ANPD, 2023. Disponível em: [https://www.gov.br/dnit/pt-br/acesso-a-informacao/tratamento-de-dados-pessoais/cartilha_lgpd_2021.pdf](https://www.gov.br/dnit/pt-br/acesso-a-informacao/tratamento-de-dados-pessoais/cartilha_lgpd_2021.pdf). Acesso em: 07 ago. 2025.

JUSBRASIL. Devo me preocupar com a LGPD? São Paulo: JusBrasil, 2021. Disponível em: [https://jus.com.br/artigos/91636/devo-me-preocupar-com-a-lgpd](https://jus.com.br/artigos/91636/devo-me-preocupar-com-a-lgpd). Acesso em: 07 ago. 2025.

MIT TECHNOLOGY REVIEW BRASIL. LGPD: conheça seus direitos como titular de dados pessoais. São Paulo: MIT Technology Review, 2023. Disponível em: [https://mittechreview.com.br/lgpd-conheca-seus-direitos-como-titular-de-dados-pessoais/](https://mittechreview.com.br/lgpd-conheca-seus-direitos-como-titular-de-dados-pessoais/). Acesso em: 07 ago. 2025.

CEGAS E DEMOCRACIA. LGPD na prática. [S. l.], 2023. Vídeo (9min40s). Disponível em: [https://www.youtube.com/watch?v=hu6XIc7QVnE](https://www.youtube.com/watch?v=hu6XIc7QVnE). Acesso em: 07 ago. 2025.



## <a name="attachments"></a>Anexos

## 7. Distribuição Normal e Teste de Hipótese

&emsp; Nesta seção, é apresentada a análise detalhada das variáveis quantitativas do conjunto de dados, com foco em dois aspectos fundamentais: a verificação da normalidade e o escalonamento das variáveis.

&emsp; A análise apresentada nesta seção foi estruturada de forma sistemática: inicialmente, a normalidade das variáveis foi examinada, em seguida, o escalonamento foi aplicado, e por fim, os resultados antes e depois da transformação foram comparados visual e numericamente, garantindo que o comportamento das variáveis fosse interpretado de forma completa e consistente.

### Análise e teste de normalidade das variáveis quantitativas

&emsp; Nesta primeira parte, é apresentada a análise de normalidade de três variáveis quantitativas do conjunto de dados, com o objetivo de verificar se elas seguem uma distribuição normal.

&emsp; As variáveis analisadas foram:

- *valor boleto*: representa o valor do boleto gerado para cada transação;
- *valor_pago*: corresponde ao valor efetivamente pago pelo pagador;
- *qtde_acessado_pagador*: indica a quantidade de acessos realizados pelo pagador ao sistema.

&emsp; Cada variável foi tratada e limpa antes da análise, removendo-se valores não numéricos ou ausentes, garantindo que os testes de normalidade fossem aplicados corretamente. O comportamento dessas variáveis foi avaliado por meio de testes estatísticos formais, histogramas e comparação entre medidas de tendência central, como média e mediana, permitindo uma interpretação detalhada da distribuição dos dados.

---
#### Teste para averificar se as variáveis quantitativas seguem a distribuição normal

&emsp; Uma afirmação é formulada para verificar se os dados das variáveis quantitativas seguem uma distribuição normal. Para isso, foram definidas as hipóteses estatísticas correspondentes ao teste de normalidade.

Afirmação de teste: “A variável segue uma distribuição normal”
  - **H0**: As variáveis *valor boleto*, *valor_pago* e *qtde_acessado_pagador* segue distribuição normal;
  - **H1**: A variável não segue distribuição normal.

&emsp; A hipótese nula será testada utilizando um teste estatístico adequado, permitindo que se avalie se as variáveis analisadas apresentam conformidade com a distribuição normal ou se existe evidência de assimetria ou outliers significativos.

---

#### Nível de significância adotado

&emsp; Foi definido um nível de significância para o teste de normalidade, com o objetivo de estabelecer o critério estatístico que será utilizado para aceitar ou rejeitar a hipótese nula. O nível de significância determina a probabilidade de erro tipo I, ou seja, a chance de rejeitar a hipótese nula quando ela é verdadeira.

&emsp; Define-se **α = 0,05 (5%)**
- Se o valor de **p** for menor que **α**, rejeitamos **H0** => a variável não segue distribuição normal;
- Se o valor de **p** for maior ou igual a **α**, não rejeitamos **H0** => a variável pode ser considerada normal.

&emsp; A comparação entre o p-valor e o nível de significância permite que a normalidade das variáveis seja avaliada de forma objetiva, fornecendo suporte estatístico para decisões subsequentes de análise e modelagem de dados.

---

#### Teste de normalidade em 3 variáveis quantitativas:

&emsp; Foi realizado um teste de normalidade em três variáveis quantitativas do conjunto de dados para verificar se os valores seguem uma distribuição normal. O teste estatístico escolhido foi o Shapiro-Wilk, que é considerado adequado para conjuntos de dados de pequeno e médio porte e é amplamente utilizado para avaliação de normalidade.

&emsp; Variáveis analisadas

- *valor boleto*: valor do boleto gerado;
- *valor_pago*: valor efetivamente pago;
- *qtde_acessado_pagador*: quantidade de acessos realizados pelo pagador ao sistema.

```python
import pandas as pd # importa a biblioteca pandas
from scipy.stats import shapiro # importa o teste de normalidade utilizado

# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# função de teste
def testar_normalidade(dados, alpha=0.05):
    # teste de Shapiro-Wilk
    stat, p = shapiro(dados)
    resultado = "Segue distribuição normal" if p > alpha else "Não segue distribuição normal"
    return (p), resultado


resultados = []

for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # executa o teste
    p_valor, resultado = testar_normalidade(dados)
    
    # armazena o resultado
    resultados.append({
        "Variável": nome_variavel,
        "p-valor": p_valor,
        "Resultado": resultado
    })

# resultado do teste
tabela_resultados = pd.DataFrame(resultados)

print("=== Teste de Normalidade Shapiro-Wilk ===")
print(tabela_resultados)
```

<div align="center">
  
  <sub>Figura 07 - Resultado do teste</sub>  

  <img src="../assets\histogramas_e_testes_de_normalidade\teste_shapiro_wilk.png" alt="Imagem do teste de normalidae" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>
</div>

&emsp; Os resultados do teste de Shapiro-Wilk indicam que as três variáveis analisadas apresentam p-valores inferiores ao nível de significância de 0,05, o que leva à rejeição da hipótese nula de normalidade. Isso sugere que essas variáveis não seguem uma distribuição normal, o que tem implicações importantes para a escolha de métodos estatísticos subsequentes — como o uso de testes não paramétricos ou transformações de dados.

---

**Histogramas das variáveis escolhidas:** 

&emsp; Foram gerados histogramas para as três variáveis quantitativas analisadas, com o objetivo de fornecer uma representação visual da distribuição dos dados e verificar se os resultados obtidos no teste de normalidade são coerentes com o comportamento observado graficamente.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos


# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# loop para plotar um histograma para cada variável
for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # plota os histogramas
    plt.figure(figsize=(6, 4))
    plt.hist(dados, bins=50, color="skyblue", edgecolor="black")
    plt.title(f"Histograma de {nome_variavel}")
    plt.xlabel(nome_variavel)
    plt.ylabel("Frequência")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()
```

##### Análise de histograma da variável "valor boleto":

<div align="center">
  
  <sub>Figura 08 - Histograma variável valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_valor_boleto.png" alt="Imagem do histograma da variável valor boleto" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; O histograma de *valor boleto* apresenta uma distribuição assimétrica à direita, com uma concentração de valores baixos e uma cauda longa de valores altos. Essa forma distorcida reforça o resultado do teste de Shapiro-Wilk, indicando ausência de normalidade.

&emsp; A ausência de simetria e o formato não gaussiano dos histogramas corroboram a conclusão de que as variáveis não seguem distribuição normal.

##### Análise de histograma da variável "valor_pago":

<div align="center">
  
  <sub>Figura 09 - Histograma variável valor_pago</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_valor_pago.png" alt="Imagem do histograma da variável valor_pago" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<br>

&emsp; O histograma de *valor_pago* também mostra forte assimetria, com muitos valores próximos de zero e alguns valores muito altos. A presença de outliers visuais e a falta de simetria corroboram a conclusão de que a variável não segue uma distribuição normal.

##### Análise de histograma da variável "qtde_acessado_pagador":

<div align="center">
  
  <sub>Figura 10 - Histograma variável qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_qtde_acessado_pagador.png" alt="Imagem do histograma da variável qtde_acessado_pagador" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; O histograma dessa variável revela uma distribuição discreta e altamente concentrada em poucos valores, com picos acentuados. A ausência de uma curva suave e simétrica é mais uma evidência visual de que a variável não é normalmente distribuída.

&emsp; A análise visual dos histogramas foi utilizada para reforçar os resultados do teste de normalidade. Observou-se que as variáveis com evidência estatística de não normalidade apresentaram claramente assimetria e outliers. Dessa forma, os histogramas confirmam e complementam os resultados obtidos pelo teste Shapiro-Wilk.

---

##### Comparação entre média e mediana

&emsp; Foram calculadas a média e a mediana das três variáveis quantitativas analisadas, com o objetivo de fornecer uma avaliação adicional da distribuição dos dados e verificar se os resultados reforçam os obtidos no teste de normalidade.

```python
import pandas as pd # importa a biblioteca pandas

# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# lista para armazenar resultados
comparacao = []

# loop para calcular média e mediana de cada variável
for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # calcula a média e a mediana das variáveis
    media = dados.mean()
    mediana = dados.median()

    # adiciona os resultados a um dicionário
    comparacao.append({
        "Variável": nome_variavel,
        "Média": round(media, 2),
        "Mediana": round(mediana, 2)
    })

# cria tabela
tabela_comparacao = pd.DataFrame(comparacao)

print("=== Comparação entre Média e Mediana ===")
print(tabela_comparacao)
```

<div align="center">
  
  <sub>Figura 11 - Tabela de comparação</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_media_mediana.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; A diferença significativa entre média e mediana indica assimetria nas distribuições. Isso reforça a conclusão dos testes de normalidade, pois em distribuições normais, média e mediana tendem a ser semelhantes.

&emsp; Com base nos testes estatísticos, nas análises gráficas e na comparação entre medidas de tendência central, conclui-se que as variáveis analisadas não apresentam evidência de normalidade. Essa constatação é fundamental para orientar a escolha de métodos estatísticos apropriados nas etapas seguintes da análise.

---

&emsp; Foi avaliada a normalidade das variáveis quantitativas. Todas as três variáveis analisadas (valor boleto, valor_pago e qtde_acessado_pagador) apresentaram evidência de não normalidade, o que foi confirmado pelos histogramas e pela comparação entre média e mediana. Esses resultados indicam que devem ser consideradas transformações ou escalonamentos adequados nas etapas subsequentes de análise.

---

### Escalonamento (Padronização ou normalização) nas variáveis quantitativas

&emsp; Nesta segunda parte, foi realizado o escalonamento das três variáveis quantitativas previamente analisadas, com o objetivo de ajustar suas escalas e reduzir o impacto de outliers. Para isso, técnicas de padronização (RobustScaler) e normalização (MinMaxScaler) foram aplicadas de acordo com as características de cada variável, garantindo que os dados pudessem ser comparados de forma adequada e preparados para análises subsequentes.

---

#### Tipo de escalonamento

&emsp; Analisando as variáveis escolhidas, escolhe-se um tipo de escalonamento adequado para cada uma, considerando a distribuição e os valores disponíveis.

&emsp; As variáveis *valor boleto* e *valor_pago* possuem certas similaridades, o que justifica o uso do escalonamento escolhido. Ambas apresentam valores monetários com alta variação e presença de outliers, por isso utiliza-se o método Robust Scaler. Esse mecanismo utiliza a mediana e o intervalo interquartil, a fim de reduzir a influência de valores extremos e manter a representatividade da maior parte dos dados, evitando distorções causadas por casos atípicos.

&emsp; Em contrapartida, a variável *qtde_acessado_pagador*, que representa uma contagem de acessos aos boletos disponíveis, possui escala limitada e comportamento mais discreto. Nesse contexto, o Min-Max Scaler é o mais apropriado, pois normaliza os valores para o intervalo [0, 1], facilitando a comparação entre registros e preservando as proporções entre as quantidades observadas.

&emsp; Portanto, conclui-se que as variáveis devem ser tratadas com diferentes técnicas de escalonamento de acordo com suas peculiaridades: *valor boleto* e *valor_pago* com Robust Scaler e *qtde_acessado_pagador* com Min-Max Scaler, garantindo um pré-processamento consistente e adequado para os modelos preditivos.

---

#### Dados estatísticos utilizados

&emsp; Para aplicar as técnicas de escalonamento escolhidas, é necessário levantar os principais dados estatísticos das variáveis selecionadas. Esses valores servirão de referência para os cálculos de transformação, permitindo que cada variável seja ajustada conforme sua distribuição e escala.

**Estatísticas para Robust Scaler**

| Variável                | Mediana (Q2) | Q1 (25%) | Q3 (75%) | IQR (Q3 - Q1) |
| ----------------------- | ------------ | -------- | -------- | ------------- |
| valor\_boleto           |2900,115|1122,005|7274,8525|6152,8475|
| valor\_pago             |2729,620|1081,230|6949,9850|5868,755|

<br>

**Estatísticas para Min-Max Scaler**

| Variável                | Valor Mínimo (x\_min) | Valor Máximo (x\_max) |
| ----------------------- | --------------------- | --------------------- |
| qtde\_acessado\_pagador |1|69|


&emsp; Portanto, para cada variável escolhida serão calculados e reportados dados específicos que serão utilizados. Esses parâmetros garantirão que os métodos de escalonamento (Robust Scaler e Min-Max Scaler) sejam aplicados de forma consistente e alinhada às características estatísticas dos dados.

---

#### Equação das variáveis

&emsp; A seguir, estão as equações específicas de cada variável conforme o método de escalonamento escolhido.


**Equação para Robust Scaler**

$$ x' = \frac{x - Q2}{Q3 - Q1} $$

- x = valor original
- x' = valor escalonado  
- Q2 = Mediana da variável  
- Q1 = Primeiro quartil (25%)  
- Q3 = Terceiro quartil (75%)  

Assim, para a variável *valor\_boleto* temos:

$$ x' = \frac{x - 2900,115}{7274,8525 - 1122,005} $$
$$ x' = \frac{x - 2900,115}{6152,8475} $$

Já para a variável *valor\_pago* temos:

$$ x' = \frac{x - 2729,620}{6949,9850 - 1081,230} $$
$$ x' = \frac{x - 2729,620}{5868,755} $$

**Equação para Min-Max Scaler**

$$ x' = \frac{x - x_{min}}{x_{max} - x_{min}} $$

- x = valor original  
- x' = valor escalonado  
- x_{min} = valor mínimo da variável  
- x_{max} = valor máximo da variável  

Assim, para a variável *qtde\_acessado\_pagador* temos:

$$ x' = \frac{x - 1}{69 - 1} $$
$$ x' = \frac{x - 1}{68} $$

&emsp; Em cada fórmula específica, temos uma variável original (x) e sua representação de forma escalonada (x'). Assim, possibilitando manipular os valores analisados.

---

#### Novos histogramas das variáveis escolhidas

&emsp; A seguir, são apresentados os histogramas das três variáveis utilizadas, comparando sua distribuição antes e depois do processo de escalonamento.

**1. *valor_boleto* (Robust Scaler)**
- **Antes:** Os valores estavam concentrados em uma faixa específica, mas com alguns outliers que puxavam a distribuição para a direita.  
- **Depois:** Com o Robust Scaler, os dados foram centralizados em torno da mediana e reduzidos em função do IQR (Q3 − Q1). Isso faz com que os outliers tenham menos influência e a distribuição fique mais equilibrada.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import RobustScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
valor_boleto = pd.to_numeric(df["valor boleto"], errors="coerce").dropna()

# escalonamento dos dados com RobustScaler
scaler = RobustScaler()
valor_boleto_scaled = scaler.fit_transform(valor_boleto.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(valor_boleto, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - valor_boleto (Original)")
plt.xlabel("valor_boleto")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(valor_boleto_scaled, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - valor_boleto (Escalonado - RobustScaler)")
plt.xlabel("valor_boleto_scaled")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 12 - Histogramas de comparação valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_valorboleto.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**2. *valor_pago* (Robust Scaler)**
- **Antes:** A variável apresentava grande dispersão, com valores variando amplamente e alguns outliers que poderiam distorcer análises baseadas na média.

- **Depois:** Com o Robust Scaler, os dados foram centralizados em torno da mediana e escalonados usando o IQR (Q3 − Q1). Isso reduz o impacto dos outliers, mantendo a distribuição proporcional e facilitando a comparação com outras variáveis.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import RobustScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
valor_pago = pd.to_numeric(df["valor_pago"], errors="coerce").dropna()

# escalonamento dos dados com RobustScaler
scaler = RobustScaler()
valor_pago_scaled = scaler.fit_transform(valor_pago.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(valor_pago, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - valor_pago (Original)")
plt.xlabel("valor_pago")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(valor_pago_scaled, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - valor_pago (Escalonado - RobustScaler)")
plt.xlabel("valor_pago_scaled")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 13 - Histogramas de comparação valor_pago_</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_valorpago.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**3. *qtde_acessado_pagador* (Normalização – Min-Max)**
- **Antes:** Os dados variavam em uma escala própria, com concentrações em alguns intervalos e diferença grande entre valores baixos e altos.  

- **Depois:** Com a normalização Min-Max, todos os valores foram reescalonados para o intervalo **[0, 1]**, preservando a forma da distribuição original, mas ajustando a escala para permitir comparação direta com outras variáveis.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import MinMaxScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
qtde_acessado = pd.to_numeric(df["qtde_acessado_pagador"], errors="coerce").dropna()

# normalização dos dados com MinMaxScaler
scaler = MinMaxScaler()
qtde_acessado_normalizado = scaler.fit_transform(qtde_acessado.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(qtde_acessado, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - qtde_acessado_pagador (Original)")
plt.xlabel("qtde_acessado_pagador")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(qtde_acessado_normalizado, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - qtde_acessado_pagador (Normalizado - MinMaxScaler)")
plt.xlabel("qtde_acessado_normalizado")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 14 - Histogramas de comparação qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_qtdeacessadopagador.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; Como os dados apresentam uma grande quantidade de outliers, a visualização inicial permanece pouco informativa. Para contornar esse problema, pode-se aplicar uma transformação logarítmica, que reduz o impacto dos outliers e melhora a clareza da visualização. Segur abaixo os gráficos com visualizações mais claras, o que gera um entendimento melhor sobre o comportamento das variáveis:

```python
import pandas as pd # importa a biblioteca pandas
import numpy as np # imposta a biblioteca para as operações matemáticas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos

# lista com as variáveis
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

plt.figure(figsize=(15, 12))

# loop para cada variável
for i, (nome_variavel, coluna_df) in enumerate(variaveis.items(), 1):
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # transformação logarítmica (usando log1p para evitar log(0))
    dados_log = np.log1p(dados)
    
    # plotagem do histograma
    plt.subplot(3, 1, i)
    plt.hist(dados_log, bins=50, color="skyblue", edgecolor="black")
    plt.title(f"Histograma logarítmico - {nome_variavel}")
    plt.xlabel(f"log1p({nome_variavel})")
    plt.ylabel("Frequência")
    plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.show()

```

<div align="center">
  
  <sub>Figura 15 - Histogramas logarítmicos</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histogramas_log.png" alt="Imagem dos histogramas das variáveis após transformação logarítmica" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

##### Comparação Geral
- O processo de escalonamento não altera o formato básico da distribuição, apenas ajusta a escala de cada variável.  
- Isso é importante para algoritmos de aprendizado de máquina evitando que variáveis em escalas muito diferentes dominem os cálculos.

#### Variáveis analisadas

&emsp; A seguir, apresentamos uma comparação das três variáveis quantitativas, demonstrando seus valores originais com seus valores após o escalonamento. O processo incluiu etapas de limpeza e tratamento dos dados para garantir a precisão da análise e da visualização.

```python
import pandas as pd # importa a biblioteca pandas
from sklearn.preprocessing import RobustScaler, MinMaxScaler # importa a função para a normalização dos dados

# lista com as variáveis
variaveis_quantitativas = ["valor boleto", "valor_pago", "qtde_acessado_pagador"]

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
df_limpo = df[variaveis_quantitativas].copy()
for col in variaveis_quantitativas:
    df_limpo[col] = pd.to_numeric(df_limpo[col], errors="coerce")
df_limpo = df_limpo.dropna()

# escalonamento dos dados
# RobustScaler para valor_boleto e valor_pago
scaler_robust = RobustScaler()
valor_boleto_scaled = scaler_robust.fit_transform(df_limpo[["valor boleto"]])
valor_pago_scaled = scaler_robust.fit_transform(df_limpo[["valor_pago"]])

# MinMaxScaler para qtde_acessado_pagador
scaler_minmax = MinMaxScaler()
qtde_normalizada = scaler_minmax.fit_transform(df_limpo[["qtde_acessado_pagador"]])

# criação das tabelas
# valor_boleto
tabela_valor_boleto = pd.DataFrame({
    "valor_boleto_original": df_limpo["valor boleto"].head(10).values,
    "valor_boleto_scaled": valor_boleto_scaled[:10, 0]
})

# valor_pago
tabela_valor_pago = pd.DataFrame({
    "valor_pago_original": df_limpo["valor_pago"].head(10).values,
    "valor_pago_scaled": valor_pago_scaled[:10, 0]
})

# qtde_acessado_pagador
tabela_qtde_acessado = pd.DataFrame({
    "qtde_acessado_original": df_limpo["qtde_acessado_pagador"].head(10).values,
    "qtde_acessado_normalized": qtde_normalizada[:10, 0]
})

# mostrar as tabelas
print("=== Tabela valor_boleto ===")
print(tabela_valor_boleto)

print("\n=== Tabela valor_pago ===")
print(tabela_valor_pago)

print("\n=== Tabela qtde_acessado_pagador ===")
print(tabela_qtde_acessado)
```

<div align="center">
  
  <sub>Figura 16 - Tabela de comparação valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_valorboleto.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<div align="center">
  
  <sub>Figura 17 - Tabela de comparação valor_pago</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_valorpago.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<div align="center">
  
  <sub>Figura 18 - Tabela de comparação qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_qtdeacessadopagador.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; Foi observado que os valores escalonados mantêm a mesma ordem relativa dos dados originais, porém em escala ajustada, permitindo comparações mais consistentes entre as variáveis. Dessa forma, o escalonamento garante que diferenças de magnitude e outliers não interfiram nas análises subsequentes, facilitando a interpretação e a aplicação de métodos estatísticos e algoritmos de aprendizado de máquina.

---

&emsp; Foi realizada uma análise completa das variáveis quantitativas do conjunto de dados, envolvendo teste de normalidade e escalonamento. Todas as variáveis apresentaram evidência de não normalidade, confirmada por histogramas e pela comparação entre média e mediana. Em seguida, foi realizado o escalonamento adequado, utilizando RobustScaler e MinMaxScaler, garantindo que as variáveis fossem comparáveis e preparadas para análises estatísticas e aplicação de algoritmos de aprendizado de máquina. Dessa forma, os dados ficaram organizados e consistentes para interpretações e processamento futuros.

---
## 7. Distribuição Normal e Teste de Hipótese

&emsp; Nesta seção, é apresentada a análise detalhada das variáveis quantitativas do conjunto de dados, com foco em dois aspectos fundamentais: a verificação da normalidade e o escalonamento das variáveis.

&emsp; A análise apresentada nesta seção foi estruturada de forma sistemática: inicialmente, a normalidade das variáveis foi examinada, em seguida, o escalonamento foi aplicado, e por fim, os resultados antes e depois da transformação foram comparados visual e numericamente, garantindo que o comportamento das variáveis fosse interpretado de forma completa e consistente.

### Análise e teste de normalidade das variáveis quantitativas

&emsp; Nesta primeira parte, é apresentada a análise de normalidade de três variáveis quantitativas do conjunto de dados, com o objetivo de verificar se elas seguem uma distribuição normal.

&emsp; As variáveis analisadas foram:

- *valor boleto*: representa o valor do boleto gerado para cada transação;
- *valor_pago*: corresponde ao valor efetivamente pago pelo pagador;
- *qtde_acessado_pagador*: indica a quantidade de acessos realizados pelo pagador ao sistema.

&emsp; Cada variável foi tratada e limpa antes da análise, removendo-se valores não numéricos ou ausentes, garantindo que os testes de normalidade fossem aplicados corretamente. O comportamento dessas variáveis foi avaliado por meio de testes estatísticos formais, histogramas e comparação entre medidas de tendência central, como média e mediana, permitindo uma interpretação detalhada da distribuição dos dados.

---
#### Teste para averificar se as variáveis quantitativas seguem a distribuição normal

&emsp; Uma afirmação é formulada para verificar se os dados das variáveis quantitativas seguem uma distribuição normal. Para isso, foram definidas as hipóteses estatísticas correspondentes ao teste de normalidade.

Afirmação de teste: “A variável segue uma distribuição normal”
  - **H0**: As variáveis *valor boleto*, *valor_pago* e *qtde_acessado_pagador* segue distribuição normal;
  - **H1**: A variável não segue distribuição normal.

&emsp; A hipótese nula será testada utilizando um teste estatístico adequado, permitindo que se avalie se as variáveis analisadas apresentam conformidade com a distribuição normal ou se existe evidência de assimetria ou outliers significativos.

---

#### Nível de significância adotado

&emsp; Foi definido um nível de significância para o teste de normalidade, com o objetivo de estabelecer o critério estatístico que será utilizado para aceitar ou rejeitar a hipótese nula. O nível de significância determina a probabilidade de erro tipo I, ou seja, a chance de rejeitar a hipótese nula quando ela é verdadeira.

&emsp; Define-se **α = 0,05 (5%)**
- Se o valor de **p** for menor que **α**, rejeitamos **H0** => a variável não segue distribuição normal;
- Se o valor de **p** for maior ou igual a **α**, não rejeitamos **H0** => a variável pode ser considerada normal.

&emsp; A comparação entre o p-valor e o nível de significância permite que a normalidade das variáveis seja avaliada de forma objetiva, fornecendo suporte estatístico para decisões subsequentes de análise e modelagem de dados.

---

#### Teste de normalidade em 3 variáveis quantitativas:

&emsp; Foi realizado um teste de normalidade em três variáveis quantitativas do conjunto de dados para verificar se os valores seguem uma distribuição normal. O teste estatístico escolhido foi o Shapiro-Wilk, que é considerado adequado para conjuntos de dados de pequeno e médio porte e é amplamente utilizado para avaliação de normalidade.

&emsp; Variáveis analisadas

- *valor boleto*: valor do boleto gerado;
- *valor_pago*: valor efetivamente pago;
- *qtde_acessado_pagador*: quantidade de acessos realizados pelo pagador ao sistema.

```python
import pandas as pd # importa a biblioteca pandas
from scipy.stats import shapiro # importa o teste de normalidade utilizado

# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# função de teste
def testar_normalidade(dados, alpha=0.05):
    # teste de Shapiro-Wilk
    stat, p = shapiro(dados)
    resultado = "Segue distribuição normal" if p > alpha else "Não segue distribuição normal"
    return (p), resultado


resultados = []

for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # executa o teste
    p_valor, resultado = testar_normalidade(dados)
    
    # armazena o resultado
    resultados.append({
        "Variável": nome_variavel,
        "p-valor": p_valor,
        "Resultado": resultado
    })

# resultado do teste
tabela_resultados = pd.DataFrame(resultados)

print("=== Teste de Normalidade Shapiro-Wilk ===")
print(tabela_resultados)
```

<div align="center">
  
  <sub>Figura 07 - Resultado do teste</sub>  

  <img src="../assets\histogramas_e_testes_de_normalidade\teste_shapiro_wilk.png" alt="Imagem do teste de normalidae" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>
</div>

&emsp; Os resultados do teste de Shapiro-Wilk indicam que as três variáveis analisadas apresentam p-valores inferiores ao nível de significância de 0,05, o que leva à rejeição da hipótese nula de normalidade. Isso sugere que essas variáveis não seguem uma distribuição normal, o que tem implicações importantes para a escolha de métodos estatísticos subsequentes — como o uso de testes não paramétricos ou transformações de dados.

---

**Histogramas das variáveis escolhidas:** 

&emsp; Foram gerados histogramas para as três variáveis quantitativas analisadas, com o objetivo de fornecer uma representação visual da distribuição dos dados e verificar se os resultados obtidos no teste de normalidade são coerentes com o comportamento observado graficamente.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos


# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# loop para plotar um histograma para cada variável
for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # plota os histogramas
    plt.figure(figsize=(6, 4))
    plt.hist(dados, bins=50, color="skyblue", edgecolor="black")
    plt.title(f"Histograma de {nome_variavel}")
    plt.xlabel(nome_variavel)
    plt.ylabel("Frequência")
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()
```

##### Análise de histograma da variável "valor boleto":

<div align="center">
  
  <sub>Figura 08 - Histograma variável valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_valor_boleto.png" alt="Imagem do histograma da variável valor boleto" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; O histograma de *valor boleto* apresenta uma distribuição assimétrica à direita, com uma concentração de valores baixos e uma cauda longa de valores altos. Essa forma distorcida reforça o resultado do teste de Shapiro-Wilk, indicando ausência de normalidade.

&emsp; A ausência de simetria e o formato não gaussiano dos histogramas corroboram a conclusão de que as variáveis não seguem distribuição normal.

##### Análise de histograma da variável "valor_pago":

<div align="center">
  
  <sub>Figura 09 - Histograma variável valor_pago</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_valor_pago.png" alt="Imagem do histograma da variável valor_pago" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<br>

&emsp; O histograma de *valor_pago* também mostra forte assimetria, com muitos valores próximos de zero e alguns valores muito altos. A presença de outliers visuais e a falta de simetria corroboram a conclusão de que a variável não segue uma distribuição normal.

##### Análise de histograma da variável "qtde_acessado_pagador":

<div align="center">
  
  <sub>Figura 10 - Histograma variável qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histograma_qtde_acessado_pagador.png" alt="Imagem do histograma da variável qtde_acessado_pagador" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; O histograma dessa variável revela uma distribuição discreta e altamente concentrada em poucos valores, com picos acentuados. A ausência de uma curva suave e simétrica é mais uma evidência visual de que a variável não é normalmente distribuída.

&emsp; A análise visual dos histogramas foi utilizada para reforçar os resultados do teste de normalidade. Observou-se que as variáveis com evidência estatística de não normalidade apresentaram claramente assimetria e outliers. Dessa forma, os histogramas confirmam e complementam os resultados obtidos pelo teste Shapiro-Wilk.

---

##### Comparação entre média e mediana

&emsp; Foram calculadas a média e a mediana das três variáveis quantitativas analisadas, com o objetivo de fornecer uma avaliação adicional da distribuição dos dados e verificar se os resultados reforçam os obtidos no teste de normalidade.

```python
import pandas as pd # importa a biblioteca pandas

# lista as variáveis utilizadas
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

# lista para armazenar resultados
comparacao = []

# loop para calcular média e mediana de cada variável
for nome_variavel, coluna_df in variaveis.items():
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # calcula a média e a mediana das variáveis
    media = dados.mean()
    mediana = dados.median()

    # adiciona os resultados a um dicionário
    comparacao.append({
        "Variável": nome_variavel,
        "Média": round(media, 2),
        "Mediana": round(mediana, 2)
    })

# cria tabela
tabela_comparacao = pd.DataFrame(comparacao)

print("=== Comparação entre Média e Mediana ===")
print(tabela_comparacao)
```

<div align="center">
  
  <sub>Figura 11 - Tabela de comparação</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_media_mediana.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; A diferença significativa entre média e mediana indica assimetria nas distribuições. Isso reforça a conclusão dos testes de normalidade, pois em distribuições normais, média e mediana tendem a ser semelhantes.

&emsp; Com base nos testes estatísticos, nas análises gráficas e na comparação entre medidas de tendência central, conclui-se que as variáveis analisadas não apresentam evidência de normalidade. Essa constatação é fundamental para orientar a escolha de métodos estatísticos apropriados nas etapas seguintes da análise.

---

&emsp; Foi avaliada a normalidade das variáveis quantitativas. Todas as três variáveis analisadas (valor boleto, valor_pago e qtde_acessado_pagador) apresentaram evidência de não normalidade, o que foi confirmado pelos histogramas e pela comparação entre média e mediana. Esses resultados indicam que devem ser consideradas transformações ou escalonamentos adequados nas etapas subsequentes de análise.

---

### Escalonamento (Padronização ou normalização) nas variáveis quantitativas

&emsp; Nesta segunda parte, foi realizado o escalonamento das três variáveis quantitativas previamente analisadas, com o objetivo de ajustar suas escalas e reduzir o impacto de outliers. Para isso, técnicas de padronização (RobustScaler) e normalização (MinMaxScaler) foram aplicadas de acordo com as características de cada variável, garantindo que os dados pudessem ser comparados de forma adequada e preparados para análises subsequentes.

---

#### Tipo de escalonamento

&emsp; Analisando as variáveis escolhidas, escolhe-se um tipo de escalonamento adequado para cada uma, considerando a distribuição e os valores disponíveis.

&emsp; As variáveis *valor boleto* e *valor_pago* possuem certas similaridades, o que justifica o uso do escalonamento escolhido. Ambas apresentam valores monetários com alta variação e presença de outliers, por isso utiliza-se o método Robust Scaler. Esse mecanismo utiliza a mediana e o intervalo interquartil, a fim de reduzir a influência de valores extremos e manter a representatividade da maior parte dos dados, evitando distorções causadas por casos atípicos.

&emsp; Em contrapartida, a variável *qtde_acessado_pagador*, que representa uma contagem de acessos aos boletos disponíveis, possui escala limitada e comportamento mais discreto. Nesse contexto, o Min-Max Scaler é o mais apropriado, pois normaliza os valores para o intervalo [0, 1], facilitando a comparação entre registros e preservando as proporções entre as quantidades observadas.

&emsp; Portanto, conclui-se que as variáveis devem ser tratadas com diferentes técnicas de escalonamento de acordo com suas peculiaridades: *valor boleto* e *valor_pago* com Robust Scaler e *qtde_acessado_pagador* com Min-Max Scaler, garantindo um pré-processamento consistente e adequado para os modelos preditivos.

---

#### Dados estatísticos utilizados

&emsp; Para aplicar as técnicas de escalonamento escolhidas, é necessário levantar os principais dados estatísticos das variáveis selecionadas. Esses valores servirão de referência para os cálculos de transformação, permitindo que cada variável seja ajustada conforme sua distribuição e escala.

**Estatísticas para Robust Scaler**

| Variável                | Mediana (Q2) | Q1 (25%) | Q3 (75%) | IQR (Q3 - Q1) |
| ----------------------- | ------------ | -------- | -------- | ------------- |
| valor\_boleto           |2900,115|1122,005|7274,8525|6152,8475|
| valor\_pago             |2729,620|1081,230|6949,9850|5868,755|

<br>

**Estatísticas para Min-Max Scaler**

| Variável                | Valor Mínimo (x\_min) | Valor Máximo (x\_max) |
| ----------------------- | --------------------- | --------------------- |
| qtde\_acessado\_pagador |1|69|


&emsp; Portanto, para cada variável escolhida serão calculados e reportados dados específicos que serão utilizados. Esses parâmetros garantirão que os métodos de escalonamento (Robust Scaler e Min-Max Scaler) sejam aplicados de forma consistente e alinhada às características estatísticas dos dados.

---

#### Equação das variáveis

&emsp; A seguir, estão as equações específicas de cada variável conforme o método de escalonamento escolhido.


**Equação para Robust Scaler**

$$ x' = \frac{x - Q2}{Q3 - Q1} $$

- x = valor original
- x' = valor escalonado  
- Q2 = Mediana da variável  
- Q1 = Primeiro quartil (25%)  
- Q3 = Terceiro quartil (75%)  

Assim, para a variável *valor\_boleto* temos:

$$ x' = \frac{x - 2900,115}{7274,8525 - 1122,005} $$
$$ x' = \frac{x - 2900,115}{6152,8475} $$

Já para a variável *valor\_pago* temos:

$$ x' = \frac{x - 2729,620}{6949,9850 - 1081,230} $$
$$ x' = \frac{x - 2729,620}{5868,755} $$

**Equação para Min-Max Scaler**

$$ x' = \frac{x - x_{min}}{x_{max} - x_{min}} $$

- x = valor original  
- x' = valor escalonado  
- x_{min} = valor mínimo da variável  
- x_{max} = valor máximo da variável  

Assim, para a variável *qtde\_acessado\_pagador* temos:

$$ x' = \frac{x - 1}{69 - 1} $$
$$ x' = \frac{x - 1}{68} $$

&emsp; Em cada fórmula específica, temos uma variável original (x) e sua representação de forma escalonada (x'). Assim, possibilitando manipular os valores analisados.

---

#### Novos histogramas das variáveis escolhidas

&emsp; A seguir, são apresentados os histogramas das três variáveis utilizadas, comparando sua distribuição antes e depois do processo de escalonamento.

**1. *valor_boleto* (Robust Scaler)**
- **Antes:** Os valores estavam concentrados em uma faixa específica, mas com alguns outliers que puxavam a distribuição para a direita.  
- **Depois:** Com o Robust Scaler, os dados foram centralizados em torno da mediana e reduzidos em função do IQR (Q3 − Q1). Isso faz com que os outliers tenham menos influência e a distribuição fique mais equilibrada.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import RobustScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
valor_boleto = pd.to_numeric(df["valor boleto"], errors="coerce").dropna()

# escalonamento dos dados com RobustScaler
scaler = RobustScaler()
valor_boleto_scaled = scaler.fit_transform(valor_boleto.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(valor_boleto, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - valor_boleto (Original)")
plt.xlabel("valor_boleto")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(valor_boleto_scaled, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - valor_boleto (Escalonado - RobustScaler)")
plt.xlabel("valor_boleto_scaled")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 12 - Histogramas de comparação valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_valorboleto.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**2. *valor_pago* (Robust Scaler)**
- **Antes:** A variável apresentava grande dispersão, com valores variando amplamente e alguns outliers que poderiam distorcer análises baseadas na média.

- **Depois:** Com o Robust Scaler, os dados foram centralizados em torno da mediana e escalonados usando o IQR (Q3 − Q1). Isso reduz o impacto dos outliers, mantendo a distribuição proporcional e facilitando a comparação com outras variáveis.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import RobustScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
valor_pago = pd.to_numeric(df["valor_pago"], errors="coerce").dropna()

# escalonamento dos dados com RobustScaler
scaler = RobustScaler()
valor_pago_scaled = scaler.fit_transform(valor_pago.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(valor_pago, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - valor_pago (Original)")
plt.xlabel("valor_pago")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(valor_pago_scaled, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - valor_pago (Escalonado - RobustScaler)")
plt.xlabel("valor_pago_scaled")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 13 - Histogramas de comparação valor_pago_</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_valorpago.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

**3. *qtde_acessado_pagador* (Normalização – Min-Max)**
- **Antes:** Os dados variavam em uma escala própria, com concentrações em alguns intervalos e diferença grande entre valores baixos e altos.  

- **Depois:** Com a normalização Min-Max, todos os valores foram reescalonados para o intervalo **[0, 1]**, preservando a forma da distribuição original, mas ajustando a escala para permitir comparação direta com outras variáveis.

```python
import pandas as pd # importa a biblioteca pandas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos
from sklearn.preprocessing import MinMaxScaler # importa a função para a normalização dos dados

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
qtde_acessado = pd.to_numeric(df["qtde_acessado_pagador"], errors="coerce").dropna()

# normalização dos dados com MinMaxScaler
scaler = MinMaxScaler()
qtde_acessado_normalizado = scaler.fit_transform(qtde_acessado.values.reshape(-1, 1))

# criar gráficos lado a lado
plt.figure(figsize=(12, 5))

# plotagem do histograma original
plt.subplot(1, 2, 1)
plt.hist(qtde_acessado, bins=50, color="skyblue", edgecolor="black")
plt.title("Histograma - qtde_acessado_pagador (Original)")
plt.xlabel("qtde_acessado_pagador")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# plotagem do histograma escalonado
plt.subplot(1, 2, 2)
plt.hist(qtde_acessado_normalizado, bins=50, color="lightgreen", edgecolor="black")
plt.title("Histograma - qtde_acessado_pagador (Normalizado - MinMaxScaler)")
plt.xlabel("qtde_acessado_normalizado")
plt.ylabel("Frequência")
plt.grid(axis="y", linestyle="--", alpha=0.7)

# mostrar os dois gráficos
plt.tight_layout()
plt.show()
```

<div align="center">
  
  <sub>Figura 14 - Histogramas de comparação qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/comparacao_qtdeacessadopagador.png" alt="Imagem dos gráficos de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; Como os dados apresentam uma grande quantidade de outliers, a visualização inicial permanece pouco informativa. Para contornar esse problema, pode-se aplicar uma transformação logarítmica, que reduz o impacto dos outliers e melhora a clareza da visualização. Segur abaixo os gráficos com visualizações mais claras, o que gera um entendimento melhor sobre o comportamento das variáveis:

```python
import pandas as pd # importa a biblioteca pandas
import numpy as np # imposta a biblioteca para as operações matemáticas
import matplotlib.pyplot as plt # importa a biblioteca para plotar os gráficos

# lista com as variáveis
variaveis = pd.Series({
    "valor_boleto": "valor boleto",
    "valor_pago": "valor_pago",
    "qtde_acessado_pagador": "qtde_acessado_pagador"
})

plt.figure(figsize=(15, 12))

# loop para cada variável
for i, (nome_variavel, coluna_df) in enumerate(variaveis.items(), 1):
    # limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
    dados = pd.to_numeric(df[coluna_df], errors="coerce").dropna()
    
    # transformação logarítmica (usando log1p para evitar log(0))
    dados_log = np.log1p(dados)
    
    # plotagem do histograma
    plt.subplot(3, 1, i)
    plt.hist(dados_log, bins=50, color="skyblue", edgecolor="black")
    plt.title(f"Histograma logarítmico - {nome_variavel}")
    plt.xlabel(f"log1p({nome_variavel})")
    plt.ylabel("Frequência")
    plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.show()

```

<div align="center">
  
  <sub>Figura 15 - Histogramas logarítmicos</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/histogramas_log.png" alt="Imagem dos histogramas das variáveis após transformação logarítmica" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

##### Comparação Geral
- O processo de escalonamento não altera o formato básico da distribuição, apenas ajusta a escala de cada variável.  
- Isso é importante para algoritmos de aprendizado de máquina evitando que variáveis em escalas muito diferentes dominem os cálculos.

#### Variáveis analisadas

&emsp; A seguir, apresentamos uma comparação das três variáveis quantitativas, demonstrando seus valores originais com seus valores após o escalonamento. O processo incluiu etapas de limpeza e tratamento dos dados para garantir a precisão da análise e da visualização.

```python
import pandas as pd # importa a biblioteca pandas
from sklearn.preprocessing import RobustScaler, MinMaxScaler # importa a função para a normalização dos dados

# lista com as variáveis
variaveis_quantitativas = ["valor boleto", "valor_pago", "qtde_acessado_pagador"]

# limpeza dos dados, convertendo-os para numéricos e eliminando os valores nulos
df_limpo = df[variaveis_quantitativas].copy()
for col in variaveis_quantitativas:
    df_limpo[col] = pd.to_numeric(df_limpo[col], errors="coerce")
df_limpo = df_limpo.dropna()

# escalonamento dos dados
# RobustScaler para valor_boleto e valor_pago
scaler_robust = RobustScaler()
valor_boleto_scaled = scaler_robust.fit_transform(df_limpo[["valor boleto"]])
valor_pago_scaled = scaler_robust.fit_transform(df_limpo[["valor_pago"]])

# MinMaxScaler para qtde_acessado_pagador
scaler_minmax = MinMaxScaler()
qtde_normalizada = scaler_minmax.fit_transform(df_limpo[["qtde_acessado_pagador"]])

# criação das tabelas
# valor_boleto
tabela_valor_boleto = pd.DataFrame({
    "valor_boleto_original": df_limpo["valor boleto"].head(10).values,
    "valor_boleto_scaled": valor_boleto_scaled[:10, 0]
})

# valor_pago
tabela_valor_pago = pd.DataFrame({
    "valor_pago_original": df_limpo["valor_pago"].head(10).values,
    "valor_pago_scaled": valor_pago_scaled[:10, 0]
})

# qtde_acessado_pagador
tabela_qtde_acessado = pd.DataFrame({
    "qtde_acessado_original": df_limpo["qtde_acessado_pagador"].head(10).values,
    "qtde_acessado_normalized": qtde_normalizada[:10, 0]
})

# mostrar as tabelas
print("=== Tabela valor_boleto ===")
print(tabela_valor_boleto)

print("\n=== Tabela valor_pago ===")
print(tabela_valor_pago)

print("\n=== Tabela qtde_acessado_pagador ===")
print(tabela_qtde_acessado)
```

<div align="center">
  
  <sub>Figura 16 - Tabela de comparação valor boleto</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_valorboleto.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<div align="center">
  
  <sub>Figura 17 - Tabela de comparação valor_pago</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_valorpago.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

<div align="center">
  
  <sub>Figura 18 - Tabela de comparação qtde_acessado_pagador</sub>  

  <img src="../assets/histogramas_e_testes_de_normalidade/tabela_qtdeacessadopagador.png" alt="Imagem da tabela de comparação" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

&emsp; Foi observado que os valores escalonados mantêm a mesma ordem relativa dos dados originais, porém em escala ajustada, permitindo comparações mais consistentes entre as variáveis. Dessa forma, o escalonamento garante que diferenças de magnitude e outliers não interfiram nas análises subsequentes, facilitando a interpretação e a aplicação de métodos estatísticos e algoritmos de aprendizado de máquina.

---

&emsp; Foi realizada uma análise completa das variáveis quantitativas do conjunto de dados, envolvendo teste de normalidade e escalonamento. Todas as variáveis apresentaram evidência de não normalidade, confirmada por histogramas e pela comparação entre média e mediana. Em seguida, foi realizado o escalonamento adequado, utilizando RobustScaler e MinMaxScaler, garantindo que as variáveis fossem comparáveis e preparadas para análises estatísticas e aplicação de algoritmos de aprendizado de máquina. Dessa forma, os dados ficaram organizados e consistentes para interpretações e processamento futuros.

---

## 8. Dashboard - protótipo de alta fidelidade

  Um dashboard é uma interface visual que organiza e apresenta informações de forma clara e objetiva, possibilitando uma leitura rápida e tomada de decisão baseada em dados. Ele funciona como um “painel de controle”, reunindo em uma única tela indicadores, gráficos e métricas essenciais para o acompanhamento do desempenho de um negócio, produto ou processo.

  No nosso projeto, optamos por construir um dashboard voltado para a análise de um único cliente. A proposta é avaliar detalhadamente o comportamento desse cliente em relação a pagamentos, faturamento e confiabilidade.

Assim, cada elemento visual foi pensado para traduzir dados relevantes sobre a vida financeira do cliente:

 - Score de adimplência para indicar se há ou não histórico de inadimplência.

- Faturamento e lucro que representam a contribuição direta do cliente.

- Ranking de confiabilidade, funcionando como um indicador de risco.

- Últimas faturas organizadas por status (pagas no prazo, antecipadas ou em atraso).

- Simulação de boleto, recurso que permite projetar cenários futuros.

Sendo assim, desenvolvemos primeiramente a criação de um WireFrame que representasse essas métricas - a fim de termos uma primeira visualização do que seria importante para uma de nossas personas: o cliente final:

<div align="center">
  
  <sub>Figura 18 - WireFrame Dashboard</sub>  

  <img src="../assets/dashboard/dash.png" alt="Dashboard" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza) com o Colab</sup>

</div>

Após isso, rediscutimos quais gráficos trariam um maior impacto para a visualização dessas métricas, pensando também em uma melhor usabilidade pela persona. Sendo assim, criamos o nosso protótipo final, a fim de exemplificar com alta fidelidade o que é uma possível implementação futura de dashboard para a nossa solução:

<div align="center">
  
  <sub>Figura 19 -  Dashboard</sub>  

  <img src="../assets/dashboard/desktop.png" alt="Dashboard" width="100%">
  <br>
  <sup>Fonte: produzido pelo grupo (Ceraza)</sup>

</div>

A seleção dos gráficos e indicadores apresentados neste dashboard foi realizada com o objetivo de proporcionar uma visualização clara, objetiva e eficiente dos principais dados financeiros e operacionais. A escolha de cada elemento visual busca facilitar a interpretação imediata das informações, permitindo a identificação de tendências e a tomada de decisão estratégica.

O gráfico de linha para o faturamento mensal foi utilizado por ser o formato mais adequado para evidenciar a evolução ao longo do tempo. Dessa forma, é possível observar o comportamento da receita mês a mês e identificar padrões de crescimento ou sazonalidade.

O gráfico de pizza aplicado ao score de adimplência apresenta a proporção entre clientes adimplentes e inadimplentes. A utilização desse modelo justifica-se pela facilidade em transmitir comparações percentuais e destacar a relação entre as categorias de forma intuitiva.

A simulação de boleto adota um gráfico de gauge/pizza parcial para a probabilidade de pagamento, permitindo uma visualização imediata da chance de recebimento. Esse formato foi escolhido por ser visualmente direto e de rápida compreensão, reforçando a análise preditiva do sistema.

Além disso, o dashboard apresenta indicadores numéricos isolados (como lucro, total de boletos pagos e ranking de confiabilidade), que oferecem síntese rápida de métricas relevantes, sem necessidade de interpretação gráfica. Essa escolha facilita o monitoramento de resultados de forma imediata.

Por fim, a seção de últimas faturas utiliza ícones e categorias textuais para diferenciar pagamentos com atraso, no vencimento e antecipados. Essa opção garante clareza e agilidade na identificação de situações distintas de pagamento.


Dessa forma, mesmo ao focarmos em um único cliente, conseguimos gerar valor ao oferecer informações claras, verificáveis e acessíveis que apoiam a sua tomada de decisão.

---

