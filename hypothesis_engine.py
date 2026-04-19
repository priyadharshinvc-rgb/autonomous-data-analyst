class HypothesisEngine:
    def __init__(self, query_engine):
        self.engine = query_engine

    def generate_hypotheses(self):
        hypotheses = []

        # 1. Revenue by region
        revenue_data = self.engine.run_query("""
            SELECT region, SUM(revenue) as total_revenue
            FROM data
            GROUP BY region
        """).to_dict('records')

        max_rev = max(revenue_data, key=lambda x: x['total_revenue'])
        min_rev = min(revenue_data, key=lambda x: x['total_revenue'])

        hypotheses.append(f"{max_rev['region']} has the highest revenue.")
        hypotheses.append(f"{min_rev['region']} has the lowest revenue.")

        # 2. Churn analysis
        churn_data = self.engine.run_query("""
            SELECT region, AVG(churn) as avg_churn
            FROM data
            GROUP BY region
        """).to_dict('records')

        max_churn = max(churn_data, key=lambda x: x['avg_churn'])

        hypotheses.append(f"{max_churn['region']} has the highest churn rate.")

        # 3. Users vs Revenue relationship
        user_data = self.engine.run_query("""
            SELECT users, revenue FROM data
        """).to_dict('records')

        high_users = max(user_data, key=lambda x: x['users'])
        high_revenue = max(user_data, key=lambda x: x['revenue'])

        if high_users == high_revenue:
            hypotheses.append("Higher users may be driving higher revenue.")
        else:
            hypotheses.append("User count and revenue are not directly aligned.")

        return hypotheses