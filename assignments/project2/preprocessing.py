import psycopg2

class DBConnection:
    def __init__(self, configList):
        self.conn = psycopg2.connect(host=configList[0], port=configList[1],
                                     database=configList[2], user=configList[3], password=configList[4])
        self.cur = self.conn.cursor()

    def execute(self, query: str):
        try:
            self.cur.execute(query)
            return self.cur.fetchall(), [desc[0] for desc in self.cur.description]
        except Exception:
            return None, None

    def is_query_valid(self, query: str):
        try:
            self.cur.execute(query)
            self.cur.fetchone()
        except Exception as e:
            print(f"Exception in is_query_valid: {e}")
            return False, e
        return True, None

class Preprocessing:
    def __init__(self, configList):
        self.db = DBConnection(configList)
        self.set_parallel_config_settings()

    def set_parallel_config_settings(self):
        try:
            self.db.execute("""
                SET max_parallel_workers_per_gather = 4;
                SET parallel_tuple_cost = 0.1;
                SET parallel_setup_cost = 0.1;
                SET min_parallel_table_scan_size = 0;
                SET min_parallel_index_scan_size = 0;
            """)
        except Exception as e:
            print(f"Failed to set parallel settings: {e}")

    def get_query_results(self, sql_query):
        if self.validate_query(sql_query)["error"]:
            return None, None
        return self.db.execute(sql_query)

    def get_query_plan(self, sql_query):
        if self.validate_query(sql_query)["error"]:
            return {}
        query_plan_res = self.db.execute(f"EXPLAIN (FORMAT JSON) {sql_query}")
        try:
            return query_plan_res[0][0][0][0]['Plan']
        except Exception:
            return {}

    def validate_query(self, query):
        if not query:
            return {"error": True, "error_message": "There is no query to execute."}
        is_valid, error = self.db.is_query_valid(query)
        if not is_valid:
            return {"error": True, "error_message": f"The query is invalid. \nError: {error}"}
        return {"error": False, "error_message": ""}