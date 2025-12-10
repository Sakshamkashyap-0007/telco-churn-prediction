from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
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
scaler_all = StandardScaler()
model_all = LogisticRegression(random_state=42, max_iter=1000)
model_all.fit(scaler_all.fit_transform(X_train_all), y_train)

# Select top 5 features
top_features = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': np.abs(model_all.coef_[0])
}).nlargest(5, 'Coefficient')['Feature'].tolist()

print(f"\nTop 5 Features: {top_features}")

# Train final model with top features
X_top = X[top_features]
X_train, X_test, y_train, y_test = train_test_split(X_top, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_scaled, X_test_scaled = scaler.fit_transform(X_train), scaler.transform(X_test)

model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train_scaled, y_train)

# Evaluate
y_pred = model.predict(X_test_scaled)
print(f"\nTraining Accuracy: {model.score(X_train_scaled, y_train):.4f}")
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
print(f"\nModel Coefficients:\n{pd.DataFrame({'Feature': top_features, 'Coef': model.coef_[0]}).to_string(index=False)}")

