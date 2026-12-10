import math

# Les valeurs de n présentes dans le tableau
tailles = [2, 16, 64, 256, 1024]

# Calcul de l'exposant de Strassen : log2(7) ≈ 2.80735
exposant_strassen = math.log2(7)
print(f"Exposant de Strassen (log2(7)) = {exposant_strassen:.5f}\n")

# En-tête du tableau
print(f"{'n':<6} | {'Scolaire (n³)':<15} | {'Strassen (n^2.807)':<18} | {'Économie'}")
print("-" * 58)

for n in tailles:
    # Méthode classique : n³
    ops_scolaire = n ** 3
    
    # Méthode de Strassen : n^(log2(7))
    # On utilise round() pour éviter les micro-imprécisions des nombres flottants
    ops_strassen = round(n ** exposant_strassen)
    
    # Pourcentage d'opérations économisées
    economie = (1 - ops_strassen / ops_scolaire) * 100
    
    print(f"{n:<6} | {ops_scolaire:<15,} | {ops_strassen:<18,} | -{economie:.1f}%")