"""Estimate drone flight time from battery and power draw."""
from dataclasses import dataclass

@dataclass
class Battery:
    cells: int; capacity_mah: float; health: float = 0.95
    @property
    def nominal_voltage(self): return self.cells * 3.7
    @property
    def energy_wh(self): return self.nominal_voltage * self.capacity_mah / 1000

def usable_energy_wh(bat, dod=0.80, reserve=0.15, temp_c=25.0):
    temp_factor = 1.0 if temp_c >= 20 else max(0.65, 1.0 - (20-temp_c)*0.012)
    return bat.energy_wh * dod * (1-reserve) * bat.health * temp_factor

def flight_time_minutes(bat, avg_power_w, payload_kg=0.0, base_mass_kg=1.2, **kw):
    # Induced power scales roughly with mass^(3/2)
    power = avg_power_w * ((base_mass_kg+payload_kg)/base_mass_kg) ** 1.5
    return usable_energy_wh(bat, **kw) / power * 60, power

def main():
    print("DroneLab Flight Time Estimator")
    print("="*52)
    for mah in (2200, 3300, 4500, 6000, 8000):
        bat = Battery(cells=4, capacity_mah=mah)
        mins, power = flight_time_minutes(bat, avg_power_w=180, payload_kg=0.25)
        rng_km = mins/60 * 12 * 3.6  # 12 m/s cruise
        print(f"4S {mah:>5} mAh | {bat.energy_wh:5.1f} Wh | usable {usable_energy_wh(bat):5.1f} Wh "
              f"| {mins:5.1f} min | range ~{rng_km:4.1f} km @12 m/s")
    print()
    bat = Battery(6, 5000)
    for temp in (-5, 10, 25, 35):
        mins,_ = flight_time_minutes(bat, 260, temp_c=temp)
        print(f"6S 5000 mAh at {temp:>3} C: {mins:.1f} min")
    for payload in (0, 0.3, 0.6, 1.0):
        mins,p = flight_time_minutes(bat, 260, payload_kg=payload)
        print(f"Payload {payload:.1f} kg -> power {p:.0f} W, flight {mins:.1f} min")

if __name__ == "__main__":
    main()
