import json
from pathlib import Path

import pandas as pd

arquivos = list(Path("data/raw").glob("*.json"))
registros = []

for arquivo in sorted(arquivos):
    with open(arquivo, encoding="utf-8") as f:
        dados = json.load(f)
    registros.extend(dados)

df = pd.json_normalize(registros)

colunas = {
    "numeroControlePNCP": "numero_controle_pncp",
    "dataPublicacaoPncp": "data_publicacao",
    "dataInclusao": "data_inclusao",
    "dataAtualizacao": "data_atualizacao",
    "dataAberturaProposta": "data_abertura_proposta",
    "modalidadeId": "modalidade_id",
    "modalidadeNome": "modalidade_nome",
    "objetoCompra": "objeto_compra",
    "situacaoCompraNome": "situacao_compra",
    "valorTotalEstimado": "valor_estimado",
    "valorTotalHomologado": "valor_homologado",
    "orgaoEntidade.cnpj": "orgao_cnpj",
    "orgaoEntidade.razaoSocial": "orgao_nome",
    "orgaoEntidade.esferaId": "esfera_id",
    "unidadeOrgao.nomeUnidade": "unidade_nome",
}

df = df[list(colunas)].rename(columns=colunas)

df["data_publicacao"] = pd.to_datetime(df["data_publicacao"])
df["data_inclusao"] = pd.to_datetime(df["data_inclusao"])
df["data_atualizacao"] = pd.to_datetime(df["data_atualizacao"])
df["data_abertura_proposta"] = pd.to_datetime(df["data_abertura_proposta"])

print(df.shape)
print(df["modalidade_nome"].value_counts())
destino = Path("data/silver/contratacoes.parquet")
destino.parent.mkdir(parents=True, exist_ok=True)

if destino.exists():
    antigo = pd.read_parquet(destino)
    df = pd.concat([antigo, df], ignore_index=True)

df = df.sort_values("data_atualizacao")
df = df.drop_duplicates(subset="numero_controle_pncp", keep="last")

df.to_parquet(destino, index=False)
print("salvo:", len(df))