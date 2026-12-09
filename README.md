# ☀️ Previsão de Geração Solar

Sistema de previsão de geração de energia solar fotovoltaica para o **dia seguinte**, com resolução horária. O projeto combina dados meteorológicos previstos (Open-Meteo / GFS) com um modelo de Machine Learning treinado, e apresenta os resultados em um painel interativo feito com Streamlit.

> Projeto Integrador I – Engenharia das Energias | UFPB

---

## 📋 Sumário

- [Visão geral](#-visão-geral)
- [Funcionalidades](#-funcionalidades)
- [Como funciona](#-como-funciona)
- [Estrutura do repositório](#-estrutura-do-repositório)
- [Tecnologias](#-tecnologias)
- [Instalação](#-instalação)
- [Gerando o arquivo do modelo](#-gerando-o-arquivo-do-modelo)
- [Como executar](#-como-executar)
- [Variáveis de entrada](#-variáveis-de-entrada)
- [Modelos avaliados](#-modelos-avaliados)
- [Limitações conhecidas](#-limitações-conhecidas)
- [Possíveis melhorias](#-possíveis-melhorias)
=======
- [Como executar](#-como-executar)
- [Variáveis de entrada da previsão](#-variáveis-de-entrada-da-previsão)
- [Limitações conhecidas](#-limitações-conhecidas)
- [Autor](#-autor)

---

## 🔎 Visão geral

Prever a geração fotovoltaica com antecedência ajuda no planejamento do consumo, no dimensionamento de sistemas e na integração de fontes renováveis à rede. A cada execução, o projeto busca a previsão do tempo para o dia seguinte e a transforma em uma estimativa de geração (em kWh) para cada hora.
=======
Prever a geração fotovoltaica com antecedência ajuda no planejamento do consumo, no dimensionamento de sistemas e na integração de fontes renováveis à rede. Este projeto busca, a cada execução, a previsão do tempo para o dia seguinte e a transforma em uma estimativa de geração (em kWh) para cada hora do dia.

## ✨ Funcionalidades

- Previsão **horária** de geração solar para o dia seguinte.
- Seleção da **potência da usina de 1 a 100 kWp** (controle deslizante).
- Consulta automática da API **Open-Meteo**.
- Painel web com:
  - **energia total prevista** (kWh);
  - **pico de geração** (kWh) e **horário do pico**;
  - gráfico de linha da geração ao longo do dia;
  - tabela com os dados detalhados.
- Cache de 1 hora para evitar consultas repetidas à API, com botão para **forçar a atualização**.
- Tratamento de erros (modelo não encontrado, falha na API, dados incompletos para o dia seguinte).
=======
- Consulta automática de dados meteorológicos via API **Open-Meteo** (modelo `gfs_seamless`).
- Painel web com:
  - **Energia total prevista** (kWh);
  - **Pico de geração** (kWh) e **horário do pico**;
  - Gráfico de linha da geração ao longo do dia;
  - Tabela com os dados detalhados.
- Cache de 1 hora para evitar consultas repetidas à API, com botão para **forçar a atualização**.
- Tratamento de erros (modelo não encontrado, falha na API meteorológica, ausência de dados para o dia seguinte).

## ⚙️ Como funciona

```
Open-Meteo        ──►  geracao_solar.py  ──►  modelo_geracao_solar_2.0.pkl  ──►  principal.py
previsão do tempo      filtra amanhã e        normaliza e prevê a geração      multiplica pela potência
(hoje e amanhã)        cria as features       de 1 kWp (kWh por hora)          escolhida e exibe o painel
```

1. `geracao_solar.py` consulta a Open-Meteo para hoje e amanhã e mantém só as horas do dia seguinte (fuso `America/Recife`).
2. Cria as features de hora e dia do ano (seno e cosseno), as mesmas do treinamento.
3. O arquivo `modelo_geracao_solar_2.0.pkl` guarda um dicionário com o **modelo**, o **normalizador** e a **lista de features**. As entradas são normalizadas e o modelo prevê a geração de **1 kWp**.
4. Horas sem sol têm a geração zerada, e valores negativos são cortados em zero.
5. `principal.py` **multiplica o resultado pela potência escolhida** e exibe métricas, gráfico e tabela.

> O modelo é treinado para 1 kWp, e a escala é linear. Para usinas muito grandes, perdas do inversor e limitação de potência não são consideradas.

Open-Meteo (GFS)  ──►  geracao_solar.py  ──►  modelo_geracao_solar.pkl  ──►  principal.py (Streamlit)
 previsão do tempo      filtra o dia de        prevê a geração (kWh)          métricas, gráfico e tabela
 para hoje e amanhã     amanhã e seleciona     para cada hora
                        as features
```

1. `geracao_solar.py` consulta a API Open-Meteo para hoje e amanhã e mantém apenas as horas do dia seguinte (fuso `America/Recife`).
2. As colunas usadas pelo modelo são lidas de `colunas_features.pkl`, garantindo a mesma ordem e os mesmos nomes do treinamento.
3. O modelo salvo em `modelo_geracao_solar.pkl` gera a previsão de geração para cada hora.
4. `principal.py` exibe o resultado no painel Streamlit.
>>>>>>> 1dd9b69f1803f5aca5a005586721a8928c7202a6

## 📁 Estrutura do repositório

```
Previsao-de-Geracao-Solar/
├── Interface/                       # Aplicação web
│   ├── principal.py                 # Interface (Streamlit)
│   ├── geracao_solar.py             # Função prever(): busca o clima e aplica o modelo
│   ├── modelo_geracao_solar_2.0.pkl # Pacote: modelo + normalizador + features
│   └── requirements.txt             # Dependências do app, com versões fixas
├── treinamento_modelo/
│   └── Geracao_Solar.ipynb          # Notebook de treinamento e avaliação
├── principal.py                # Interface web (Streamlit)
├── geracao_solar.py            # Função prever(): busca o clima e aplica o modelo
├── modelo_geracao_solar.pkl    # Modelo de Machine Learning treinado
├── colunas_features.pkl        # Lista de features esperadas pelo modelo
├── treinamento_modelo/         # Material usado no treinamento do modelo
├── .gitignore
└── README.md
```

## 🛠️ Tecnologias

- **Python 3**
- [Streamlit](https://streamlit.io/): interface web
- [pandas](https://pandas.pydata.org/) e [NumPy](https://numpy.org/): manipulação de dados
- [scikit-learn](https://scikit-learn.org/) e [XGBoost](https://xgboost.readthedocs.io/): modelos de Machine Learning
- [pvlib](https://pvlib-python.readthedocs.io/): cálculo da geração usada como alvo no treinamento
- [joblib](https://joblib.readthedocs.io/): salvar e carregar o modelo
- [requests](https://requests.readthedocs.io/): consumo da API
- [Open-Meteo API](https://open-meteo.com/): dados meteorológicos
- [Streamlit](https://streamlit.io/) – interface web
- [pandas](https://pandas.pydata.org/) e [NumPy](https://numpy.org/) – manipulação de dados
- [joblib](https://joblib.readthedocs.io/) – carregamento do modelo e das features
- [requests](https://requests.readthedocs.io/) – consumo da API
- [Open-Meteo API](https://open-meteo.com/) – dados meteorológicos (modelo GFS)
- Biblioteca de Machine Learning usada no treinamento do modelo (ex.: scikit-learn) — necessária para carregar o arquivo `.pkl`

## 🚀 Instalação

1. Clone o repositório:

   ```bash
   git clone https://github.com/Kayky-Miguel/Previsao-de-Geracao-Solar.git
   cd Previsao-de-Geracao-Solar/Interface
=======
   cd Previsao-de-Geracao-Solar
   ```

2. (Opcional) Crie e ative um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate         # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

   > Os comandos abaixo devem ser executados dentro da pasta `Interface`.

   O `requirements.txt`, dentro de `Interface`, fixa as versões usadas no desenvolvimento (por exemplo, `scikit-learn==1.9.1` e `xgboost==3.4.1`). Mantenha essas versões: o `.pkl` pode não carregar em versões diferentes das usadas no treinamento.

## 🧠 Gerando o arquivo do modelo

O notebook (`treinamento_modelo/Geracao_Solar.ipynb`) termina salvando um **dicionário**. Execute esta célula depois de treinar o XGBoost:

```python
joblib.dump({"modelo": XG, "scaler": scaler_x, "features": features},
            "modelo_geracao_solar_2.0.pkl")
```

Salvar só o modelo (`joblib.dump(XG, ...)`) não funciona: o app precisa também do normalizador e da lista de features. Copie o arquivo gerado para a pasta `Interface`.

## ▶️ Como executar

Dentro da pasta `Interface`, rode:
   pip install streamlit pandas numpy requests joblib scikit-learn
   ```

   > Use a mesma versão da biblioteca de ML com a qual o modelo foi treinado, para evitar incompatibilidades ao carregar o `.pkl`.

## ▶️ Como executar

Na raiz do projeto, rode:

```bash
streamlit run principal.py
```

O painel abrirá no navegador (por padrão em `http://localhost:8501`).

**Uso:**
1. Escolha a potência da usina (1 a 100 kWp) na barra lateral.
2. Veja as métricas, o gráfico e a tabela da geração prevista para amanhã.
3. Clique em **🔄 Atualizar previsão** para buscar dados meteorológicos novos.

> ⚠️ O arquivo `.pkl` deve ficar na mesma pasta do `geracao_solar.py` (`Interface`).

## 🌦️ Variáveis de entrada

Dados horários da Open-Meteo, para um plano com inclinação de 7° e azimute 180 (painel voltado para o norte):

| Variável | Descrição |
|---|---|
| `global_tilted_irradiance` | Irradiância global no plano inclinado |
| `cloud_cover` | Cobertura de nuvens |
| `temperature_2m` | Temperatura a 2 m |
| `wind_speed_10m` | Velocidade do vento a 10 m (m/s) |
| `hora_sin`, `hora_cos` | Hora do dia em seno e cosseno |
| `dia_sin`, `dia_cos` | Dia do ano em seno e cosseno |

## 📊 Modelos avaliados

No treinamento foram comparados **Regressão Linear**, **XGBoost** e **MLP**, usando 2024–2025 para treino e 2026 para teste, com as métricas R², MAE e RMSE. Os resultados são apresentados em gráficos de barras e em matrizes de confusão por faixa de geração (baixa, média e alta). O XGBoost foi o modelo escolhido para o app.

**Como o alvo é construído:** a geração de 1 kWp usada no treino é calculada com o pvlib a partir da irradiância, da temperatura e do vento **observados** (satélite e reanálise da Open-Meteo). As entradas do modelo são as **previsões** feitas 1 dia antes. Assim o modelo aprende a prever a geração real, sem vazamento de dados.

## ⚠️ Limitações conhecidas

- A localização está **fixa** no código (latitude -7,1195 e longitude -34,8450, região de João Pessoa/PB). O modelo foi treinado só com dados desse ponto.
- A potência apenas **multiplica** a previsão de 1 kWp. Perdas específicas de cada usina (sombreamento, inversor, sujeira) não são consideradas.
- A geração usada no treino é uma **estimativa por modelo físico**, não a medição de uma usina real. Comparar com dados de inversor é o próximo passo para medir o erro verdadeiro.
- A qualidade da previsão depende da previsão meteorológica da Open-Meteo.
- A Open-Meteo é gratuita só para uso **não comercial**.
- O `requirements.txt` cobre só o app. O notebook de treinamento usa também `pvlib` e `matplotlib`.

## 💡 Possíveis melhorias

- Treinar com vários locais da Paraíba e permitir escolher a cidade.
- Calibrar o modelo com dados reais de geração de inversores.
- Incluir a previsão de vários dias.
- Considerar o corte do inversor em usinas de grande porte.
1. Ajuste as configurações na barra lateral (cidade e potência do sistema em kWp).
2. Veja as métricas, o gráfico e a tabela de geração prevista para amanhã.
3. Clique em **🔄 Atualizar previsão** para buscar dados meteorológicos novos.

> ⚠️ Execute o comando a partir da raiz do projeto: os arquivos `.pkl` são carregados com caminho relativo.

## 🌦️ Variáveis de entrada da previsão

Dados horários obtidos da Open-Meteo:

| Variável | Descrição |
|---|---|
| `shortwave_radiation` | Radiação de onda curta |
| `direct_radiation` | Radiação direta |
| `diffuse_radiation` | Radiação difusa |
| `global_tilted_irradiance` | Irradiância global no plano inclinado (inclinação 7°, azimute 0) |
| `temperature_2m` | Temperatura a 2 m |
| `wind_speed_10m` | Velocidade do vento a 10 m |
| `cloud_cover` | Cobertura de nuvens |

As colunas efetivamente enviadas ao modelo são definidas em `colunas_features.pkl`.

## ⚠️ Limitações conhecidas

- A localização usada na consulta meteorológica está **fixa** no código (latitude -7,1195 e longitude -34,8450, região de João Pessoa/PB). Os campos **Cidade** e **Potência do sistema** da barra lateral ainda não alteram o cálculo da previsão; hoje servem apenas como informação exibida.
- Não há arquivo `requirements.txt`; as dependências precisam ser instaladas manualmente.
- A qualidade da previsão depende da qualidade da previsão meteorológica (GFS) e dos dados usados no treinamento.

## 💡 Possíveis melhorias

- Usar a cidade informada para buscar as coordenadas (geocodificação) e consultar o clima do local escolhido.
- Escalar a previsão de acordo com a potência instalada informada.
- Adicionar um `requirements.txt` com versões fixas.
- Documentar o processo de treinamento e as métricas do modelo (MAE, RMSE, R²).

## 👤 Autor

**Kayky Miguel**
GitHub: [@Kayky-Miguel](https://github.com/Kayky-Miguel)

Projeto desenvolvido na disciplina Projeto Integrador I – Engenharia das Energias, UFPB.
