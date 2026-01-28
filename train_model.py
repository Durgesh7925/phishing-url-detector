import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle

from feature_extraction import extract_features

# Load dataset
df = pd.read_csv("phishing_urls.csv")

# FIXED LABEL MAPPING (IMPORTANT)
# bad = phishing (1), good = legitimate (0)
df['Label'] = df['Label'].map({'bad': 1, 'good': 0})

# Drop rows if any label is missing
df = df.dropna()

# Feature extraction
X = df['URL'].apply(extract_features).tolist()
y = df['Label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Evaluation
predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions))

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)
