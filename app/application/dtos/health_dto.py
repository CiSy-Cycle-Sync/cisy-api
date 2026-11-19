from dataclasses import dataclass


@dataclass(frozen=True)
class HealthDto:
    database_reachable: bool