from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import requests

ARQUIVO_MODELO = Path(__file__).parent / "modelo_geracao_solar_2.0.pkl"


def prever():
    """
    Previsão horária para amanhã de um sistema de 1 kWp.
    Colunas: 'Hora' (HH:MM) e 'Geração Prevista' (kWh).
    """
    pacote = joblib.load(ARQUIVO_MODELO)   # modelo + normalizador + features

    # --- Busca o clima previsto (mesmos parâmetros usados no treino) ---
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": -7.1195,
        "longitude": -34.8450,
        "hourly": "global_tilted_irradiance,temperature_2m,wind_speed_10m,cloud_cover",
        "tilt": 7,
        "azimuth": 180,              # 180 = painel voltado para o norte
        "wind_speed_unit": "ms",
        "forecast_days": 2,          # hoje + amanhã
        "timezone": "America/Recife",
    }
    resp = requests.get(url, params=params, timeout=60)
    resp.raise_for_status()
    df = pd.DataFrame(resp.json()["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    df = df.set_index("time")

    # Filtra só o dia de amanhã
    amanha = (pd.Timestamp.now(tz="America/Recife") + pd.Timedelta(days=1)).date()
    df = df[df.index.date == amanha].copy()
    if df.empty or df.isna().any().any():
        raise ValueError("Dados meteorológicos de amanhã indisponíveis ou incompletos. "
                         "Tente novamente mais tarde.")

    # --- Mesmas features criadas no notebook ---
    df["hora_sin"] = np.sin(2 * np.pi * df.index.hour / 24)
    df["hora_cos"] = np.cos(2 * np.pi * df.index.hour / 24)
    df["dia_sin"] = np.sin(2 * np.pi * df.index.dayofyear / 365.25)
    df["dia_cos"] = np.cos(2 * np.pi * df.index.dayofyear / 365.25)

    X = pacote["scaler"].transform(df[pacote["features"]])
    geracao = pacote["modelo"].predict(X)

    # sem sol não há geração, e geração nunca é negativa
    geracao = np.where(df["global_tilted_irradiance"] > 0, np.clip(geracao, 0, None), 0)

    return pd.DataFrame({"Hora": df.index.strftime("%H:%M"), "Geração Prevista": geracao})