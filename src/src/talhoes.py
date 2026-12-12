"""Módulo de cadastro de talhões do AgroCampo."""

def area_total(talhoes):
    """Soma a área (em hectares) de uma lista de talhões."""
    return sum(t["area_ha"] for t in talhoes)
