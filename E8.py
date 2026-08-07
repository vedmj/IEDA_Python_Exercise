import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('MOSFET_ID_VDS.csv')

Vgs_list = df['V_GS (V)'].unique()

plt.figure(figsize=(10,6))



for Vgs in Vgs_list:
    df_sub = df[df['V_GS (V)'] == Vgs]
    v_ds = df_sub['V_DS (V)']
    i_d = df_sub['I_D (mA)'].values  
    gd = np.gradient(i_d,v_ds)
    plt.plot(v_ds, gd, label=f'V_GS = {Vgs} V')

plt.xlabel('Vds')
plt.ylabel('gd')
plt.legend()
plt.grid(True)
plt.savefig('E8_output_characteristics.png', dpi=300)
plt.show()

gd_last = gd[-1]
R = 1/gd_last * 0.001
print("The Resisitance in kilo ohm :",R)
