import bpy
from mathutils import Vector

class OBJECT_OT_align_origins_z(bpy.types.Operator):
	"""Move selected objects so their origins overlap on X/Y, offset Z by 0.1"""
	bl_idname = "object.align_origins_z"
	bl_label = "Align Origins with 0.1 overlap"
	bl_options = {'REGISTER', 'UNDO'}
	offset_z: bpy.props.FloatProperty(
		name="Z Offset",
		default=0.1,
		description="Vertical offset between origins"
	)
	def execute(self, context):
		selected = context.selected_objects

		if len(selected) < 2:
			self.report({'WARNING'}, "Select at least two objects")
			return {'CANCELLED'}

		# Use the first object as reference
		ref_obj = selected[0]
		ref_loc = ref_obj.matrix_world.translation

		for obj in selected[1:]:
			# Move X/Y to match reference
			loc = obj.matrix_world.translation
			new_loc = Vector((ref_loc.x, ref_loc.y, ref_loc.z + self.offset_z))
			
			obj.location = new_loc

		return {'FINISHED'}
