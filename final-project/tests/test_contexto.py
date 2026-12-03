import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.contexto import deve_sugerir_alternativa


# Teste 1 - Destino com compromisso fixo
def test_compromisso_fixo():
    ctx = {
        "objetivo": "Formatura",
        "aceita_alternativa": True
    }

    assert deve_sugerir_alternativa(ctx) is False


# Teste 2 - Destino flexível
def test_destino_flexivel():
    ctx = {
        "objetivo": "Turismo",
        "aceita_alternativa": True
    }

    assert deve_sugerir_alternativa(ctx) is True