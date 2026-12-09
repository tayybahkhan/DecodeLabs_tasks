
from sklearn.datasets import load_iris
import pandas as pd

# Load the Iris dataset
iris = load_iris()

# Convert dataset into a DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)

# Add flower categories
df['target'] = iris.target

# Display dataset information
print("First Five Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nFlower Categories:")
print(iris.target_names)

print("\nDataset Information:")
print(df.info())


from sklearn.preprocessing import StandardScaler

# Separate features and target
X = iris.data
y = iris.target

# Apply feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\nOriginal Features:")
print(X[:5])

print("\nScaled Features:")
print(X_scaled[:5])


from sklearn.model_selection import train_test_split

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)

print("\nTraining Labels Shape:")
print(y_train.shape)

print("\nTesting Labels Shape:")
print(y_test.shape)


from sklearn.neighbors import KNeighborsClassifier

# Create the KNN model
knn = KNeighborsClassifier(n_neighbors=5)

# Train the model
knn.fit(X_train, y_train)

print("\nKNN Model Training Completed Successfully!")


import matplotlib.pyplot as plt

# Test different K values
k_values = range(1, 21)
accuracies = []

for k in k_values:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)
    accuracies.append(score)

# Find the best K value
best_k = list(k_values)[accuracies.index(max(accuracies))]

print("\nAccuracy for Different K Values:")
for k, score in zip(k_values, accuracies):
    print(f"K = {k}, Accuracy = {score * 100:.2f}%")

print("\nBest K Value:", best_k)


plt.figure(figsize=(8, 5))
plt.plot(list(k_values), accuracies, marker='o')

plt.xlabel("K Value")
plt.ylabel("Accuracy")
plt.title("Finding the Optimal K Value")
plt.xticks(list(k_values))
plt.grid(True)

plt.savefig("accuracy_graph.png")
plt.show()


# Create model using the best K value
final_model = KNeighborsClassifier(n_neighbors=best_k)

# Train the final model
final_model.fit(X_train, y_train)

# Make predictions
y_pred = final_model.predict(X_test)

print("\nActual Flower Categories:")
print(y_test)

print("\nPredicted Flower Categories:")
print(y_pred)

# Display flower names
print("\nPredicted Flower Names:")
print(iris.target_names[y_pred])


from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Calculate confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Display confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

display.plot(cmap='Blues')
plt.title("Confusion Matrix - Iris Classification")

# Save the confusion matrix
plt.savefig("confusion_matrix.png")

plt.show()


from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# Calculate performance metrics
accuracy = accuracy_score(y_test, y_pred)

precision = precision_score(y_test, y_pred, average='weighted')

recall = recall_score(y_test, y_pred, average='weighted')

f1 = f1_score(y_test, y_pred, average='weighted')

# Display results
print("\nMODEL PERFORMANCE")
print("------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

