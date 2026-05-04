"""
Descrição: Remove pontuação, artigos e palavras irrelevantes do texto
"""

import re
import os

# ============================================================
# LISTA DE PALAVRAS A REMOVER
# ============================================================
STOPWORDS = {
    # Artigos
    "o", "a", "os", "as", "um", "uma", "uns", "umas",
    # Preposições
    "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas",
    "por", "para", "com", "sem", "sob", "sobre", "entre", "até",
    "ao", "aos", "à", "às", "pelo", "pela", "pelos", "pelas",
    # Pronomes
    "que", "se", "não", "mais", "como", "mas", "foi", "ele", "ela",
    "eles", "elas", "seu", "sua", "seus", "suas", "isso", "este",
    "esta", "estes", "estas", "esse", "essa", "esses", "essas",
    "aqui", "ali", "lá", "já", "ainda", "também", "apenas",
    # Conjunções / conectivos
    "e", "ou", "nem", "pois", "porque", "quando", "onde", "quem",
    "qual", "quais", "quanto", "sempre", "muito", "bem", "ser",
    "ter", "há", "são", "está", "estão", "tem", "têm", "será",
    "seria", "pode", "podem", "deve", "devem", "além", "após",
    # Números e termos genéricos
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "0",
    "ano", "anos", "vez", "vezes", "cada", "todo", "toda",
    "todos", "todas", "outro", "outra", "outros", "outras",
}


def limpar_texto(texto: str) -> list[str]:
    """
    Realiza a limpeza do texto:
    1. Converte para minúsculas
    2. Remove pontuação e caracteres especiais
    3. Tokeniza (separa em palavras)
    4. Remove stopwords e palavras muito curtas

    Retorna lista de palavras limpas.
    """
    # 1. Minúsculas
    texto = texto.lower()

    # 2. Remove pontuação, números isolados e caracteres especiais
    texto = re.sub(r"[^a-záàãâéêíóôõúüçñ\s]", " ", texto)

    # 3. Tokeniza
    palavras = texto.split()

    # 4. Remove stopwords e palavras com menos de 3 letras
    palavras_limpas = [
        p for p in palavras
        if p not in STOPWORDS and len(p) >= 3
    ]

    return palavras_limpas


# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================
if __name__ == "__main__":
    import sys

    ARQUIVO_ENTRADA = ".txt"
    ARQUIVO_SAIDA   = ".txt"

    if len(sys.argv) > 1:
        ARQUIVO_ENTRADA = sys.argv[1]
    if len(sys.argv) > 2:
        ARQUIVO_SAIDA = sys.argv[2]

    if not os.path.exists(ARQUIVO_ENTRADA):
        raise FileNotFoundError(f"Arquivo não encontrado: {ARQUIVO_ENTRADA}")

    with open(ARQUIVO_ENTRADA, "r", encoding="utf-8") as f:
        texto_bruto = f.read()

    print(f"📥 Palavras antes da limpeza : {len(texto_bruto.split()):,}")

    palavras = limpar_texto(texto_bruto)

    print(f"📤 Palavras após a limpeza   : {len(palavras):,}")
    print(f"🗑️  Palavras removidas         : {len(texto_bruto.split()) - len(palavras):,}")

    # Salva como texto separado por espaços (uma linha)
    with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as f:
        f.write(" ".join(palavras))

    print(f"\n✅ Arquivo limpo salvo em: {ARQUIVO_SAIDA}")