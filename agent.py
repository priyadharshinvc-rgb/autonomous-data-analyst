class AnalystAgent:
    def __init__(self, hypothesis_engine, analysis_engine):
        self.hypo_engine = hypothesis_engine
        self.analysis_engine = analysis_engine

    def run(self):
        print("\nAGENT STARTED")

        learned_regions = []

        for step in range(2):
            print(f"\n--- ITERATION {step+1} ---")

            hypotheses = self.hypo_engine.generate_hypotheses()

            print("\nGenerated Hypotheses:")
            for i, h in enumerate(hypotheses):
                print(f"{i+1}. {h}")

            print("\nAgent deciding which hypotheses to test...")

            results = []

            for h in hypotheses:
                h_lower = h.lower()

                if "highest revenue" in h_lower:
                    print(f"\nTesting: {h}")
                    res = self.analysis_engine.validate_revenue_hypothesis()
                    results.append(res["conclusion"])

                    region = res["hypothesis"].split()[0]
                    learned_regions.append(region)

                elif "highest churn" in h_lower:
                    print(f"\nTesting: {h}")
                    res = self.analysis_engine.validate_churn_hypothesis()
                    results.append(res["conclusion"])

                else:
                    print(f"\nSkipping: {h}")

            results = list(set(results))

            print("\nIteration Insights:")
            for r in results:
                print(f"- {r}")

        # 🔥 Deep analysis after loop
        if learned_regions:
            print("\n--- DEEP ANALYSIS ---")
            for region in set(learned_regions):
                details = self.analysis_engine.analyze_region_details(region)
                print(f"\nDetailed analysis for {region}:")
                print(details)