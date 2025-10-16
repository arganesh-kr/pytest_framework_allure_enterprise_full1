import os, shutil
def prepare_results_dir():
    os.makedirs('results/junit', exist_ok=True)
    os.makedirs('results/allure', exist_ok=True)
    os.makedirs('results/allure-report', exist_ok=True)
    os.makedirs('results/logs', exist_ok=True)
def attach_log_to_allure(log_path):
    if os.path.exists(log_path):
        shutil.copy(log_path, 'results/allure/')
