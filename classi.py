from dataclasses import dataclass

@dataclass
class Circuito:
    circuitId: int
    circuitRef: str
    name: str
    location: str
    country: str
    lat: float
    Ing: float
    alt: int
    url: str
    year: int
    raceId: int

    def __str__(self):
        return (f"{self.circuitId}, {self.circuitRef}, {self.name}, {self.location}, {self.country}, {self.lat}, "
            f"{self.Ing}, {self.alt}, {self.url}, {self.year}")


    def __hash__(self):
        return hash(self.circuitId)


def __eq__(self, other):
    return isinstance(other, Circuito) and self.circuitId == other.circuitId

