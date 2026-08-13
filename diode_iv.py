import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

Vt = 0.02585 
Vd = np.linspace(0,0.8,81)
n_list = [1 , 1.5 , 2]
Is = 1e-12

data = {'V': Vd}
df = pd.DataFrame(data)

for i in n_list:
    df[f'Id_{i}'] = Is*(np.exp(Vd/(i*Vt)) - 1)


plt.figure(figsize=(10,6))

for i  in n_list:
    x = df['V']
    y = df[f'Id_{i}']
    plt.plot(x,y,label=f'Ideality Factor = {i}')

plt.title("$I_d$ vs $V_d$")
plt.xlabel("$V_d$")
plt.ylabel("$I_d$")
plt.grid()
plt.tight_layout()
plt.legend()
plt.savefig("Id vs Vd Characterstics",dpi = 300)
plt.show()


plt.figure(figsize=(10,6))

for i  in n_list:
    x = df['V']
    y = df[f'Id_{i}']
    plt.semilogy(x, y, label=f'Ideality Factor = {i}')

plt.title("$I_d$ vs $V_d$ on SemilogY axis")
plt.xlabel("$V_d$")
plt.ylabel("$I_d$")
plt.grid()
plt.tight_layout()
plt.legend()
plt.savefig("Id vs Vd Semilogy",dpi = 300)
plt.show()

plt.figure(figsize=(10,6))

for i  in n_list:
    x = df['V']
    y = df[f'Id_{i}']
    g_d = np.gradient(y,x)
    plt.semilogy(x, g_d, label=f'Ideality Factor = {i}')

plt.title("Conductance")
plt.xlabel("$V_d$")
plt.ylabel("$g_d$")
plt.grid()
plt.tight_layout()
plt.legend()
plt.savefig("gd vs Vd Semilogy",dpi = 300)
plt.show()