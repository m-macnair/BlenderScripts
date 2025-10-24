import bpy
import bmesh

class MESH_OT_set_mesh_bottom_z(bpy.types.Operator):
	"""Raise all vertices lower than the active vertex to match its Z"""
	bl_idname = "mesh.set_mesh_bottom_z"
	bl_label = "Set mesh bottom Z"
	bl_options = {'REGISTER', 'UNDO'}

	def execute(self, context):
		obj = context.active_object
		if obj is None or obj.type != 'MESH':
			self.report({'WARNING'}, "Select a mesh object in Edit Mode")
			return {'CANCELLED'}

		if context.mode != 'EDIT_MESH':
			self.report({'WARNING'}, "Switch to Edit Mode")
			return {'CANCELLED'}

		bm = bmesh.from_edit_mesh(obj.data)

		# Get the active vertex
		active_vert = None
		for v in bm.verts:
			if v.select:
				active_vert = v
				break

		if active_vert is None:
			self.report({'WARNING'}, "Select one vertex as reference")
			return {'CANCELLED'}

		ref_z = active_vert.co.z

		# Move all vertices lower than ref_z
		for v in bm.verts:
			if v.co.z < ref_z:
				v.co.z = ref_z

		bmesh.update_edit_mesh(obj.data)
		self.report({'INFO'}, f"Raised vertices to Z={ref_z:.3f}")
		return {'FINISHED'}
 
