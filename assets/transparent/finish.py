"""Reusable looks for intact meshes. Applying a look never creates motion or changes the camera."""
import argparse
import json
from pathlib import Path
import sys

import bpy

ROOT = Path(__file__).resolve().parent
LOOKS = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["looks"]

# sRGB, metallic, roughness, transmission, anisotropy. Optical and cosmetic parts are distinct.
FINISHES = {
    "clear":     ("feffff", 0, .019, 1, 0),
    "satin_pc":  ("fbfcfd", 0, .052, 1, 0),
    "alloy":     ("bec4cc", .965, .258, 0, .32),
    "bright":    ("e3e5e9", 1, .103, 0, .08),
    "steel":     ("b9bcc2", .99, .179, 0, .23),
    "copper":    ("ca783c", .965, .205, 0, .16),
    "graphite":  ("262931", .57, .287, 0, .1),
    "black":     ("0c0d0f", 0, .254, 0, 0),
    "rubber":    ("080809", 0, .45, 0, 0),
}


def material(role, look):
    kind = LOOKS[look]["roles"].get(role, role)
    color, metallic, roughness, transmission, anisotropy = FINISHES[kind]
    def linear(v):
        v = v / 255
        return v / 12.92 if v <= .04045 else ((v+.055) / 1.055)**2.4
    rgba = tuple(map(linear, bytes.fromhex(color))) + (1.,)
    m = bpy.data.materials.new(f"{look} / {role}")
    m.use_nodes = True
    m.diffuse_color = rgba
    bs = m.node_tree.nodes.get("Principled BSDF")
    for key, value in [("Base Color",rgba), ("Metallic",metallic), ("Roughness",roughness),
                       ("Transmission Weight",transmission), ("Anisotropic",anisotropy)]:
        bs.inputs[key].default_value = value
    if transmission:
        bs.inputs["IOR"].default_value = 1.559
        bs.inputs["Coat Weight"].default_value = .035
        bs.inputs["Coat Roughness"].default_value = .042
        # Let light reach the internals without flattening camera-visible refraction.
        nodes, link = m.node_tree.nodes, m.node_tree.links.new
        path = nodes.new("ShaderNodeLightPath")
        clear = nodes.new("ShaderNodeBsdfTransparent")
        clear.inputs[0].default_value = (.941, .945, .95, 1.)
        mix = nodes.new("ShaderNodeMixShader")
        path.location = (-380,490)
        clear.location = (0,410)
        mix.location = (340,220)
        nodes["Material Output"].location = (610,200)
        link(path.outputs["Is Shadow Ray"], mix.inputs[0])
        link(bs.outputs[0], mix.inputs[1])
        link(clear.outputs[0], mix.inputs[2])
        link(mix.outputs[0], nodes["Material Output"].inputs["Surface"])
    return m


def apply(mapping, look):
    """Only touch explicitly mapped object slots. Keep other instances of shared meshes intact."""
    if not isinstance(mapping, dict) or not mapping:
        raise ValueError("Map object names to roles or per-slot role dictionaries.")
    plan = []
    for name, slots in mapping.items():
        obj = bpy.context.scene.objects.get(name)
        if obj is None or obj.type != "MESH" or obj.library or obj.data.library:
            raise ValueError(f"Expected an editable mesh in the active scene: {name}")
        if isinstance(slots, str):
            if len(obj.material_slots)>1:
                raise ValueError(f"Specify individual material slot indices for {name}")
            slots = {"0":slots}
        if not isinstance(slots, dict) or not slots:
            raise ValueError(f"No material assignments for {name}")
        for key, role in slots.items():
            i = int(key)
            if not 0<=i<max(1,len(obj.material_slots)) or LOOKS[look]["roles"].get(role, role) not in FINISHES:
                raise ValueError(f"Invalid slot or material role on {name}: {key} {role}")
            plan.append((obj, i, role))
    cache = {}
    for obj, i, role in plan:
        if role not in cache:
            cache[role] = material(role, look)
        if not obj.material_slots:
            if obj.data.users>1:
                obj.data = obj.data.copy()
            obj.data.materials.append(cache[role])
        else:
            obj.material_slots[i].link = "OBJECT"
            obj.material_slots[i].material = cache[role]
    print(f"Styled {len(plan)} slots. Existing transforms, animation and framing retained.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--look", choices=LOOKS, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    dest = args.out.resolve()
    if not bpy.app.background or not bpy.data.filepath or dest.exists() or dest.suffix.lower()!=".blend":
        parser.error("Open a source blend in background mode and choose a new .blend destination.")
    apply(json.loads(args.map.read_text(encoding="utf-8")), args.look)
    dest.parent.mkdir(parents=True, exist_ok=True)
    result = bpy.ops.wm.save_as_mainfile(filepath=str(dest),copy=True,relative_remap=True)
    if "FINISHED" not in result:
        raise RuntimeError("Could not save the working copy")
