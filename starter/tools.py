import os
from mcp.server import MCPServer

m = MCPServer("clubs")

@m.tool()
def ping():
    return "pong"

@m.tool()
def lookup_club_room(club_id: str):
    """Найти аудиторию клуба по точному ID."""
    return {"orbit":"Б-204", "rook":"А-112", "prism":"В-305"}.get(club_id, "Клуб не найден")

if __name__ == "__main__":
    m.run("streamable-http", host=os.getenv("BIND", "127.0.0.1"), stateless_http=True, json_response=True)
