import allure
from framework import ai_analyzer
@allure.feature('AI')
def test_ai_rca():
    logs='ERROR: timeout when calling external API'
    expl=ai_analyzer.root_cause_explain(logs)
    allure.attach(expl,'explain')
    assert isinstance(expl,str)
