import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------- Setup ----------
if not os.path.exists("figures"):
    os.makedirs("figures")

# ---------- Load data ----------
df = pd.read_csv("spotify-2023.csv", encoding="latin1")

# Clean column names
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

print("Columns loaded:", df.columns)
print(df.head())

# ---------- Clean numeric columns ----------

# streams may have commas / weird chars -> make numeric safely
df["streams"] = (
    df["streams"]
    .astype(str)
    .str.replace(",", "", regex=False)
)
df["streams"] = pd.to_numeric(df["streams"], errors="coerce")

df["energy_%"] = pd.to_numeric(df["energy_%"], errors="coerce")
df["released_year"] = pd.to_numeric(df["released_year"], errors="coerce")

# ---------- 1. Top 10 songs by streams ----------

top_songs = df.sort_values("streams", ascending=False).head(10)
top_songs_labels = top_songs["track_name"] + " - " + top_songs["artist(s)_name"]

plt.figure(figsize=(10, 5))
plt.bar(top_songs_labels, top_songs["streams"])
plt.title("Top 10 Songs by Streams")
plt.ylabel("Streams")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("figures/top_songs_streams.png")
plt.close()
print("Saved: figures/top_songs_streams.png")

# ---------- 2. Energy vs Streams ----------

plt.figure(figsize=(7, 5))
plt.scatter(df["energy_%"], df["streams"], alpha=0.4)
plt.xlabel("Energy (%)")
plt.ylabel("Streams")
plt.title("Energy vs Streams")
plt.tight_layout()
plt.savefig("figures/energy_vs_streams.png")
plt.close()
print("Saved: figures/energy_vs_streams.png")

# ---------- 3. Number of songs released per year ----------

tracks_by_year = df["released_year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
tracks_by_year.plot(kind="line")
plt.title("Songs Released Per Year")
plt.xlabel("Year")
plt.ylabel("Song Count")
plt.tight_layout()
plt.savefig("figures/tracks_by_year.png")
plt.close()
print("Saved: figures/tracks_by_year.png")

print("Analysis complete!")