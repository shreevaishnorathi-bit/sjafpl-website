"""Studio renders of SJAFPL stretch film rolls (Blender bpy).

Usage: python scene.py <shot> <out.png> [width height samples]
"""
import sys, math
import bpy
from mathutils import Vector

SHOT = sys.argv[1] if len(sys.argv) > 1 else "hand"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/out.png"
W = int(sys.argv[3]) if len(sys.argv) > 3 else 1600
H = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
SAMPLES = int(sys.argv[5]) if len(sys.argv) > 5 else 96


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 16
    sc.cycles.transmission_bounces = 16
    sc.cycles.glossy_bounces = 8
    sc.cycles.transparent_max_bounces = 16
    sc.cycles.volume_bounces = 2
    sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.cycles.blur_glossy = 1.0
    sc.render.resolution_x = W
    sc.render.resolution_y = H
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Base Contrast"
    sc.view_settings.exposure = 0.15
    return sc


def mat_principled(name, color, rough=0.5, metal=0.0, trans=0.0, ior=1.45, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    b.inputs["Alpha"].default_value = alpha
    return m


TRANS = 0.9


def film_material(tint=(0.97, 0.985, 0.99), rough=0.15, scatter=0.0, opaque=False, color=None):
    """Wound LLDPE roll: frosted transmission under a clear gloss coat, light volume scatter
    so the roll reads as a bright, clean, silvery-clear body (not solid glass, not milky)."""
    m = bpy.data.materials.new("Film")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*(color or tint), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["IOR"].default_value = 1.51
    b.inputs["Transmission Weight"].default_value = 0.0 if opaque else TRANS
    b.inputs["Coat Weight"].default_value = 0.55
    b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Coat IOR"].default_value = 1.5
    if opaque:
        b.inputs["Roughness"].default_value = 0.28
    elif scatter > 0:
        vol = nt.nodes.new("ShaderNodeVolumePrincipled")
        vol.inputs["Color"].default_value = (0.97, 0.985, 0.99, 1)
        vol.inputs["Density"].default_value = scatter
        vol.inputs["Absorption Color"].default_value = (0.9, 0.95, 0.96, 1)
        nt.links.new(vol.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    # concentric winding rings on the roll ends
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.rings_direction = "Z"
    wave.inputs["Scale"].default_value = 300
    wave.inputs["Distortion"].default_value = 0.6
    wave.inputs["Detail"].default_value = 2.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0006
    bump.inputs["Strength"].default_value = 0.08
    nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    if not opaque:
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (60, 60, 1.5)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 1.0
        nz.inputs["Detail"].default_value = 4
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position = 0.35
        rp.color_ramp.elements[0].color = (0.72, 0.79, 0.83, 1)
        rp.color_ramp.elements[1].position = 0.7
        rp.color_ramp.elements[1].color = (*(color or tint), 1)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs[0], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"])
        nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    return m


def end_material(color=None):
    """Roll end face: frosted, layered white with fine concentric winding rings."""
    m = bpy.data.materials.new("End")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    base = color or (0.40, 0.43, 0.45)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "RINGS"
    wave.rings_direction = "Z"
    wave.inputs["Scale"].default_value = 110
    wave.inputs["Distortion"].default_value = 2.5
    wave.inputs["Detail"].default_value = 3
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (base[0] * 0.7, base[1] * 0.75, base[2] * 0.78, 1)
    rp.color_ramp.elements[1].color = (*base, 1)
    nt.links.new(tc.outputs["Object"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], rp.inputs["Fac"])
    nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.6
    b.inputs["Transmission Weight"].default_value = 0.0
    b.inputs["Specular IOR Level"].default_value = 0.25
    b.inputs["Coat Weight"].default_value = 0.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0006
    bump.inputs["Strength"].default_value = 0.12
    nt.links.new(wave.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def core_material():
    m = bpy.data.materials.new("Core")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 180
    noise.inputs["Detail"].default_value = 6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.42, 0.29, 0.17, 1)
    ramp.color_ramp.elements[1].color = (0.58, 0.42, 0.26, 1)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = 0.0006
    bump.inputs["Strength"].default_value = 0.15
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def tube(name, r_out, r_in, length, mat, verts=160, end_mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r_out, depth=length)
    o = bpy.context.object
    o.name = name
    # hollow it with a boolean
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r_in, depth=length * 1.2)
    cut = bpy.context.object
    mod = o.modifiers.new("hole", "BOOLEAN")
    mod.object = cut
    mod.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier="hole")
    bpy.data.objects.remove(cut)
    bev = o.modifiers.new("bev", "BEVEL")
    bev.width = min(0.0025, (r_out - r_in) * 0.2)
    bev.segments = 3
    bev.limit_method = "ANGLE"
    bpy.ops.object.shade_smooth()
    try:
        bpy.ops.object.shade_auto_smooth(angle=math.radians(40))
    except Exception:
        pass
    o.data.materials.clear()
    o.data.materials.append(mat)
    for p in o.data.polygons:
        p.material_index = 0
    if end_mat is not None:
        o.data.materials.append(end_mat)
        for p in o.data.polygons:
            if abs(p.normal.z) > 0.9:
                p.material_index = 1
    return o


def film_roll(loc=(0, 0, 0), rot=(0, 0, 0), width=0.5, r_out=0.115, core_od=0.083,
              core_wall=0.006, core_overhang=0.006, film=None, tail=True, tail_len=0.18,
              film_color=None):
    film = film or film_material()
    core = tube("core", core_od / 2, core_od / 2 - core_wall, width + 2 * core_overhang, core_material())
    # dark plug at mid-length so the core reads as a deep hollow tube
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=core_od / 2 - core_wall - 0.0005, depth=width * 0.55)
    plug = bpy.context.object
    plug.data.materials.append(mat_principled("Plug", (0.03, 0.022, 0.015), rough=1.0))
    roll = tube("roll", r_out, core_od / 2 + 0.0005, width, film, end_mat=end_material(film_color))
    parts = [core, roll, plug]
    if tail:
        # a loose leaf of film leaving the roll tangentially and curling down
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=40, y_subdivisions=6, size=1)
        t = bpy.context.object
        t.scale = (tail_len, width * 0.98, 1)
        bpy.ops.object.transform_apply(scale=True)
        me = t.data
        for v in me.vertices:
            u = v.co.x / tail_len + 0.5          # 0..1 along the tail
            w = v.co.y                           # across film width (roll axis = Z)
            px = r_out + 0.0006 + u * u * 0.06 + math.sin(u * 9 + w * 25) * 0.0015 * u
            py = u * tail_len
            v.co = Vector((px, py, w))
        t.data.materials.append(film_sheet_material())
        sol = t.modifiers.new("sol", "SOLIDIFY")
        sol.thickness = 0.0002
        bpy.ops.object.shade_smooth()
        parts.append(t)
    root = bpy.data.objects.new("rollroot", None)
    bpy.context.collection.objects.link(root)
    for p in parts:
        p.parent = root
    root.location = loc
    root.rotation_euler = rot
    return root


def film_sheet_material():
    m = bpy.data.materials.new("Sheet")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.97, 0.98, 0.99, 1)
    b.inputs["Roughness"].default_value = 0.03
    b.inputs["IOR"].default_value = 1.51
    b.inputs["Transmission Weight"].default_value = 1.0
    b.inputs["Coat Weight"].default_value = 0.3
    return m


def studio(bg=(0.66, 0.69, 0.72), key=130, fill=45, rim=90):
    # curved sweep backdrop
    bpy.ops.mesh.primitive_plane_add(size=1)
    p = bpy.context.object
    me = p.data
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.subdivide(number_cuts=60)
    bpy.ops.object.mode_set(mode="OBJECT")
    for v in me.vertices:
        x, y = v.co.x * 8, v.co.y * 8  # -4..4
        z = 0.0
        if y > 0.6:
            d = y - 0.6
            z = d * d * 0.9 if d < 1.2 else 1.3 + (d - 1.2) * 2.2
        v.co = Vector((x, y, z))
    bpy.ops.object.shade_smooth()
    p.data.materials.append(mat_principled("Sweep", bg, rough=0.32))
    p.location.z = 0

    def area(name, loc, size, energy, color=(1, 1, 1), target=(0, 0, 0.25), size_y=None):
        bpy.ops.object.light_add(type="AREA", location=loc)
        l = bpy.context.object
        l.name = name
        if size_y:
            l.data.shape = "RECTANGLE"
            l.data.size = size
            l.data.size_y = size_y
        else:
            l.data.size = size
        l.data.energy = energy
        l.data.color = color
        d = Vector(target) - Vector(loc)
        l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        return l

    def flag(loc, sx, sz, target=(0, 0, 0.25)):
        bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
        f = bpy.context.object
        f.scale = (sx, sz, 1)
        d = Vector(target) - Vector(loc)
        f.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        f.data.materials.append(mat_principled("Flag", (0.01, 0.01, 0.012), rough=0.9))
        f.visible_camera = False
        return f

    # tall strip softboxes give the crisp vertical highlights seen in film-roll product shots
    area("stripL", (-1.3, -0.9, 0.5), 0.18, key * 0.55, size_y=1.6)
    area("stripR", (1.2, -1.0, 0.5), 0.14, key * 0.4, (0.95, 0.97, 1.0), size_y=1.6)
    area("key", (-0.9, -1.2, 2.2), 1.2, key * 0.6, target=(0, 0, 0.1))
    area("rim", (0.8, 1.4, 1.2), 0.5, rim, (0.92, 0.96, 1.0))
    area("top", (0, 0.2, 2.6), 2.5, 25)
    area("fill", (0.0, -2.6, 0.6), 2.5, fill * 0.6, (0.96, 0.97, 1.0))
    # black cards give dark reflection bands so the clear film reads as glossy, not milky
    flag((-1.4, 0.3, 0.45), 0.25, 0.8)
    flag((1.4, 0.3, 0.45), 0.25, 0.8)
    world = bpy.data.worlds.new("w")
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.9, 0.92, 0.94, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.2


def camera(loc, target, lens=70):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    c.data.lens = lens
    d = Vector(target) - Vector(loc)
    c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = c
    return c


# ---------------------------------------------------------------- shots
def shot_hand():
    studio()
    # standing roll (axis vertical) + one lying roll in front
    film_roll(loc=(0.05, 0.12, 0.25 + 0.006), rot=(0, 0, math.radians(-25)), tail=False)
    film_roll(loc=(-0.24, -0.30, 0.115), rot=(0, math.radians(90), math.radians(52)), tail=False)
    camera((0.05, -2.1, 0.95), (-0.04, 0.0, 0.22), lens=58)


SHOTS = {"hand": shot_hand}

if __name__ == "__main__":
    sc = reset()
    SHOTS[SHOT]()
    sc.render.filepath = OUT
    bpy.ops.render.render(write_still=True)
    print("WROTE", OUT)
