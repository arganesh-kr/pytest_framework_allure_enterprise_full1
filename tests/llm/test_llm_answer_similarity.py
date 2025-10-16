import allure
from sentence_transformers import SentenceTransformer, util
model=SentenceTransformer('all-MiniLM-L6-v2')
@allure.feature('LLM')
def test_similarity():
    ref='Bitcoin price is volatile.'; out='Bitcoin prices often fluctuate.'
    score=util.cos_sim(model.encode(ref), model.encode(out)).item()
    allure.attach(str(score),'score')
    assert score>0.7
