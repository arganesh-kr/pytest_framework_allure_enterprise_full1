import pytest, os
from framework.report_manager import prepare_results_dir

def pytest_configure(config):
    prepare_results_dir()

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default=os.getenv("TEST_ENV","staging"))

@pytest.fixture(scope='session')
def env(request):
    return request.config.getoption("--env")
