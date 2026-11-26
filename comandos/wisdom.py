import random

with open("comandos/wisdomlist.txt", encoding='utf-8') as file:
    wisdoms = [line.strip() for line in file]

untoldknowledge = []


def give_wisdom():
    global untoldknowledge

    if not untoldknowledge:
        untoldknowledge = wisdoms.copy()


    wisdomPosition = random.randrange(len(untoldknowledge))
    wisdom = untoldknowledge.pop(wisdomPosition)

    print(wisdom)


if __name__ == "__main__":
    give_wisdom()