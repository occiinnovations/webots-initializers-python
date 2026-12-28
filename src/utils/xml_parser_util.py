import xml.etree.ElementTree as ET


def parse_xml(file_path):

    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        name = root.get('name')
        print(f"Fetched {name} ")

        joint_count = 0
        link_count = 0

        joint_names = []
        link_names = []
        joint_axes = []
        joint_limits = []
        joint_types = []

        joint_grabber = root.findall('joint')
        for joint in joint_grabber:

            joint_count += 1
            joint_names.append(joint.get('name'))
            joint_types.append(joint.get('type'))

            axis = joint.find('axis')
            if axis is not None and axis.get('xyz') is not None:
                axis_vector = [float(n) for n in axis.get('xyz').split()]
                joint_axes.append(axis_vector)
            else:
                # Default axis if not specified
                joint_axes.append([0.0, 0.0, 0.0])

            limit = joint.find('limit')
            if limit is not None:
                joint_limits.append({
                    'lower': float(limit.get('lower', 0)),
                    'upper': float(limit.get('upper', 0)),
                    'effort': float(limit.get('effort', 0)),
                    'velocity': float(limit.get('velocity', 0))
                })
            else:
                joint_limits.append(None)

        link_grabber = root.findall('link')
        for link in link_grabber:
            link_count += 1
            link_names.append(link.get('name'))

        print(
            f"{name}: {joint_count} joints, {link_count} links")

        return dict(
            root=root,
            joint_names=joint_names,
            link_names=link_names,
            joint_count=joint_count,
            link_count=link_count,
            joint_axes=joint_axes,
            joint_limits=joint_limits,
            joint_types=joint_types
        )

    except FileNotFoundError:
        print(f"File Not Found: {file_path}")
        return None
    except ET.ParseError:
        print("Error Parsing")
        return None
