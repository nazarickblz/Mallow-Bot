import random

with open("comandos/space.txt", encoding='utf-8') as file:
    spacefacts = [line.strip() for line in file]

untoldfacts = []


def space_curiosities():
    global untoldfacts

    if not untoldfacts:
        untoldfacts = spacefacts.copy()


    spacecuriosityPosition = random.randrange(len(untoldfacts))
    spacecuriosity = untoldfacts.pop(spacecuriosityPosition)

    print(spacecuriosity)


if __name__ == "__main__":
    space_curiosities()