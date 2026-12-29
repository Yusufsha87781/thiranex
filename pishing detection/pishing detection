import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

data = {
'text': [
'Congratulations! You have won a lottery. Click here to claim.',
'Hey, are we still meeting for lunch today?',
'Urgent: Update your account information immediately.',
'Can you send me the report by end of day?',
'Get a free iPhone now! Limited offer.',
'Happy birthday! Hope you have a great day.'
],
'label': [1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)
print(df)

X = df['text']
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

vectorizer = CountVectorizer()
X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vectorized, y_train)

y_pred = model.predict(X_test_vectorized)

accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print(f'Accuracy: {accuracy}')
print('Classification Report:')
print(report)