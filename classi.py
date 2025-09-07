from dataclasses import dataclass, field
from typing import List

@dataclass
class Circuito:
    circuitId: int
    circuitRef: str
    name: str
    location: str
    country: str
    lat: float
    lng: float
    alt: int
    url: str
    raceIdYear: List[List[int]] = field(default_factory=list)

    def __str__(self):
        return (f"{self.circuitId}, {self.circuitRef}, {self.name}, {self.location}, {self.country}, {self.lat}, "
            f"{self.lng}, {self.alt}, {self.url}, {self.raceIdYear}")


    def __hash__(self):
        return hash(self.circuitId)


    def __eq__(self, other):
        return isinstance(other, Circuito) and self.circuitId == other.circuitId

