import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.llm import analisar_criminalidade


# Dados fictícios para avaliação controlada
estat = {
    "destino": {
        "uf": "ES",
        "municipio": "Vitória",
        "total_geral": 100,
        "total_ocorrencias": 100,
        "total_vitimas": 0,
        "detalhes_eventos": {
            "Furto": 80,
            "Roubo": 20
        }
    },
    "alternativa": None
}

# Perfil do usuário
ctx = {
    "meio_transporte": "Transporte público",
    "acompanhantes": "Crianças",
    "periodo": "Noite",
    "objetivo": "Turismo"
}


# Teste 1 - Personalização da resposta
def test_personalizacao():
    resultado = analisar_criminalidade(estat, ctx)
    resposta = resultado["analise"].lower()

    assert resultado["success"] is True
    assert "crianç" in resposta
    assert "noite" in resposta or "noturn" in resposta
    assert "transporte" in resposta


# Teste 2 - Consistência dos dados
def test_consistencia():
    resultado = analisar_criminalidade(estat, ctx)
    resposta = resultado["analise"].lower()

    assert resultado["success"] is True
    assert "100" in resposta
    assert "80" in resposta
    assert "20" in resposta
    assert "furto" in resposta
    assert "roubo" in resposta