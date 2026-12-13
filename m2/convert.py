import csv
from pyproj import Transformer

out_name1 = "point_3857.csv"
out_name2 = "point_4548.csv"
header = ["point_id", "name", "type", "lon", "lat", "x", "y", "source_epsg"]

with open("points_12.csv", "r", encoding="UTF-8") as f_in, \
     open(out_name1, "w", encoding="UTF-8", newline="") as f3857, \
     open(out_name2, "w", encoding="UTF-8", newline="") as f4548:

    reader = csv.DictReader(f_in)
    w3857 = csv.DictWriter(f3857, fieldnames=header)
    w4548 = csv.DictWriter(f4548, fieldnames=header)
    w3857.writeheader()
    w4548.writeheader()

    for row in reader:
        src_epsg = int(row["epsg"])
        lon = float(row["lon"])
        lat = float(row["lat"])

        t3857 = Transformer.from_crs(src_epsg, 3857, always_xy=True)
        t4548 = Transformer.from_crs(src_epsg, 4548, always_xy=True)
        x3857, y3857 = t3857.transform(lon, lat)
        x4548, y4548 = t4548.transform(lon, lat)

        base = {
            "point_id": row["point_id"],
            "name": row["name"],
            "type": row["type"],
            "lon": row["lon"],
            "lat": row["lat"],
            "source_epsg": row["epsg"]
        }
        row3857 = base.copy()
        row3857["x"] = f"{x3857:.2f}"
        row3857["y"] = f"{y3857:.2f}"
        w3857.writerow(row3857)

        row4548 = base.copy()
        row4548["x"] = f"{x4548:.2f}"
        row4548["y"] = f"{y4548:.2f}"
        w4548.writerow(row4548)

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

df_4326 = pd.read_csv("points_original.csv")
plt.figure()
plt.scatter(df_4326["lon"], df_4326["lat"], c="red")
plt.xlabel("经度 lon (°)")
plt.ylabel("纬度 lat (°)")
plt.title("EPSG:4326")
plt.savefig("compare_4326.png", dpi=300)
plt.close()

df_3857 = pd.read_csv("points_3857.csv")
plt.figure()
plt.scatter(df_3857["x"], df_3857["y"], c="blue")
plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.title("EPSG:3857")
plt.savefig("compare_3857.png", dpi=300)
plt.close()

df_4548 = pd.read_csv("points_4548.csv")
plt.figure()
plt.scatter(df_4548["x"], df_4548["y"], c="green")
plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.title("EPSG:4548")
plt.savefig("compare_4548.png", dpi=300)
plt.close()

