from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, accuracy_score
import pandas as pd
import numpy as np

# Load and prepare data
data = pd.read_csv('telcodata_cleaned.csv')
y = (data['Churn'] == 'Yes').astype(int)
X = data.drop(columns=['Churn', 'customerID'])

# Encode categorical columns
categorical_cols = X.select_dtypes(include=['object']).columns
for col in categorical_cols:
    X[col] = LabelEncoder().fit_transform(X[col])


# Train on all features to identify importance
X_train_all, X_test_all, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model_all = RandomForestClassifier(random_state=42, n_estimators=100)
model_all.fit(X_train_all, y_train)

# Select top 5 features
top_features = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model_all.feature_importances_
}).nlargest(5, 'Importance')['Feature'].tolist()

print(f"\nTop 5 Features: {top_features}")

# Train final model with top features
X_top = X[top_features]
X_train, X_test, y_train, y_test = train_test_split(X_top, y, test_size=0.2, random_state=42, stratify=y)

model = RandomForestClassifier(random_state=42, n_estimators=100)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"\nTraining Accuracy: {model.score(X_train, y_train):.4f}")
print(f"Test Accuracy: {accuracy_score(y_test, y_pred):.4f}")

# Classification Report 
report = classification_report(y_test, y_pred, target_names=['No Churn', 'Churn'], output_dict=True)
print(f"\nClassification Report:")
print(f"{'Class':<12} {'Precision':<12} {'Recall':<12} {'F1-Score':<12}")
print("-" * 58)
for label in ['No Churn', 'Churn']:
    m = report[label]
    print(f"{label:<12} {m['precision']:<12.2f} {m['recall']:<12.2f} {m['f1-score']:<12.2f}")
print(f"{'Accuracy':<12} {report['accuracy']:<12.4f}")

# Feature importance
feature_imp_df = pd.DataFrame({'Feature': top_features, 'Importance': model.feature_importances_})
print(f"\nFeature Importance:\n{feature_imp_df.to_string(index=False)}")

