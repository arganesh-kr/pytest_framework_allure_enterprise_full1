import requests, allure
from framework import config_manager, logger
cfg = config_manager.load_config()
log = logger.get_logger('api-tests')
@allure.feature('API Health')
def test_health_endpoint():
    resp = requests.get(f"{cfg.get('base_url')}/posts/1", timeout=10)
    assert resp.status_code == 200
    allure.attach(str(resp.json()), 'resp', allure.attachment_type.JSON)
