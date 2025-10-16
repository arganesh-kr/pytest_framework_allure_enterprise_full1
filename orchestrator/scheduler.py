import yaml, subprocess, uuid, os, json, glob, shutil
from datetime import datetime
MANIFEST_DIR = 'manifests'
CENTRAL_DIR = 'central_reports'
def run_project(manifest_path):
    manifest = yaml.safe_load(open(manifest_path))
    project = manifest['project_name']
    run_id = str(uuid.uuid4())
    print(f'Running {project} (run {run_id})...')
    env = os.environ.copy()
    env.update(manifest.get('environment', {}))
    rc = subprocess.call(manifest['test_command'], shell=True, env=env)
    src_allure = os.path.join('results','allure-report')
    dst = os.path.join(CENTRAL_DIR, project)
    if os.path.exists(src_allure):
        dst_allure = os.path.join(dst, 'allure-report')
        shutil.rmtree(dst_allure, ignore_errors=True)
        shutil.copytree(src_allure, dst_allure)
    junit_src = os.path.join('results','junit','results.xml')
    if os.path.exists(junit_src):
        os.makedirs(os.path.join(dst,'junit'), exist_ok=True)
        shutil.copy2(junit_src, os.path.join(dst,'junit','results.xml'))
    meta = {'project':project,'run_id':run_id,'timestamp':datetime.utcnow().isoformat(),'exit_code':rc}
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst,'metadata.json'),'w') as mf:
        json.dump(meta,mf)
    print(f'Completed {project} (rc={rc}). Results copied to {dst}')
    return rc
def discover_and_run_all():
    for mf in glob.glob(os.path.join(MANIFEST_DIR, '*.yaml')):
        run_project(mf)
if __name__=='__main__':
    discover_and_run_all()
