import allure
from framework import ai_analyzer
@allure.feature('AI')
def test_ai_risk_flagging():
    metrics={'latency_ms':[100,200,1500,3000,200]}
    score=ai_analyzer.anomaly_score(metrics)
    allure.attach(str(score),'score')
    assert score>=0
