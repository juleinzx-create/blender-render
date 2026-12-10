# Run inside Blender: blender -b --python make-test-scene.py
# Creates scene.blend: a bouncing cube + camera, 150 frames, 1080x1920.
import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 150
scene.render.fps = 30
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920

bpy.ops.mesh.primitive_cube_add(location=(0, 0, 1))
cube = bpy.context.active_object
mat = bpy.data.materials.new("CubeMat")
mat.use_nodes = True
mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.4, 0.9, 1)
cube.data.materials.append(mat)
cube.location.z = 1
cube.keyframe_insert("location", frame=1)
cube.location.z = 2.2
cube.keyframe_insert("location", frame=40)
cube.location.z = 1
cube.keyframe_insert("location", frame=75)
cube.location.z = 2.2
cube.keyframe_insert("location", frame=115)
cube.location.z = 1
cube.keyframe_insert("location", frame=150)
cube.rotation_euler.z = 0
cube.keyframe_insert("rotation_euler", frame=1)
cube.rotation_euler.z = 6.283
cube.keyframe_insert("rotation_euler", frame=150)

bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, 0))
bpy.ops.object.camera_add(location=(4.5, -6, 3), rotation=(1.1, 0, 0.65))
scene.camera = bpy.context.active_object
bpy.ops.object.light_add(type="SUN", location=(3, -2, 6))
bpy.context.active_object.data.energy = 4
world = bpy.data.worlds.new("W")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.7, 0.85, 1, 1)
scene.world = world

bpy.ops.wm.save_as_mainfile(filepath="scene.blend")
print("scene.blend saved")
