class AnalysisEngine:
    def __init__(self, query_engine):
        self.engine = query_engine
    def predict_churn_model(self):
        from sklearn.linear_model import LinearRegression

        df = self.engine.run_query("SELECT users, revenue, churn FROM data")

        X = df[["users", "revenue", "discount", "delivery_time", "returns"]]
        y = df["churn"]

        model = LinearRegression()
        model.fit(X, y)

        return {
        "users_impact": model.coef_[0],
        "revenue_impact": model.coef_[1]
    }

    def validate_revenue_hypothesis(self):
        result = self.engine.run_query("""
            SELECT region, SUM(revenue) as total_revenue
            FROM data
            GROUP BY region
        """).to_dict('records')

        sorted_data = sorted(result, key=lambda x: x['total_revenue'], reverse=True)

        top = sorted_data[0]
        second = sorted_data[1]

        diff = top['total_revenue'] - second['total_revenue']

        if diff > 500:
            confidence = "High"
        elif diff > 200:
            confidence = "Medium"
        else:
            confidence = "Low"

        return {
            "hypothesis": f"{top['region']} has the highest revenue",
            "conclusion": f"{top['region']} leads in revenue (Confidence: {confidence})"
        }

    def validate_churn_hypothesis(self):
        result = self.engine.run_query("""
            SELECT region, AVG(churn) as avg_churn
            FROM data
            GROUP BY region
        """).to_dict('records')

        sorted_data = sorted(result, key=lambda x: x['avg_churn'], reverse=True)

        top = sorted_data[0]
        second = sorted_data[1]

        diff = top['avg_churn'] - second['avg_churn']

        if diff > 2:
            confidence = "High"
        elif diff > 1:
            confidence = "Medium"
        else:
            confidence = "Low"

        return {
            "hypothesis": f"{top['region']} has the highest churn",
            "conclusion": f"{top['region']} has highest churn rate (Confidence: {confidence})"
        }

    def analyze_region_details(self, region):
        result = self.engine.run_query(f"""
            SELECT 
                region,
                AVG(users) as avg_users,
                AVG(churn) as avg_churn,
                SUM(revenue) as total_revenue
            FROM data
            WHERE region = '{region}'
            GROUP BY region
        """).to_dict('records')

        return result[0]

    # ✅ ML MODEL
    def predict_churn_model(self):
        from sklearn.linear_model import LinearRegression

        df = self.engine.run_query("SELECT users, revenue, churn FROM data")

        X = df[["users", "revenue"]]
        y = df["churn"]

        model = LinearRegression()
        model.fit(X, y)

        return {
            "users_impact": model.coef_[0],
            "revenue_impact": model.coef_[1]
        }