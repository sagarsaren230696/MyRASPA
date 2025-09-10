import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv('./Output/System_0/All_iterations_MFI_SI_2.2.2_300.000000_100000.data')
df["Current cycle"][5000:] = df['Current cycle'][5000:] + 5000
df['Number of molecules average'] = [df['Number of molecules'][:i].mean() for i in range(df.shape[0])]
df['Total pot energy average'] = [df['Total pot energy'][:i].mean() for i in range(df.shape[0])]
df['qst average'] = [1.380649*6.023*300-6.023*1.380649*(
    (df['Total pot energy'][:i]*df['Number of molecules'][:i]).mean()-
    df['Total pot energy'][:i].mean()*df['Number of molecules'][:i].mean())/
    ((df['Number of molecules'][:i]*df['Number of molecules'][:i]).mean()-
     df['Number of molecules'][:i].mean()*df['Number of molecules'][:i].mean()) for i in range(df.shape[0])]

# plt.plot(df['Current cycle'],df['Number of molecules average'])
plt.plot(df['Current cycle'],abs(df['qst average']))
plt.show()
