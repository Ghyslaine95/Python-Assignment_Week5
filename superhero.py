class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self._power = power         # Encapsulated attribute
        self.origin = origin

    def reveal_identity(self):
        return f"I am {self.name} from {self.origin}!"

    def use_power(self):
        return f"{self.name} uses {self._power}!"

    def set_power(self, new_power):
        self._power = new_power

    def get_power(self):
        return self._power


# Inherited class
class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} soars through the sky at {self.flight_speed} km/h using {self._power}!"


# Example usage
hero1 = Superhero("ShadowStrike", "Shadow Manipulation", "Nightvale")
hero2 = FlyingHero("SkyBlazer", "Wind Control", "Cloud City", 800)

print(hero1.reveal_identity())
print(hero1.use_power())
print(hero2.reveal_identity())
print(hero2.use_power())