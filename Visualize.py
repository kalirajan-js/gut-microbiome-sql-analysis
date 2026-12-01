import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("T2DM_top20_species.csv")

df = df.sort_values("abus_mean", ascending=True)

plt.figure(figsize=(10, 8))

plt.barh(
    df["ncbi_taxon_id"].astype(str),
    df["abus_mean"]
)

plt.xlabel("Mean abundance")
plt.ylabel("NCBI Taxonomy ID")

plt.title("Top 20 Taxa Associated with T2DM")

plt.tight_layout()

plt.savefig("T2DM_top20.png", dpi=300)

plt.show()
