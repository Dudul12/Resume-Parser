from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_score(resume_text, job_desc):
    texts = [resume_text, job_desc]

    cv = CountVectorizer().fit_transform(texts)
    similarity = cosine_similarity(cv)[0][1]

    return round(similarity * 100, 2)