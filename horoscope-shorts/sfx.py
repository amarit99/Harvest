"""Synthesize sound effects and mix them at given times into one WAV.
All sounds are generated here from sine waves and noise, so there are no copyright issues.

Usage: python3 sfx.py events.json total_seconds out.wav
events.json = [{"t": seconds, "s": sound name, "v": volume 0..1}, ...]
"""
import json, sys, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(7)


def env(n, attack, decay_tau):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay_tau)


def lowpass(x, cutoff):
    """One-pole low-pass; cutoff may be an array (sweeping)."""
    cutoff = np.broadcast_to(cutoff, x.shape)
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def tone(freqs, dur, decay, attack=0.004, amps=None):
    n = int(SR * dur)
    t = np.arange(n) / SR
    amps = amps or [1 / (k + 1) for k in range(len(freqs))]
    s = sum(a * np.sin(2 * np.pi * f * t) for f, a in zip(freqs, amps))
    return s * env(n, attack, decay)


def noise_sweep(dur, f0, f1, attack_frac=0.45):
    n = int(SR * dur)
    x = rng.standard_normal(n)
    cut = np.geomspace(f0, f1, n)
    y = lowpass(lowpass(x, cut), cut)
    y = y - lowpass(y, 150)                # remove rumble
    t = np.linspace(0, 1, n)
    e = np.where(t < attack_frac, t / attack_frac, (1 - t) / (1 - attack_frac)) ** 1.6
    return y * e


def sparkle(count, span, lo=2200, hi=4200):
    out = np.zeros(int(SR * (span + 0.4)))
    for k in range(count):
        f = rng.uniform(lo, hi)
        s = tone([f, f * 2.01], 0.35, 0.07)
        i = int(SR * (k / max(count - 1, 1)) * span)
        out[i:i + len(s)] += s * rng.uniform(.5, 1)
    return out


def mixs(*parts):
    """Add arrays of different lengths (padding the shorter ones)."""
    n = max(len(p) for p in parts)
    return sum(np.pad(p, (0, n - len(p))) for p in parts)


def make():
    S = {}
    S["chime"] = tone([880, 1320, 1760, 2637], 2.0, 0.6)
    S["bell"] = tone([659, 988, 1318, 1976], 1.4, 0.45, amps=[1, .5, .35, .2])
    S["tick"] = tone([1200, 2400], 0.12, 0.03)
    S["pop"] = (lambda n: np.sin(2 * np.pi * np.cumsum(np.geomspace(700, 260, n)) / SR) * env(n, .002, .05))(int(SR * .18))
    S["whoosh"] = noise_sweep(0.55, 300, 5000)
    S["swoosh"] = noise_sweep(0.35, 4000, 600, attack_frac=.3)
    snap = rng.standard_normal(int(SR * .05)) * env(int(SR * .05), .001, .008)
    snap = snap - lowpass(snap, 1500)
    flip = noise_sweep(0.28, 800, 6000, attack_frac=.6) * .7
    flip[-len(snap):] += snap * 1.4  # the "snap" as the card lands
    S["flip"] = flip
    S["sparkle"] = sparkle(4, 0.18)
    S["shimmer"] = mixs(sparkle(16, 0.9, 1800, 4800), tone([440, 660, 880], 2.5, 1.0, attack=.6) * .5)
    boom = tone([70, 105], 1.2, .35, attack=.01) * 1.2
    S["reveal"] = mixs(boom, S["chime"])
    for k in S:  # normalise each sound to peak 1
        S[k] = S[k] / (np.max(np.abs(S[k])) + 1e-9)
    return S


def main(events_path, total, out):
    events = json.load(open(events_path))
    S = make()
    mix = np.zeros(int(SR * (float(total) + 2)))
    for e in events:
        s = S[e["s"]] * float(e.get("v", 1)) * 0.5
        i = int(SR * float(e["t"]))
        j = min(len(mix), i + len(s))
        mix[i:j] += s[:j - i]
    mix = mix[:int(SR * float(total))]
    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix *= 0.95 / peak
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main(*sys.argv[1:4])
