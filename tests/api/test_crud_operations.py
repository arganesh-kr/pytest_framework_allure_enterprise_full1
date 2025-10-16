import requests, allure
@allure.feature('API CRUD')
def test_crud_cycle():
    create = requests.post('https://jsonplaceholder.typicode.com/posts', json={'title':'t','body':'b','userId':1})
    assert create.status_code in (201,201)
    pid = create.json().get('id')
    read = requests.get(f'https://jsonplaceholder.typicode.com/posts/{pid}')
    assert read.status_code == 200
    update = requests.put(f'https://jsonplaceholder.typicode.com/posts/{pid}', json={'title':'u'})
    assert update.status_code in (200,204)
    delete = requests.delete(f'https://jsonplaceholder.typicode.com/posts/{pid}')
    assert delete.status_code in (200,204)
