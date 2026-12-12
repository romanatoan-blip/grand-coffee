"""Grand Coffee — procedural product renders (Blender Cycles via the `bpy` module).

One consistent studio setup for every drink: same glass family, same camera,
same softbox lighting, transparent background + shadow catcher, so every
concept can place the same cut-out on its own ground.

usage: python render_drinks.py [drink_id ...] [--samples N] [--size W] [--view hero|top] [--out DIR]
"""
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textures  # noqa: E402

# ---------------------------------------------------------------- drink specs
# vessel: 'low' (300 ml tumbler), 'tall' (400 ml highball), 'cup' (espresso glass)
# layers: list of (z_fraction_of_fill, rgb) from bottom → top, interpolated
DRINKS = {
    "cappuccino": dict(vessel="low", fill=0.9, top="cappuccino", foam=0.012,
                       layers=[(0, (0.62, 0.42, 0.25)), (0.55, (0.68, 0.48, 0.3)), (0.75, (0.9, 0.86, 0.79)), (1, (0.93, 0.9, 0.84))]),
    "flat-white": dict(vessel="low", fill=0.86, top="rosetta", foam=0.004, scale=0.86,
                       layers=[(0, (0.42, 0.25, 0.12)), (0.7, (0.5, 0.3, 0.15)), (1, (0.58, 0.38, 0.2))]),
    "latte": dict(vessel="latte", fill=0.92, top="tulip", foam=0.006,
                  layers=[(0, (0.9, 0.87, 0.8)), (0.35, (0.86, 0.79, 0.68)), (0.55, (0.6, 0.4, 0.23)), (0.8, (0.7, 0.52, 0.34)), (1, (0.85, 0.77, 0.66))]),
    "raf": dict(vessel="low", fill=0.9, top="raf", foam=0.008,
                layers=[(0, (0.86, 0.76, 0.6)), (1, (0.92, 0.84, 0.7))]),
    "americano": dict(vessel="low", fill=0.85, top="americano", foam=0.002,
                      layers=[(0, (0.022, 0.009, 0.004)), (1, (0.035, 0.014, 0.006))], sss=0.0),
    "cocoa": dict(vessel="low", fill=0.88, top="cocoa", foam=0.004, marshmallow=True,
                  layers=[(0, (0.09, 0.035, 0.015)), (1, (0.13, 0.055, 0.025))], sss=0.35),
    "iced-latte": dict(vessel="tall", fill=0.8, top="heart_flat", ice=7, foam=0.0,
                       layers=[(0, (0.93, 0.91, 0.86)), (0.45, (0.9, 0.86, 0.78)), (0.6, (0.62, 0.42, 0.24)), (0.78, (0.3, 0.16, 0.07)), (1, (0.24, 0.12, 0.05))]),
    "espresso-tonic": dict(vessel="tall", fill=0.82, top=None, ice=7, foam=0.0, clear=True, volramp=True, density=420,
                           layers=[(0, (0.98, 0.98, 0.95)), (0.5, (0.97, 0.95, 0.88)), (0.66, (0.8, 0.45, 0.15)), (1, (0.55, 0.2, 0.05))]),
    "bumble": dict(vessel="tall", fill=0.82, top=None, ice=7, foam=0.0, sss=0.7,
                   layers=[(0, (0.95, 0.42, 0.04)), (0.5, (0.93, 0.45, 0.05)), (0.62, (0.42, 0.16, 0.04)), (0.8, (0.12, 0.05, 0.02)), (1, (0.08, 0.035, 0.015))]),
    "iced-matcha": dict(vessel="tall", fill=0.8, top="matcha", ice=6, foam=0.0,
                        layers=[(0, (0.93, 0.91, 0.86)), (0.5, (0.9, 0.9, 0.82)), (0.62, (0.6, 0.72, 0.36)), (1, (0.46, 0.6, 0.22))]),
    "espresso": dict(vessel="cup", fill=0.62, top="americano", foam=0.003, sss=0.15,
                     layers=[(0, (0.03, 0.012, 0.005)), (0.85, (0.05, 0.02, 0.008)), (1, (0.25, 0.12, 0.04))]),
    "tea": dict(vessel="low", fill=0.85, top="tea", foam=0.0,
                layers=[(0, (0.42, 0.13, 0.02)), (1, (0.62, 0.25, 0.04))], sss=0.6),
}

VESSELS = {
    #        base r, top r, height, wall, base thickness
    "low": (0.036, 0.042, 0.085, 0.0022, 0.0055),
    "latte": (0.031, 0.036, 0.125, 0.0022, 0.007),
    "tall": (0.033, 0.039, 0.145, 0.0022, 0.007),
    "cup": (0.026, 0.031, 0.062, 0.0022, 0.005),
}

LIGHT = 1.0
VIEW = "Standard"
EXPOSURE = -1.2
BG = None  # linear RGB tuple when rendering on a coloured sweep

# ---------------------------------------------------------------- helpers

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def lathe(name, profile, segments=128, close_top=False):
    """Revolve [(r, z), ...] around Z. r == 0 points become poles."""
    verts, faces, rings = [], [], []
    for (r, z) in profile:
        if r <= 1e-6:
            rings.append([len(verts)])
            verts.append((0.0, 0.0, z))
        else:
            idx = []
            for s in range(segments):
                a = 2 * math.pi * s / segments
                idx.append(len(verts))
                verts.append((r * math.cos(a), r * math.sin(a), z))
            rings.append(idx)
    for a, b in zip(rings[:-1], rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        if len(a) == 1:
            for s in range(segments):
                faces.append((a[0], b[s], b[(s + 1) % segments]))
        elif len(b) == 1:
            for s in range(segments):
                faces.append((a[s], b[0], a[(s + 1) % segments]))
        else:
            for s in range(segments):
                faces.append((a[s], b[s], b[(s + 1) % segments], a[(s + 1) % segments]))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    for p in mesh.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def lathe_ring(name, profile, segments=128):
    """Revolve a closed profile loop (no poles) into a torus-like solid."""
    o = lathe(name, profile + [profile[0]], segments)
    return o


def principled(name, **kw):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m, b


def glass_material():
    m, b = principled("glass", **{"Base Color": (1, 1, 1, 1), "Roughness": 0.02, "IOR": 1.5, "Transmission Weight": 1.0})
    return m


def ice_material():
    m, b = principled("ice", **{"Base Color": (0.97, 0.99, 1, 1), "Roughness": 0.3, "IOR": 1.31, "Transmission Weight": 0.55,
                                 "Subsurface Weight": 0.4, "Subsurface Scale": 0.004})
    return m


def liquid_material(spec, z0, z1):
    m = bpy.data.materials.new("liquid")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    mr = nt.nodes.new("ShaderNodeMapRange")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = z0
    mr.inputs["From Max"].default_value = z1
    nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
    els = ramp.color_ramp.elements
    layers = spec["layers"]
    els[0].position, els[0].color = layers[0][0], (*layers[0][1], 1)
    els[1].position, els[1].color = layers[-1][0], (*layers[-1][1], 1)
    for pos, col in layers[1:-1]:
        e = els.new(pos)
        e.color = (*col, 1)
    ramp.color_ramp.interpolation = "EASE"
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.06
    b.inputs["Specular IOR Level"].default_value = 0.35
    b.inputs["Coat Weight"].default_value = spec.get("coat", 0.35)
    b.inputs["Coat Roughness"].default_value = 0.02
    b.inputs["Coat IOR"].default_value = 1.5
    if spec.get("clear"):
        # translucent drinks: tonic, americano, tea — tinted transmission
        b.inputs["Transmission Weight"].default_value = 0.92
        b.inputs["IOR"].default_value = 1.34
        b.inputs["Roughness"].default_value = 0.05
        vol = nt.nodes.new("ShaderNodeVolumeAbsorption")
        vol.inputs["Density"].default_value = 60.0 if spec["vessel"] != "tall" else 18.0
        inv = nt.nodes.new("ShaderNodeInvert")
        nt.links.new(ramp.outputs["Color"], inv.inputs["Color"])
        # absorption colour must be the complement; keep simple: use ramp colour directly
        vol.inputs["Color"].default_value = (*spec.get("tint", (0.8, 0.4, 0.12)), 1)
        vol.inputs["Density"].default_value = spec.get("density", vol.inputs["Density"].default_value)
        if spec.get("volramp"):
            nt.links.new(ramp.outputs["Color"], vol.inputs["Color"])
            b.inputs["Base Color"].default_value = (1, 1, 1, 1)
            for l in list(nt.links):
                if l.to_socket == b.inputs["Base Color"]:
                    nt.links.remove(l)
        nt.links.new(vol.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    else:
        b.inputs["Subsurface Weight"].default_value = spec.get("sss", 1.0)
        b.inputs["Subsurface Scale"].default_value = 0.0012
        b.inputs["Subsurface Radius"].default_value = (1.0, 0.75, 0.5)
        nt.links.new(ramp.outputs["Color"], b.inputs["Subsurface Radius"]) if False else None
    return m


def image_from_array(name, rgba):
    h, w = rgba.shape[:2]
    img = bpy.data.images.new(name, w, h, alpha=True)
    img.pixels.foreach_set(np.flipud(rgba).ravel())
    img.pack()
    return img


def top_material(kind):
    m = bpy.data.materials.new("top")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage")
    key = "heart" if kind == "heart_flat" else kind
    tex.image = image_from_array("top_" + kind, textures.make(key))
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.45 if kind not in ("americano", "tea") else 0.12
    b.inputs["Subsurface Weight"].default_value = 0.6
    b.inputs["Subsurface Scale"].default_value = 0.002
    nt.links.new(tex.outputs["Color"], b.inputs["Subsurface Radius"])
    # micro bump for foam
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 900.0
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.08
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def rounded_cube(name, size, loc, rot, mat):
    bpy.ops.mesh.primitive_cube_add(size=size, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    bev = o.modifiers.new("bev", "BEVEL")
    bev.width = size * 0.18
    bev.segments = 4
    o.modifiers.new("sub", "SUBSURF").levels = 1
    for p in o.data.polygons:
        p.use_smooth = True
    o.data.materials.append(mat)
    return o


# ---------------------------------------------------------------- scene

def build(drink_id):
    spec = DRINKS[drink_id]
    rb, rt, h, wall, base_t = VESSELS[spec["vessel"]]
    sc = spec.get("scale", 1.0)
    rb, rt, h = rb * sc, rt * sc, h * sc

    def r_out(z):
        return rb + (rt - rb) * z / h

    z1 = base_t + (h - base_t) * spec["fill"]
    z0 = base_t - 0.0004

    # (1) solid glass base with soft outer bevel
    bp = [(0, 0), (rb - 0.004, 0), (rb - 0.0012, 0.0004), (rb, 0.003), (r_out(base_t), base_t), (0, base_t)]
    base = lathe("glass_base", bp)
    gm = glass_material()
    base.data.materials.append(gm)

    # (2) glass ring above the drink: outer up, rounded lip, inner down, closed at z1
    zr = z1 - 0.0015
    prof = []
    for i in range(0, 7):
        z = zr + (h - zr) * i / 6
        prof.append((r_out(z), z))
    lip = wall / 2
    for i in range(1, 6):
        a = math.pi * i / 6
        prof.append((rt - lip + lip * math.cos(a), h + lip * math.sin(a) * 0.9))
    for i in range(6, -1, -1):
        z = zr + (h - zr) * i / 6
        prof.append((r_out(z) - wall, z))
    ring = lathe_ring("glass_ring", prof)
    ring.data.materials.append(gm)

    # (3) the drink itself; its side IS the glass wall (glass reflection via coat)
    lp = [(0, z0)]
    for i in range(0, 9):
        z = z0 + (z1 - z0) * i / 8
        lp.append((r_out(z) - 0.00005, z))
    lp.append((0, z1 - 0.0004))
    liq = lathe("liquid", lp)
    liq.data.materials.append(liquid_material(spec, z0, z1))
    r_in_top = r_out(z1) - 0.0003

    # top disc: domed foam surface carrying latte art
    if spec.get("top"):
        rr = r_in_top
        foam = spec.get("foam", 0.0)
        tp = [(rr, z1 - 0.001)]
        for i in range(1, 9):
            t = i / 8
            tp.append((rr * (1 - t), z1 + foam * math.sin(t * math.pi / 2) ** 0.6))
        tp[-1] = (0, z1 + foam)
        top = lathe("top", tp)
        top.data.materials.append(top_material(spec["top"]))

    # ice
    n_ice = spec.get("ice", 0)
    if n_ice:
        rng = np.random.default_rng(hash(drink_id) % 2 ** 32)
        im = ice_material()
        r_in = r_out(z1) - wall - 0.001
        for k in range(n_ice):
            s = rng.uniform(0.019, 0.023)
            ang = rng.uniform(0, 2 * math.pi)
            rad = rng.uniform(0.0, r_in - s * 0.62)
            z = z1 - (k // 3) * s * 1.05 + rng.uniform(-0.004, 0.01) - s * 0.1
            rounded_cube(f"ice{k}", s, (rad * math.cos(ang), rad * math.sin(ang), z),
                         tuple(rng.uniform(0, 0.6, 3)), im)

    if spec.get("marshmallow"):
        mm, _ = principled("marsh", **{"Base Color": (0.98, 0.95, 0.9, 1), "Roughness": 0.6,
                                         "Subsurface Weight": 1.0, "Subsurface Scale": 0.003})
        rng = np.random.default_rng(5)
        for k in range(5):
            ang = rng.uniform(0, 2 * math.pi)
            rad = rng.uniform(0.004, 0.022)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.0075, depth=0.011,
                                                location=(rad * math.cos(ang), rad * math.sin(ang), z1 + 0.003),
                                                rotation=(rng.uniform(1.0, 1.6), 0, ang))
            o = bpy.context.active_object
            bv = o.modifiers.new("b", "BEVEL")
            bv.width, bv.segments = 0.0025, 4
            for p in o.data.polygons:
                p.use_smooth = True
            o.data.materials.append(mm)
    return h * (1.0 if spec["vessel"] != "cup" else 1.0)


def studio(view, height, size, samples):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device = "CPU"
    cy.samples = samples
    cy.use_denoising = True
    try:
        cy.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    cy.max_bounces = 24
    cy.transmission_bounces = 24
    cy.transparent_max_bounces = 24
    cy.glossy_bounces = 8
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.blur_glossy = 0.5
    sc.render.film_transparent = True
    cy.film_transparent_glass = True
    sc.render.resolution_x = size
    sc.render.resolution_y = int(size * 1.25)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = VIEW
    sc.view_settings.exposure = EXPOSURE
    try:
        sc.view_settings.look = "None" if VIEW == "Standard" else "AgX - Punchy"
    except Exception:
        pass

    world = bpy.data.worlds.new("w")
    sc.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.82, 0.8, 0.78, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.12

    if BG is None:
        # shadow catcher floor (transparent cut-out)
        bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 0, 0))
        floor = bpy.context.active_object
        floor.is_shadow_catcher = True
    else:
        sc.render.film_transparent = False
        # seamless cyclorama sweep in the concept colour
        prof = [(-0.0, 0.0)]
        verts = []
        for i in range(0, 31):
            t = i / 30
            if t < 0.5:
                y, z = -1.0 + t * 2.0 * 1.25, 0.0
            else:
                a = (t - 0.5) * 2 * (math.pi / 2)
                y, z = 0.25 + 0.3 * math.sin(a), 0.3 - 0.3 * math.cos(a)
            verts.append((y, z))
        verts += [(0.55, 0.3 + 0.8 * k / 5) for k in range(1, 6)]
        vv, ff = [], []
        for j, (y, z) in enumerate(verts):
            vv += [(-2, y, z), (2, y, z)]
            if j:
                a = 2 * (j - 1)
                ff.append((a, a + 1, a + 3, a + 2))
        me = bpy.data.meshes.new("sweep")
        me.from_pydata(vv, [], ff)
        for p in me.polygons:
            p.use_smooth = True
        sw = bpy.data.objects.new("sweep", me)
        bpy.context.collection.objects.link(sw)
        mat, b = principled("bg", **{"Base Color": (*BG, 1), "Roughness": 0.85})
        sw.data.materials.append(mat)

    def area(name, loc, rot, size_xy, power, color=(1, 0.97, 0.93)):
        d = bpy.data.lights.new(name, "AREA")
        d.shape = "RECTANGLE"
        d.size, d.size_y = size_xy
        d.energy = power
        d.color = color
        o = bpy.data.objects.new(name, d)
        o.location = loc
        o.rotation_euler = rot
        bpy.context.collection.objects.link(o)
        return o

    def aim(o, target=(0, 0, height * 0.5)):
        import mathutils
        direction = mathutils.Vector(target) - o.location
        o.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

    key = area("key", (-0.32, -0.22, 0.34), (0, 0, 0), (0.18, 0.42), 9 * LIGHT)
    aim(key)
    rim = area("rim", (0.3, 0.32, 0.26), (0, 0, 0), (0.05, 0.4), 7 * LIGHT, (0.95, 0.97, 1.0))
    aim(rim)
    fill = area("fill", (0.35, -0.35, 0.18), (0, 0, 0), (0.4, 0.4), 2 * LIGHT)
    aim(fill)
    top = area("top", (0, 0, 0.55), (0, 0, 0), (0.3, 0.3), 3 * LIGHT)

    cam_d = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cam_d)
    bpy.context.collection.objects.link(cam)
    sc.camera = cam
    import mathutils
    if view == "top":
        cam_d.lens = 85
        cam.location = (0, 0, 0.9)
        cam.rotation_euler = (0, 0, 0)
        sc.render.resolution_y = size
    else:
        cam_d.lens = 85
        elev = math.radians(32)
        dist = 0.30 + height * 2.6
        target = mathutils.Vector((0, 0, height * 0.5))
        cam.location = target + mathutils.Vector((0, -dist * math.cos(elev), dist * math.sin(elev)))
        cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()


def main():
    global LIGHT, BG, EXPOSURE
    args = sys.argv[1:]
    samples, size, view, out = 192, 900, "hero", None
    ids = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--samples":
            samples = int(args[i + 1]); i += 2; continue
        if a == "--size":
            size = int(args[i + 1]); i += 2; continue
        if a == "--view":
            view = args[i + 1]; i += 2; continue
        if a == "--exposure":

            EXPOSURE = float(args[i + 1]); i += 2; continue
        if a == "--light":

            LIGHT = float(args[i + 1]); i += 2; continue
        if a == "--bg":

            hx = args[i + 1].lstrip("#")
            srgb = [int(hx[k:k + 2], 16) / 255 for k in (0, 2, 4)]
            BG = tuple(((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb)
            i += 2; continue
        if a == "--out":
            out = args[i + 1]; i += 2; continue
        ids.append(a); i += 1
    ids = ids or list(DRINKS)
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "photos", "cutout")
    os.makedirs(out, exist_ok=True)
    for d in ids:
        reset()
        h = build(d)
        studio(view, h, size, samples)
        bpy.context.scene.render.filepath = os.path.join(out, f"{d}{'-top' if view == 'top' else ''}.png")
        bpy.ops.render.render(write_still=True)
        print("rendered", d, flush=True)


if __name__ == "__main__":
    main()
