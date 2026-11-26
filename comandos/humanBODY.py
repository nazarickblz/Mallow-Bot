import random

with open("comandos/humanBODY.txt", encoding='utf-8') as file:
    bodyknowledge = [line.strip() for line in file]

untoldCuriosities = []


def human_facts():
    global untoldCuriosities

    if not untoldCuriosities:
        untoldCuriosities = bodyknowledge.copy()


    bodyCuriositesPosition = random.randrange(len(untoldCuriosities))
    bodyCuriosites = untoldCuriosities.pop(bodyCuriositesPosition)

    print(bodyCuriosites)


if __name__ == "__main__":
    human_facts()