class Sun:
    def __init__(self, name, radius, mass, temp, x=0.0, y=0.0):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.x = x
        self.y = y

    def get_mass(self):
        return self.mass

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def __str__(self):
        return (f"Sun {self.name}: "
                f"pos=({self.x:.2f}, {self.y:.2f}), "
                f"mass={self.mass}, radius={self.radius}, temp={self.temp}")
