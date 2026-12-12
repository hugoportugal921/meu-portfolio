# Qualidade em chapas de aço

Análise descritiva da base **Steel Plates Faults**, comparando a frequência das sete categorias de falha superficial e a mediana de área (pixels) entre os aços A300 e A400.

## Fonte

Buscema, M.; Terzi, S.; Tastle, W. (2010). [Steel Plates Faults — UCI Machine Learning Repository](https://doi.org/10.24432/C5J88N). DOI: `10.24432/C5J88N`. Licença CC BY 4.0. A base possui 1.941 registros e sete indicadores binários de falha.

## Executar

Requer Python 3.10 ou superior e acesso à internet para obter a base UCI.

```bash
python -m pip install pandas ucimlrepo
python analise_chapas_aco.py
```

O script valida o total de registros e a classificação única de tipo de aço e falha; em seguida, apresenta a frequência e a área mediana por categoria para A300 e A400. Os resultados são descritivos da amostra, não taxas de defeito da produção.
