from interfaces.simulation_world_interface import create_simulation

objects = ["blue cube", "green cube", "red cube"]
world, cfree = create_simulation(objects)

world.set_object_position("blue cube", [0.40, 0.00, 0.025])
world.set_object_position("green cube", [0.50, 0.00, 0.025])
world.set_object_position("red cube", [0.60, 0.00, 0.025])

print("=== MUNDO VIRTUAL BETR-XP ===")
for obj in objects:
    print(obj, ":", world.object_positions[obj])

print("\nRobô:", world.robot_position)
print("Obstáculos virtuais:", cfree.obstacles)
print("\nSIMULAÇÃO INICIALIZADA!")
