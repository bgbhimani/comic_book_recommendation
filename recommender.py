from joblib import load
import numpy as np

vectorizer = load("models/tfidf_vectorizer.joblib")
matrix     = load("models/tfidf_matrix.joblib")
knn        = load("models/knn_model.joblib")
df         = load("models/comics_dataframe.joblib")
df_model   = load("models/comics_model_dataframe.joblib")

def recommend_from_history_wt_knn(history):
    indices = []
    weights = []
    for i, title in enumerate(history):
        title = title.lower()
        title = title.lower()
        title = title.replace(":", " ")
        title = title.replace("-", " ")
        title = title.replace("/", " ")
        # print(title)
        match = df_model[df_model["Title"].str.lower().str.contains(title)]
        if not match.empty:
            indices.append(match.index[0])
            weights.append(i + 1)
    if len(indices) == 0:
        return "No titles found"
    weights = np.array(weights)
    vectors = matrix[indices].toarray()
    user_vector = np.average(vectors, axis=0, weights=weights)
    user_vector = user_vector.reshape(1, -1)
    distances, neighbors = knn.kneighbors(user_vector, n_neighbors=15)
    recommendations = []
    for i in neighbors[0]:
        title = df.iloc[i]["Title"]
        if title not in history:
            recommendations.append(title)
        if len(recommendations) == 8:
            break
    return recommendations

from sklearn.metrics.pairwise import cosine_similarity
similarity_matrix = cosine_similarity(matrix)

def recommend(title):
    try:
      title = title.lower()
      title = title.replace(":", " ")
      title = title.replace("-", " ")
      title = title.replace("/", " ")


      idx = df[df["Title"].str.lower().str.contains(title)].index[0]
      scores = list(enumerate(similarity_matrix[idx]))
      scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:9]
      recs = [df.iloc[i[0]]["Title"] for i in scores]
      return recs
    except:
      return "Title not found"