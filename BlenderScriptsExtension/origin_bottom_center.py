import bpy
from mathutils import Vector
class OBJECT_OT_origin_bottom_center(bpy.types.Operator):
	bl_idname = "object.origin_bottom_center"
	bl_label = "Set Origin to Bottom Center"
	bl_options = {'REGISTER', 'UNDO'}
	def execute(self, context):
		obj = context.active_object
		if obj is None:
			self.report({'WARNING'}, "No active object")
			return {'CANCELLED'}
		bbox = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
		bbox_center = sum(bbox, Vector()) / 8.0
		min_z = min(v.z for v in bbox)

		new_origin = Vector((bbox_center.x, bbox_center.y, min_z))

		cursor = context.scene.cursor.location.copy()
		context.scene.cursor.location = new_origin
		bpy.ops.object.origin_set(type='ORIGIN_CURSOR', center='MEDIAN')
		context.scene.cursor.location = cursor

		return {'FINISHED'}
