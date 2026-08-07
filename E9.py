import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('MOSFET_ID_VGS.csv')

fig,A = plt.subplots(1,2,figsize=(20,6))

Vds_list = df['V_DS (V)'].unique()

for Vds in Vds_list :
    data = df[df['V_DS (V)'] == Vds]
    id = data['I_D (mA)']
    vg = data['V_GS (V)']
    A[0].plot(vg,id,label=f'Vds = {Vds}')
    gm = np.gradient(id,vg)
    A[1].plot(vg,gm,label=f'Vds = {Vds}')

A[0].set_title('Id vs Vg')
A[0].set_xlabel('Vg (V)')
A[0].set_ylabel('Id (A)')
A[0].legend()
A[1].set_title('Id vs gm')
A[1].set_xlabel('Vg (V)')
A[1].set_ylabel('gm (A)')
A[1].legend()


plt.tight_layout()
plt.savefig('gm_transfer.png', dpi=300)
plt.show()


