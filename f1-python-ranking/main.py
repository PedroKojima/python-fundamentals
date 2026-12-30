pilotos = {
    "Verstappen": {
        "equipe": "Red Bull",
        "vitorias": 5
    },
    "Hamilton": {
        "equipe": "Ferrari",
        "vitorias": 3
    },
    "Leclerc": {
        "equipe": "Ferrari",
        "vitorias": 4
    },
    "Norris": {
        "equipe": "McLaren",
        "vitorias": 6
    }
}

def total_vitorias_equipe(pilotos):
    try:
        equipe = input("Qual equipe buscada: ").capitalize().strip()
        total = 0
        for nome, dados in pilotos.items():
            if dados["equipe"] == equipe:
                total += dados["vitorias"]
        return (f"A soma das notas da equipe e: {total}")
    except:
        print("erro no input")

def vitorias_por_equipe(pilotos):
    equipes = {}

    for nome, dados in pilotos.items():
        equipe = dados["equipe"]

        if equipe not in equipes:
            equipes[equipe] = 0

        equipes[equipe] += dados["vitorias"]

    return equipes

def ranking_equipes(pilotos):
    rank = sorted(vitorias_por_equipe(pilotos).items(), key = lambda x: x[1], reverse = True)
    campea = max(vitorias_por_equipe(pilotos).items(), key = lambda x: x[1])
    perdedora = min(vitorias_por_equipe(pilotos).items(), key = lambda x: x[1])
    return rank, campea, perdedora

def equipes_acima_da_media(pilotos):
    acima = []
    totais = vitorias_por_equipe(pilotos)

    notas = list(totais.values())
    media = sum(notas) / len(notas)

    for equipe, vitorias in totais.items():
        if vitorias > media:
            acima.append(equipe)

    return acima
        
def estatisticas_equipes(pilotos):
    estatisticas = {}

    for nome, dados in pilotos.items():
        equipe = dados["equipe"]

        if equipe not in estatisticas:
            estatisticas[equipe] = {
                "vitorias": 0,
                "quantidade_pilotos": 0
            }
        vitorias = dados["vitorias"]
        estatisticas[equipe]["vitorias"] += vitorias
        estatisticas[equipe]["quantidade_pilotos"] += 1

    for equipe, dados_equipe in estatisticas.items():
        dados_equipe["media_vitorias"] = dados_equipe["vitorias"] / dados_equipe["quantidade_pilotos"]

    return estatisticas

def ranking_por_equipe(pilotos):
    equipes = {}

    for nome, dados in pilotos.items():
        equipe = dados["equipe"]
        if equipe not in equipes:
            equipes[equipe] = []
        
        equipes[equipe].append(nome)
    for equipe, lista_pilotos in equipes.items():
        rank = sorted(lista_pilotos, key=lambda nome: pilotos[nome]["vitorias"], reverse=True)
        equipes[equipe] = rank

    return equipes

def ranking_pilotos(pilotos):
    rank = sorted(pilotos.items(), key = lambda x: x[1]["vitorias"], reverse = True) #esse eh um dicionario nomes e dados

    nomes = []
    for x in rank:
        nomes.append(x[0])

    vitorias = [x[1]["vitorias"] for x in rank]

    tres = [x[0] for x in rank if x[1]["vitorias"] > 3]

    dobro = [(x[0] , x[1]["vitorias"] * 2) for x in rank]

    pilotos_ferrari = [x[0] for x in rank if x[1]['equipe'] == "Ferrari"]
    
    return rank, nomes, vitorias, tres


