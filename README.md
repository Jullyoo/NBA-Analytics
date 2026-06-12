# 🏀 NBA Draft Analytics

Projeto de análise de dados do Draft da NBA utilizando Python, Power BI e modelagem dimensional para transformar dados históricos do Draft em insights sobre desempenho de jogadores, equipes e universidades.

---

## 📋 Sobre o Projeto

O objetivo deste projeto é construir um ecossistema analítico completo capaz de responder perguntas como:

* Quais escolhas de Draft geraram mais valor para as franquias?
* Quais universidades produzem mais talentos da NBA?
* Qual a relação entre posição de Draft e sucesso na carreira?
* Como identificar possíveis "steals" e "busts" do Draft?
* Quais prospectos atuais possuem maior potencial segundo métricas históricas?

O projeto contempla:

* Coleta e tratamento de dados
* Processo ETL em Python
* Modelagem dimensional
* Criação de tabelas de dimensão e fato
* Dashboard interativo em Power BI
* Possível expansão para Landing Page Web

---

## 🛠️ Tecnologias Utilizadas

### Linguagens

* Python
* SQL (conceitos)
* DAX

### Bibliotecas Python

* Pandas
* NumPy
* Requests
* OpenPyXL

### Visualização

* Power BI

### Desenvolvimento Web (Próxima Etapa)

* HTML5
* CSS3
* JavaScript
* React

---

## 📂 Estrutura do Projeto

```text
NBA-Analytics/
│
├── data/
│   ├── raw/
│   │   └── draft_2015.csv (2016, 2017... 2025)
│   │
│   └── processed/
│       ├── dim_players.csv
│       ├── dim_teams.csv
│       ├── dim_colleges.csv
│       ├── dim_prospect_watchlist.csv
│       └── draft_history.csv
│
├── etl/
│   └── main.py
│
├── power bi/
│   └── NBA Analytics.pbix
│
├── bi images/
│
└── README.md
```

---

Principais métricas:

* Win Shares
* Win Shares/48
* BPM
* VORP
* Jogos
* Pontos
* Rebotes
* Assistências

### Dimensões

#### draft_history

Informações gerais dos anos do Draft

#### dim_players

Informações dos jogadores:

* Nome
* Posição
* Nacionalidade
* Altura
* Peso

#### dim_teams

Nomes das franquias NBA.

#### dim_colleges

Universidades dos jogadores.

#### dim_prospect_watchlist

Prospectos do Draft 2026 para comparação com históricos.

---

## 📊 Principais Métricas

### Win Shares (WS)

Estimativa de quantas vitórias um jogador gerou para sua equipe.

### Win Shares per 48 Minutes (WS/48)

Eficiência do jogador ajustada por tempo em quadra.

### BPM (Box Plus Minus)

Impacto estimado do jogador em 100 posses de bola.

### VORP (Value Over Replacement Player)

Valor agregado acima de um jogador de reposição.

---

## 📈 Análises Desenvolvidas

O dashboard foi estruturado em seis áreas analíticas principais, permitindo explorar o Draft da NBA sob diferentes perspectivas.

---

### 🌎 Visão Geral do Draft

Apresenta indicadores consolidados de todo o histórico analisado.

Principais análises:

* Total de franquias participantes
* Total de jogadores draftados
* Total de universidades representadas
* Média de Win Shares por equipe
* Média de Win Shares por ano de Draft
* Média de VORP por franquia
* Distribuição dos jogadores por categoria de escolha:

  * Top 5
  * Lottery Pick
  * Primeira Rodada
  * Segunda Rodada
* Taxa de jogadores All-Star

**Objetivo:**
Fornecer uma visão macro da base histórica e identificar tendências gerais do Draft.

---

### 🏀 Análise do Draft por Equipe

Avalia a eficiência das franquias na seleção de jogadores.

Principais análises:

* Média de Win Shares por equipe
* Média de BPM por equipe
* Quantidade de jogadores selecionados
* Total acumulado de Win Shares
* Relação entre:

  * Escolha média
  * VORP médio
  * Quantidade de seleções
* Ranking das franquias mais eficientes no Draft

**Objetivo:**
Identificar quais organizações historicamente extraíram mais valor de suas escolhas.

---

### 🎓 Análise do Draft por Faculdade

Investiga o impacto das universidades na formação de talentos NBA.

Principais análises:

* Quantidade de jogadores draftados por faculdade
* Total de Win Shares produzidos
* Total de VORP gerado
* Evolução anual de atletas selecionados
* Distribuição por nível de escolha:

  * Top 5
  * Lottery
  * Primeira Rodada
  * Segunda Rodada

**Objetivo:**
Determinar quais programas universitários produzem os jogadores mais valiosos da NBA.

---

### 💎 Análise de Valor de Escolha (Draft Value)

Avalia o retorno obtido em cada posição do Draft.

Principais análises:

* Média de BPM por equipe
* Média de Win Shares por equipe
* Média de VORP por equipe
* VORP total por jogador
* Distribuição de jogadores por faixa de escolha
* Taxa histórica de busts
* Win Shares esperadas por posição do Draft

**Objetivo:**
Compreender o valor esperado de cada escolha e o risco associado a cada faixa do Draft.

---

### 🔥 Draft Steals & Busts

Identifica os maiores acertos e erros do Draft.

Principais métricas:

* Draft Value Index
* Career Score
* Win Shares
* BPM
* VORP
* Escolha original do jogador

Principais análises:

* Ranking dos maiores roubos do Draft
* Ranking dos maiores busts
* Comparação entre expectativa da escolha e desempenho real
* Impacto gerado ao longo da carreira

**Objetivo:**
Destacar jogadores que superaram ou ficaram abaixo das expectativas de sua posição de Draft.

---

### 👤 Análise Individual de Jogadores

Permite uma investigação detalhada da carreira de cada atleta.

Principais análises:

* Histórico completo do jogador
* Time que realizou a escolha
* Faculdade de origem
* Nacionalidade
* Posição
* Draft Year
* Win Shares
* WS/48
* BPM
* VORP
* Classificação de carreira
* Status de jogador Elite

Indicadores derivados:

* Career Rating
* Career Tier por BPM
* Career Tier por VORP
* Elite Player Classification

**Objetivo:**
Realizar scouting retrospectivo e comparar carreiras individuais.

---

### 🚀 Prospectos do Draft 2026

Módulo dedicado ao acompanhamento dos principais prospectos da próxima classe.

Principais análises:

* Prospectos por posição
* Prospectos por nacionalidade
* Prospectos por universidade
* Distribuição geográfica dos talentos
* Ranking completo dos prospectos monitorados

Informações exibidas:

* Nome
* Posição
* Nacionalidade
* Faculdade
* Ranking projetado

**Objetivo:**
Criar uma ponte entre os dados históricos e as futuras classes do Draft, permitindo comparações e projeções.

---

## 🎯 Principais Insights Gerados

O dashboard permite responder perguntas como:

* Quais franquias draftam melhor?
* Quais universidades produzem mais talentos NBA?
* Qual o retorno esperado de cada posição do Draft?
* Quais foram os maiores steals da história recente?
* Quais escolhas se tornaram busts?
* Quais jogadores superaram as expectativas?
* Como os prospectos atuais se comparam ao histórico do Draft?

Essas análises transformam dados históricos em informações estratégicas para scouting, avaliação de talentos e estudo do Draft da NBA.


---

## 🧮 Métricas DAX

Exemplos implementados:

### Elite Player

```DAX
Elite Player =
IF(
    SUM(draft_history[win_shares]) >= 50,
    "SIM",
    "NÃO"
)
```

### Career by BPM

```DAX
Career by BPM = 
SWITCH(
    TRUE(),
    [Média de BPM] >= 10, "MVP",
    [Média de BPM] >= 7, "All-NBA",
    [Média de BPM] >= 5, "All-Star",
    [Média de BPM] >= 2, "Titular Sólido",
    [Média de BPM] >= 0, "Jogador Médio",
    [Média de BPM] >= -1, "Reserva",
    [Média de BPM] >= -5, "Muito abaixo da média",
    "Fim de elenco"
)
```
### Career by BPM

```DAX
Career Score = 
  SUM(draft_history[win_shares])
  +
  SUM(draft_history[vorp]) * 2
  +
  SUM(draft_history[bpm]) * 5
```

---

## 🎯 Objetivos do Dashboard

Permitir que usuários:

* Explorem históricos do Draft.
* Comparem jogadores.
* Avaliem franquias.
* Identifiquem tendências.
* Analisem prospectos futuros.

---

## 🚀 Próximos Passos

* [ ] Landing Page interativa
* [ ] Dashboard Web com React

---

## 📸 Dashboard

### Visão Geral

![Visão Geral](BI Images/Dashboard/Visao-geral.PNG)

### Analise dos Times da NBA

![Times] (BI Images/Dashboard/Draft-equipe.PNG) 

### Analise das Faculdades

![Faculades](BI Images/Dashboard/Draft-faculdade.PNG)

### Analise do Valor por Escolhas

![Valor por Escolha](BI Images/Dashboard/Valor-escolha.PNG)

### Steals & Busts

![Steals & Busts](BI Images/Dashboard/Draft-steal-busts.PNG)

### Métricas dos Jogadores

![Jogadores](BI Images/Dashboard/Player-visao.PNG)

### Prospectos de 2026

![Prospectos 2026](BI Images/Dashboard/2026-draft.PNG)

---

## 👨‍💻 Autor

Julio Guimarães

Estudante de Engenharia de Software, focado em:

* Análise de Dados
* Business Intelligence
* Python
* Power BI
* Desenvolvimento Web

LinkedIn: [LinkedIn]linkedin.com/in/j-guimaraes/

Portfólio: [Portfólio](https://jullyoo.github.io/Julyo.dev/)

```
```
