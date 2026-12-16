import csv
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------- 1. ЧТЕНИЕ CSV ----------
CSV_PATH = os.path.join("data", "stars_type.csv")

temperatures = []
luminosities = []
radii = []
star_types = []
star_colors = []
spectral_classes = []

with open(CSV_PATH, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        temperatures.append(float(row["Temperature (K)"]))
        luminosities.append(float(row["Luminosity(L/Lo)"]))
        radii.append(float(row["Radius(R/Ro)"]))
        star_types.append(int(row["Star type"]))
        color = row["Star color"].strip().lower()
        if "blue" in color:
            color = "Blue-white"
        elif color == "white" or color == "whitish":
            color = "White"
        elif "yellow" in color and "white" in color:
            color = "Yellow-white"
        elif "yellow" in color:
            color = "Yellow"
        elif "orange" in color:
            color = "Orange"
        elif "red" in color:
            color = "Red"
        star_colors.append(color)
        spectral_classes.append(row["Spectral Class"].strip())

temp = np.array(temperatures)
lum = np.array(luminosities)
rad = np.array(radii)
stype = np.array(star_types)
scolor = np.array(star_colors)
sclass = np.array(spectral_classes)

N = len(temp)
print(f"Всего звёзд: {N}")

# ---------- 2. ПОКАЗАТЕЛИ ----------
stars_count = N
avg_temp = float(np.mean(temp))
avg_lum = float(np.mean(lum))

print(f"Средняя температура: {avg_temp:.1f} K")
print(f"Средняя светимость: {avg_lum:.3f}")

# ---------- 3. СТОЛБЧАТАЯ: средняя температура по спектральному классу ----------
classes = sorted(set(sclass))
class_avg_temp = [float(np.mean(temp[sclass == c])) for c in classes]
order = np.argsort(class_avg_temp)[::-1]
classes_sorted = [classes[i] for i in order]
class_avg_temp_sorted = [class_avg_temp[i] for i in order]

plt.figure(figsize=(10, 6))
bars = plt.bar(classes_sorted, class_avg_temp_sorted, color="steelblue")
plt.title("Средняя температура по спектральному классу")
plt.xlabel("Spectral Class")
plt.ylabel("Temperature (K)")
plt.xticks(rotation=45)
for bar, val in zip(bars, class_avg_temp_sorted):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"{val:.0f}", ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig("chart1_temp_by_class.png", dpi=120)
plt.close()

# ---------- 4. КОЛЬЦЕВАЯ: звёзды по цвету ----------
unique_colors = sorted(set(scolor))
color_counts = [int(np.sum(scolor == c)) for c in unique_colors]

plt.figure(figsize=(8, 8))
wedges, texts, autotexts = plt.pie(
    color_counts,
    labels=unique_colors,
    autopct="%1.1f%%",
    startangle=90,
    colors=plt.cm.tab20.colors
)
plt.title("Звёзды по цвету")
plt.gca().add_artist(plt.Circle((0, 0), 0.4, fc="white"))
plt.tight_layout()
plt.savefig("chart2_stars_by_color.png", dpi=120)
plt.close()

# ---------- 5. СТОЛБЧАТАЯ: средняя светимость по типу звезды ----------
types = sorted(set(stype))
type_avg_lum = [float(np.mean(lum[stype == t])) for t in types]
order2 = np.argsort(type_avg_lum)[::-1]
types_sorted = [types[i] for i in order2]
type_avg_lum_sorted = [type_avg_lum[i] for i in order2]

plt.figure(figsize=(10, 6))
bars = plt.bar([str(t) for t in types_sorted], type_avg_lum_sorted, color="darkorange")
plt.title("Средняя светимость по типу звезды")
plt.xlabel("Star type")
plt.ylabel("Luminosity (L/Lo)")
plt.yscale("log")
for bar, val in zip(bars, type_avg_lum_sorted):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
             f"{val:.2f}", ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig("chart3_lum_by_type.png", dpi=120)
plt.close()

# ---------- 6. ИНДИКАТОР ----------
plt.figure(figsize=(6, 3))
plt.text(0.5, 0.55, "Средняя температура звёзд", ha="center", fontsize=14)
plt.text(0.5, 0.30, f"{avg_temp:.0f} K", ha="center", fontsize=36, color="darkred")
plt.axis("off")
plt.tight_layout()
plt.savefig("chart4_indicator.png", dpi=120)
plt.close()

# ---------- 7. ВЫЧИСЛЯЕМОЕ ПОЛЕ Size index + ТАБЛИЦА ----------
size_index = rad * lum

with open("table_size_index.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Star color", "Spectral Class", "Star type", "Size index"])
    for i in range(N):
        writer.writerow([scolor[i], sclass[i], stype[i], round(size_index[i], 6)])

# ---------- 8. СБОРКА ДАШБОРДА ----------
from matplotlib.image import imread

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle("Лабораторная 12 — Дашборд: характеристики звёзд", fontsize=18)

axes[0, 0].imshow(imread("chart1_temp_by_class.png")); axes[0, 0].axis("off")
axes[0, 1].imshow(imread("chart2_stars_by_color.png")); axes[0, 1].axis("off")
axes[1, 0].imshow(imread("chart3_lum_by_type.png")); axes[1, 0].axis("off")
axes[1, 1].imshow(imread("chart4_indicator.png")); axes[1, 1].axis("off")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=120)
plt.close()

print("Готово. Дашборд собран: dashboard.png")
