"""Run after installing with the plot extra."""
from kavolta import rc_cutoff, export_bode_csv, plot_bode
import matplotlib.pyplot as plt

fc = rc_cutoff(1000, 1e-6)
frequencies = [10**(1 + i*4/100) for i in range(101)]
export_bode_csv('bode.csv', frequencies, fc)
figure = plot_bode(frequencies, fc, save_to='bode.png')
plt.close(figure)
print(f'Cutoff: {fc:.2f} Hz; wrote bode.csv and bode.png')
