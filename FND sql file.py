import pandas as pd
import mysql.connector

df_fake = pd.read_csv("/Users/swastikanaskar/Desktop/projs/Fake.csv")
df_real = pd.read_csv("/Users/swastikanaskar/Desktop/projs/True.csv")
df_fake["label"] = 0
df_real["label"] = 1
df = pd.concat([df_fake,df_real])
conn = mysql.connector.connect(
    host="localhost",
    user = "root",
    password = "root12345",
    database = "news_db"
)
cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute(
        "INSERT INTO news (title, text, label) VALUES (%s, %s, %s)",
        (row["title"], row["text"], row["label"])
    )

conn.commit()
cursor.close()
conn.close()


  