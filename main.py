VERDE = "\033[92m"
RESET = "\033[0m"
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
def comparar_e_alinhar(sequencia_1, sequencia_2, nome_1, nome_2, cadeia):
    total = min(len(sequencia_1), len(sequencia_2))
    if total == 0:
        print(f"\nNão foi possível comparar: uma das sequências está vazia para a cadeia '{cadeia}'.")
        return
    vetor_1 = list(sequencia_1[:total])
    vetor_2 = list(sequencia_2[:total])
    vetor_1_colorido = []
    vetor_2_colorido = []
    iguais = 0
    for i in range(total):
        if vetor_1[i] == vetor_2[i]:
            iguais += 1
            vetor_1_colorido.append(f"{VERDE}{vetor_1[i]}{RESET}")
            vetor_2_colorido.append(f"{VERDE}{vetor_2[i]}{RESET}")
        else:
            vetor_1_colorido.append(vetor_1[i])
            vetor_2_colorido.append(vetor_2[i])
    linha_1_colorida = "".join(vetor_1_colorido)
    linha_2_colorida = "".join(vetor_2_colorido)
    print("\n" + "=" * 70)
    print(f"ALINHAMENTO DAS SEQUÊNCIAS - CADEIA {cadeia} (Match em Verde)")
    print("=" * 70)
    print(f"{nome_1[:10]:<10}: {linha_1_colorida}")
    print(f"{nome_2[:10]:<10}: {linha_2_colorida}")
    print("-" * 70)
    porcentagem = (iguais / total) * 100
    print(f"Similaridade (Identidade) entre {nome_1} e {nome_2}: {porcentagem:.2f}% ({iguais}/{total})")
    print("=" * 70)
    nome_arquivo_saida = f"alinhamento_cadeia_{cadeia}.txt"
    with open(nome_arquivo_saida, "w", encoding="utf-8") as arq_saida:
        arq_saida.write(f"ALINHAMENTO DE PROTEÍNAS - CADEIA {cadeia}\n")
        arq_saida.write(f"Similaridade: {porcentagem:.2f}% ({iguais}/{total} aminoácidos idênticos)\n\n")
        arq_saida.write(f"{nome_1}:\n{''.join(vetor_1)}\n\n")
        arq_saida.write(f"{nome_2}:\n{''.join(vetor_2)}\n")
    print(f"\n[OK] Arquivo '{nome_arquivo_saida}' salvo com sucesso!")
print("=== ANÁLISE E ALINHAMENTO DE PROTEÍNAS (PDB) ===")
cadeia_usuario = input("Digite a letra da cadeia desejada (ex: A, B, C, D): ").strip().upper()
cavalo = pegar_sequencia("Horse.pdb", cadeia_usuario)
humano = pegar_sequencia("Humam.pdb", cadeia_usuario)
calcular_percentual_aminoacidos(cavalo, f"Cavalo (Horse) - Cadeia {cadeia_usuario}")
calcular_percentual_aminoacidos(humano, f"Humano (Humam) - Cadeia {cadeia_usuario}")
comparar_e_alinhar(cavalo, humano, "Cavalo", "Humano", cadeia_usuario)