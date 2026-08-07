import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('MOSFET_ID_VDS.csv')
Vgs_list = df['V_GS (V)'].unique()[:4]

plt.figure(figsize=(10,6))
for Vgs in Vgs_list:
    data = df[df['V_GS (V)'] == Vgs]
    plt.plot(data['V_DS (V)'], data['I_D (mA)'], label=f'Vgs = {Vgs}V')

plt.xlabel('Vds (V)')
plt.ylabel('Id (A)')
plt.legend()
plt.grid(True)
plt.savefig('E7_output_characteristics.png', dpi=300)
plt.show()