import os
import re
import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import stopwords

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Sample legal contracts (replace with your actual data loading)
documents = [
    "This agreement outlines the terms and conditions for the sale of goods.",
    "The contract specifies the payment schedule and delivery dates for the services provided.",
    "This is a lease agreement for the property located at 123 Main Street.",
    "The terms of service include a privacy policy and acceptable use guidelines.",
    "This contract governs the intellectual property rights and confidentiality obligations.",
    "The sale of goods agreement includes warranty disclaimers and limitations of liability.",
    "A lease agreement detailing property maintenance responsibilities and rent payment terms.",
    "The service agreement describes the scope of work and project deliverables.",
    "Intellectual property rights are protected under this agreement, including copyright and trademarks.",
    "Confidentiality obligations are outlined to protect sensitive business information."
]

# Preprocessing functions
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [w for w in tokens if not w in stop_words]
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    return " ".join(tokens)

# Preprocess the documents
processed_documents = [preprocess_text(doc) for doc in documents]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_documents)

# Clustering (K-Means)
num_clusters = 3  # Adjust based on your data
kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10) # explicitly set n_init
kmeans.fit(tfidf_matrix)

# Assign documents to clusters
clusters = kmeans.labels_

# Print cluster assignments
for i, cluster in enumerate(clusters):
    print(f"Document {i+1}: Cluster {cluster}")

# Analyze clusters (example: print keywords for each cluster)
print("\nCluster Analysis:")
order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]
terms = vectorizer.get_feature_names_out()
for i in range(num_clusters):
    print(f"Cluster {i}:")
    top_terms = [terms[ind] for ind in order_centroids[i, :10]] #top 10 terms
    print(", ".join(top_terms))