!pip install streamlit pandas numpy matplotlib seaborn scikit-learn pyngrok --quiet

import threading, time, subprocess
from pyngrok import ngrok


!ngrok authtoken "350486RGcFlBOntzZF4DBhZNhOs_6dXAug2G7gHtayLWZvR6B"

with open("app.py", "w") as f:
    f.write('''
import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, classification_report

st.set_page_config(page_title="Классификация клиентов", layout="wide")
st.title(" Анализ клиентского поведения")

np.random.seed(42)
data = {
    'age': np.random.randint(18, 70, 300),
    'region': np.random.choice(['North', 'South', 'West', 'East'], 300),
    'purchase_freq': np.random.randint(1, 20, 300),
    'total_spent': np.random.randint(100, 10000, 300),
    'active_time': np.random.randint(1, 24, 300),
    'class': np.random.choice(['Low', 'Medium', 'High'], 300)
}
df = pd.DataFrame(data)
st.subheader(" Пример данных")
st.dataframe(df.head())

df = pd.get_dummies(df, columns=['region'], drop_first=True)
X = df.drop('class', axis=1)
y = df['class']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

st.subheader("Результаты модели")
st.text(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots()
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax)
st.pyplot(fig)

st.subheader(" Сегментация клиентов")
fig, ax = plt.subplots()
sns.scatterplot(data=df, x='purchase_freq', y='total_spent', hue='class', palette='Set2', ax=ax)
st.pyplot(fig)
''')

# ====== ЗАПУСК Streamlit через ngrok ======
def start_streamlit():
    subprocess.run(["streamlit", "run", "app.py", "--server.port", "8501"])

threading.Thread(target=start_streamlit).start()
time.sleep(5)

public_url = ngrok.connect(8501)
print(" Открой сайт по ссылке ниже:")
print(public_url)