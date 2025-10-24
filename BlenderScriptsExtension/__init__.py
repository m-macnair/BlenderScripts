bl_info = {
	"name": "BlenderScriptsExtension",
	"author": "Your Name",
	"version": (0, 0, 9),
	"blender": (2, 83,5),
	"location": "Search Menu (F3)",
	"description": "Custom tools for origins and mesh manipulation",
	"category": "Object",
}

import bpy
import importlib

# List of script module names (without .py)
module_names = [
	"origin_bottom_center",
	"align_origins_z",
	"set_mesh_bottom_z",
	"cylindrify",
]

modules = []
classes = []

# Dynamically import each module and collect classes
for name in module_names:
	mod = importlib.import_module(f".{name}", package=__package__)
	importlib.reload(mod)  # optional: reload if already imported
	modules.append(mod)
	
	# Automatically add all classes in the module that start with "OBJECT_OT_"
	for attr_name in dir(mod):
		attr = getattr(mod, attr_name)
		if isinstance(attr, type) and ((attr_name.startswith("OBJECT_OT_") or attr_name.startswith("MESH_OT_"))):
			classes.append(attr)

def register():
	for cls in classes:
		bpy.utils.register_class(cls)

def unregister():
	for cls in reversed(classes):
		bpy.utils.unregister_class(cls)

if __name__ == "__main__":
	register()
