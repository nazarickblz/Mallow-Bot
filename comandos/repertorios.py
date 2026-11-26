import random

with open("comandos/repertorioslist.txt", encoding='utf-8') as file:
    fundaments = [line.strip() for line in file]

untoldrepertories = []


def give_repertories():
    global untoldrepertories

    if not untoldrepertories:
        untoldrepertories = fundaments.copy()


    fundamentsPosition = random.randrange(len(untoldrepertories))
    repertory = untoldrepertories.pop(fundamentsPosition)

    print(repertory)


if __name__ == "__main__":
    give_repertories()