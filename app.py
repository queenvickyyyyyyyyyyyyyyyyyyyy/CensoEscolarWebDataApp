import json
from pathlib import Path

import pandas as pd

ARQUIVO_CSV = Path("dados/Tabela_Matricula_2025_V2.csv")
ARQUIVO_JSON = Path("ies_pb_2025.json")
CAMPOS = {
    "no_entidade": "NO_ENTIDADE",
    "co_entidade": "CO_ENTIDADE",
    "no_uf": "NO_UF",
    "sg_uf": "SG_UF",
    "co_uf": "CO_UF",
    "no_municipio": "NO_MUNICIPIO",
    "co_municipio": "CO_MUNICIPIO",
    "no_mesorregiao": "NO_REGIAO_GEOG_INTERM",
    "co_mesorregiao": "CO_REGIAO_GEOG_INTERM",
    "no_microrregiao": "NO_REGIAO_GEOG_IMED",
    "co_microrregiao": "CO_REGIAO_GEOG_IMED",
    "nu_ano_censo": "NU_ANO_CENSO",
    "no_regiao": "NO_REGIAO",
    "co_regiao": "CO_REGIAO",
    "qt_mat_bas": "QT_MAT_BAS",
    "qt_mat_inf": "QT_MAT_INF",
    "qt_mat_fund": "QT_MAT_FUND",
    "qt_mat_med": "QT_MAT_MED",
    "qt_mat_prof": "QT_MAT_PROF",
    "qt_mat_eja": "QT_MAT_EJA",
    "qt_mat_esp": "QT_MAT_ESP",
}


def extrair_dados():
    df = pd.read_csv(
        ARQUIVO_CSV,
        sep=";",
        encoding="latin-1",
        usecols=list(CAMPOS.values()),
        low_memory=False,
    )

    df = df[df["SG_UF"] == "PB"]

    df = df.rename(columns={v: k for k, v in CAMPOS.items()})[list(CAMPOS.keys())]

    colunas_qt = [c for c in df.columns if c.startswith("qt_")]
    df[colunas_qt] = df[colunas_qt].fillna(0).astype(int)

    return df.to_dict(orient="records")

def main():
    dados = extrair_dados()
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
    print(f"{len(dados)} instituições salvas em {ARQUIVO_JSON}")


if __name__ == "__main__":
    main()