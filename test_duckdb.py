import duckdb

con = duckdb.connect("research.duckdb")

print("Duckdb installed successfully")
print("Duckdb version:", duckdb.__version__)

con.close()