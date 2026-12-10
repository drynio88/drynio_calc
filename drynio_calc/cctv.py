"""Pure CCTV calculations, decimal storage units."""
import math

def positive(*values):
    if any(not math.isfinite(v) or v <= 0 for v in values):
        raise ValueError("Wartości muszą być dodatnie i skończone")

def reserve_factor(reserve):
    if not math.isfinite(reserve) or not 0 <= reserve <= 100:
        raise ValueError("Zapas: 0–100%")
    return 1 + reserve / 100

def storage(cameras, bitrate, days, recording=100, reserve=20):
    positive(cameras, bitrate, days, recording)
    if cameras != int(cameras) or recording > 100:
        raise ValueError("Nieprawidłowa liczba kamer lub czas nagrywania")
    daily = cameras * bitrate * 10.8 * recording / 100
    return daily, daily * days / 1000, daily * days / 1000 * reserve_factor(reserve)

def poe(devices, watts, reserve=25):
    positive(devices, watts)
    if devices != int(devices):
        raise ValueError("Liczba urządzeń musi być całkowita")
    return devices * watts, devices * watts * reserve_factor(reserve)

def bandwidth(cameras, bitrate, reserve=25):
    return poe(cameras, bitrate, reserve)

def dori(pixels, width):
    positive(pixels, width)
    density = pixels / width
    return density, tuple(pixels / threshold for threshold in (25, 62.5, 125, 250))
