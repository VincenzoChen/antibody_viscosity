# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


# %%
def func(x, a, b, c):
    return a * np.exp((b * x) / (1 - c * b * x))


# %%
paper_calculated_vs = np.array([3.4, 24.4, 31.7], dtype=np.float64)
concentration = np.array([150, 200, 250], dtype=np.float64)
paper_error = np.array([0.2, 6.5, 14.3], dtype=np.float64)
calculated_vs = np.array([10.1, 19.0, 37.3], dtype=np.float64)
error = np.array([3.1, 6.2, 12.3], dtype=np.float64)

# %%
xdata = np.array([13, 56, 103, 149, 204, 240], dtype=np.float64)
ydata = np.array([1.9, 1.7, 3.4, 12.6, 37.1, 74.2], dtype=np.float64)

popt, pcov = curve_fit(
    func, xdata, ydata, method="trf", bounds=([0, 0, 0], [100, 100, 100])
)
# %%
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=40, label="Experimental data", zorder=3)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=2
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentration,
    paper_calculated_vs,
    paper_error,
    fmt="o",
    c="#dd8452",
    markersize=6,
    label="Paper simulation",
    zorder=4,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=6,
    label="Our simulation",
    zorder=5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)

plt.annotate(
    f"3.4 ± 0.2",  # The text to display
    (150, 3.4),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -10),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"24.4 ± 6.5",  # The text to display
    (200, 24.4),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"31.7 ± 14.3",  # The text to display
    (250, 31.7),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, 0),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"10.1 ± 3.1",  # The text to display
    (150, 10.1),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"19.0 ± 6.2",  # The text to display
    (200, 19.0),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"37.3 ± 12.3",  # The text to display
    (250, 37.3),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, 5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/NaCl_viscosity.png",
    dpi=600,
)
# %%
paper_calculated_vs = np.array([4.8, 10.5, 17.2], dtype=np.float64)
concentration = np.array([150, 200, 250], dtype=np.float64)
paper_error = np.array([0.6, 1.7, 2.6], dtype=np.float64)
calculated_vs = np.array([4.3, 7.6, 15.4], dtype=np.float64)
error = np.array([1.0, 2.6, 3.7], dtype=np.float64)

# %%
xdata = np.array([9, 48, 98, 152, 196, 245], dtype=np.float64)
ydata = np.array([1.2, 1.3, 2.6, 7.9, 11.9, 26.7], dtype=np.float64)

popt, pcov = curve_fit(
    func, xdata, ydata, method="trf", bounds=([0, 0, 0], [10, 10, 10])
)
# %%
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=40, label="Experimental data", zorder=3)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=2
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentration,
    paper_calculated_vs,
    paper_error,
    fmt="o",
    c="#dd8452",
    markersize=6,
    label="Paper simulation",
    zorder=4,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=6,
    label="Our simulation",
    zorder=5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)
plt.annotate(
    f"4.8 ± 0.6",  # The text to display
    (150, 4.8),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, 0),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"10.5 ± 1.7",  # The text to display
    (200, 10.5),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"17.2 ± 2.6",  # The text to display
    (250, 17.2),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#dd8452",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"4.3 ± 1.0",  # The text to display
    (150, 4.3),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -10),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"7.6 ± 2.6",  # The text to display
    (200, 7.6),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -10),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)
plt.annotate(
    f"15.4 ± 3.7",  # The text to display
    (250, 15.4),
    textcoords="offset points",  # Position the text relative to the point
    xytext=(-10, -5),  # Distance from the point (horizontal, vertical)
    ha="right",  # Horizontal alignment (center, left, right)
    color="#55a868",
    fontsize=11,
    fontweight="bold",
)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/ArgCl_viscosity.png",
    dpi=600,
)

# %%
# plot viscosity with three replica
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=35, label="Experimental data", zorder=2)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=1
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

calculated_vs_three_points = []
standard_error = []
concentrations = []
for item in concentration:
    file_path = f"/home/chenzhao/data/huang_lab/others/for_others/antibody/martini/NaCl/{int(item)}mM/three_points.txt"
    with open(file_path, "r") as f:
        for line in f.readlines():
            calculated_vs_three_points.append(line.split(",")[0])
            standard_error.append(line.split(",")[1])
            concentrations.append(item)

calculated_vs_three_points = np.array(calculated_vs_three_points, dtype=np.float64)
standard_error = np.array(standard_error, dtype=np.float64)
concentrations = np.array(concentrations, dtype=np.float64)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentrations,
    calculated_vs_three_points,
    standard_error,
    fmt="o",
    c="#dd8452",
    markersize=5,
    label="Three Replicas",
    zorder=3,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=5,
    label="Five Replicas",
    zorder=4,
    alpha=0.5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/NaCl_viscosity_three_replicas.png",
    dpi=600,
)
# %%
# plot viscosity with three replica
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=35, label="Experimental data", zorder=2)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=1
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

calculated_vs_three_points = []
standard_error = []
concentrations = []
for item in concentration:
    file_path = f"/home/chenzhao/data/huang_lab/others/for_others/antibody/martini/ArgCl/{int(item)}mM/three_points.txt"
    with open(file_path, "r") as f:
        for line in f.readlines():
            calculated_vs_three_points.append(line.split(",")[0])
            standard_error.append(line.split(",")[1])
            concentrations.append(item)

calculated_vs_three_points = np.array(calculated_vs_three_points, dtype=np.float64)
standard_error = np.array(standard_error, dtype=np.float64)
concentrations = np.array(concentrations, dtype=np.float64)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentrations,
    calculated_vs_three_points,
    standard_error,
    fmt="o",
    c="#dd8452",
    markersize=5,
    label="Three Replicas",
    zorder=3,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=5,
    label="Five Replicas",
    zorder=4,
    alpha=0.5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/ArgCl_viscosity_three_replicas.png",
    dpi=600,
)
# %%
# plot viscosity with four replica
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=35, label="Experimental data", zorder=2)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=1
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

calculated_vs_three_points = []
standard_error = []
concentrations = []
for item in concentration:
    file_path = f"/home/chenzhao/data/huang_lab/others/for_others/antibody/martini/NaCl/{int(item)}mM/four_points.txt"
    with open(file_path, "r") as f:
        for line in f.readlines():
            calculated_vs_three_points.append(line.split(",")[0])
            standard_error.append(line.split(",")[1])
            concentrations.append(item)

calculated_vs_three_points = np.array(calculated_vs_three_points, dtype=np.float64)
standard_error = np.array(standard_error, dtype=np.float64)
concentrations = np.array(concentrations, dtype=np.float64)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentrations,
    calculated_vs_three_points,
    standard_error,
    fmt="o",
    c="#dd8452",
    markersize=5,
    label="Four Replicas",
    zorder=3,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=5,
    label="Five Replicas",
    zorder=4,
    alpha=0.5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/NaCl_viscosity_four_replicas.png",
    dpi=600,
)
# %%
# plot viscosity with four replica
new_xdata = np.linspace(0, 250, 100)
new_xdata_1 = np.linspace(0, 250, 100) * 1.1
new_xdata_2 = np.linspace(0, 250, 100) * 0.9
fig, ax = plt.subplots(figsize=(6, 8))
plt.scatter(xdata, ydata, c="#4c72b0", s=35, label="Experimental data", zorder=2)
plt.plot(
    new_xdata, func(new_xdata, *popt), c="#4c72b0", label="Ross-Minton fit", zorder=1
)
plt.plot(new_xdata, func(new_xdata_1, *popt), alpha=0, color="#4c72b0", linewidth=0.1)
plt.plot(new_xdata, func(new_xdata_2, *popt), alpha=0, color="#4c72b0")
plt.fill_between(
    new_xdata,
    func(new_xdata_1, *popt),
    func(new_xdata_2, *popt),
    alpha=0.15,
    color="#4c72b0",
    zorder=1,
)

calculated_vs_three_points = []
standard_error = []
concentrations = []
for item in concentration:
    file_path = f"/home/chenzhao/data/huang_lab/others/for_others/antibody/martini/ArgCl/{int(item)}mM/four_points.txt"
    with open(file_path, "r") as f:
        for line in f.readlines():
            calculated_vs_three_points.append(line.split(",")[0])
            standard_error.append(line.split(",")[1])
            concentrations.append(item)

calculated_vs_three_points = np.array(calculated_vs_three_points, dtype=np.float64)
standard_error = np.array(standard_error, dtype=np.float64)
concentrations = np.array(concentrations, dtype=np.float64)

# plt.scatter(concentration, paper_calculated_vs, c="#dd8452",s=20)
# plt.scatter(concentration, calculated_vs, c="#55a868",s=20)
plt.errorbar(
    concentrations,
    calculated_vs_three_points,
    standard_error,
    fmt="o",
    c="#dd8452",
    markersize=5,
    label="Four Replicas",
    zorder=3,
)
plt.errorbar(
    concentration,
    calculated_vs,
    error,
    fmt="o",
    c="#55a868",
    markersize=5,
    label="Five Replicas",
    zorder=4,
    alpha=0.5,
)
plt.xlabel(r"c / mg$\cdot$ml$^{-1}$", fontsize=20)
plt.ylabel(r"$\eta$ / mPa$\cdot$s", fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.legend()
handles, labels = ax.get_legend_handles_labels()
order = [1, 0, 2, 3]
ax.legend(
    [handles[i] for i in order],
    [labels[i] for i in order],
    fontsize=15,
    markerscale=1.5,
)

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(
    "/home/chenzhao/data/huang_lab/others/for_others/antibody/ArgCl_viscosity_four_replicas.png",
    dpi=600,
)
