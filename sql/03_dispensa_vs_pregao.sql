SELECT
    date_trunc('month', data_publicacao) AS mes,
    COUNT(*) AS total,
    SUM(CASE WHEN modalidade_nome = 'Dispensa' THEN 1 ELSE 0 END) AS dispensas,
    ROUND(100.0 * dispensas / total, 1) AS pct_dispensa,
    total - dispensas AS pregoes
FROM 'data/silver/contratacoes.parquet'
GROUP BY mes
ORDER BY mes;
