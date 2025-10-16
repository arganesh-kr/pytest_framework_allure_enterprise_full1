import os, sqlite3, glob, json, xml.etree.ElementTree as ET
from datetime import datetime
CENTRAL_DIR='central_reports'
DB_PATH=os.path.join(CENTRAL_DIR,'reports.db')
def init_db():
    os.makedirs(CENTRAL_DIR, exist_ok=True)
    conn=sqlite3.connect(DB_PATH)
    c=conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS projects (project TEXT PRIMARY KEY, last_run TEXT, total INT, passed INT, failed INT)''')
    conn.commit(); conn.close()
def parse_junit(junit_path):
    try:
        tree=ET.parse(junit_path); root=tree.getroot()
        total=int(root.attrib.get('tests',0))
        failures=int(root.attrib.get('failures',0)) if 'failures' in root.attrib else 0
        errors=int(root.attrib.get('errors',0)) if 'errors' in root.attrib else 0
        skipped=int(root.attrib.get('skipped',0)) if 'skipped' in root.attrib else 0
        passed=total - failures - errors - skipped
        return total, passed, failures+errors
    except Exception:
        return 0,0,0
def aggregate():
    init_db(); conn=sqlite3.connect(DB_PATH); c=conn.cursor()
    for project_dir in glob.glob(os.path.join(CENTRAL_DIR,'*')):
        if not os.path.isdir(project_dir): continue
        project=os.path.basename(project_dir)
        junit=os.path.join(project_dir,'junit','results.xml')
        total,passed,failed = (0,0,0)
        if os.path.exists(junit): total,passed,failed=parse_junit(junit)
        meta_file=os.path.join(project_dir,'metadata.json'); last_run=None
        if os.path.exists(meta_file): meta=json.load(open(meta_file)); last_run=meta.get('timestamp')
        c.execute('REPLACE INTO projects(project,last_run,total,passed,failed) VALUES (?,?,?,?,?)',(project,last_run or datetime.utcnow().isoformat(),total,passed,failed))
    conn.commit(); conn.close()
if __name__=='__main__':
    aggregate(); print('Aggregation complete. DB at', DB_PATH)
