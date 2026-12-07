class FakeCFreeInterface:
    """Interface virtual simplificada para simulação."""

    def __init__(self):
        self.obstacles = {}

    def get_collfree_path(self, *args, **kwargs):
        return True

    def move_obstacle(self, name, position, size):
        self.obstacles[name] = position

    def remove_obstacle(self, name):
        self.obstacles.pop(name, None)

    def add_obstacle(self, name, position, variant=None):
        self.obstacles[name] = position


def create_simulation(objects, table_offset=0):
    from interfaces.planner_world_interface import WorldInterface

    cfree = FakeCFreeInterface()

    world = WorldInterface(
        cfree_interface=cfree,
        rws=None,
        movable_objects=objects,
        graspable_objects=objects,
        table_offset=table_offset
    )

    return world, cfree
