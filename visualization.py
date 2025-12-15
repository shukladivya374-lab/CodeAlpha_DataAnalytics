
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("books_data.csv")

# Rating Distribution
sns.countplot(x="Rating", data=df)
plt.title("Book Rating Distribution")
plt.show()

# Price Distribution
plt.hist(df["Price"].astype(float), bins=10)
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.show()
