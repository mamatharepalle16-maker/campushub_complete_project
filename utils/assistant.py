from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
FALLBACK="I couldn't find a close answer in the demo knowledge base. Try rephrasing or add a verified FAQ."
def answer_question(question,items):
    questions=[x["question"] for x in items]
    vectorizer=TfidfVectorizer(stop_words="english")
    matrix=vectorizer.fit_transform(questions+[question])
    scores=cosine_similarity(matrix[-1],matrix[:-1]).flatten()
    idx=int(scores.argmax()); confidence=float(scores[idx])
    if confidence<0.08: return FALLBACK,confidence
    return items[idx]["answer"],confidence
