import tiktoken 

enc = tiktoken.encoding_for_model("gpt-4o-mini")

def analisa_frases(texto:str, idioma:str):
    ids = enc.encode(texto)
    print(f"\n--- {idioma} ---")
    print(f"Frase {texto} ")
    print(f"Quantidade de tokens: {len(ids)}")
    print(f"Lista de ID's: {ids}")

    print("\nTokens decodificados:")
    for i in ids:
        frag = enc.decode([i])
        print(
            f"Token ID: {i}, Fragmento: {frag!r}"
        )
    return len(ids)

frase_ingles = "Artificial intelligence is powerful"
frase_portugues = "Inteligência artificial é poderosa"

tokens_ingles = analisa_frases(frase_ingles, "Inglês")
tokens_portugues = analisa_frases(frase_portugues, "Português")


print("\nComparação:")

if tokens_ingles > tokens_portugues:
    diferenca = tokens_ingles - tokens_portugues
    percentual = (diferenca / tokens_portugues) * 100

    print("O inglês gastou mais tokens.")
    print(f"Diferença: {diferenca} token(s)")
    print(f"Diferença percentual: {percentual:.2f}%")

elif tokens_portugues > tokens_ingles:
    diferenca = tokens_portugues - tokens_ingles
    percentual = (diferenca / tokens_ingles) * 100

    print("O português gastou mais tokens.")
    print(f"Diferença: {diferenca} token(s)")
    print(f"Diferença percentual: {percentual:.2f}%")

else:
    print("As duas frases gastaram a mesma quantidade de tokens.")
    print("Diferença percentual: 0.00%")