import os, shutil, subprocess
def copy_history(old_path='results/allure-history', new_path='results/allure'):
    if os.path.exists(old_path):
        shutil.copytree(os.path.join(old_path,'history'), os.path.join(new_path,'history'), dirs_exist_ok=True)
def publish_to_pages(report_dir='results/allure-report'):
    subprocess.run(['ghp-import','-n','-p','-f', report_dir], check=True)
def publish_to_s3(bucket, report_dir='results/allure-report'):
    subprocess.run(['aws','s3','sync', report_dir, f's3://{bucket}/'], check=True)
if __name__=='__main__':
    copy_history()
