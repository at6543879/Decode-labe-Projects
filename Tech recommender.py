from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
# Dataset: job roles and their skills
jobs = {
    "Data Scientist":     "python sql machine_learning statistics tensorflow",
    "ML Engineer":        "python tensorflow deep_learning docker cloud",
    "Backend Developer":  "python java sql apis docker git",
    "Frontend Developer": "javascript react html css git",
    "DevOps Engineer":    "docker kubernetes aws ci_cd linux automation",
    "Data Analyst":       "sql excel python statistics visualization",
    "Cloud Architect":    "aws cloud kubernetes networking automation",
}

# Take user input
print("=== Tech Stack Recommender ===")
skills = input("Enter your skills (e.g. python sql machine_learning): ")

# Vectorize using TF-IDF
role_names = list(jobs.keys())
role_texts = list(jobs.values())

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(role_texts + [skills])

# Cosine similarity between user and each job
user_vec = vectors[-1]
job_vecs = vectors[:-1]
scores = cosine_similarity(user_vec, job_vecs)[0]

# Top 3 results
top3 = sorted(zip(role_names, scores), key=lambda x: x[1], reverse=True)[:3]

print("\n Top 3 Recommended Roles:")
for i, (role, score) in enumerate(top3, 1):
    print(f"  {i}. {role} ({round(score*100, 1)}% match)")