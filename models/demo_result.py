"""
DemoResult: the return type of every pattern's run_demo() function.
UI-agnostic — lets any UI layer decide how to render the output.
"""

from dataclasses import dataclass, field


@dataclass
class DemoResult:
    """
    Captures the outcome of running a pattern's live demonstration.

    Attributes:
        pattern_name: Which pattern produced this result.
        steps:        Ordered list of narrated steps explaining what happened.
        output:       The final console/text output of the demo.
    """
    pattern_name: str
    steps: list[str] = field(default_factory=list)
    output: str = ""

    def __str__(self) -> str:
        lines = [f"=== Demo: {self.pattern_name} ==="]
        for i, step in enumerate(self.steps, 1):
            lines.append(f"  Step {i}: {step}")
        lines.append("")
        lines.append(self.output)
        return "\n".join(lines)
