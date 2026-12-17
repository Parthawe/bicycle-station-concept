"""Build an original, illustrative commuter bike and export its service-area meshes."""
import math
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)


def material(name, rgb, metallic=0, roughness=.4):
    result = bpy.data.materials.new(name)
    result.diffuse_color = (*rgb, 1)
    result.use_nodes = True
    shader = result.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = roughness
    return result


def collect(obj, name, mat):
    obj.name = name
    obj.data.materials.append(mat)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def tube(a, b, radius, mat, name="frame"):
    start, end = Vector(a), Vector(b)
    bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=radius, depth=(end - start).length,
                                        location=(start + end) / 2)
    obj = bpy.context.object
    obj.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
    return collect(obj, name, mat)


def ring(x, y, z, radius, thickness, mat, name):
    bpy.ops.mesh.primitive_torus_add(major_segments=56, minor_segments=10,
                                     location=(x, y, z), rotation=(math.pi / 2, 0, 0),
                                     major_radius=radius, minor_radius=thickness)
    return collect(bpy.context.object, name, mat)


def part(location, size, mat, name):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, location=location)
    obj = collect(bpy.context.object, name, mat)
    obj.scale = size
    return obj


paint = material("Traffic orange enamel", (.89, .15, .035), .32)
steel = material("Brushed silver", (.58, .66, .7), .7)
rubber = material("Charcoal rubber", (.024, .027, .038), 0, .59)
cream = material("Gumwall", (.60, .38, .18), 0, .7)
blue = material("Repair-stand blue", (.038, .083, .22), .23)
metal = material("Graphite hardware", (.073, .081, .093), .42)

rear, front = (-.82, 0, .53), (.88, 0, .53)
head, lower_head = (.54, 0, 1.28), (.60, 0, 1.10)
seat, crank = (-.37, 0, 1.29), (-.12, 0, .60)
for hub in (rear, front):
    x, _, z = hub
    ring(x, 0, z, .48, .034, rubber, "wheels-tire")
    ring(x, -.022, z, .458, .014, cream, "wheels-sidewall")
    ring(x, 0, z, .436, .015, steel, "wheels-rim")
    tube((x, -.085, z), (x, .085, z), .037, steel, "wheels-hub")
    for i in range(18):
        t = i * math.tau / 18
        tube((x, .052 * (-1)**i, z), (x + .424 * math.cos(t), 0, z + .424 * math.sin(t)),
             .0035, steel, "wheels-spoke")

for a, b, width in [(seat, head, .031), (lower_head, crank, .042), (seat, crank, .035), (head, lower_head, .039)]:
    tube(a, b, width, paint)
for side in (-.074, .074):
    axle = (rear[0], side, rear[2])
    tube(axle, (crank[0], side * .52, crank[2]), .018, paint)
    tube(axle, seat, .015, paint)
    tube(lower_head, (front[0], side, front[2]), .020, paint)

tube(seat, (-.44, 0, 1.55), .02, steel)
part((-.46, 0, 1.557), (.143, .079, .042), rubber, "saddle")
tube(head, (.51, 0, 1.46), .019, steel, "brakes-stem")
tube((.51, 0, 1.46), (.66, 0, 1.48), .021, steel, "brakes-stem")
tube((.66, -.22, 1.48), (.66, .22, 1.48), .018, steel, "brakes-bar")
for side in (-1, 1):
    tube((.66, side * .14, 1.48), (.66, side * .27, 1.48), .028, rubber, "brakes-grip")
    tube((.65, side * .14, 1.47), (.75, side * .24, 1.423), .012, steel, "brakes-lever")
for x in (-.79, .83):
    part((x, -.025, .96), (.037, .046, .031), metal, "brakes-caliper")

for x, z, radius in [(crank[0], crank[2], .115), (rear[0], rear[2], .063)]:
    ring(x, -.10, z, radius, .012, steel, "gears-sprocket")
    part((x, -.10, z), (radius * .85, .016, radius * .85), metal, "gears-hub")
tube((rear[0], -.10, rear[2] + .06), (crank[0], -.10, crank[2] + .115), .009, metal, "gears-chain")
tube((rear[0], -.10, rear[2] - .06), (crank[0], -.10, crank[2] - .115), .009, metal, "gears-chain")
tube((crank[0], -.123, crank[2]), (crank[0] + .11, -.123, crank[2] - .12), .017, steel, "gears-crank")
part((crank[0] + .115, -.177, crank[2] - .12), (.065, .058, .018), rubber, "gears-pedal")

bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.gltf(filepath=str(ROOT / "assets" / "bike.glb"), export_format="GLB", use_selection=True)

bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -.004))
bpy.context.object.data.materials.append(blue)

def aim(obj, point):
    obj.rotation_euler = (Vector(point) - obj.location).to_track_quat("-Z", "Y").to_euler()


for location, power, size in [((1, -3, 5), 380, 4), ((-3, -1, 2.4), 120, 3), ((0, 3, 3), 230, 4)]:
    bpy.ops.object.light_add(type="AREA", location=location)
    light = bpy.context.object
    light.data.energy = power
    light.data.shape = "DISK"
    light.data.size = size
    aim(light, (0, 0, .7))
bpy.ops.object.camera_add(location=(.57, -6, 2.55))
camera = bpy.context.object
aim(camera, (0, 0, .75))
camera.data.type = "ORTHO"
camera.data.ortho_scale = 3.36
scene = bpy.context.scene
scene.camera = camera
scene.render.engine = "CYCLES"
scene.cycles.samples = 14
scene.cycles.use_denoising = True
scene.world.color = (.23, .23, .23)
scene.render.resolution_x = 1100
scene.render.resolution_y = 660
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 86
scene.render.filepath = str(ROOT / "assets" / "bike.jpg")
bpy.ops.render.render(write_still=True)
