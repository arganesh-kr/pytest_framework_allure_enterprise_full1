import subprocess, sys, os
os.makedirs('results/allure', exist_ok=True)
rc = subprocess.call(['pytest'])
try:
    import framework.generate_allure_report as gar
    gar.generate_allure_report()
except Exception:
    pass
try:
    import framework.ai_analyzer as aa
    summary = aa.root_cause_explain('No detailed logs in scaffold run.')
    with open('results/ai_summary.txt','w') as f:
        f.write(summary)
except Exception:
    pass
sys.exit(rc)
