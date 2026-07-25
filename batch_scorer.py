import pandas as pd
import joblib

# Load model
model = joblib.load("severity_model.pkl")

# Load TF-IDF vectorizer
tfidf = joblib.load("tfidf_vectorizer.pkl")

# Read CSV
data = pd.read_csv("final_dataset.csv")

# Display first 5 rows
print(data.head())

# Get only the bug description column
bug_reports = data["text"]

# Display the first 5 bug reports
print(bug_reports.head())

bug_reports_tfidf = tfidf.transform(bug_reports)

print("TF-IDF Shape:", bug_reports_tfidf.shape)

# Predict severity for all bug reports
predictions = model.predict(bug_reports_tfidf)

print(predictions[:10])

# Save results to a new CSV file
data.to_csv("predicted_bug_severity.csv", index=False)

print("Batch scoring completed successfully!")
print("Results saved to predicted_bug_severity.csv")