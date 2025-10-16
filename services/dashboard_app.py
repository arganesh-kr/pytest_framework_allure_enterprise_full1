from flask import Flask, render_template, send_from_directory, g
import sqlite3, os
APP_DIR=os.path.dirname(__file__)
CENTRAL_DIR=os.path.join(os.path.dirname(APP_DIR),'central_reports')
DB_PATH=os.path.join(CENTRAL_DIR,'reports.db')
app=Flask(__name__, template_folder=os.path.join(APP_DIR,'templates'), static_folder=os.path.join(APP_DIR,'static'))
def get_db():
    db=getattr(g,'_database',None)
    if db is None:
        db=g._database=sqlite3.connect(DB_PATH)
    return db
@app.teardown_appcontext
def close_connection(exception):
    db=getattr(g,'_database',None)
    if db is not None: db.close()
@app.route('/')
def index():
    db=get_db(); cur=db.cursor(); cur.execute('SELECT project,last_run,total,passed,failed FROM projects ORDER BY project'); rows=cur.fetchall()
    projects=[]
    for r in rows:
        project,last_run,total,passed,failed=r
        pass_rate=(passed/total*100) if total else 0
        report_path=os.path.join(CENTRAL_DIR,project,'allure-report','index.html')
        report_url=f'/reports/{project}/allure-report/index.html' if os.path.exists(report_path) else None
        projects.append({'project':project,'last_run':last_run,'total':total,'passed':passed,'failed':failed,'pass_rate':pass_rate,'report_url':report_url})
    return render_template('index.html',projects=projects)
@app.route('/reports/<project>/<path:filename>')
def serve_report(project, filename):
    report_dir=os.path.join(CENTRAL_DIR,project)
    return send_from_directory(report_dir, filename)
if __name__=='__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
