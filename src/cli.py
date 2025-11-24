import click
from .service import ResourceService

# Initializam o singura instanta a Serviciului care va gestiona datele
resource_manager = ResourceService()

# --- Definirea Grupului Principal (Comanda de baza: 'inventory') ---
@click.group()
def inventory():
    """Sistem CLI pentru Gestiunea Resurselor (Inventar/Task-uri)."""
    pass

# --- 1. COMANDA ADD ---
@inventory.command()
@click.option('--name', required=True, help='Numele resursei.')
@click.option('--quantity', required=True, type=int, help='Cantitatea (sau status numeric).')
@click.option('--description', default=None, help='Descriere optionala.')
def add(name, quantity, description):
    """Adauga o resursa noua in inventar."""
    try:
        new_resource = resource_manager.add_resource(name, quantity, description)
        click.echo(f"✅ Resursă adăugată cu succes!")
        click.echo(new_resource)
    except Exception as e:
        click.echo(f"❌ Eroare la adăugare: {e}", err=True)

# --- 2. COMANDA LIST ---
@inventory.command()
def list():
    """Listeaza toate resursele din inventar."""
    resources = resource_manager.list_resources()
    if not resources:
        click.echo("Inventarul este gol.")
        return
    
    click.echo("\n--- INVENTAR RESURSE ---\n")
    for resource in resources:
        click.echo(resource)
    click.echo("\n------------------------")

# --- 3. COMANDA GET (Vizualizare dupa ID) ---
@inventory.command()
@click.argument('resource_id', type=int)
def get(resource_id):
    """Afiseaza detaliile unei resurse dupa ID."""
    resource = resource_manager.get_resource_by_id(resource_id)
    if resource:
        click.echo("\n--- DETALII RESURSĂ ---")
        click.echo(resource)
        click.echo("-----------------------")
    else:
        click.echo(f"❌ Eroare: Resursa cu ID-ul {resource_id} nu a fost gasita.", err=True)

# --- 4. COMANDA UPDATE ---
@inventory.command()
@click.argument('resource_id', type=int)
@click.option('--quantity', type=int, default=None, help='Noua cantitate.')
@click.option('--description', default=None, help='Noua descriere.')
def update(resource_id, quantity, description):
    """Modifica cantitatea sau descrierea unei resurse."""
    if quantity is None and description is None:
        click.echo("❌ Specifică cel puțin o opțiune de actualizare (--quantity sau --description).", err=True)
        return

    success = resource_manager.update_resource(resource_id, quantity, description)
    if success:
        click.echo(f"✅ Resursa cu ID-ul {resource_id} a fost actualizată.")
        click.echo(resource_manager.get_resource_by_id(resource_id))
    else:
        click.echo(f"❌ Eroare: Nu s-a putut actualiza. Resursa cu ID-ul {resource_id} nu a fost gasita.", err=True)

# --- 5. COMANDA DELETE ---
@inventory.command()
@click.argument('resource_id', type=int)
def delete(resource_id):
    """Sterge o resursa dupa ID."""
    success = resource_manager.delete_resource(resource_id)
    if success:
        click.echo(f"✅ Resursa cu ID-ul {resource_id} a fost ștearsă.")
    else:
        click.echo(f"❌ Eroare: Resursa cu ID-ul {resource_id} nu a fost gasita.", err=True)

# --- 6. COMANDA SEARCH ---
@inventory.command()
@click.argument('term')
def search(term):
    """Cauta resurse dupa un termen in Nume sau Descriere."""
    results = resource_manager.search_resources(term)
    if not results:
        click.echo(f"Nici o resursă nu a fost găsită pentru termenul: '{term}'.")
        return
    
    click.echo(f"\n--- REZULTATE CĂUTARE ('{term}') ---\n")
    for resource in results:
        click.echo(resource)
    click.echo("\n----------------------------------")


