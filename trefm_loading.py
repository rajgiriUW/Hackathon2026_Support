import numpy as np
import matplotlib.pyplot as plt
import h5py

'''
instfreq is a 128 x 64 x 40000 matrix of instantaneous frequency data
Each pixel contains a signal that is 4 ms long at 10 MHz sampling (40000 points), forming an image. You need to calculate a time-axis yourself,
but 40000 points at 10 MHz 
of 128 x 64 pixels

if you plot instfreq[50,50,3500:20000] you will see a signal that is important
this trace is an AFM signal that defines how fast the AFM cantilever responds to light
The signal actually starts at 4000 (not 3500)

We will attempt to correlate this signal with time-resolved photoluminescence
'''

instfreq = np.load('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/instfreq.npy')
plt.figure()
plt.plot(instfreq[50,50,3500:20000])

''' These files are the already processed data that we can use to start with

topo : topography image
tfp : a time-constant image from the data above. It essentially measures where in time that "dip" occurs
shift : a frequency magnitude image; for our purposes, not so critical to use this but it is more information
pl : photoluminescence image that we wish to align to
pl_raw : the larger photoluminescence image. Ideally, start from here, find rotation and overlap. 
peak1 : example of a time-resolved trace. Only pixels 150:-2000 are necessary. 
time : the time axis for a peak file, if you plot the peak from pixel 150:-2000
'''

tfp = np.load('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/tfp.npy')
shift = np.load('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/shift.npy')
topo = np.load('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/topo.npy')
pl = np.load('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/flim/PL_brightness_ROI.npy')
pl_raw = np.loadtxt(r'C:\Users\raj\UW\gingerlabserverdata1 - Server Data 1\Rajiv Giridharagopal\Hackathon Datasets\trEFM\flim\PL_brightness_raw.txt')
peak = np.loadtxt('C:/Users/raj/UW/gingerlabserverdata1 - Server Data 1/Rajiv Giridharagopal/Hackathon Datasets/trEFM/flim/peak3_405nm_histogram_data.txt')
time = np.linspace(0,2500,peak.shape[0]-2158) # in nanoseconds

plt.figure()
plt.semilogy(time,peak[158:-2000,1])

plt.figure()
plt.imshow(pl_raw, origin='lower')

plt.figure()
plt.imshow(tfp, 'afmhot', vmin=1e-4, origin='lower')

