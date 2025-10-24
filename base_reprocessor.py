#ABSTRACT: a script to turn various formats of stl base toppers into a coherent and repeatable form
import bpy
import time
import bmesh
import sys
from mathutils import Vector
import os


# -----------------------------
# Subroutine: Cylindrify XY
# -----------------------------
#TODO: make this a variable
def cylindrify_xy(obj, max_distance=39.0):
	"""Flatten vertices whose XY distance from origin exceeds max_distance"""
	if obj.type != 'MESH':
		print(f"Skipping {obj.name}, not a mesh")
		return

	bpy.ops.object.mode_set(mode='EDIT')
	bm = bmesh.from_edit_mesh(obj.data)

	for v in bm.verts:
		co_world = obj.matrix_world @ v.co
		xy_vec = Vector((co_world.x, co_world.y))
		dist = xy_vec.length
		if dist > max_distance:
			xy_vec = xy_vec.normalized() * max_distance
			new_co_world = Vector((xy_vec.x, xy_vec.y, co_world.z))
			v.co = obj.matrix_world.inverted() @ new_co_world

	bmesh.update_edit_mesh(obj.data)
	print(f"{obj.name}: Cylindrification done (max XY distance {max_distance})")

def do_origin_bottom_center(obj):
	"""
	Calls the existing MESH_OT_origin_bottom_center operator on obj.
	"""
	bpy.context.view_layer.objects.active = obj
	bpy.ops.object.mode_set(mode='OBJECT')
	bpy.ops.mesh.origin_bottom_center()
	print(f"{obj.name}: Bottom-center origin applied")


def example_subroutine(obj):
	"""Placeholder for another operation"""
	print(f"{obj.name}: Example subroutine executed")

# -----------------------------
# Main batch processing
# -----------------------------
def main(filepaths, max_distance=39.0):
	for filepath in filepaths:
		bpy.ops.import_mesh.stl(filepath=filepath)
		print(f"Processing {filepath}")

		# Example: apply all subroutines to the active object
		obj = bpy.context.view_layer.objects.active

		#File Processing
		#cylindrify_xy(obj, max_distance)
		do_origin_bottom_center(obj)

		# Get Unix timestamp
		timestamp = int(time.time())

		# Build processed file name
		dirname, filename = os.path.split(filepath)
		name, ext = os.path.splitext(filename)
		new_filename = f"{name}_processed_{timestamp}{ext}"
		output_path = os.path.join(dirname, new_filename)

		# Export the processed mesh
		bpy.ops.export_mesh.stl(filepath=output_path)
		print(f"Processed file saved as: {output_path}")

# -----------------------------
# Command-line entry point
# -----------------------------
if __name__ == "__main__":
	argv = sys.argv
	if "--" not in argv:
		print("Usage: blender --background --python script.py -- file1.blend file2.blend")
		sys.exit(1)

	filepaths = argv[argv.index("--") + 1:]
	main(filepaths, max_distance=39.0)
