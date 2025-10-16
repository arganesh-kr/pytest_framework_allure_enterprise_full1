import json, allure
@allure.feature('LLM')
def test_json_validity():
    out='{"name":"Test","value":123}'
    parsed=json.loads(out)
    allure.attach(str(parsed),'parsed')
    assert 'name' in parsed
