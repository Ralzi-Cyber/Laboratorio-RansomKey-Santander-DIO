from collections import Counter
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parents[1] / "samples" / "eventos_ficticios.txt"

def main():
    if not ARQUIVO.exists():
        print(f"Arquivo de amostra não encontrado: {ARQUIVO}")
        return

    conteudo = ARQUIVO.read_text(encoding="utf-8")
    marcadores = ["[Key.left]", "[Key.right]", "[ESC]", "[Key.enter]"]
    contagem = Counter()

    for marcador in marcadores:
        quantidade = conteudo.count(marcador)
        if quantidade:
            contagem[marcador] = quantidade

    print("Análise de amostra fictícia")
    print(f"Arquivo: {ARQUIVO.name}")
    print(f"Caracteres no arquivo: {len(conteudo)}")
    print("Marcadores encontrados:")

    if not contagem:
        print("Nenhum marcador conhecido.")
    else:
        for marcador, quantidade in contagem.items():
            print(f"  {marcador}: {quantidade}")

if __name__ == "__main__":
    main()
