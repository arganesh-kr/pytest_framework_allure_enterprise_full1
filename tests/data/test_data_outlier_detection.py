import pandas as pd, numpy as np, allure
from scipy import stats
@allure.feature('Data')
def test_outliers():
    df=pd.read_csv('data/sample_dataset.csv'); vals=df['value'].values
    z=np.abs(stats.zscore(vals)); out=df[z>3]
    allure.attach(str(out.to_dict()),'outliers')
    assert not out.empty
