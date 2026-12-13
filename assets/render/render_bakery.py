"""Grand Coffee — procedural bakery renders in the same studio as the drinks.

Croissant, cinnamon roll and chocolate-chip cookie for the «Добавить сегодня?» rail.
[ДЕМО-ДАННЫЕ] — stand-ins until real product photography exists.

usage: python render_bakery.py [croissant cinnamon-roll cookie] [--samples N] [--size W] [--out DIR]
"""
import math
import os
import random
import sys

import bpy
import mathutils

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_drinks as rd  # noqa: E402  (studio, reset, principled)


def mesh_obj(name, verts, faces, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    for p in me.polygons:
        p.use_smooth = smooth
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o


def baked_material(name, light, dark, gloss=0.25, bump=0.4, scale=60.0):
    """Golden crust: noise-driven mix of light/dark crust + fine bump + egg-wash coat."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexNoise")
    tex.inputs["Scale"].default_value = scale
    tex.inputs["Detail"].default_value = 6
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Normal"], sep.inputs[0])
    # darker where the surface faces up (more heat) + noise
    mix_f = nt.nodes.new("ShaderNodeMath")
    mix_f.operation = "MULTIPLY_ADD"
    nt.links.new(sep.outputs["Z"], mix_f.inputs[0])
    mix_f.inputs[1].default_value = 0.55
    nt.links.new(tex.outputs["Fac"], mix_f.inputs[2])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[0].color = (*light, 1)
    ramp.color_ramp.elements[1].position = 0.95
    ramp.color_ramp.elements[1].color = (*dark, 1)
    nt.links.new(mix_f.outputs[0], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.6
    b.inputs["Coat Weight"].default_value = gloss
    b.inputs["Coat Roughness"].default_value = 0.25
    b.inputs["Subsurface Weight"].default_value = 0.15
    b.inputs["Subsurface Scale"].default_value = 0.003
    bn = nt.nodes.new("ShaderNodeBump")
    bn.inputs["Strength"].default_value = bump
    bn.inputs["Distance"].default_value = 0.0006
    nt.links.new(tex.outputs["Fac"], bn.inputs["Height"])
    nt.links.new(bn.outputs["Normal"], b.inputs["Normal"])
    return m


# ---------------------------------------------------------------- croissant

def croissant():
    seg_u, seg_v = 220, 48
    ridges = 7
    verts, faces = [], []
    length_ang = math.radians(215)
    R = 0.034  # arc radius of the crescent spine
    for i in range(seg_u + 1):
        t = i / seg_u
        a = -length_ang / 2 + t * length_ang
        c = mathutils.Vector((R * math.sin(a), -R * math.cos(a) + R * 0.75, 0))
        tangent = mathutils.Vector((math.cos(a), math.sin(a), 0)).normalized()
        side = tangent.cross(mathutils.Vector((0, 0, 1))).normalized()
        base = 0.024 * math.sin(math.pi * (0.03 + 0.94 * t)) ** 1.1 + 0.0025
        ridge = abs(math.sin(math.pi * ridges * t)) ** 0.55
        r = base * (0.82 + 0.22 * ridge)
        for j in range(seg_v):
            v = 2 * math.pi * j / seg_v
            p = c + side * (r * math.cos(v)) + mathutils.Vector((0, 0, 1)) * (r * 0.78 * max(math.sin(v), -0.25) + r * 0.2)
            verts.append(tuple(p))
    for i in range(seg_u):
        for j in range(seg_v):
            a = i * seg_v + j
            b = i * seg_v + (j + 1) % seg_v
            faces.append((a, a + seg_v, b + seg_v, b))
    # caps
    for end, rng in ((0, range(seg_v)), (seg_u, range(seg_v))):
        ci = len(verts)
        ring = [end * seg_v + j for j in rng]
        cx = sum(verts[k][0] for k in ring) / seg_v
        cy = sum(verts[k][1] for k in ring) / seg_v
        cz = sum(verts[k][2] for k in ring) / seg_v
        verts.append((cx, cy, cz))
        for j in range(seg_v):
            f = (ring[j], ring[(j + 1) % seg_v], ci)
            faces.append(f if end else f[::-1])
    o = mesh_obj("croissant", verts, faces)
    o.data.materials.append(baked_material("crust", (0.6, 0.25, 0.04), (0.22, 0.065, 0.008), gloss=0.28))
    o.rotation_euler = (0, 0, math.radians(180))
    return 0.05


# ---------------------------------------------------------------- cinnamon roll

def cinnamon_roll():
    pts = []
    turns, a0, k = 3.2, 0.004, 0.0068
    n = 900
    for i in range(n + 1):
        th = 2 * math.pi * turns * i / n
        r = a0 + k * th / (2 * math.pi)
        pts.append((r * math.cos(th), r * math.sin(th)))
    h = 0.032
    # dough ribbon: a thick rounded wall along the spiral
    seg_v = 24
    verts, faces = [], []
    w = 0.0042
    for i, (x, y) in enumerate(pts):
        th = 2 * math.pi * turns * i / n
        nx, ny = math.cos(th), math.sin(th)
        taper = min(1, i / 40) * (1 - 0.35 * (i / n) ** 4)
        top = h * (0.78 + 0.22 * math.cos(math.hypot(x, y) / 0.03 * 1.4)) * taper + 0.006
        for j in range(seg_v):
            v = 2 * math.pi * j / seg_v
            dx = w * math.cos(v)
            dz = (top / 2) * (1 + math.sin(v) * 0.98)
            verts.append((x + nx * dx, y + ny * dx, dz))
    for i in range(n):
        for j in range(seg_v):
            a = i * seg_v + j
            b = i * seg_v + (j + 1) % seg_v
            faces.append((a, b, b + seg_v, a + seg_v))
    o = mesh_obj("roll", verts, faces)
    o.data.materials.append(baked_material("roll", (0.62, 0.3, 0.07), (0.25, 0.08, 0.012), gloss=0.3, scale=45))
    # icing drizzle: a few wobbly tubes across the top
    icing, _ = rd.principled("icing", **{"Base Color": (0.95, 0.92, 0.86, 1), "Roughness": 0.35,
                                         "Subsurface Weight": 0.5, "Subsurface Scale": 0.002, "Coat Weight": 0.3})
    random.seed(4)
    for s in range(1, 4):
        cu = bpy.data.curves.new(f"ic{s}", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.0009
        cu.use_fill_caps = True
        cu.bevel_resolution = 4
        sp = cu.splines.new("NURBS")
        m = 9
        sp.points.add(m - 1)
        ang = math.radians(-35 + s * 17 + random.uniform(-4, 4))
        for q in range(m):
            t = -1 + 2 * q / (m - 1)
            L = 0.024 * t * (1 - 0.15 * abs(s - 2))
            x = L * math.cos(ang) + 0.003 * math.sin(q * 2.1 + s)
            y = L * math.sin(ang) + 0.004 * math.cos(q * 1.7 + s) + (s - 2) * 0.007
            rr_ = math.hypot(L * math.cos(ang), L * math.sin(ang) + (s - 2) * 0.007)
            z = h * (0.78 + 0.22 * math.cos(rr_ / 0.03 * 1.4)) + 0.0028
            sp.points[q].co = (x, y, z, 1)
        sp.use_endpoint_u = True
        sp.order_u = 4
        ob = bpy.data.objects.new(f"ic{s}", cu)
        ob.data.materials.append(icing)
        bpy.context.collection.objects.link(ob)
    return 0.04


# ---------------------------------------------------------------- cookie

def cookie():
    seg_u, seg_v = 140, 30
    R, H = 0.038, 0.015
    verts, faces = [], []
    random.seed(7)
    lobes = [(random.uniform(0, 2 * math.pi), random.uniform(0.02, 0.05), random.randint(3, 7)) for _ in range(4)]
    for i in range(seg_v + 1):
        v = i / seg_v  # 0 bottom centre → 1 top centre around the rim
        phi = math.pi * v
        for j in range(seg_u):
            th = 2 * math.pi * j / seg_u
            wob = 1 + sum(a * math.sin(k * th + p) for p, a, k in lobes)
            rr = R * wob * (math.sin(phi) ** 0.35)
            z = H * (0.5 - 0.5 * math.cos(phi)) * (1 + 0.25 * math.sin(phi) ** 2)
            verts.append((rr * math.cos(th), rr * math.sin(th), z))
    for i in range(seg_v):
        for j in range(seg_u):
            a = i * seg_u + j
            b = i * seg_u + (j + 1) % seg_u
            faces.append((a, b, b + seg_u, a + seg_u))
    o = mesh_obj("cookie", verts, faces)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bm.to_mesh(o.data)
    bm.free()
    tex = bpy.data.textures.new("ck", "CLOUDS")
    tex.noise_scale = 0.008
    d = o.modifiers.new("disp", "DISPLACE")
    d.texture = tex
    d.strength = 0.0035
    sub = o.modifiers.new("sub", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 2
    o.modifiers.move(1, 0)
    o.data.materials.append(baked_material("cookie", (0.66, 0.36, 0.1), (0.3, 0.12, 0.02), gloss=0.05, bump=1.2, scale=70))
    choc, _ = rd.principled("choc", **{"Base Color": (0.05, 0.02, 0.01, 1), "Roughness": 0.3, "Coat Weight": 0.2})
    for c in range(9):
        a = random.uniform(0, 2 * math.pi)
        r = R * 0.78 * math.sqrt(random.uniform(0.02, 1))
        x, y = r * math.cos(a), r * math.sin(a)
        zt = H * (0.95 - 0.55 * (r / R) ** 2) - 0.0005
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=random.uniform(0.0055, 0.0075), location=(x, y, zt))
        ch = bpy.context.active_object
        ch.scale = (1, random.uniform(0.8, 1.2), random.uniform(0.6, 0.85))
        ch.rotation_euler = (random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3))
        ch.data.materials.append(choc)
        bpy.ops.object.shade_smooth()
    return 0.035


ITEMS = {"croissant": croissant, "cinnamon-roll": cinnamon_roll, "cookie": cookie}


def main():
    args = sys.argv[1:]
    samples, size, out, ids = 96, 800, None, []
    i = 0
    while i < len(args):
        if args[i] == "--samples":
            samples = int(args[i + 1]); i += 2; continue
        if args[i] == "--size":
            size = int(args[i + 1]); i += 2; continue
        if args[i] == "--out":
            out = args[i + 1]; i += 2; continue
        ids.append(args[i]); i += 1
    ids = ids or list(ITEMS)
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(out, exist_ok=True)
    for name in ids:
        rd.reset()
        h = ITEMS[name]()
        rd.studio("hero", h, size, samples)
        bpy.context.scene.render.filepath = os.path.join(out, f"{name}.png")
        bpy.ops.render.render(write_still=True)
        print("rendered", name, flush=True)


if __name__ == "__main__":
    main()
