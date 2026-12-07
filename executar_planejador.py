from interfaces.simulation_world_interface import create_simulation
from behaviors.behavior_list_settings import get_behavior_list
from behaviors.behaviors import AtPos
from interfaces.py_trees_interface import PyTree
import behaviors.behaviors as behaviors
import planner.planner as planner

# Desativar apenas a geração gráfica incompatível
PyTree.save_fig = lambda self, *args, **kwargs: None

objects = ["blue cube", "green cube", "red cube"]

world, cfree = create_simulation(objects)

world.set_object_position("blue cube", [0.40, 0.00, 0.025])
world.set_object_position("green cube", [0.50, 0.00, 0.025])
world.set_object_position("red cube", [0.60, 0.00, 0.025])

behavior_list = get_behavior_list(
    objects=objects,
    relations=["on"]
)

goal = AtPos(
    name="blue cube on green cube",
    parameters={
        "not": False,
        "target_object": "blue cube",
        "relation": "on",
        "relative_object": "green cube"
    },
    world_interface=world
)

print("\n=== OBJETIVO ===")
print("Colocar blue cube sobre green cube")

print("\n=== PLANEJAMENTO BETR-XP ===")

bt, tree = planner.plan(
    world_interface=world,
    behaviors=behaviors,
    goals=[goal],
    behavior_lists=behavior_list
)

print("\n=== RESULTADO ===")
print(tree)

print("\n=== POSICOES FINAIS ===")
for obj in objects:
    print(obj, ":", world.object_positions[obj])

print("\n=== PLANEJAMENTO CONCLUIDO ===")
