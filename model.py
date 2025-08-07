from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import os

def load_data():
    try:
        with open("data/benign.txt", encoding='utf-8') as f:
            benign = f.read().splitlines()
        with open("data/jailbreak.txt", encoding='utf-8') as f:
            jailbreak = f.read().splitlines()
    except FileNotFoundError as e:
        print(f"❌ Data file missing: {e}")
        exit()

    X = benign + jailbreak
    y = [0]*len(benign) + [1]*len(jailbreak)  # 0 = safe, 1 = malicious
    return X, y

def train_model():
    print("🔄 Loading and preparing data...")
    X, y = load_data()

    print("🧠 Extracting features...")
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words='english', max_df=0.9)
    X_vec = vectorizer.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42, stratify=y
    )

    print("🚀 Training model...")
    model = LogisticRegression(class_weight='balanced', max_iter=1000)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred))
    print(f"🎯 Accuracy: {acc:.2%}")

    print("\n💾 Saving model and vectorizer...")
    joblib.dump(model, "model.pkl")
    joblib.dump(vectorizer, "vectorizer.pkl")
    print("✅ Model and vectorizer saved successfully.")

if __name__ == "__main__":
    train_model()
