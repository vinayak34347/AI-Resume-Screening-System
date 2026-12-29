
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

resume = """
I know Python, SQL, Machine Learning,
Pandas and Data Analysis.
"""

job_description = """
We need a Python developer with SQL,
Machine Learning and Data Analysis skills.
"""

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform([
    resume,
    job_description
])

# Calculate similarity
similarity = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:2]
)

score = similarity[0][0] * 100

print("===== RESUME SIMILARITY =====")
print("Similarity Score:", round(score, 2), "%")
