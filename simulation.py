from solar_system import SolarSystem
from sun import Sun
from planet import Planet


class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods

    def run(self):
        print("Starting simulation...")
        for step in range(self.num_periods):
            if step % 100 == 0:
                print(f"\n=== Step {step} ===")
                self.solar_system.show_planets()
            self.solar_system.move_planets()


if __name__ == '__main__':
    solar_system = SolarSystem()

    the_sun = Sun("SOL", 5000, 10000000, 5800)
    solar_system.add_sun(the_sun)

    earth = Planet("EARTH", 47.5, 1, 25, 5.0, 200.0, 5.0, 0.0, "green")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, .1, 62, 10.0, 125.0, 4.0, 0.0, "red")
    solar_system.add_planet(mars)

    simulation = Simulation(solar_system, 500, 500, 2000)
    simulation.run()