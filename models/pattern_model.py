"""
Core data models for the Design Patterns application.
This module is UI-agnostic — no UI framework imports allowed here.
"""

from dataclasses import dataclass, field
from enum import Enum


class PatternType(Enum):
    """The three classic GOF pattern categories."""
    CREATIONAL = "Creational"
    STRUCTURAL = "Structural"
    BEHAVIORAL = "Behavioral"


@dataclass
class PatternModel:
    """
    Represents a single design pattern with all its metadata.

    Attributes:
        name:              The pattern's canonical name (e.g. "Strategy").
        type:              GOF category (Creational / Structural / Behavioral).
        head_first_chapter: Chapter number in the Head First Design Patterns book.
        intent:            One-sentence description of what the pattern does.
        motivation:        Multi-sentence explanation of WHY and WHEN to use it.
        head_first_example: The real-world example as used in the Head First book.
        uml_ascii:         ASCII representation of the pattern's UML class diagram.
        pros:              List of advantages of using this pattern.
        cons:              List of drawbacks or trade-offs.
        related_patterns:  Names of closely related patterns.
        design_principles: Object-oriented design principles demonstrated by the pattern.
    """
    name: str
    type: PatternType
    head_first_chapter: int
    intent: str
    motivation: str
    head_first_example: str
    uml_ascii: str
    pros: list[str] = field(default_factory=list)
    cons: list[str] = field(default_factory=list)
    related_patterns: list[str] = field(default_factory=list)
    design_principles: list[str] = field(default_factory=list)

    def __str__(self) -> str:
        return f"[{self.type.value}] {self.name} (Ch.{self.head_first_chapter})"
