"""
Factory Method Pattern — core implementation.
Head First example: Pizza Store — NY and Chicago styles.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class Pizza:
    name: str
    dough: str
    sauce: str
    toppings: list[str] = field(default_factory=list)

    def prepare(self) -> list[str]:
        lines = [f"Preparing {self.name}:"]
        lines.append(f"  Tossing dough: {self.dough}")
        lines.append(f"  Adding sauce: {self.sauce}")
        lines.append("  Adding toppings:")
        for t in self.toppings:
            lines.append(f"    + {t}")
        return lines

    def bake(self) -> str:
        return f"Baking {self.name} for 25 minutes at 350°F 🔥"

    def cut(self) -> str:
        return f"Cutting {self.name} into diagonal slices ✂️"

    def box(self) -> str:
        return f"Placing {self.name} in official PizzaStore box 📦"


# ── Creator (abstract PizzaStore) ──────────────────────────────────────────

class PizzaStore(ABC):
    def order_pizza(self, pizza_type: str) -> tuple[Pizza, list[str]]:
        """Template — uses the factory method, then prepares the pizza."""
        pizza = self.create_pizza(pizza_type)   # FACTORY METHOD
        log = []
        log.extend(pizza.prepare())
        log.append(pizza.bake())
        log.append(pizza.cut())
        log.append(pizza.box())
        return pizza, log

    @abstractmethod
    def create_pizza(self, pizza_type: str) -> Pizza:
        """Factory Method — subclasses decide what type of Pizza to create."""
        ...


# ── Concrete Creators ──────────────────────────────────────────────────────

class NYPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type: str) -> Pizza:
        pizzas = {
            "cheese": Pizza(
                "NY Style Sauce and Cheese Pizza",
                "Thin Crust Dough",
                "Marinara Sauce",
                ["Grated Reggiano"],
            ),
            "clam": Pizza(
                "NY Style Clam Pizza",
                "Thin Crust Dough",
                "Marinara Sauce",
                ["Grated Reggiano", "Fresh Clams from Long Island Sound"],
            ),
            "veggie": Pizza(
                "NY Style Veggie Pizza",
                "Thin Crust Dough",
                "Marinara Sauce",
                ["Grated Reggiano", "Garlic", "Onion", "Mushrooms", "Red Pepper"],
            ),
        }
        return pizzas.get(
            pizza_type,
            Pizza("NY Style Plain Pizza", "Thin Crust Dough", "Marinara Sauce"),
        )


class ChicagoPizzaStore(PizzaStore):
    def create_pizza(self, pizza_type: str) -> Pizza:
        pizzas = {
            "cheese": Pizza(
                "Chicago Style Deep Dish Cheese Pizza",
                "Extra Thick Crust Dough",
                "Plum Tomato Sauce",
                ["Shredded Mozzarella Cheese"],
            ),
            "clam": Pizza(
                "Chicago Style Clam Pizza",
                "Extra Thick Crust Dough",
                "Plum Tomato Sauce",
                ["Shredded Mozzarella Cheese", "Frozen Clams from Chesapeake Bay"],
            ),
            "veggie": Pizza(
                "Chicago Style Veggie Pizza",
                "Extra Thick Crust Dough",
                "Plum Tomato Sauce",
                ["Shredded Mozzarella Cheese", "Black Olives", "Spinach", "Eggplant"],
            ),
        }
        return pizzas.get(
            pizza_type,
            Pizza("Chicago Style Plain Pizza", "Extra Thick Crust Dough", "Plum Tomato Sauce"),
        )
