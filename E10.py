import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('MOSFET_ID_VGS.csv')
vds_val = df['V_DS (V)'].unique()[1]
data = df[df['V_DS (V)'] == vds_val].sort_values('V_GS (V)')

g_m = np.gradient(data['I_D (mA)'], data['V_GS (V)'])
m_index = np.argmax(g_m)
m,c = np.polyfit(data['V_GS (V)'].iloc[m_index-1:m_index+1],data['I_D (mA)'].iloc[m_index-1:m_index+1],1)
plt.figure(figsize=(10,6))
plt.plot(data['V_GS (V)'],data['I_D (mA)'],label=f'Vds = {vds_val}',lw=4)
plt.title('Threshold Voltage Calculation')
plt.xlabel('$V_{gs}$')
plt.ylabel('$I_{d}$')
plt.tight_layout()
plt.grid(True, linestyle='--',alpha=0.6)
vt = -c / m
print(vt)
x_filtered = data['V_GS (V)'][data['V_GS (V)'] >= vt]
plt.plot(x_filtered,x_filtered*m+c)
plt.legend()
plt.savefig('E10_output',dpi=100)
plt.show()