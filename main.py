
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("raw_skills.csv")

# Check dataset
if data.empty:
    print("Dataset is empty. Please add career information.")
    exit()

# Prepare career information
data = data.fillna("")

data["combined"] = (
    data["job_role"] + " " +
    data["skills"] + " " +
    data["tools"]
)

# Welcome message
print("=" * 50)
print("       AI TECH STACK RECOMMENDER")
print("=" * 50)

print("\nFind career paths based on your skills and interests.")

# Get user input
user_input = input(
    "\nEnter your skills separated by commas: "
).strip()

if not user_input:
    print("Please enter at least one skill.")
    exit()

user_input = user_input.replace(",", " ")

# Convert text into TF-IDF vectors
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(
    data["combined"]
)

user_vector = vectorizer.transform([user_input])

# Calculate cosine similarity
similarity_scores = cosine_similarity(
    user_vector, tfidf_matrix
).flatten()

# Add similarity scores
data["similarity"] = similarity_scores

# Check matching skills
if max(similarity_scores) == 0:
    print("\nNo matching skills found.")
    print("Try entering skills such as Python, AWS, or SQL.")
    exit()

# Sort recommendations
recommendations = data.sort_values(
    by="similarity",
    ascending=False
)

# Display top 3 recommendations
print("\n" + "=" * 50)
print("          YOUR TOP 3 CAREER MATCHES")
print("=" * 50)

for rank, (index, row) in enumerate(
    recommendations.head(3).iterrows(), start=1
):
    print(f"\nRank {rank}: {row['job_role']}")
    print("-" * 40)
    print("Required Skills:", row["skills"])
    print("Recommended Tools:", row["tools"])
    print(f"Match Score: {row['similarity'] * 100:.2f}%")

print("\n" + "=" * 50)
print("Thank you for using our recommender!")
print("=" * 50)
