from pathlib import Path
import webbrowser

PASTA = Path(__file__).parent / "diagramas"
PASTA.mkdir(exist_ok=True)

ESTILO = """
<style>
text { font-family: Arial, sans-serif; fill: #222; }
.titulo { font-size: 25px; font-weight: bold; }
.subtitulo { font-size: 17px; }
.ponto { fill: #fff; stroke: #111; stroke-width: 2; }
.medicao { fill: #dceeff; stroke: #111; stroke-width: 2; }
.rotulo { font-size: 16px; font-weight: bold; }
.luminaria { fill: #ddd; stroke: #333; stroke-width: 2; }
.tracejado { fill: none; stroke: #555; stroke-width: 1.5; stroke-dasharray: 7 5; }
</style>
"""

def inicio(titulo, descricao):
    return f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="100%" viewBox="0 0 900 650">
    {ESTILO}
    <text x="450" y="42" text-anchor="middle" class="titulo">{titulo}</text>
    <text x="450" y="72" text-anchor="middle" class="subtitulo">{descricao}</text>
    '''

def ponto(x, y, nome, dx=10, dy=-10):
    return f'''
    <circle cx="{x}" cy="{y}" r="7" class="medicao"/>
    <text x="{x+dx}" y="{y+dy}" class="rotulo">{nome}</text>
    '''

def luminaria(x, y, raio=8):
    return f'<circle cx="{x}" cy="{y}" r="{raio}" class="ponto"/>'

def ambiente(x=100, y=120, largura=700, altura=430):
    return f'<rect x="{x}" y="{y}" width="{largura}" height="{altura}" fill="white" stroke="#222" stroke-width="3"/>'

def diagrama_a1():
    s = inicio(
        "NHO 11 - Figura A1",
        "Duas ou mais fileiras regulares de luminárias"
    )
    s += ambiente()

    # Malha ilustrativa de luminárias, conforme a configuração A1
    for y in range(150, 531, 54):
        for x in range(130, 771, 80):
            s += luminaria(x, y)

    # Pontos P: cantos opostos
    s += ponto(115, 135, "P1", 12, 0)
    s += ponto(785, 535, "P2", -35, -12)

    # Pontos Q: lados opostos superior e inferior
    s += ponto(395, 135, "Q1")
    s += ponto(455, 135, "Q2")
    s += ponto(455, 535, "Q3")
    s += ponto(515, 535, "Q4")

    # Pontos T: lados opostos esquerdo e direito
    s += ponto(130, 285, "T1", 12, -8)
    s += ponto(130, 335, "T2", 12, 18)
    s += ponto(770, 385, "T3", -42, -8)
    s += ponto(770, 435, "T4", -42, 18)

    # Pontos R: dois conjuntos centrais de quatro pontos
    pontos_r = [
        (395, 230, "R3"), (455, 230, "R4"),
        (395, 285, "R4a"), (455, 285, "R1"),
        (395, 390, "R8"), (455, 390, "R7"),
        (395, 445, "R6"), (455, 445, "R5")
    ]
    for x, y, nome in pontos_r:
        s += ponto(x, y, nome)

    s += '''
    <text x="450" y="590" text-anchor="middle" class="subtitulo">
    Grupos: R (8 pontos), Q (4 pontos), T (4 pontos), P (2 pontos)
    </text>
    </svg>'''
    return s

def diagrama_a2():
    s = inicio(
        "NHO 11 - Figura A2",
        "Área retangular com luminária central"
    )
    s += ambiente(250, 115, 400, 430)

    # Divisões diagonais e centrais da figura oficial
    s += '''
    <path d="M250 115 L650 545 M650 115 L250 545" class="tracejado"/>
    <path d="M450 115 L450 545 M250 330 L650 330" class="tracejado"/>
    <path d="M250 115 L450 330 L650 115 M250 545 L450 330 L650 545"
    class="tracejado"/>
    <circle cx="450" cy="330" r="11" class="ponto"/>
    <text x="465" y="320" class="rotulo">Luminária</text>
    '''

    s += ponto(350, 222, "P1")
    s += ponto(550, 222, "P2")
    s += ponto(350, 438, "P3")
    s += ponto(550, 438, "P4")

    s += '''
    <text x="450" y="590" text-anchor="middle" class="subtitulo">
    Medir os quatro pontos P e calcular a média aritmética
    </text>
    </svg>'''
    return s

def diagrama_a3():
    s = inicio(
        "NHO 11 - Figura A3",
        "Área retangular com uma única fileira de luminárias"
    )
    s += ambiente(100, 120, 700, 430)

    # Fileira horizontal de luminárias
    for x in range(150, 751, 100):
        s += f'<rect x="{x-30}" y="325" width="60" height="18" class="luminaria"/>'

    # Pontos P nas extremidades
    s += ponto(120, 400, "P1", 12, 0)
    s += ponto(780, 180, "P2", -38, -12)

    # Oito pontos Q distribuídos em torno da fileira
    pontos_q = [
        (300, 210, "Q1"), (350, 210, "Q2"),
        (500, 210, "Q3"), (550, 210, "Q4"),
        (400, 460, "Q5"), (450, 460, "Q6"),
        (650, 460, "Q7"), (700, 460, "Q8")
    ]

    for x, y, nome in pontos_q:
        s += ponto(x, y, nome)

    # Regiões tracejadas de referência
    s += '''
    <path d="M250 120 L250 325 L350 325 L350 120" class="tracejado"/>
    <path d="M450 120 L450 325 L550 325 L550 120" class="tracejado"/>
    <path d="M350 343 L350 550 L450 550 L450 343" class="tracejado"/>
    <path d="M600 343 L600 550 L700 550 L700 343" class="tracejado"/>
    '''

    s += '''
    <text x="450" y="590" text-anchor="middle" class="subtitulo">
    Grupos: Q (8 pontos) e P (2 pontos)
    </text>
    </svg>'''
    return s

def gerar_e_abrir_diagrama(metodo):
    diagramas = {
        "1": ("metodo_1.svg", diagrama_a1),
        "2": ("metodo_2.svg", diagrama_a2),
        "3": ("metodo_3.svg", diagrama_a3)
    }

    if str(metodo) not in diagramas:
        raise ValueError("Método não disponível.")

    nome, funcao = diagramas[str(metodo)]
    arquivo = PASTA / nome
    arquivo.write_text(funcao(), encoding="utf-8")
    webbrowser.open(arquivo.resolve().as_uri())
    return arquivo

