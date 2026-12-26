from math import *
import numpy as np

# Globale Menge für bereits gewarnte Raumgruppen
warned_space_groups = set()

print('')
print('                   ########################          ')
print('                   #   WRITE TONTO INPUT  #          ')
print('                   ########################          ')
print('')
print('        --- A routine for writing TONTO Input File ---    ')
print('')

# 1. Koordinaten-File wird zeilenweise eingelesen
print('')
coord = input('name of xyz-File:')

file = open(str(coord))
tmp = []

for line in file:
    tmp.append(line.strip())

# 2. Eingabe aller erforderlichen Parameter
name = input('name of the calculation:')
print('')
prec = input('real_precision [4]:') or '4'
print('')
charge = input('charge [0]:') or '0'
print('')
mult = input('multiplicity [1]:') or '1'
print('')
basis = input('Basissatz [def2-TZVPP]:') or 'def2-TZVPP'
print('')
group = input('space group (z.B. P 1, P 21/c):')
print('')
print('!unit cell information:')
print('')
alpha = float(input('alpha:'))
beta = float(input('beta:'))
gamma = float(input('gamma:'))
a = float(input('a:'))
b = float(input('b:'))
c = float(input('c:'))
print('')
wave = input('wavelength [Mo: 0.71073]:') or '0.71073'
d_min = float(input('Gewünschte Auflösung (in Å): '))

# Funktionen für hkl-Generierung
def get_crystal_system(a, b, c, alpha, beta, gamma):
    """Bestimmt das Kristallsystem basierend auf den Gitterparametern."""
    if a == b == c and alpha == beta == gamma == 90:
        return "kubisch"
    elif a == b != c and alpha == beta == 90 and gamma == 90:
        return "tetragonal"
    elif a != b != c and alpha == beta == gamma == 90:
        return "orthorhombisch"
    elif a != b != c and alpha == gamma == 90 and beta != 90:
        return "monoklin"
    elif a != b != c and alpha != 90 and beta != 90 and gamma != 90:
        return "triklin"
    elif a == b != c and alpha == beta == 90 and gamma == 120:
        return "hexagonal"
    else:
        raise ValueError("Unbekanntes Kristallsystem basierend auf den eingegebenen Parametern.")

def get_space_group_info(space_group):
    """Bestimmt Laue-Gruppe und Kristallsystem für die Raumgruppe."""
    space_group_clean = space_group.replace(" ", "").lower()
    laue_mapping = {
        "p1": {"laue_group": "-1", "system": "triklin"},
        "p-1": {"laue_group": "-1", "system": "triklin"},
        "p2": {"laue_group": "2/m", "system": "monoklin"},
        "p21": {"laue_group": "2/m", "system": "monoklin"},
        "c2": {"laue_group": "2/m", "system": "monoklin"},
        "pm": {"laue_group": "2/m", "system": "monoklin"},
        "pc": {"laue_group": "2/m", "system": "monoklin"},
        "cm": {"laue_group": "2/m", "system": "monoklin"},
        "cc": {"laue_group": "2/m", "system": "monoklin"},
        "p2/m": {"laue_group": "2/m", "system": "monoklin"},
        "p21/m": {"laue_group": "2/m", "system": "monoklin"},
        "c2/m": {"laue_group": "2/m", "system": "monoklin"},
        "p2/c": {"laue_group": "2/m", "system": "monoklin"},
        "p21/c": {"laue_group": "2/m", "system": "monoklin"},
        "p21/n": {"laue_group": "2/m", "system": "monoklin"},
        "c2/c": {"laue_group": "2/m", "system": "monoklin"},
        "p222": {"laue_group": "mmm", "system": "orthorhombisch"},
        "p2221": {"laue_group": "mmm", "system": "orthorhombisch"},
        "p21212": {"laue_group": "mmm", "system": "orthorhombisch"},
        "p212121": {"laue_group": "mmm", "system": "orthorhombisch"},
        "c2221": {"laue_group": "mmm", "system": "orthorhombisch"},
        "c222": {"laue_group": "mmm", "system": "orthorhombisch"},
        "f222": {"laue_group": "mmm", "system": "orthorhombisch"},
        "i222": {"laue_group": "mmm", "system": "orthorhombisch"},
        "i212121": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pmmm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pnnn": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pccm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pban": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pmma": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pnna": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pmna": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pcca": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pbam": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pccn": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pbcm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pnnm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pmmn": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pbcn": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pbca": {"laue_group": "mmm", "system": "orthorhombisch"},
        "pnma": {"laue_group": "mmm", "system": "orthorhombisch"},
        "cmcm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "cmce": {"laue_group": "mmm", "system": "orthorhombisch"},
        "cmmm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "cccm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "cmma": {"laue_group": "mmm", "system": "orthorhombisch"},
        "ccca": {"laue_group": "mmm", "system": "orthorhombisch"},
        "fmmm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "fddd": {"laue_group": "mmm", "system": "orthorhombisch"},
        "immm": {"laue_group": "mmm", "system": "orthorhombisch"},
        "ibam": {"laue_group": "mmm", "system": "orthorhombisch"},
        "ibca": {"laue_group": "mmm", "system": "orthorhombisch"},
        "imma": {"laue_group": "mmm", "system": "orthorhombisch"},
        "p4": {"laue_group": "4/m", "system": "tetragonal"},
        "p41": {"laue_group": "4/m", "system": "tetragonal"},
        "p42": {"laue_group": "4/m", "system": "tetragonal"},
        "p43": {"laue_group": "4/m", "system": "tetragonal"},
        "i4": {"laue_group": "4/m", "system": "tetragonal"},
        "i41": {"laue_group": "4/m", "system": "tetragonal"},
        "p-4": {"laue_group": "4/m", "system": "tetragonal"},
        "i-4": {"laue_group": "4/m", "system": "tetragonal"},
        "p4/m": {"laue_group": "4/m", "system": "tetragonal"},
        "p42/m": {"laue_group": "4/m", "system": "tetragonal"},
        "p4/n": {"laue_group": "4/m", "system": "tetragonal"},
        "p42/n": {"laue_group": "4/m", "system": "tetragonal"},
        "i4/m": {"laue_group": "4/m", "system": "tetragonal"},
        "i41/a": {"laue_group": "4/m", "system": "tetragonal"},
        "p422": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4212": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4122": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p41212": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4222": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p42212": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4322": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p43212": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i422": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i4122": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4mm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4bm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p42cm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p42nm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4cc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4nc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/mmm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/mcc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/nbm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/nnc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/mbm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/mnc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/nmm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p4/ncc": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i4mm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i4cm": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i41md": {"laue_group": "4/mmm", "system": "tetragonal"},
        "i41cd": {"laue_group": "4/mmm", "system": "tetragonal"},
        "p3": {"laue_group": "-3", "system": "trigonal"},
        "p31": {"laue_group": "-3", "system": "trigonal"},
        "p32": {"laue_group": "-3", "system": "trigonal"},
        "r3": {"laue_group": "-3", "system": "trigonal"},
        "p-3": {"laue_group": "-3", "system": "trigonal"},
        "r-3": {"laue_group": "-3", "system": "trigonal"},
        "p3m1": {"laue_group": "-3m", "system": "trigonal"},
        "p31m": {"laue_group": "-3m", "system": "trigonal"},
        "p3c1": {"laue_group": "-3m", "system": "trigonal"},
        "p31c": {"laue_group": "-3m", "system": "trigonal"},
        "r3m": {"laue_group": "-3m", "system": "trigonal"},
        "r3c": {"laue_group": "-3m", "system": "trigonal"},
        "p6": {"laue_group": "6/m", "system": "hexagonal"},
        "p61": {"laue_group": "6/m", "system": "hexagonal"},
        "p65": {"laue_group": "6/m", "system": "hexagonal"},
        "p62": {"laue_group": "6/m", "system": "hexagonal"},
        "p64": {"laue_group": "6/m", "system": "hexagonal"},
        "p63": {"laue_group": "6/m", "system": "hexagonal"},
        "p-6": {"laue_group": "6/m", "system": "hexagonal"},
        "p6/m": {"laue_group": "6/m", "system": "hexagonal"},
        "p63/m": {"laue_group": "6/m", "system": "hexagonal"},
        "p622": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6122": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6522": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6222": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6422": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6322": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6mm": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6cc": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p63cm": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p63mc": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6/mmm": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p6/mcc": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p63/mcm": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p63/mmc": {"laue_group": "6/mmm", "system": "hexagonal"},
        "p23": {"laue_group": "m-3", "system": "kubisch"},
        "f23": {"laue_group": "m-3", "system": "kubisch"},
        "i23": {"laue_group": "m-3", "system": "kubisch"},
        "p213": {"laue_group": "m-3", "system": "kubisch"},
        "i213": {"laue_group": "m-3", "system": "kubisch"},
        "pm-3": {"laue_group": "m-3", "system": "kubisch"},
        "pn-3": {"laue_group": "m-3", "system": "kubisch"},
        "fm-3": {"laue_group": "m-3", "system": "kubisch"},
        "fd-3": {"laue_group": "m-3", "system": "kubisch"},
        "im-3": {"laue_group": "m-3", "system": "kubisch"},
        "pa-3": {"laue_group": "m-3", "system": "kubisch"},
        "ia-3": {"laue_group": "m-3", "system": "kubisch"},
        "p432": {"laue_group": "m-3m", "system": "kubisch"},
        "p4232": {"laue_group": "m-3m", "system": "kubisch"},
        "f432": {"laue_group": "m-3m", "system": "kubisch"},
        "f4132": {"laue_group": "m-3m", "system": "kubisch"},
        "i432": {"laue_group": "m-3m", "system": "kubisch"},
        "p4332": {"laue_group": "m-3m", "system": "kubisch"},
        "p4132": {"laue_group": "m-3m", "system": "kubisch"},
        "i4132": {"laue_group": "m-3m", "system": "kubisch"},
        "pm-3m": {"laue_group": "m-3m", "system": "kubisch"},
        "pn-3n": {"laue_group": "m-3m", "system": "kubisch"},
        "pm-3n": {"laue_group": "m-3m", "system": "kubisch"},
        "pn-3m": {"laue_group": "m-3m", "system": "kubisch"},
        "fm-3m": {"laue_group": "m-3m", "system": "kubisch"},
        "fm-3c": {"laue_group": "m-3m", "system": "kubisch"},
        "fd-3m": {"laue_group": "m-3m", "system": "kubisch"},
        "fd-3c": {"laue_group": "m-3m", "system": "kubisch"},
        "im-3m": {"laue_group": "m-3m", "system": "kubisch"},
        "ia-3d": {"laue_group": "m-3m", "system": "kubisch"}
    }
    
    if space_group_clean in laue_mapping:
        return laue_mapping[space_group_clean]["laue_group"], laue_mapping[space_group_clean]["system"]
    else:
        if space_group not in warned_space_groups:
            print(f"Warnung: Raumgruppe {space_group} nicht explizit unterstützt. Verwende P 1 Regeln für hkl-Generierung.")
            warned_space_groups.add(space_group)
        return "-1", "triklin"

def is_unique(h, k, l, laue_group):
    """Prüft, ob der Reflex (hkl) unique ist basierend auf der Laue-Gruppe."""
    if laue_group == "-1":  # Triklin
        if h < 0 or (h == 0 and (k < 0 or (k == 0 and l < 0))):
            return False
        return True
    elif laue_group == "2/m":  # Monoklin
        if l < 0 or (l == 0 and k < 0):
            return False
        return True
    elif laue_group == "mmm":  # Orthorhombisch
        return h >= 0 and k >= 0 and l >= 0
    elif laue_group == "4/m":  # Tetragonal
        if h < 0 or (h == 0 and k < 0):
            return False
        return True
    elif laue_group == "4/mmm":  # Tetragonal
        return h >= k >= 0
    elif laue_group == "-3":  # Trigonal
        if h < 0 or (h == 0 and k < 0):
            return False
        return True
    elif laue_group == "-3m":  # Trigonal
        return h >= k >= 0
    elif laue_group == "6/m":  # Hexagonal
        if h < 0 or (h == 0 and k < 0):
            return False
        return True
    elif laue_group == "6/mmm":  # Hexagonal
        return h >= k >= 0
    elif laue_group == "m-3":  # Kubisch
        h_abs, k_abs, l_abs = abs(h), abs(k), abs(l)
        sorted_indices = sorted([h_abs, k_abs, l_abs], reverse=True)
        return h_abs == sorted_indices[0] and k_abs == sorted_indices[1] and l_abs == sorted_indices[2]
    elif laue_group == "m-3m":  # Kubisch
        return h >= k >= l >= 0
    else:
        return True

def calculate_cell_volume(a, b, c, alpha, beta, gamma):
    """Berechnet das Volumen der Einheitszelle."""
    alpha_rad = np.deg2rad(alpha)
    beta_rad = np.deg2rad(beta)
    gamma_rad = np.deg2rad(gamma)
    return a * b * c * np.sqrt(1 - np.cos(alpha_rad)**2 - np.cos(beta_rad)**2 - np.cos(gamma_rad)**2 +
                                2 * np.cos(alpha_rad) * np.cos(beta_rad) * np.cos(gamma_rad))

def calculate_d_hkl(h, k, l, lattice_params):
    """Berechnet die Auflösung d für einen Reflex (hkl) mit der allgemeinen Formel."""
    a, b, c, alpha, beta, gamma = lattice_params
    alpha_rad = np.deg2rad(alpha)
    beta_rad = np.deg2rad(beta)
    gamma_rad = np.deg2rad(gamma)

    V = calculate_cell_volume(a, b, c, alpha, beta, gamma)

    term1 = h**2 * b**2 * c**2 * np.sin(alpha_rad)**2
    term2 = k**2 * a**2 * c**2 * np.sin(beta_rad)**2
    term3 = l**2 * a**2 * b**2 * np.sin(gamma_rad)**2
    term4 = 2 * h * k * a * b * c**2 * (np.cos(alpha_rad) * np.cos(beta_rad) - np.cos(gamma_rad))
    term5 = 2 * h * l * a * b**2 * c * (np.cos(alpha_rad) * np.cos(gamma_rad) - np.cos(beta_rad))
    term6 = 2 * k * l * a**2 * b * c * (np.cos(beta_rad) * np.cos(gamma_rad) - np.cos(alpha_rad))

    one_over_d_squared = (term1 + term2 + term3 + term4 + term5 + term6) / V**2

    if one_over_d_squared <= 0:
        return float('inf')

    return 1 / np.sqrt(one_over_d_squared)

def generate_hkl_list(lattice_params, d_min, space_group):
    """Generiert die Liste der erlaubten hkl-Indizes."""
    a, b, c, _, _, _ = lattice_params
    max_hkl = int(np.ceil(max(a, b, c) / d_min)) + 1
    hkl_list = []
    laue_group, _ = get_space_group_info(space_group)

    for h in range(-max_hkl, max_hkl + 1):
        for k in range(-max_hkl, max_hkl + 1):
            for l in range(-max_hkl, max_hkl + 1):
                if h == 0 and k == 0 and l == 0:
                    continue
                try:
                    d = calculate_d_hkl(h, k, l, lattice_params)
                    if d >= d_min and is_unique(h, k, l, laue_group):
                        hkl_list.append((h, k, l))
                except (ValueError, ZeroDivisionError):
                    continue

    return hkl_list

# 3. Erzeugung des Tonto_Input_Files
f = open("stdin", "w")

f.write('{')
f.write('\n')
f.write('\n   name=       ' + str(name))
f.write('\n')
f.write('\n   output_style_options= {')
f.write('\n      real_precision= ' + str(prec))
f.write('\n   }')
f.write('\n')
f.write('\n basis_name= ' + str(basis))
f.write('\n')
f.write('\n')
f.write('\n   charge=  ' + str(charge))
f.write('\n   multiplicity=  ' + str(mult))
f.write('\n')
f.write('\n')
f.write('\n   atoms= {')
f.write('\n')
f.write('\n   keys= { label= { units= angstrom } pos= }')
f.write('\n')
f.write('\n   data= {')

for u in range(2, len(tmp)):
    f.write('\n' + str(tmp[u]))

f.write('\n      }')
f.write('\n')
f.write('\n   }')
f.write('\n')
f.write('\n   becke_grid = {')
f.write('\n      set_defaults')
f.write('\n      accuracy= high')
f.write('\n   }')
f.write('\n')
f.write('\n   scfdata= {')
f.write('\n')
f.write('\n      initial_density= promolecule')
f.write('\n      kind=            rks')
f.write('\n')
f.write('\n      dft_exchange_functional= b3lypgx')
f.write('\n      dft_correlation_functional= b3lypgc')
f.write('\n      direct=          on')
f.write('\n      convergence= 0.000001')
f.write('\n      diis= { convergence_tolerance= 0.000001 }')
f.write('\n')
f.write('\n      output= NO')
f.write('\n      output_results= YES')
f.write('\n   }')
f.write('\n')
f.write('\n   scf')
f.write('\n   make_scf_density_matrix')
f.write('\n!  delete_scf_archives')
f.write('\n   crystal= {')
f.write('\n')
f.write('\n     spacegroup= { HM_symbol=   "' + str(group) + '" }')
f.write('\n')
f.write('\n     unit_cell= {')
f.write('\n     angles=      ' + str(alpha) + ' ' + str(beta) + ' ' + str(gamma) + '      Degree')
f.write('\n     dimensions=  ' + str(a) + ' ' + str(b) + ' ' + str(c) + '     angstrom')
f.write('\n    }')
f.write('\n')
f.write('\n     xray_data= {')
f.write('\n')
f.write('\n       wavelength= ' + str(wave))
f.write('\n       thermal_smearing_model= stewart')
f.write('\n       partition_model= gaussian')
f.write('\n       optimise_extinction= false')
f.write('\n')
f.write('\n       reflection_data=  {')
f.write('\n')
f.write('\n       keys= { h= k= l= }')
f.write('\n')
f.write('\n       data= {')

# hkl-Liste generieren
lattice_params = [a, b, c, alpha, beta, gamma]
crystal_system = get_crystal_system(a, b, c, alpha, beta, gamma)
hkl_list = generate_hkl_list(lattice_params, d_min, group)

# Schreibe hkl-Liste in die Datei
for h, k, l in hkl_list:
    f.write(f'\n         {h:4d} {k:4d} {l:4d}')

f.write('\n         }')
f.write('\n       }')
f.write('\n')
f.write('\n       show_refinement_output= NO')
f.write('\n')
f.write('\n     }')
f.write('\n   }')
f.write('\n')
f.write('\n   atoms= {')
f.write('\n')
f.write('\n      keys= {')
f.write('\n         { thermal_axis_system= crystal  units= angstrom^2 }')
f.write('\n         thermal_tensor=')
f.write('\n      }')
f.write('\n')
f.write('\n      altered_data= {')

for g in range(0, int(tmp[0])):
    i = int(g) + 1
    f.write('\n' + ' ' + str(i) + '  ' + '0.00313' + '  ' + '0.00313' + '  ' + '0.00313' + '  ' + '0.0' + '  ' + '0.00139' + '  ' + '0.0')

f.write('\n      }')
f.write('\n   }')
f.write('\n')
f.write('\n   read_archive molecular_orbitals restricted')
f.write('\n   make_scf_density_matrix')
f.write('\n')
f.write('\n   put')
f.write('\n   put_structure_factors')
f.write('\n   put_cif')
f.write('\n')
f.write('\n   delete_scf_archives')
f.write('\n')
f.write('\n}')

f.close()

# 4. Ausgabe des Programms
print('')
print('writing stdin file')
print(f"Generierte {len(hkl_list)} Reflexe.")
