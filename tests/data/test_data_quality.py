import pandas as pd, allure
@allure.feature('Data')
def test_no_duplicates():
    df=pd.read_csv('data/sample_dataset.csv')
    dup=df[df.duplicated('id')]
    allure.attach(df.to_csv(index=False),'data')
    assert dup.empty
