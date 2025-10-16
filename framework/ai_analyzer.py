import os, json, glob
def anomaly_score(metrics):
    lat = metrics.get('latency_ms', [])
    if not lat: return 0
    bad = len([x for x in lat if x>1000])
    return bad / len(lat)

def summarize_api_data(data, source='api'):
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        try:
            import openai
            openai.api_key = api_key
            prompt = f"Summarize this data from {source}:\n{json.dumps(data)}\nKeep it short."
            resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}])
            return resp.choices[0].message.content
        except Exception as e:
            return 'OpenAI error: '+str(e)
    if isinstance(data, dict) and 'bpi' in data:
        return f"Bitcoin price: {data['bpi']['USD']['rate_float']} USD"
    return 'Summary: ' + str(list(data.keys())[:5])

def root_cause_explain(logs):
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        try:
            import openai
            openai.api_key = api_key
            prompt = f"Explain the root cause for these logs:\n{logs}\nProvide brief diagnosis."
            resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}])
            return resp.choices[0].message.content
        except Exception as e:
            return 'OpenAI error: '+str(e)
    if 'timeout' in logs.lower():
        return 'Likely network or downstream timeout issues.'
    if 'failed to save' in logs.lower():
        return 'Database write failure.'
    return 'Insufficient data: review logs.'
