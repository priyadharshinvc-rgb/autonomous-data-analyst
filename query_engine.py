import duckdb

class QueryEngine:
    def __init__(self, file_path):
        self.conn = duckdb.connect()
        self.conn.execute(
            f"CREATE TABLE data AS SELECT * FROM read_csv_auto('{file_path}')"
        )

    def run_query(self, query):
        try:
            return self.conn.execute(query).fetchdf()
        except Exception as e:
            return f"Error: {e}"