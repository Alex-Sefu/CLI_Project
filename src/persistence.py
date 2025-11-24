import json
import os
from typing import List, Dict, Any
from .model import Resource # Importam clasa Resource (punctul in fata inseamna import relativ din pachetul 'src')

# Definirea caii catre fisierul de date
DATA_FILE = os.path.join('data', 'resources.json')

class PersistenceManager:
    """Gestioneaza citirea si scrierea obiectelor Resource in format JSON."""

    def __init__(self):
        # Afisam calea pe care o foloseste sistemul
        print(f"DEBUG: Calea fisierului de date este: {os.path.abspath(DATA_FILE)}")
        
        # 1. Asigura existenta directorului 'data'
        try:
            os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True) 
        except Exception as e:
            print(f"DEBUG: Eroare la crearea directorului 'data': {e}")
    
        
        # 2. Creeaza fisierul JSON gol DACA nu exista SAU este gol
        # Am adaugat verificarea 'os.path.getsize(DATA_FILE) == 0'
        if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
            with open(DATA_FILE, 'w') as f:
                json.dump([], f) # Scrie o lista JSON goala

    def load_resources(self) -> List[Resource]:
        """Citeste datele din JSON si le converteste in obiecte Resource."""
        with open(DATA_FILE, 'r') as f:
            try:
                # Citeste lista de dictionare
                data: List[Dict[str, Any]] = json.load(f)
                # Convertește fiecare dicționar în obiect Resource
                resources = [Resource(**item) for item in data]
                return resources
            except json.JSONDecodeError:
                # Returneaza o lista goala daca fisierul este gol sau corupt
                print("Avertisment: Fișier de date JSON corupt. Se începe cu date goale.")
                return []

    def save_resources(self, resources: List[Resource]) -> None:
        """Converteste obiectele Resource in JSON si le scrie pe disc."""
        
        # Convertește lista de obiecte Resource in dictionare folosind __dict__
        data_to_save = [item.__dict__ for item in resources]

        with open(DATA_FILE, 'w') as f:
            # Scrie datele in fisier JSON, indentat pentru lizibilitate
            json.dump(data_to_save, f, indent=4)