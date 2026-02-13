import os
import uuid

from core.scene_info import SceneInfo
from data_gen.main_function_new import main


_project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
logic_scene_path = os.path.join(_project_root, "data_gen", "scene_0.json")


class TaskConfig:
    def __init__(self):
        self.task_name = "task" + str(uuid.uuid4())
        self.road_split_way = "CENet"
        self.virtual_lidar_way = "simulation"
        self.execute_date = "2024-01-01"
        self.username = "dylan"

    def to_dict(self):
        return {
            "task_name-": self.task_name,
            "road_split_way": self.road_split_way,
            "virtual_lidar_way": self.virtual_lidar_way,
            "execute_date": self.execute_date,
            "username": self.username
        }


if __name__ == "__main__":
    logic_scene = SceneInfo(logic_scene_path)
    main(logic_scene, TaskConfig())
