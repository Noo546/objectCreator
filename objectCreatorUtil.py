import maya.cmds as cmds

def create_object(obj_type, name):
    if obj_type == "cube":
        obj = cmds.polyCube(name=name)[0]
    elif obj_type == "cone":
        obj = cmds.polyCone(name=name)[0]
    elif obj_type == "cylinder":
        obj = cmds.polycylinder(name=name)[0]
    elif obj_type == "sphere":
        obj = cmds.polySphere(name=name)[0]
    elif obj_type == "torus":
        obj = cmds.polyTorus(name=name)[0]
    else:
        cmds.warning(f"Unknown object type: {obj_type}")
        return None

    print(f"Created {obj_type}: {obj}")
    return obj


