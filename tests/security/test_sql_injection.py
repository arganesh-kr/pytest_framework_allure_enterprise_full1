import requests, allure
@allure.feature('Security')
def test_sql_injection_httpbin():
    r=requests.get("https://httpbin.org/get", params={'q':"' OR '1'='1"})
    assert r.status_code==200
    allure.attach(r.text,'resp')
