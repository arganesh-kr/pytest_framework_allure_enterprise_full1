import requests, os
class QTestClient:
    def __init__(self, project_id):
        self.base_url = os.getenv('QTEST_BASE_URL', 'https://qtest.example.com/api/v3')
        self.project_id = project_id
        self.token = os.getenv('QTEST_TOKEN')
    def post_result(self, test_name, status, comment=None):
        url = f"{self.base_url}/projects/{self.project_id}/test-runs"
        headers = {'Authorization': f'Bearer {self.token}', 'Content-Type': 'application/json'}
        payload = {'name': test_name, 'status': status, 'comment': comment}
        if not self.token:
            print('QTest token not set; skipping (stub).')
            return {'skipped': True}
        resp = requests.post(url, json=payload, headers=headers, timeout=10)
        resp.raise_for_status()
        return resp.json()
