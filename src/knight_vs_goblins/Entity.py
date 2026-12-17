from dataclasses import dataclass

from .types import EntityType


@dataclass
class Entity:
    entity_type: EntityType
    max_hp: int
    current_hp: int
    attack_damage: int
    armour: int
    attack_range: int
