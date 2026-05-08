import pandas as pd
import matplotlib.pyplot as plt

# ── Load data ──────────────────────────────────────
df = pd.read_csv('data.csv')
print("✅ Data loaded successfully!")
print(f"Total posts: {len(df)}\n")

# ── Analysis 1: Average likes per platform ─────────
platform_likes = df.groupby('platform')['likes'].mean().round(0)
print("Average Likes by Platform:")
print(platform_likes)
print()

# ── Analysis 2: Best day for engagement ────────────
day_engagement = df.groupby('day')['likes'].sum().sort_values(ascending=False)
print("Best Days for Likes:")
print(day_engagement)
print()

# ── Analysis 3: Most popular post type ─────────────
post_type = df.groupby('post_type')['likes'].mean().round(0)
print("Average Likes by Post Type:")
print(post_type)
print()

# ── Chart 1: Average likes by platform (Bar chart) ─
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
platform_likes.plot(kind='bar', color=['#E1306C', '#1DA1F2', '#FF0000'])
plt.title('Average Likes by Platform')
plt.xlabel('Platform')
plt.ylabel('Average Likes')
plt.xticks(rotation=0)

# ── Chart 2: Likes share by platform (Pie chart) ───
plt.subplot(1, 2, 2)
df.groupby('platform')['likes'].sum().plot(
    kind='pie',
    autopct='%1.1f%%',
    colors=['#E1306C', '#1DA1F2', '#FF0000'],
    startangle=90
)
plt.title('Total Likes Share by Platform')
plt.ylabel('')

plt.tight_layout()
plt.savefig('charts.png')
plt.show()
print("✅ Charts saved as charts.png!")