from flask import Flask, render_template, request
import csv
import os

import pandas as pd

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOSSES_CSV = os.path.join(BASE_DIR, "bosses_combate.csv")
EQUIPMENT_CSV = os.path.join(BASE_DIR, "equipamentos_combate.csv")

BOSS_ALIASES = {"hammer of justice": "Gerson Boom"}

def criar_csvs_iniciais():
    dados_bosses = """id,nome,capitulo,tipo,hp,atq,def,shadow_crystal,recompensa_principal,trilha_sonora
1,Jevil,1,Secreto / Shadow Crystal,3500,6,5,True,Jevilstail / Devilsknife,THE WORLD REVOLVING
2,King,1,Final de Capítulo,3000,5,0,False,Progressão na história,Chaos King
3,Spamton,2,Minichefe,1600,6,0,False,Não cadastrado,BIG SHOT
4,Spamton NEO,2,Final / Shadow Crystal,4802,7,3,True,Shadow Crystal / Dealer's Ribbon / Dealmaker / PuppetScarf,BIG SHOT
5,Queen,2,Chefe de Capítulo,3500,6,2,False,Progressão na história,Attack of the Killer Queen
6,GIGA Queen,2,Final (Arcade),2500,7,4,False,Progressão na história,Knock You Down !!
7,Tenna,3,Chefe de Capítulo,4200,7,3,False,TV Remote / TennaTie,TV Time
8,Knight,3,Secreto / Shadow Crystal,5500,9,6,True,Black Knife,Black Knife
9,Titan,4,Final de Capítulo,6000,8,5,False,Guard's Shard,GUARDIAN
10,Hammer of Justice,4,Secreto / Shadow Crystal,4600,7,4,True,Justice Badge / JusticeAxe,Hammer of Justice
11,Flowery,5,Chefe de Capítulo,7000,9,7,False,Flower Crown,Flower Man
12,Pink,5,Secreto / Shadow Crystal,4500,7,4,True,Pink Ribbon,Cutie Mew Mew Magic"""

    # LISTA COMPLETA DE EQUIPAMENTOS EXPANDIDA
    dados_equipamentos = """id,nome,tipo_item,subtipo,atq,def,mag,preco,capitulo_obtencao,efeito_combate,quem_equipa
1,Wood Blade,Arma,Espada,0,0,0,N/C,1,Arma inicial de Kris,Kris
2,Spookysword,Arma,Espada,2,0,0,200 D$,1,Spookiness UP,Kris
3,BounceBlade,Arma,Espada,3,1,0,N/C,1,Aumenta +1 DEF ao defender,Kris
4,MechaSaber,Arma,Espada,5,0,0,250 D$,2,Annoying,Kris
5,TwistedSwd,Arma,Espada,16,0,0,N/C,2,Aumenta Trance na Rota Alternativa,Kris
6,Mane Ax,Arma,Machado,0,0,0,N/C,1,Arma inicial de Susie,Susie
7,Brave Ax,Arma,Machado,2,0,0,150 D$,1,Guts UP,Susie
8,AutoAxe,Arma,Machado,4,0,0,250 D$,2,BadIdea,Susie
9,Devilsknife,Arma,Machado/Foice,5,0,0,N/C,1,Reduz custo de TP de Spells em 10%,Susie
10,Red Scarf,Arma,Cachecol,0,0,0,N/C,1,Arma inicial de Ralsei,Ralsei
11,DaintyScarf,Arma,Cachecol,1,0,2,200 D$,1,Fluffiness UP,Ralsei
12,FiberScarf,Arma,Cachecol,2,0,2,N/C,1,Nenhum,Ralsei
13,PuppetScarf,Arma,Cachecol,4,0,-3,N/C,2,Alto ATQ mas penaliza Magia,Ralsei
14,FreezeRing,Arma,Anel,0,0,4,N/C,2,Permite conjurar SnowGrave,Noelle
15,ThornRing,Arma,Anel,10,0,0,N/C,2,Drena HP e reduz custo de TP,Noelle
16,Bandage,Armadura,Acessório,0,1,0,N/C,1,Item inicial de cura passiva,Todos
17,Amber Card,Armadura,Carta,0,1,0,100 D$,1,Nenhum,Todos
18,White Ribbon,Armadura,Fita,0,2,0,N/C,1,Aumenta chance de ser alvo,Todos
19,Iron Shackles,Armadura,Algemas,1,1,0,N/C,1,Aumenta ataque e defesa leve,Todos
20,Chain Mail,Armadura,Armadura,0,3,0,N/C,1,Nenhum,Todos
21,Silver Card,Armadura,Carta,0,2,0,250 D$,1,Aumenta ganho de Dark Dollars,Todos
22,Silver Watch,Armadura,Acessório,0,2,0,300 D$,1,Aumenta efeito de Graze,Todos
23,Jevilstail,Armadura,Repelente,2,2,2,N/C,1,Aumenta ATQ, DEF e MAG simultaneamente,Todos
24,B.ShotBowtie,Armadura,Gravata,1,2,1,300 D$,2,Aumenta ATQ / DEF / MAG,Todos
25,RoyalPin,Armadura,Broche,0,3,1,1000 D$,2,Aumenta defesa e magia,Todos
26,Dealmaker,Armadura,Óculos,0,5,5,N/C,2,Aumenta D$ em +30% / Alta resistência,Todos
27,Shadow Mantle,Armadura,Manto,0,10,0,N/C,1,Reduz dano de elementos Dark/Star,Todos
28,Pink Ribbon,Armadura,Fita,0,1,0,N/C,2,Aumenta o raio de Graze no SOUL,Todos
29,TwinRibbon,Armadura,Fita,0,3,0,N/C,2,Maior alcance de Graze,Todos
30,BlueRibbon,Armadura,Fita,0,2,1,N/C,2,Aumenta eficácia de curas recebidas,Todos
31,SpikeShackle,Armadura,Algemas,3,1,0,N/C,2,Aumenta ataque bruto,Todos
32,SpikeBand,Armadura,Bracelete,2,2,0,N/C,2,Equilíbrio de ataque e defesa,Todos
33,SkyMantle,Armadura,Manto,0,8,0,N/C,2,Reduz dano Elec/Holy,Todos
34,Waferguard,Armadura,Escudo,0,4,0,N/C,2,Reduz impacto físico pesado,Todos
35,GreenApron,Armadura,Avental,0,2,0,100 F$,1,Recupera HP ao usar Defend,Todos
36,SethSpecs,Armadura,Óculos,0,2,2,N/C,2,Aumenta tempo de invencibilidade,Todos
37,Mannequin,Armadura,Acessório,0,3,0,N/C,2,Resistência a ataques Puppet/Cat,Todos
38,TrueTie,Armadura,Gravata,0,4,0,N/C,2,Reduz dano de fantoches,Todos
39,TennaTie,Armadura,Gravata,2,3,0,N/C,3,Aumenta poder em batalhas de chefe,Todos
40,TensionBow,Armadura,Acessório,0,2,0,N/C,2,Aumenta ganho de TP no Graze,Todos"""

    with open(BOSSES_CSV, "w", encoding="utf-8") as f:
        f.write(dados_bosses)
    with open(EQUIPMENT_CSV, "w", encoding="utf-8") as f:
        f.write(dados_equipamentos)

def carregar_dados():
    bosses = []
    with open(BOSSES_CSV, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["alias"] = BOSS_ALIASES.get(row["nome"].strip().lower(), "")
            bosses.append(row)

    equipamentos = []
    with open(EQUIPMENT_CSV, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            equipamentos.append(row)
            
    return bosses, equipamentos


def eh_item_unico(item):
    return item["preco"].strip().lower() in ("n/c", "nc", "")


RECOMPENSAS_SECRETAS_POR_BOSS = {
    "jevil": {"jevilstail", "devilsknife"},
    "spamton neo": {"dealmaker", "puppetscarf"},
    "gerson boom": {"justiceaxe"},
}


def recompensas_do_boss_secreto(boss):
    if "Secreto" not in boss["tipo"] and "Shadow Crystal" not in boss["tipo"]:
        return set()
    nome_boss = boss["nome"].strip().lower()
    nome_origem = BOSS_ALIASES.get(nome_boss, nome_boss).lower()
    recompensas = {
        recompensa.strip().lower()
        for recompensa in boss["recompensa_principal"].split("/")
        if recompensa.strip()
    }
    recompensas.update(RECOMPENSAS_SECRETAS_POR_BOSS.get(nome_origem, set()))
    return recompensas


def filtrar_itens_disponiveis(
    equipamentos, personagem, capitulo, recompensas_boss_atual, usados=None
):
    usados = usados or set()
    return [
        item
        for item in equipamentos
        if int(item["capitulo_obtencao"]) <= capitulo
        and item["quem_equipa"].strip().lower() in (personagem.lower(), "todos")
        and item["nome"].strip().lower() not in recompensas_boss_atual
        and not (eh_item_unico(item) and item["nome"] in usados)
    ]


FOCOS_BATALHA = {
    "ataque": "atq",
    "defesa": "def",
    "magia": "mag",
}


def analisar_bosses(bosses, equipamentos):
    personagens_party = ("Kris", "Susie", "Ralsei")
    categorias = (
        ("Defensivo", "def"),
        ("Magia", "mag"),
        ("Ataque", "atq"),
    )
    equipamentos_df = pd.DataFrame(equipamentos)
    for atributo in ("atq", "def", "mag", "capitulo_obtencao"):
        equipamentos_df[atributo] = pd.to_numeric(
            equipamentos_df[atributo], errors="raise"
        )
    equipamentos_df["nome_normalizado"] = (
        equipamentos_df["nome"].str.strip().str.lower()
    )
    equipamentos_df["tipo_normalizado"] = (
        equipamentos_df["tipo_item"].str.strip().str.lower()
    )
    equipamentos_df["equipavel_por"] = (
        equipamentos_df["quem_equipa"].str.strip().str.lower()
    )
    equipamentos_df["item_unico"] = (
        equipamentos_df["preco"].str.strip().str.lower().isin(("n/c", "nc", ""))
    )
    analise = []

    for boss in bosses:
        capitulo = int(boss["capitulo"])
        recompensas_boss_atual = recompensas_do_boss_secreto(boss)
        itens_do_capitulo = equipamentos_df[
            (equipamentos_df["capitulo_obtencao"] <= capitulo)
            & ~equipamentos_df["nome_normalizado"].isin(recompensas_boss_atual)
        ]
        pontuacoes = {}

        for nome_categoria, atributo in categorias:
            usados = set()
            pontuacao = 0

            for personagem in personagens_party:
                itens = itens_do_capitulo[
                    itens_do_capitulo["equipavel_por"].isin(
                        (personagem.lower(), "todos")
                    )
                    & ~itens_do_capitulo["nome"].isin(usados)
                ]
                for tipo_item in ("Arma", "Armadura"):
                    candidatos = itens[
                        itens["tipo_normalizado"] == tipo_item.lower()
                    ].sort_values(atributo, ascending=False, kind="stable")
                    quantidade = 2 if tipo_item == "Armadura" else 1
                    for _, item in candidatos.head(quantidade).iterrows():
                        pontuacao += int(item[atributo])
                        if bool(item["item_unico"]):
                            usados.add(item["nome"])

            pontuacoes[nome_categoria] = pontuacao

        maior_pontuacao = max(pontuacoes.values(), default=0)
        melhor_categoria = [
            categoria
            for categoria, pontuacao in pontuacoes.items()
            if pontuacao == maior_pontuacao
        ]
        analise.append({
            "nome": boss["nome"],
            "capitulo": capitulo,
            "pontuacoes": pontuacoes,
            "barras": {
                categoria: round(pontuacao / maior_pontuacao * 100)
                if maior_pontuacao else 0
                for categoria, pontuacao in pontuacoes.items()
            },
            "melhor_categoria": " / ".join(melhor_categoria),
        })

    return analise


@app.route("/", methods=["GET", "POST"])
def index():
    if not os.path.exists(BOSSES_CSV) or not os.path.exists(EQUIPMENT_CSV):
        criar_csvs_iniciais()

    bosses, equipamentos = carregar_dados()
    personagens = ["Kris", "Susie", "Ralsei", "Noelle", "Party"]

    resultado = None
    boss_info = None

    if request.method == "POST":
        nome_boss = request.form.get("boss", "")
        nome_personagem = request.form.get("personagem", "")
        foco = request.form.get("foco", "ataque")
        focos_party = {
            personagem: request.form.get(f"foco_{personagem.lower()}", "ataque")
            for personagem in ("Kris", "Susie", "Ralsei")
        }

        if foco not in FOCOS_BATALHA:
            return "Tipo de foco inválido.", 400
        if any(valor not in FOCOS_BATALHA for valor in focos_party.values()):
            return "Tipo de foco inválido para um membro da Party.", 400

        boss_escolhido = next((b for b in bosses if b["nome"] == nome_boss), None)
        if boss_escolhido:
            boss_info = boss_escolhido
            capitulo_boss = int(boss_escolhido["capitulo"])
            boss_atq = int(boss_escolhido["atq"])
            is_secreto = "Secreto" in boss_escolhido["tipo"]
            recompensas_boss_atual = recompensas_do_boss_secreto(boss_escolhido)

            def itens_disponiveis(personagem, usados=None):
                return filtrar_itens_disponiveis(
                    equipamentos,
                    personagem,
                    capitulo_boss,
                    recompensas_boss_atual,
                    usados,
                )

            def pontuar_item(item, foco_item):
                atributo_principal = FOCOS_BATALHA[foco_item]
                atributos_secundarios = {
                    "ataque": ("mag", "def"),
                    "defesa": ("mag", "atq"),
                    "magia": ("atq", "def"),
                }
                atributo_secundario, atributo_terciario = atributos_secundarios[foco_item]
                score = [
                    int(item[atributo_principal]),
                    int(item[atributo_secundario]),
                    int(item[atributo_terciario]),
                ]
                if foco_item == "magia" and "custo de tp" in item["efeito_combate"].lower():
                    score[0] += 5
                return tuple(score)

            def pontuar_armadura(armadura, foco_item):
                score = list(pontuar_item(armadura, foco_item))
                efeito = armadura["efeito_combate"].lower()
                if (
                    foco_item == "defesa"
                    and is_secreto
                    and ("sombra" in efeito or "resistência" in efeito or "dark/star" in efeito)
                ):
                    score[0] += 10
                if (
                    foco_item == "defesa"
                    and boss_atq >= 7
                    and int(armadura["def"]) >= 5
                ):
                    score[0] += 8
                return tuple(score)

            def montar_setup(personagem, foco_item, usados=None, party=False):
                usados = usados if usados is not None else set()
                itens = itens_disponiveis(personagem, usados)
                armas = [eq for eq in itens if eq["tipo_item"].strip().lower() == "arma"]
                armas_ordenadas = sorted(
                    armas,
                    key=lambda item: pontuar_item(item, foco_item),
                    reverse=True,
                )
                melhor_arma = armas_ordenadas[0] if armas_ordenadas else None
                if melhor_arma and eh_item_unico(melhor_arma):
                    usados.add(melhor_arma["nome"])

                armaduras = [
                    eq
                    for eq in itens_disponiveis(personagem, usados)
                    if eq["tipo_item"].strip().lower() == "armadura"
                ]
                armaduras_ordenadas = sorted(
                    armaduras,
                    key=lambda item: pontuar_armadura(item, foco_item),
                    reverse=True,
                )
                armaduras_setup = armaduras_ordenadas[:2]
                for armadura in armaduras_setup:
                    if eh_item_unico(armadura):
                        usados.add(armadura["nome"])

                return {
                    "personagem": personagem,
                    "foco": foco_item,
                    "arma": melhor_arma,
                    "alternativa_arma": (
                        armas_ordenadas[1] if len(armas_ordenadas) > 1 and not party else None
                    ),
                    "armadura": armaduras_setup[0] if armaduras_setup else None,
                    "segunda_armadura": armaduras_setup[1] if len(armaduras_setup) > 1 else None,
                }

            if nome_personagem == "Party":
                usados = set()
                resultado_party = []
                for personagem in ("Kris", "Susie", "Ralsei"):
                    foco_membro = focos_party[personagem]
                    setup = montar_setup(personagem, foco_membro, usados, party=True)
                    resultado_party.append(setup)

                resultado = {
                    "personagem": "Party",
                    "membros": resultado_party,
                    "focos": focos_party,
                }
            else:
                if nome_personagem not in personagens:
                    return "Personagem inválido.", 400
                resultado = montar_setup(nome_personagem, foco)

    return render_template(
        "index.html",
        bosses=bosses,
        personagens=personagens,
        resultado=resultado,
        boss_info=boss_info,
        pagina="recomendacao",
        focos_batalha=FOCOS_BATALHA,
        foco_selecionado=foco if request.method == "POST" else "ataque",
        focos_party=focos_party if request.method == "POST" else {
            "Kris": "ataque",
            "Susie": "ataque",
            "Ralsei": "ataque",
        },
    )


@app.route("/analise")
def analise():
    if not os.path.exists(BOSSES_CSV) or not os.path.exists(EQUIPMENT_CSV):
        criar_csvs_iniciais()

    bosses, equipamentos = carregar_dados()
    return render_template(
        "index.html",
        pagina="analise",
        analise_bosses=analisar_bosses(bosses, equipamentos),
    )


if __name__ == "__main__":
    app.run(debug=True)