import json
import re

from google import genai
from interfaces.simulation_world_interface import create_simulation
from behaviors.behavior_list_settings import get_behavior_list
from behaviors.behaviors import AtPos
import behaviors.behaviors as behaviors
import planner.planner as planner
from interfaces.py_trees_interface import PyTree

# Desativar somente a geração gráfica incompatível
PyTree.save_fig = lambda self, *args, **kwargs: None

MODEL = "gemini-3.5-flash-lite"
OBJECTS = ["blue cube", "green cube", "red cube"]

# Conectar ao Gemini usando a chave já configurada no Windows
client = genai.Client()

def interpret_command(command):
    prompt = f"""
Você é o interpretador de comandos de um sistema de manipulação de cubos.

Objetos disponíveis: {OBJECTS}
Relações permitidas: on, in

Interprete o comando do usuário e responda SOMENTE com JSON válido:
{{
  "target_object": "blue cube",
  "relation": "on",
  "relative_object": "green cube"
}}

Regras:
- target_object é o cubo que será movido.
- relative_object é o cubo de destino.
- relation deve ser on ou in.
- Use somente os nomes exatos dos objetos disponíveis.
- Não invente objetos.
- Se o pedido não corresponder a uma tarefa suportada, retorne:
  {{"error": "Comando não suportado"}}

Comando do usuário: {command}
"""
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "temperature": 0.1,
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    if "error" in result:
        raise ValueError(result["error"])

    target = result["target_object"]
    relative = result["relative_object"]
    relation = result["relation"]

    if target not in OBJECTS or relative not in OBJECTS:
        raise ValueError("O Gemini retornou um objeto desconhecido.")

    if target == relative:
        raise ValueError("Um cubo não pode ser colocado sobre si mesmo.")

    if relation not in ["on", "in"]:
        raise ValueError("Relação não permitida.")

    return target, relation, relative


def main():
    print("\n===================================")
    print(" BETR-XP + GEMINI")
    print("===================================")
    print("Cubos disponíveis:", ", ".join(OBJECTS))
    print("Exemplo: coloque o cubo vermelho sobre o azul")
    print("Digite 'sair' para encerrar.\n")

    while True:
        command = input("Seu comando: ").strip()

        if command.lower() == "sair":
            break

        if not command:
            continue

        try:
            # 1. Gemini interpreta o comando
            target, relation, relative = interpret_command(command)

            print("\nInterpretação do Gemini:")
            print(f"Mover: {target}")
            print(f"Destino: {relation} {relative}")

            # 2. Criar o ambiente virtual
            world, cfree = create_simulation(OBJECTS)

            world.set_object_position("blue cube", [0.40, 0.00, 0.025])
            world.set_object_position("green cube", [0.50, 0.00, 0.025])
            world.set_object_position("red cube", [0.60, 0.00, 0.025])

            # 3. Criar o objetivo BETR-XP
            behavior_list = get_behavior_list(
                objects=OBJECTS,
                relations=["on", "in"]
            )

            goal = AtPos(
                name=f"{target} {relation} {relative}",
                parameters={
                    "not": False,
                    "target_object": target,
                    "relation": relation,
                    "relative_object": relative
                },
                world_interface=world
            )

            # 4. Planejar e executar a simulação
            print("\nPlanejando e executando...")
            bt, tree = planner.plan(
                world_interface=world,
                behaviors=behaviors,
                goals=[goal],
                behavior_lists=behavior_list
            )

            print("\n=== RESULTADO ===")
            print(tree)

            print("\n=== POSIÇÕES FINAIS ===")
            for obj in OBJECTS:
                print(obj, ":", world.object_positions[obj])

            print("\nTarefa processada!\n")

        except Exception as error:
            print("\nNão foi possível concluir a tarefa:", error)
            print("Tente reformular o comando.\n")


if __name__ == "__main__":
    main()
