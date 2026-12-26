import numpy as np
import os
from numba import njit, prange

print("OMP threads:", os.environ.get("OMP_NUM_THREADS"))

# =========================================================
# SETTINGS (UNCHANGED PHYSICS)
# =========================================================
n_reflections = 8374

flist_file = "Flist.txt"
exp_file   = "exp.hkl"

learning_rate = 1e-2
n_iterations  = 100000

lambda_reg = 0.00

eps_R   = 1e-8
eps_N   = 1e-3
conv_window = 20

eps = 1e-12

output_hkl     = "r1_maxent.hkl"
output_weights = "r1_weights.dat"


# =========================================================
# IO
# =========================================================
def read_hkl(filename):
    hkl = []
    I   = []
    with open(filename) as f:
        for line in f:
            if not line.strip():
                continue
            h, k, l, intensity = line.split()[:4]
            hkl.append((int(h), int(k), int(l)))
            I.append(float(intensity))
    return np.array(hkl), np.array(I)


# =========================================================
# SCALE FACTOR (UNCHANGED)
# =========================================================
def scale_factor(I_exp, I_calc):
    denom = np.sum(I_calc**2)
    if denom < eps:
        return 1.0
    return np.sum(I_exp * I_calc) / denom


# =========================================================
# R1 (UNCHANGED)
# =========================================================
def r1(F_exp, F_calc):
    return np.sum(np.abs(F_calc - F_exp)) / np.sum(np.abs(F_exp))


# =========================================================
# NUMBA ONLY WHERE IT MATTERS
# =========================================================
@njit(parallel=True, fastmath=True)
def compute_gradient(
    frames_x,
    frames_z,
    mean_x,
    mean_z,
    F_calc,
    sign,
    norm
):
    n_frames = frames_x.shape[0]
    n_hkl    = frames_x.shape[1]

    grad = np.zeros(n_frames)

    for t in prange(n_frames):
        acc = 0.0
        for i in range(n_hkl):

            num = mean_x[i] * frames_x[t, i] + mean_z[i] * frames_z[t, i]

            acc += sign[i] * (num / F_calc[i])

        grad[t] = acc / norm

    return grad


# =========================================================
# LOAD EXPERIMENT
# =========================================================
hkl_exp, I_exp = read_hkl(exp_file)
I_exp = np.clip(np.nan_to_num(I_exp), 0.0, None)
F_exp = np.sqrt(I_exp)


# =========================================================
# LOAD FRAMES
# =========================================================
frames_x = []
frames_z = []
hkl_ref = None

with open(flist_file) as f:
    while True:
        line = f.readline()
        if not line:
            break

        if "STEP" in line:
            x = np.zeros(n_reflections)
            z = np.zeros(n_reflections)
            current_hkl = []

            for i in range(n_reflections):
                parts = f.readline().split()
                h, k, l = map(int, parts[:3])
                x[i] = float(parts[3])
                z[i] = float(parts[4])

                if hkl_ref is None:
                    current_hkl.append((h, k, l))

            if hkl_ref is None:
                hkl_ref = np.array(current_hkl)

            frames_x.append(x)
            frames_z.append(z)


frames_x = np.ascontiguousarray(np.array(frames_x))
frames_z = np.ascontiguousarray(np.array(frames_z))

n_frames = frames_x.shape[0]

print("Frames loaded:", n_frames)


# =========================================================
# HKL CHECK
# =========================================================
if not np.all(hkl_ref == hkl_exp):
    if np.all(hkl_ref == hkl_exp[::-1]):
        print("HKL inverted -> corrected")
        hkl_exp = hkl_exp[::-1]
        I_exp   = I_exp[::-1]
        F_exp   = np.sqrt(I_exp)
    else:
        raise ValueError("HKL mismatch")


# =========================================================
# BLAS OPTIMISATION STEP 
# =========================================================
# transpose ONCE → avoids huge broadcasting cost
frames_x_T = frames_x.T.copy()
frames_z_T = frames_z.T.copy()


# =========================================================
# INITIAL WEIGHTS
# =========================================================
weights = np.ones(n_frames) / n_frames

R_history = []
N_history = []

print("\nStarting Entropic Mirror Descent MaxEnt...\n")


# =========================================================
# OPTIMISATION LOOP
# =========================================================
for it in range(n_iterations):

    # -----------------------------------------------------
    # BLAS replacement of heavy broadcast sum
    # -----------------------------------------------------
    mean_x = frames_x_T @ weights
    mean_z = frames_z_T @ weights

    # -----------------------------------------------------
    # physics unchanged
    # -----------------------------------------------------
    F_calc = np.sqrt(mean_x**2 + mean_z**2)
    F_calc = np.maximum(F_calc, eps)

    I_calc = F_calc**2

    k = scale_factor(I_exp, I_calc)
    F_calc_scaled = np.sqrt(k) * F_calc

    R = r1(F_exp, F_calc_scaled)

    sign = np.sign(F_calc_scaled - F_exp)

    norm = np.sum(np.abs(F_exp))

    # -----------------------------------------------------
    # gradient (Numba still used here)
    # -----------------------------------------------------
    grad_R = compute_gradient(
        frames_x,
        frames_z,
        mean_x,
        mean_z,
        F_calc,
        sign,
        norm
    )

    # -----------------------------------------------------
    # entropy gradient (unchanged)
    # -----------------------------------------------------
    weights_safe = np.clip(weights, eps, None)
    grad_S = -(1.0 + np.log(weights_safe))

    grad = grad_R - lambda_reg * grad_S

    # -----------------------------------------------------
    # mirror descent update (unchanged)
    # -----------------------------------------------------
    weights *= np.exp(-learning_rate * grad)

    weights = np.clip(weights, eps, None)
    weights /= np.sum(weights)

    neff = 1.0 / np.sum(weights**2)

    R_history.append(R)
    N_history.append(neff)

    # -----------------------------------------------------
    # convergence
    # -----------------------------------------------------
    if len(R_history) > conv_window:
        dR = abs(R_history[-1] - R_history[-2])
        dN = abs(N_history[-1] - N_history[-2])

        if dR < eps_R and dN < eps_N:
            print("\n>>> CONVERGED <<<")
            print("Iteration:", it+1)
            break

    if (it + 1) % 10 == 0 or it == 0:
        print(f"Iter {it+1:5d} | R1 = {R:.6f} | Neff = {neff:.1f}")


# =========================================================
# FINAL (UNCHANGED)
# =========================================================
mean_x = frames_x_T @ weights
mean_z = frames_z_T @ weights

F_final = np.sqrt(mean_x**2 + mean_z**2)
I_final = F_final**2

k = scale_factor(I_exp, I_final)
I_final *= k
F_final = np.sqrt(I_final)

R_final = r1(F_exp, F_final)

print("\n====================================")
print("FINAL RESULTS")
print("====================================")
print("Final R1  :", R_final)
print("Final Neff:", 1.0 / np.sum(weights**2))
print("====================================")


# =========================================================
# SAVE
# =========================================================
np.savetxt(output_weights, weights)

with open(output_hkl, "w") as out:
    for i in range(n_reflections):
        h, k_, l = hkl_ref[i]
        I = I_final[i]
        sigma = 0.01 * I
        out.write(f"{h:4d} {k_:3d} {l:3d} {I:12.6f} {sigma:12.6f}\n")

print("\nDone: Entropic Mirror Descent MaxEnt finished")
