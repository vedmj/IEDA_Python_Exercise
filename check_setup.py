import sys
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

print("Python :", sys.version.split()[0])
print("numpy :", np.__version__ )
print("pandas :", pd.__version__ )
print("matplotlib:", matplotlib.__version__ )

print("My ROll NO: 25EC01050")

plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works")
plt.xlabel("x"); plt.ylabel("x squared")
plt.show()

print("DOB: 11-10-2006")