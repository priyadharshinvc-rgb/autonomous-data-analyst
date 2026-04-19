from core.query_engine import QueryEngine
from core.hypothesis_engine import HypothesisEngine
from core.analysis_engine import AnalysisEngine
from core.agent import AnalystAgent

engine = QueryEngine("data/sample.csv")
hypo_engine = HypothesisEngine(engine)
analysis_engine = AnalysisEngine(engine)

agent = AnalystAgent(hypo_engine, analysis_engine)

agent.run()