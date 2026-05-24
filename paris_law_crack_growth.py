import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# Fatigue Crack Growth Analysis using Paris Law
# Central crack plate under cyclic tensile loading
# ============================================================

# -----------------------------
# Material properties
# -----------------------------
E = 73_000          # MPa
nu = 0.33
KIC = 30.0         # MPa*sqrt(m)

# Paris Law parameters
C = 3e-11          # m/cycle / (MPa*sqrt(m))^m
m = 3.0

# -----------------------------
# Geometry
# -----------------------------
W = 0.100          # plate width [m]
H = 0.200          # plate height [m]
t = 0.002          # thickness [m]

a0 = 0.002         # initial half crack length [m]

# -----------------------------
# Loading
# -----------------------------
sigma_max = 100.0  # MPa
R = 0.1
sigma_min = R * sigma_max
delta_sigma = sigma_max - sigma_min

# -----------------------------
# Functions
# -----------------------------
def geometry_factor(a, W):
    """
    Geometry correction factor for a center-cracked finite-width plate.
    Y = sqrt(sec(pi*a/W))
    """
    return np.sqrt(1 / np.cos(np.pi * a / W))


def stress_intensity_factor(a, sigma, W):
    """
    K = Y * sigma * sqrt(pi*a)
    """
    Y = geometry_factor(a, W)
    return Y * sigma * np.sqrt(np.pi * a)


def delta_K(a):
    """
    Delta K = Kmax - Kmin
    """
    return stress_intensity_factor(a, delta_sigma, W)


def paris_law_da_dN(a):
    """
    Paris Law:
    da/dN = C*(Delta K)^m
    """
    return C * delta_K(a) ** m


# -----------------------------
# Critical crack size
# -----------------------------
a_values = np.linspace(a0, 0.049, 10000)

Kmax_values = np.array([
    stress_intensity_factor(a, sigma_max, W) for a in a_values
])

critical_index = np.where(Kmax_values >= KIC)[0][0]
a_critical = a_values[critical_index]

print("========== INPUT DATA ==========")
print(f"Plate width W: {W*1000:.1f} mm")
print(f"Plate height H: {H*1000:.1f} mm")
print(f"Thickness t: {t*1000:.1f} mm")
print(f"Initial crack half-length a0: {a0*1000:.2f} mm")
print(f"Initial total crack length 2a0: {2*a0*1000:.2f} mm")
print()
print(f"Sigma max: {sigma_max:.1f} MPa")
print(f"Sigma min: {sigma_min:.1f} MPa")
print(f"Delta sigma: {delta_sigma:.1f} MPa")
print(f"Load ratio R: {R:.2f}")
print()
print(f"KIC: {KIC:.1f} MPa√m")
print(f"Paris C: {C:.2e}")
print(f"Paris m: {m:.1f}")
print()

print("========== INITIAL CRACK DATA ==========")
print(f"Y(a0): {geometry_factor(a0, W):.4f}")
print(f"Kmax(a0): {stress_intensity_factor(a0, sigma_max, W):.3f} MPa√m")
print(f"Kmin(a0): {stress_intensity_factor(a0, sigma_min, W):.3f} MPa√m")
print(f"Delta K(a0): {delta_K(a0):.3f} MPa√m")
print(f"da/dN at a0: {paris_law_da_dN(a0):.3e} m/cycle")
print()

print("========== CRITICAL CONDITION ==========")
print(f"Critical crack half-length ac: {a_critical*1000:.2f} mm")
print(f"Critical total crack length 2ac: {2*a_critical*1000:.2f} mm")
print(f"Kmax(ac): {stress_intensity_factor(a_critical, sigma_max, W):.3f} MPa√m")
print()

# -----------------------------
# Crack growth integration
# -----------------------------
a = a0
N = 0.0

da = 1e-6  # crack increment [m] = 0.001 mm

N_list = []
a_list = []
Kmax_list = []
Kmin_list = []
dK_list = []
dadN_list = []
Y_list = []

while a < a_critical:
    dK = delta_K(a)
    dadN = paris_law_da_dN(a)

    dN = da / dadN

    N += dN
    a += da

    N_list.append(N)
    a_list.append(a)
    Kmax_list.append(stress_intensity_factor(a, sigma_max, W))
    Kmin_list.append(stress_intensity_factor(a, sigma_min, W))
    dK_list.append(dK)
    dadN_list.append(dadN)
    Y_list.append(geometry_factor(a, W))

print("========== LIFE ESTIMATION ==========")
print(f"Estimated fatigue life: {N:.0f} cycles")
print(f"Estimated fatigue life: {N/1000:.1f} thousand cycles")
print()

# -----------------------------
# Convert to arrays
# -----------------------------
N_array = np.array(N_list)
a_array = np.array(a_list)
Kmax_array = np.array(Kmax_list)
Kmin_array = np.array(Kmin_list)
dK_array = np.array(dK_list)
dadN_array = np.array(dadN_list)
Y_array = np.array(Y_list)

# -----------------------------
# Plots
# -----------------------------

# Crack length vs cycles
plt.figure(figsize=(8, 5))
plt.plot(N_array, a_array * 1000)
plt.xlabel("Number of cycles, N")
plt.ylabel("Crack half-length, a [mm]")
plt.title("Fatigue Crack Growth - Paris Law")
plt.grid(True)
plt.tight_layout()
plt.show()

# Total crack length vs cycles
plt.figure(figsize=(8, 5))
plt.plot(N_array, 2 * a_array * 1000)
plt.xlabel("Number of cycles, N")
plt.ylabel("Total crack length, 2a [mm]")
plt.title("Total Crack Length Growth")
plt.grid(True)
plt.tight_layout()
plt.show()

# Delta K vs crack length
plt.figure(figsize=(8, 5))
plt.plot(a_array * 1000, dK_array)
plt.xlabel("Crack half-length, a [mm]")
plt.ylabel("Delta K [MPa√m]")
plt.title("Stress Intensity Factor Range vs Crack Length")
plt.grid(True)
plt.tight_layout()
plt.show()

# Paris curve
plt.figure(figsize=(8, 5))
plt.loglog(dK_array, dadN_array)
plt.xlabel("Delta K [MPa√m]")
plt.ylabel("da/dN [m/cycle]")
plt.title("Paris Law Curve")
plt.grid(True, which="both")
plt.tight_layout()
plt.show()

# Kmax and Kmin vs crack length
plt.figure(figsize=(8, 5))
plt.plot(a_array * 1000, Kmax_array, label="Kmax")
plt.plot(a_array * 1000, Kmin_array, label="Kmin")
plt.axhline(KIC, linestyle="--", label="KIC")
plt.xlabel("Crack half-length, a [mm]")
plt.ylabel("K [MPa√m]")
plt.title("Stress Intensity Factor vs Crack Length")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()