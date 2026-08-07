import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('Diode_IV_Temperature.csv')

plt.figure(figsize=(10,6))

temp_list = df['T (C)'].unique()

for t in temp_list:
    x_data = df.loc[df['T (C)'] == t, 'V (V)']
    y_data = df.loc[df['T (C)'] == t, 'I (mA)']
    plt.plot(x_data,y_data,lw=2,label=f'T = {t}')

plt.title('I vs V Characterstics of a Diode')
plt.xlabel('V')
plt.ylabel('I (in mA)')
plt.tight_layout
plt.grid(True,linestyle='--',alpha=0.5)
plt.legend()

plt.savefig('E11_diode_characterstics',dpi = 100)
plt.show()
