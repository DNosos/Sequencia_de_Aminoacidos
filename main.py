
from alinhamento import comparar_e_alinhar

tabela = {
    "ALA": "A",
    "ARG": "R",
    "ASN": "N",
    "ASP": "D",
    "CYS": "C",
    "GLN": "Q",
    "GLU": "E",
    "GLY": "G",
    "HIS": "H",
    "ILE": "I",
    "LEU": "L",
    "LYS": "K",
    "MET": "M",
    "PHE": "F",
    "PRO": "P",
    "SER": "S",
    "THR": "T",
    "TRP": "W",
    "TYR": "Y",
    "VAL": "V",
}


def pegar_sequencia(arquivo, cadeia):
    sequencia = ""
    ultimo_lido = None

    with open(arquivo, "r") as arq:
        for linha in arq:
            if linha.startswith("ATOM"):
                cadel = linha[21]
                lido = linha[17:20].strip()
                numero = linha[22:26].strip()

                if cadel == cadeia and numero != ultimo_lido:
                    letra = tabela.get(lido, "?")
                    sequencia += letra
                    ultimo_lido = numero

    return sequencia


def calcular_percentual_aminoacidos(sequencia, nome_proteina):
    total = len(sequencia)

    print(f"\n--- Percentual dos 20 Aminoácidos: {nome_proteina} (Total: {total}) ---")

    if total == 0:
        print("Nenhum aminoácido encontrado para essa cadeia.")
        return

    for sigla_3, letra in tabela.items():
        quantidade = sequencia.count(letra)
        percentual = (quantidade / total) * 100

        print(f"  {sigla_3} ({letra}): {quantidade:3d} ocorrências ({percentual:5.2f}%)")


print("=== ANÁLISE E ALINHAMENTO DE PROTEÍNAS (PDB) ===")

cadeia_usuario = input("Digite a letra da cadeia desejada (ex: A, B, C, D): ").strip().upper()

cavalo = pegar_sequencia("Horse.pdb", cadeia_usuario)
humano = pegar_sequencia("Humam.pdb", cadeia_usuario)

calcular_percentual_aminoacidos(cavalo, f"Cavalo (Horse) - Cadeia {cadeia_usuario}")
calcular_percentual_aminoacidos(humano, f"Humano (Humam) - Cadeia {cadeia_usuario}")

comparar_e_alinhar(cavalo, humano, "Cavalo", "Humano", cadeia_usuario)
