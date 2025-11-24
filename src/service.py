from typing import List, Optional
from .model import Resource
from .persistence import PersistenceManager

class ResourceService:
    """Implementeaza logica de baza (CRUD) pentru gestionarea resurselor."""

    def __init__(self):
        # Initializam managerul de persistenta
        self.persistence = PersistenceManager()
        # Incarcam datele din fisier la pornire
        self.resources: List[Resource] = self.persistence.load_resources()
        # Setam ID-ul urmator (pentru a evita conflictele la adaugare)
        self._next_id = self._get_next_id()

    def _get_next_id(self) -> int:
        """Determina urmatorul ID disponibil pentru o resursa noua."""
        if not self.resources:
            return 1
        # Gaseste ID-ul maxim existent si adauga 1
        return max(r.id for r in self.resources) + 1

    def _save(self):
        """Metoda privata pentru a salva resursele pe disc."""
        self.persistence.save_resources(self.resources)

    # --- Operatii CRUD ---

    # CREATE (Adaugare)
    def add_resource(self, name: str, quantity: int, description: Optional[str] = None) -> Resource:
        """Adauga o resursa noua si returneaza resursa creata."""
        new_resource = Resource(
            id=self._next_id,
            name=name,
            quantity=quantity,
            description=description
        )
        self.resources.append(new_resource)
        self._next_id += 1  # Incrementam ID-ul pentru urmatoarea resursa
        self._save()
        return new_resource

    # READ (Listare completa)
    def list_resources(self) -> List[Resource]:
        """Returneaza toate resursele din inventar."""
        return self.resources

    # READ (Cautare dupa ID)
    def get_resource_by_id(self, resource_id: int) -> Optional[Resource]:
        """Cauta o resursa dupa ID. Returneaza obiectul sau None daca nu este gasit."""
        for resource in self.resources:
            if resource.id == resource_id:
                return resource
        return None

    # UPDATE (Modificare)
    def update_resource(self, resource_id: int, new_quantity: Optional[int] = None, new_description: Optional[str] = None) -> bool:
        """Actualizeaza cantitatea sau descrierea unei resurse. Returneaza True/False."""
        resource = self.get_resource_by_id(resource_id)
        if resource:
            if new_quantity is not None:
                resource.quantity = new_quantity
            if new_description is not None:
                resource.description = new_description
            self._save()
            return True
        return False

    # DELETE (Stergere)
    def delete_resource(self, resource_id: int) -> bool:
        """Sterge o resursa dupa ID. Returneaza True/False."""
        initial_count = len(self.resources)
        # Filtreaza resursele, pastrand doar pe cele al caror ID nu se potriveste
        self.resources = [r for r in self.resources if r.id != resource_id]
        
        if len(self.resources) < initial_count:
            self._save()
            return True # Resursa a fost stearsa
        return False # Resursa nu a fost gasita

    # --- Operatii Utilitare (Search) ---
    
    def search_resources(self, search_term: str) -> List[Resource]:
        """Cauta resurse dupa un termen in nume sau descriere."""
        term = search_term.lower()
        return [
            r for r in self.resources
            if term in r.name.lower() or (r.description and term in r.description.lower())
        ]