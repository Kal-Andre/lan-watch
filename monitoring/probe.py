from abc import ABC, abstractmethod
from monitoring.models import Target, ProbeResult

class ProbeEngine(ABC):

    @abstractmethod
    def probe(self, target: Target) -> ProbeResult:
        pass