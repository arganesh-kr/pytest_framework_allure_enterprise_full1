import requests, time, allure
@allure.feature('Performance')
def test_api_performance_sla():
    url='https://jsonplaceholder.typicode.com/posts'
    t0=time.time(); r=requests.get(url, timeout=10); latency=(time.time()-t0)*1000
    allure.attach(str(latency),'latency_ms')
    assert r.status_code==200 and latency<1000
