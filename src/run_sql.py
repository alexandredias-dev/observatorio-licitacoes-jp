import sys
from pathlib import Path
import duckdb

consulta = Path(sys.argv[1]).read_text(encoding="utf-8")
resultado = duckdb.sql(consulta).df()
print(resultado.to_string(index=False))