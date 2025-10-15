import random

# -------------------------------------------------------
# Função: sortear_palavra()
# Descrição: Retorna uma palavra aleatória de uma lista.
# -------------------------------------------------------
def sortear_palavra():
    palavras = [
        "computador", "programacao", "python", "universidade", "teclado", "monitor",
        "internet", "engenharia", "codigo", "software", "hardware", "processador",
        "sistema", "algoritmo", "variavel", "funcao", "estrutura", "objeto",
        "classe", "modulo", "condicao", "repeticao", "projeto", "debug",
        "biblioteca", "terminal", "janela", "rede", "dicionario", "string"
    ]
    return random.choice(palavras)

# -------------------------------------------------------
# Função: criar_mascara(palavra)
# Descrição: Cria uma máscara inicial com "-" no lugar das letras.
# -------------------------------------------------------
def criar_mascara(palavra):
    return ["-" for _ in palavra]

# -------------------------------------------------------
# Função: atualizar_mascara(palavra, mascara, letra)
# Descrição: Atualiza a máscara revelando todas as ocorrências da letra.
# -------------------------------------------------------
def atualizar_mascara(palavra, mascara, letra):
    for i in range(len(palavra)):
        if palavra[i] == letra:
            mascara[i] = letra
    return mascara

# -------------------------------------------------------
# Função: verificar_vitoria(mascara)
# Descrição: Retorna True se o jogador já descobriu todas as letras.
# -------------------------------------------------------
def verificar_vitoria(mascara):
    return "-" not in mascara

# -------------------------------------------------------
# Função principal (main)
# Descrição: Controla o fluxo do jogo e interage com o jogador.
# -------------------------------------------------------
def main():
    print("===== JOGO DA FORCA =====")
    palavra = sortear_palavra()
    mascara = criar_mascara(palavra)
    chances = 8
    letras_tentadas = []

    while chances > 0:
        print("\nPalavra:", " ".join(mascara))
        print(f"Chances restantes: {chances}")
        print(f"Letras já tentadas: {', '.join(letras_tentadas) if letras_tentadas else 'Nenhuma'}")

        letra = input("Digite uma letra: ").lower()

        # Verifica se o usuário digitou apenas uma letra válida
        if len(letra) != 1 or not letra.isalpha():
            print("❌ Digite apenas UMA letra válida.")
            continue

        if letra in letras_tentadas:
            print("⚠️ Você já tentou essa letra!")
            continue

        letras_tentadas.append(letra)

        if letra in palavra:
            print("✅ Boa! A letra existe na palavra.")
            mascara = atualizar_mascara(palavra, mascara, letra)
        else:
            print("❌ Letra incorreta!")
            chances -= 1

        if verificar_vitoria(mascara):
            print("\n🎉 Parabéns! Você venceu!")
            print("A palavra era:", palavra)
            break

    else:
        print("\n💀 Você foi enforcado!")
        print("A palavra correta era:", palavra)

# -------------------------------------------------------
# Ponto de entrada do programa
# -------------------------------------------------------
if __name__ == "__main__":
    main()
