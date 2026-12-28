# Webots URDF Initializers — Python

Python starter templates and utilities for URDF robots in Webots. Built to eliminate setup friction so you can focus on simulation.

> **Note:** This repository is the dedicated Python successor to [`webots-urdf-initializers`](https://github.com/occiinnovations/webots-urdf-initializers), separated from compiled C/C++ controllers. This was in order to run the code as an external controller and integrate libraries.

## File Directory

```text
webots-python/
├── .github/
│   └── workflows/
│       ├── codeql.yml
│       └── python-package.yml
├── src/
│   ├── collections_urdf/
│   │   ├── jaka_zu5.urdf
│   │   ├── puma560.urdf
│   │   └── rv4fr.urdf
│   ├── IRB4600/
│   ├── Puma560/
│   ├── UR5e/
│   ├── UR10e/
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── solver_spatialmath_utils.py
│   │   ├── xml_parser_util.py
│   │   ├── opencv_util.py
│   │   └── weeping_bot/
│   │       ├── cv_logic.py
│   │       ├── main.py
│   │       └── TEST_ur10e_weeping_bot.py
│   └── youBot/
├── tests/
│   ├── parse_test.py
│   └── solver_test.py
├── conftest.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Quick Start

### 1. Install Dependencies

Make sure your terminal uses the same Python interpreter set in Webots (Tools > Preferences > General > Python command):

```bash
pip install -r requirements.txt
```

### 2. Run Directly From VS Code (`<extern>`)

Using VS Code lets you run and debug with F5, and makes it possible to use libraries alongside Webots.

1. Open your `.wbt` world in Webots.
2. In the **Scene Tree**, expand your robot node, select the **`controller`** field, and set it to **`<extern>`**.
3. Save the world (`Ctrl + S`) and press **Play** in Webots.
4. Add a `.vscode/launch.json` configuration pointing `WEBOTS_HOME`, `PYTHONPATH`, and `PATH` to your Webots installation (See the snippet below)

5. Open any starter template in `src/` inside VS Code and press **`F5`** to run. Make sure it is the same robot as the template to ensure proper variable names.

6. When you are done with a robot or controller, it may be optimal to enter the **command below** into your terminal to prevent old connections in your project.

Otherwise, Webots may refuse to connect to the controller.

`**Windows**`

```bash
taskkill /F /IM python.exe
```

Ensure you are in the correct folder before running.

## Data Structure

Newly implemented is the utilization of a multimap, or in other words, a 'dictionary of lists'. This is to make accessing motors and sensors easier.

Demonstrated below is the dictionary utilized for the UR10e template. Accessing each motor or sensor merely requires the dictionary name and two indices.

```python
ARM = {

    # {Joint Index} : [ {"motor"} , {"sensor"} ]

    1: [my_robot.getDevice("shoulder_pan_joint"), my_robot.getDevice("shoulder_pan_joint_sensor")],
    2: [my_robot.getDevice("elbow_joint"), my_robot.getDevice("elbow_joint_sensor")],
    3: [my_robot.getDevice("shoulder_lift_joint"), my_robot.getDevice("shoulder_lift_joint_sensor")],
    4: [my_robot.getDevice("wrist_1_joint"), my_robot.getDevice("wrist_1_joint_sensor")],
    5: [my_robot.getDevice("wrist_2_joint"), my_robot.getDevice("wrist_2_joint_sensor")],
    6: [my_robot.getDevice("wrist_3_joint"), my_robot.getDevice("wrist_3_joint_sensor")]

}

example_motor = ARM[1][0] = "shoulder_pan_joint" 
```

## Weeping Bot

This is a fun module I implemented to experiment with the advantages of extern controllers. The core idea behind it is inspired by the Weeping Angels from Doctor Who.

```python
threading.Thread(target=cvl.start_camera, daemon=True).start() # cvl is 'cv_logic.py'
mpy.activate_weep(ARM) # mpy is 'main.py'
```

Utilizing the new dictionary structure I implemented for the motors, the module uses threads to trigger an oscillation of the motors. This oscillation triggers when the user looks away from their webcam.

## JSON Template

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Run Webots Extern Controller",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "env": {
                "WEBOTS_HOME": "C:\\Program Files\\Webots",
                "PYTHONPATH": "C:\\Program Files\\Webots\\lib\\controller\\python",
                "PATH": "${env:PATH};C:\\Program Files\\Webots\\lib\\controller;C:\\Program Files\\Webots\\msys64\\mingw64\\bin;C:\\Program Files\\Webots\\msys64\\mingw64\\bin\\cpp"
            }
        }
    ]
}
```

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
