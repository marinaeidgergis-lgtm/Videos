"""Builds the winter-wind bed and hearth-fire bed from filtered noise (no tones)."""
import numpy as np, soundfile as sf, sys
SR = 48000
rng = np.random.default_rng(1223)


def smooth_env(n, points_per_sec, lo, hi, seed):
    r = np.random.default_rng(seed)
    k = int(n / SR * points_per_sec) + 3
    pts = r.uniform(lo, hi, k)
    xs = np.linspace(0, n, k)
    env = np.interp(np.arange(n), xs, pts)
    # cosine smoothing between points
    return np.convolve(env, np.hanning(SR // 2) / np.hanning(SR // 2).sum(), mode="same")

def wind(seconds):
    n = int(seconds * SR)
    w = rng.standard_normal(n).astype(np.float64)
    out = []
    for ch, seed in ((0, 7), (1, 11)):
        lp1 = np.cumsum(rng.standard_normal(n)); lp1 -= np.convolve(lp1, np.ones(SR)/SR, mode="same")  # brown, DC-removed
        lp1 /= np.abs(lp1).max()
        # breathy band: white noise smoothed with a short moving average
        band = np.convolve(rng.standard_normal(n), np.ones(40)/40, mode="same")
        band -= np.convolve(band, np.ones(400)/400, mode="same")
        band /= np.abs(band).max()
        gust = smooth_env(n, 0.35, 0.25, 1.0, seed)
        sig = 0.55 * lp1 * (0.5 + 0.5 * gust) + 0.35 * band * gust ** 2
        out.append(sig)
    s = np.stack(out, 1)
    return s / np.abs(s).max() * 0.5

def fire(seconds):
    n = int(seconds * SR)
    base = np.cumsum(rng.standard_normal(n)); base -= np.convolve(base, np.ones(SR//4)/(SR//4), mode="same")
    base /= np.abs(base).max()
    s = np.zeros(n)
    t = 0
    while t < n - SR // 10:
        t += int(rng.exponential(SR * 0.09))
        L = int(SR * rng.uniform(0.002, 0.018))
        if t + L >= n: break
        burst = rng.standard_normal(L) * np.exp(-np.linspace(0, rng.uniform(4, 9), L))
        burst = np.diff(burst, prepend=0)  # brighter snap
        s[t:t+L] += burst * rng.uniform(0.15, 1.0) ** 2
    s = s / np.abs(s).max() * 0.8 + base * 0.25 * smooth_env(n, 1.0, 0.5, 1.0, 5)
    st = np.stack([s, np.roll(s, 240)], 1)
    return st / np.abs(st).max() * 0.6

if __name__ == "__main__":
    sf.write("assets/sfx/wind-bed.wav", wind(float(sys.argv[1])), SR)
    sf.write("assets/sfx/fire-bed.wav", fire(float(sys.argv[2])), SR)
