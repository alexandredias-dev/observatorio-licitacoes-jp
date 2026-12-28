SELECT
    date_trunc('month', data_publicacao) AS mes,
    COUNT(*) AS quantidade,
    SUM(valor_estimado) AS valor_total
FROM 'data/silver/contratacoes.parquet'
GROUP BY mes
ORDER BY mes;
