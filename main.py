from comandos.jokes import tell_a_joke
from comandos.wisdom import give_wisdom
from comandos.ulquiorra import ulquiorra
from comandos.repertorios import give_repertories
from comandos.flowey import flowey
from comandos.tesla import tesla
from comandos.top import top_player
from comandos.redacoes import give_themes
from comandos.estufa import efeitoEstufa
from comandos.inconfidencia import inconfidence
from comandos.dnaRNA import dna
from comandos.masMAIS import mais
from comandos.physics import speed
from comandos.humanBODY import human_facts
from comandos.space import space_curiosities
from comandos.solarsystem import solar_sistema
from comandos.airconditioner import arcondicionado


##Códigos de cor ANSI de 256 cores: "\033[38;5;Nm" pinta o texto com a cor número N (de 0 a 255). RESET volta ao normal
def cor(n):
    return f"\033[38;5;{n}m"

RESET = "\033[0m"
BOLD = "\033[1m"

##Paleta: tons de mar (aqua -> azul) com detalhes em areia e dourado
BANNER_GRADIENT = [cor(86), cor(80), cor(74), cor(68), cor(67)]
BORDER = cor(67)      # azul acinzentado
HEADER = cor(223)     # creme
COMMAND = cor(179)    # dourado suave
GREETING = cor(222)   # areia
PROMPT = cor(114)     # verde menta
ARROW = cor(80)       # turquesa
ERROR = cor(203)      # coral
MUTED = cor(244)      # cinza

##Cada comando tem: o texto que você digita, uma descrição curtinha pra tabela e a função que ele executa
commands = [
    ("Conte uma piada", "Conta uma piada", tell_a_joke),
    ("Cite algum pensador", "Mostra uma citação", give_wisdom),
    ("Qual é o melhor personagem de Bleach?", "A resposta definitiva", ulquiorra),
    ("Cite um repertório para o enem", "Dá um repertório sociocultural", give_repertories),
    ("Como uma flor se parece?", "Uma flor muito simpática", flowey),
    ("Qual é o homem mais inteligente do mundo?", "(Segundo Einstein)", tesla),
    ("Toque uma música bem top", "Toca uma música bem top", top_player),
    ("Escolha um tema para redação", "Escolhe um tema aleatório", give_themes),
    ("O que é o Efeito Estufa e por que ele é importante?", "Definição", efeitoEstufa),
    ("Qual foi o principal motivo da inconfidência mineira?", "Definição", inconfidence),
    ("Qual a diferença entre RNA e DNA?", "Diferença", dna),
    ("Qual a diferença entre mas e mais?", "diferença", mais),
    ("Qual é a fórmula da velocidade média e um exemplo prático?", "definição física",speed),
    ("Conte uma curiosidade sobre o corpo humano", "curiosidade", human_facts),
    ("Conte uma curiosidade sobre o espaço", "curiosidade",space_curiosities),
    ("Como o sistema solar funciona?", "curiosidade", solar_sistema),
    ("Como o ar condicionado consegue esfriar um ambiente?", "curiosidade", arcondicionado)

]

##Aqui ficam armazenados o comando que você dá para o bot e a tarefa que ele vai executar
command_list = {name.lower(): func for name, _, func in commands}

BANNER = [
    r"  __  __    _    _     _     _____        __  ____   ___ _____ ",
    r" |  \/  |  / \  | |   | |   / _ \ \      / / | __ ) / _ \_   _|",
    r" | |\/| | / _ \ | |   | |  | | | \ \ /\ / /  |  _ \| | | || |  ",
    r" | |  | |/ ___ \| |___| |__| |_| |\ V  V /   | |_) | |_| || |  ",
    r" |_|  |_/_/   \_\_____|_____\___/  \_/\_/    |____/ \___/ |_|  ",
]


def show_banner():
    ##Cada linha do título pega uma cor da lista, aí vira um degradê
    print()
    for line, color in zip(BANNER, BANNER_GRADIENT):
        print(color + BOLD + line + RESET)
    print(f"\n{MUTED}{'─' * 62}{RESET}")
    print(f"{GREETING}Saudações mestre, eu sou um robô feito para obedecer ordens e realizar comandos.{RESET}\n")


def show_table():
    ##A largura de cada coluna é o tamanho do maior texto dela, assim a tabela se ajusta sozinha quando você adicionar comandos novos
    rows = [(name, desc) for name, desc, _ in commands]
    rows += [("ajuda", "Mostra esta tabela de novo"), ("sair", "Encerra o bot")]
    w1 = max(len(r[0]) for r in rows)
    w2 = max(len(r[1]) for r in rows)

    top = f"┌{'─' * (w1 + 2)}┬{'─' * (w2 + 2)}┐"
    mid = f"├{'─' * (w1 + 2)}┼{'─' * (w2 + 2)}┤"
    bot = f"└{'─' * (w1 + 2)}┴{'─' * (w2 + 2)}┘"
    bar = f"{BORDER}│{RESET}"

    print(BORDER + top + RESET)
    print(f"{bar} {HEADER}{BOLD}{'Comando'.ljust(w1)}{RESET} {bar} {HEADER}{BOLD}{'O que faz'.ljust(w2)}{RESET} {bar}")
    print(BORDER + mid + RESET)
    for name, desc in rows:
        print(f"{bar} {COMMAND}{name.ljust(w1)}{RESET} {bar} {desc.ljust(w2)} {bar}")
    print(BORDER + bot + RESET)
    print()


show_banner()
show_table()

##Essa parte vai ser executada pra sempre (até você digitar "sair"). O command vai ser igual ao input que o usuário der pro bot. Aí a variável func vai pegar esse input guardado no command e olhar o valor dele no dicionário. Quando isso acontecer, se existir um valor dentro da função é porque esse comando existe e ele vai ser executado pelo bot. Se não existir, o bot vai printar comando inválido
while True:
    command = input(f"{PROMPT}{BOLD}Qual é o seu comando ou pergunta?{RESET}\n{ARROW}> {RESET}").strip().lower()

    if command == "sair":
        print(f"{GREETING}Até logo, mestre!{RESET}")
        break

    if command == "ajuda":
        print()
        show_table()
        continue

    func = command_list.get(command)

    if func:
        print()
        func()
        print()

    else:
        print(f"{ERROR}Comando inválido. Digite 'ajuda' para ver a lista.{RESET}\n")
