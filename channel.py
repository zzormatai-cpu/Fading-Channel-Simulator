import numpy as np

def rayleigh_channel(n):
    return (np.random.randn(n) + 1j*np.random.randn(n)) / np.sqrt(2)

def rician_channel(n, K=3):
    s = np.sqrt(K/(K+1))
    sigma = np.sqrt(1/(2*(K+1)))
    return s + sigma*(np.random.randn(n)+1j*np.random.randn(n))