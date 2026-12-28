from utils import xml_parser_util as xpu
from pathlib import Path
from pprint import pprint


urdf_path = Path(__file__).parent.parent / "src/collections_urdf/puma560.urdf"

robot_dict = xpu.parse_xml(urdf_path)

pprint(robot_dict, sort_dicts=False)
