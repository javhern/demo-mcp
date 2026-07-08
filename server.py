from mcp.server.fastmcp import FastMCP

# El nombre identifica tu servidor ante el cliente
mcp = FastMCP("demo_mcp")

@mcp.tool()
def sumar(a: int, b: int) -> int:
    "Suma dos numeros enteros y devuelve el resultado."
    return a + b

@mcp.tool()
def contar_palabras(texto: str) -> int:
    "Cuenta cuantas palabras tiene un texto."
    return len(texto.split())

if __name__ == "__main__":
    # stdio es el transporte por defecto (local)
    mcp.run()