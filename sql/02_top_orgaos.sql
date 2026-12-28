SELECT 
	orgao_nome,
	COUNT (*) AS quantidade,
	SUM(valor_estimado) AS valor_total
FROM 'data/silver/contratacoes.parquet'
GROUP BY orgao_nome
ORDER BY valor_total DESC
LIMIT 10
