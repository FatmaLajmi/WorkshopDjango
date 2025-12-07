import os
import sys
import django 
from fastmcp import FastMCP 
# Importation de la classe FastMCP depuis le module fastmcp, utilisée pour créer un serveur MCP rapide. 
from asgiref.sync import sync_to_async 
# Importation de sync_to_async pour convertir des fonctions synchrones en asynchrones, compatible avec les ORM Django. 

# Add Django project to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'GestionConference'))

# Initialize Django environment 
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "GestionConference.settings") 
django.setup() 

# Importation des modèles Django après initialisation pour éviter des erreurs de configuration. 
from django.apps import apps
Conference = apps.get_model("ConferenceApp", "Conference")
Session = apps.get_model("SessionApp", "Session") 

# Create an MCP server 
mcp = FastMCP("Conference Assistant") 

# Tool 1: Lister toutes les conférences
@mcp.tool()
async def list_conferences() -> str:
    """List all available conferences."""
    @sync_to_async
    def _get_conferences():
        return list(Conference.objects.all())
    
    conferences = await _get_conferences()
    if not conferences:
        return "No conferences found."
    
    return "\n".join([
        f"- {c.name} ({c.start_date} to {c.end_date})"
        for c in conferences
    ])

# Tool 2: Obtenir les détails d'une conférence spécifique
@mcp.tool()
async def get_conference_details(name: str) -> str:
    """Get details of a specific conference by name."""
    @sync_to_async
    def _get_conference():
        try:
            return Conference.objects.get(name__icontains=name)
        except Conference.DoesNotExist:
            return None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE"
    
    conference = await _get_conference()
    
    if conference == "MULTIPLE":
        return f"Multiple conferences found matching '{name}'. Please be more specific."
    if not conference:
        return f"Conference '{name}' not found."
    
    return (
        f"Name: {conference.name}\n"
        f"Theme: {conference.get_theme_display()}\n"
        f"Location: {conference.location}\n"
        f"Dates: {conference.start_date} to {conference.end_date}\n"
        f"Description: {conference.description}"
    )

# Tool 3: Lister les sessions d'une conférence spécifique
@mcp.tool()
async def list_sessions(conference_name: str) -> str:
    """List sessions for a specific conference."""
    @sync_to_async
    def _get_sessions():
        try:
            conference = Conference.objects.get(name__icontains=conference_name)
            return list(conference.sessions.all()), conference
        except Conference.DoesNotExist:
            return None, None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE", None
    
    result, conference = await _get_sessions()
    
    if result == "MULTIPLE":
        return f"Multiple conferences found matching '{conference_name}'. Please be more specific."
    if conference is None:
        return f"Conference '{conference_name}' not found."
    
    sessions = result
    if not sessions:
        return f"No sessions found for conference '{conference.name}'."
    
    session_list = []
    for s in sessions:
        session_list.append(
            f"- {s.title} ({s.start_time} - {s.end_time}) in {s.room}\n"
            f"  Topic: {s.topic}"
        )
    return "\n".join(session_list)

# Tool 4: Filtrer les conférences par thème
@mcp.tool()
async def filter_conferences_by_theme(theme: str) -> str:
    """Filter conferences by theme. Available themes: CS&IA, SE, CS, IT."""
    @sync_to_async
    def _filter_conferences():
        # Recherche insensible à la casse
        conferences = Conference.objects.filter(theme__icontains=theme)
        return list(conferences)
    
    conferences = await _filter_conferences()
    
    if not conferences:
        return f"No conferences found for theme '{theme}'. Available themes: CS&IA, SE, CS, IT"
    
    result = [f"Conferences with theme '{theme}':\n"]
    for c in conferences:
        result.append(
            f"- {c.name}\n"
            f"  Location: {c.location}\n"
            f"  Dates: {c.start_date} to {c.end_date}\n"
            f"  Theme: {c.get_theme_display()}"
        )
    return "\n".join(result)

# Lancement  
if __name__ == "__main__":  
    mcp.run(transport="stdio")