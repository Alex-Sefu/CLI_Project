from dataclasses import dataclass
from typing import Optional

# Folosim dataclass pentru a defini structura cu proprietati clare
@dataclass
class Resource:
    """Reprezinta o resursa unica in sistem (ex: un articol de inventar)."""
    id: int               # ID unic, de tip intreg
    name: str             # Numele resursei
    quantity: int         # Cantitatea (sau statusul)
    description: Optional[str] = None 
    
    # Metoda pentru afisarea prietenoasa a resursei
    def __str__(self):
        return (f"ID: {self.id} | Nume: {self.name:<20} | "
                f"Cantitate: {self.quantity:<5} | Descriere: {self.description[:30] if self.description else 'N/A'}")
from dataclasses import dataclass
from typing import Optional

# Folosim dataclass pentru a defini structura cu proprietati clare
@dataclass
class Resource:
    """Reprezinta o resursa unica in sistem (ex: un articol de inventar)."""
    id: int               # ID unic, de tip intreg
    name: str             # Numele resursei
    quantity: int         # Cantitatea (sau statusul)
    description: Optional[str] = None 
    
    # Metoda pentru afisarea prietenoasa a resursei
    def __str__(self):
        return (f"ID: {self.id} | Nume: {self.name:<20} | "
                f"Cantitate: {self.quantity:<5} | Descriere: {self.description[:30] if self.description else 'N/A'}")