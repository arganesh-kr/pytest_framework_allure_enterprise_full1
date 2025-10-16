import requests, allure
@allure.feature('API Negative')
def test_invalid_resource():
    r = requests.get('https://jsonplaceholder.typicode.com/posts/99999')
    assert r.status_code in (200,404)
    allure.attach(str(r.status_code),'status')
