import matplotlib.pyplot as plt
import numpy as np

# Your DFT Results
molecules = ['Naphthalene', 'Anthracene', 'Carbazole', 'Pyrene']
homo = [-5.600, -5.224, -2.829, -4.590]
lumo = [-4.114, -1.780, -1.459, -3.744]
gap =  [1.485,   3.445,  1.370,  0.845]

# Graph 1 - HOMO LUMO Gap Comparison
plt.figure(figsize=(10, 6))
bars = plt.bar(molecules, gap, color=['blue', 'green', 'red', 'purple'])
plt.title('HOMO-LUMO Gap Comparison of OLED Molecules')
plt.xlabel('Molecule')
plt.ylabel('Band Gap (eV)')
plt.ylim(0, 4.5)

# Add values on top of bars
for bar, val in zip(bars, gap):
    plt.text(bar.get_x() + bar.get_width()/2, 
             bar.get_height() + 0.05,
             f'{val:.3f} eV', 
             ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('results/homo_lumo_gap.png')
plt.show()
print("Graph 1 saved!")

# Graph 2 - Energy Level Diagram
plt.figure(figsize=(10, 8))
x = range(len(molecules))

for i, mol in enumerate(molecules):
    # HOMO level
    plt.hlines(homo[i], i-0.3, i+0.3, 
               colors='blue', linewidth=3)
    plt.text(i+0.35, homo[i], 
             f'HOMO\n{homo[i]:.2f}eV', 
             fontsize=8, color='blue')
    
    # LUMO level
    plt.hlines(lumo[i], i-0.3, i+0.3, 
               colors='red', linewidth=3)
    plt.text(i+0.35, lumo[i], 
             f'LUMO\n{lumo[i]:.2f}eV', 
             fontsize=8, color='red')
    
    # Gap arrow
    plt.annotate('', 
                xy=(i, lumo[i]), 
                xytext=(i, homo[i]),
                arrowprops=dict(arrowstyle='<->', color='green'))

plt.xticks(range(len(molecules)), molecules)
plt.ylabel('Energy (eV)')
plt.title('HOMO and LUMO Energy Levels of OLED Molecules')
plt.axhline(y=0, color='black', linestyle='--', alpha=0.3)
plt.tight_layout()
plt.savefig('results/energy_levels.png')
plt.show()
print("Graph 2 saved!")