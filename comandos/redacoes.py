import random

with open("comandos/redacoes.txt", encoding='utf-8') as file:
    redacoes = [line.strip() for line in file]

untoldthemes = []


def give_themes():
    global untoldthemes

    if not untoldthemes:
        untoldthemes = redacoes.copy()


    redacoesPosition = random.randrange(len(untoldthemes))
    themes = untoldthemes.pop(redacoesPosition)

    print(themes)


if __name__ == "__main__":
    give_themes()