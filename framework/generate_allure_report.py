import subprocess, os, sys, shutil
def generate_allure_report():
    allure_bin = shutil.which('allure')
    if not allure_bin:
        print('Allure CLI not found. Install it to generate HTML reports.')
        return
    results_dir = 'results/allure'
    report_dir = 'results/allure-report'
    subprocess.run(['allure','generate', results_dir, '-o', report_dir, '--clean'], check=True)
    print('Allure report generated at', report_dir)
if __name__=='__main__':
    generate_allure_report()
