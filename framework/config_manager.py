import yaml, os
def load_config(env=None):
    env = env or os.getenv("TEST_ENV", "staging")
    try:
        with open('config/envs.yaml') as f:
            data = yaml.safe_load(f)
            return data.get('default', {})
    except Exception:
        return {'base_url': os.getenv('BASE_URL','https://jsonplaceholder.typicode.com')}
