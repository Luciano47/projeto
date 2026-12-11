"""Projeto: consumo consciente (Python).

Lista de hábitos de consumo com impacto no meio ambiente, dicas práticas
e uma pontuação de consciência. Complementa a lista em
lista/consumo conciente.md.txt que já existe neste repositório.
"""
import sys

# (hábito, impacto: baixo/médio/alto, dica)
HABITOS = [
    ("Sacola plástica descartável", "alto", "Leve sacola reutilizável de pano"),
    ("Garrafa de água descartável", "alto", "Use garrafa reutilizável"),
    ("Comprar roupa sem precisar", "médio", "Monte looks com o que já tem"),
    ("Deixar luz acesa sem ninguém", "médio", "Apague ao sair do cômodo"),
    ("Separar lixo reciclável", "baixo", "Separe papel, plástico, vidro e metal"),
    ("Comprar de produtor local", "baixo", "Menos transporte, menos emissão"),
    ("Desperdiçar comida", "alto", "Planeje as refeições da semana"),
    ("Banho longo", "médio", "Banho de 5 minutos economiza água"),
]

PONTOS = {"baixo": 10, "médio": 5, "alto": 0}  # pontos por praticar o hábito bom


def pontuacao(praticados: list[str]) -> int:
    """Soma os pontos dos hábitos conscientes praticados (pelo nome)."""
    total = 0
    for nome, impacto, _dica in HABITOS:
        if nome in praticados:
            total += PONTOS[impacto] if impacto == "baixo" else 10 - PONTOS[impacto]
    return total


def classificacao(pontos: int) -> str:
    if pontos >= 40:
        return "Consumidor consciente 🌿"
    if pontos >= 20:
        return "No caminho certo 🌱"
    return "Começando agora 🌰"


def dicas_para_melhorar(praticados: list[str]) -> list[str]:
    return [f"{nome}: {dica}" for nome, _i, dica in HABITOS if nome not in praticados]


def demo() -> None:
    print("=== Projeto: consumo consciente ===")
    for nome, impacto, dica in HABITOS:
        print(f"[{impacto:>5}] {nome} — dica: {dica}")
    meus = ["Separar lixo reciclável", "Comprar de produtor local",
            "Sacola plástica descartável", "Banho longo"]
    pontos = pontuacao(meus)
    print(f"\nHábitos praticados no exemplo: {len(meus)}")
    print(f"Pontuação: {pontos} — {classificacao(pontos)}")
    print("\nDicas para melhorar:")
    for dica in dicas_para_melhorar(meus):
        print("  -", dica)


def teste() -> None:
    assert pontuacao([]) == 0
    assert pontuacao(["Separar lixo reciclável"]) == 10
    assert classificacao(50).startswith("Consumidor consciente")
    assert classificacao(0).startswith("Começando")
    assert len(dicas_para_melhorar([])) == len(HABITOS)
    assert dicas_para_melhorar([h[0] for h in HABITOS]) == []
    print("OK - projeto_consumo.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        demo()
