import requests, time, allure
from concurrent.futures import ThreadPoolExecutor
@allure.feature('Performance')
def test_load_parallel_requests():
    url='https://jsonplaceholder.typicode.com/posts'
    def hit(i):
        t0=time.time(); r=requests.get(url, timeout=10); return (r.status_code, (time.time()-t0)*1000)
    results=[]
    with ThreadPoolExecutor(max_workers=20) as ex:
        for res in ex.map(hit, range(40)):
            results.append(res)
    statuses=[r for r,_ in results]; lat=[l for _,l in results]
    allure.attach(str(sum(lat)/len(lat)),'avg_latency')
    assert all(s==200 for s in statuses)
