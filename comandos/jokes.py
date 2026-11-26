import random

with open("comandos/jokelist.txt", encoding='utf-8') as file:
    jokes = [line.strip() for line in file]

untoldjokes = []


def tell_a_joke():
    global untoldjokes

    if not untoldjokes:
        untoldjokes = jokes.copy()
##Essa parte de cima vai checar uma condição. Uma variável com valor é True pro python e se for nula ela é falsa. O esquema é tipo assim: if "not untold_jokes" for True, executa esse trem aí. Então se a lista for vazia, o if considera a considera a condição verdadeira e executa. Quando ele fizer isso, ele só vai copiar as piadas e arrumar dentro da lista


    jokePosition = random.randrange(len(untoldjokes))
    joke = untoldjokes.pop(jokePosition)
##len(untoldjokes) vai ver quantos elementos tem dentro da lista, ou seja, quantas piadas ainda restam. O random.randrange escolhe um valor aleatório dentro do que sobrou. Então eu crio uma variável nova que vale untoldjokes.pop(index). Esse pop vai tirar o valor aleatório que a random escolheu e vai retornar ele. Então joke vai pasasr a valer uma piada e ela vai ser removida da lista, então não pode ser puxada de novo.


    print(joke)


if __name__ == "__main__":
    tell_a_joke()