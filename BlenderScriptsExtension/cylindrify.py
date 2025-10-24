import bpy
import bmesh
from mathutils import Vector

class MESH_OT_cylindrify(bpy.types.Operator):
    """Flatten vertices in XY plane that exceed a given distance from world origin"""
    bl_idname = "mesh.cylindrical_shrink"
    bl_label = "Force diagonal from world origin"
    bl_options = {'REGISTER', 'UNDO'}
    
    max_distance: bpy.props.FloatProperty(
        name="Max XY Distance",
        default=2.0,
        min=0.0,
        description="Maximum allowed XY distance from world origin"
    )
    
    def execute(self, context):
        obj = context.active_object
        if obj.type != 'MESH':
            self.report({'WARNING'}, "Active object must be a mesh")
            return {'CANCELLED'}
        
        bpy.ops.object.mode_set(mode='EDIT')
        bm = bmesh.from_edit_mesh(obj.data)
        
        for v in bm.verts:
            co_world = obj.matrix_world @ v.co
            xy_vec = Vector((co_world.x, co_world.y))
            dist = xy_vec.length
            if dist > self.max_distance:
                xy_vec = xy_vec.normalized() * self.max_distance
                new_co_world = Vector((xy_vec.x, xy_vec.y, co_world.z))
                v.co = obj.matrix_world.inverted() @ new_co_world
        
        bmesh.update_edit_mesh(obj.data)
        self.report({'INFO'}, f"Vertices with XY distance > {self.max_distance} flattened")
        return {'FINISHED'}

# Registration (if used standalone)
def register():
    bpy.utils.register_class(MESH_OT_flatten_xy_distance)

def unregister():
    bpy.utils.unregister_class(MESH_OT_flatten_xy_distance)

if __name__ == "__main__":
    register()
