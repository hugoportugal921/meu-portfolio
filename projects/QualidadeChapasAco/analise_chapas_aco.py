#!/usr/bin/env python3
"""Análise reprodutível da base UCI Steel Plates Faults.

Instalação: python -m pip install pandas ucimlrepo
Execução:   python analise_chapas_aco.py
"""
from __future__ import annotations

import pandas as pd
from ucimlrepo import fetch_ucirepo

DATASET_ID = 198
EXPECTED_ROWS = 1941
STEEL_FLAGS = {"A300": "TypeOfSteel_A300", "A400": "TypeOfSteel_A400"}
FAULT_COLUMNS = [
    "Pastry", "Z_Scratch", "K_Scatch", "Stains",
    "Dirtiness", "Bumps", "Other_Faults",
]


def load_data() -> pd.DataFrame:
    """Obtém as features e os sete indicadores de classe diretamente da UCI."""
    dataset = fetch_ucirepo(id=DATASET_ID)
    features = dataset.data.features.copy()
    targets = dataset.data.targets.copy()
    df = pd.concat([features, targets], axis=1)

    missing = (set(STEEL_FLAGS.values()) | set(FAULT_COLUMNS) | {"Pixels_Areas"}) - set(df.columns)
    if missing:
        raise ValueError(f"Colunas esperadas ausentes na fonte UCI: {sorted(missing)}")
    if len(df) != EXPECTED_ROWS:
        raise ValueError(f"Amostra inesperada: {len(df)} linhas; esperado {EXPECTED_ROWS}.")

    # Confere que cada registro tem exatamente um tipo de aço e uma classe de falha.
    steel_total = df[list(STEEL_FLAGS.values())].sum(axis=1)
    fault_total = df[FAULT_COLUMNS].sum(axis=1)
    if not steel_total.eq(1).all():
        raise ValueError("Há registros sem tipo de aço único (A300/A400).")
    if not fault_total.eq(1).all():
        raise ValueError("Há registros sem uma única classe de falha.")

    df["tipo_aco"] = df[STEEL_FLAGS["A300"]].map({1: "A300", 0: "A400"})
    df["falha"] = df[FAULT_COLUMNS].idxmax(axis=1)
    df["area_pixels"] = pd.to_numeric(df["Pixels_Areas"], errors="coerce")
    df = df.dropna(subset=["tipo_aco", "falha", "area_pixels"]).copy()
    return df


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula frequência e área mediana por tipo de aço e categoria."""
    summary = (
        df.groupby(["tipo_aco", "falha"], observed=True)
        .agg(frequencia=("falha", "size"), area_mediana_pixels=("area_pixels", "median"))
        .reset_index()
        .sort_values(["tipo_aco", "frequencia"], ascending=[True, False])
    )
    return summary


def main() -> None:
    df = load_data()
    summary = summarize(df)

    print(f"UCI Steel Plates Faults — {len(df):,} registros válidos".replace(",", "."))
    print(f"Classes de falha: {df['falha'].nunique()} | tipos de aço: {', '.join(sorted(df['tipo_aco'].unique()))}")
    print("\nFrequência e área mediana por tipo de aço:")
    print(summary.to_string(index=False, formatters={"area_mediana_pixels": "{:,.1f}".format}))

    print("\nConclusões descritivas da amostra:")
    for steel in ("A300", "A400"):
        part = summary[summary["tipo_aco"] == steel].sort_values("frequencia", ascending=False)
        total = int(part["frequencia"].sum())
        top = part.head(3)
        details = "; ".join(
            f"{row.falha}: {int(row.frequencia)} ocorrências "
            f"({row.frequencia / total:.1%}), área mediana {row.area_mediana_pixels:.1f} pixels"
            for row in top.itertuples(index=False)
        )
        print(f"- {steel} (n={total}): {details}.")

    print(
        "\nLimite de interpretação: a base reúne registros de falhas, não o total de chapas "
        "inspecionadas. As frequências não estimam taxas de defeito da produção nem demonstram causas."
    )


if __name__ == "__main__":
    main()
