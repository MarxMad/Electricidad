#!/usr/bin/env python3
"""Genera un STL ASCII con bloques conceptuales del flujo: red → tablero → interruptor → foco."""

from __future__ import annotations

from pathlib import Path


def facet(nx: float, ny: float, nz: float, v1, v2, v3) -> str:
    def vline(p):
        return f"      vertex {p[0]:.6f} {p[1]:.6f} {p[2]:.6f}"

    return (
        f"  facet normal {nx:.6f} {ny:.6f} {nz:.6f}\n"
        "    outer loop\n"
        f"{vline(v1)}\n"
        f"{vline(v2)}\n"
        f"{vline(v3)}\n"
        "    endloop\n"
        "  endfacet\n"
    )


def box_to_facets(x0: float, y0: float, z0: float, x1: float, y1: float, z2: float) -> list[str]:
    xm, xx = min(x0, x1), max(x0, x1)
    ym, yy = min(y0, y1), max(y0, y1)
    zm, zz = min(z0, z2), max(z0, z2)
    out: list[str] = []
    # +Z top
    out.append(facet(0, 0, 1, (xm, ym, zz), (xx, ym, zz), (xx, yy, zz)))
    out.append(facet(0, 0, 1, (xm, ym, zz), (xx, yy, zz), (xm, yy, zz)))
    # -Z bottom
    out.append(facet(0, 0, -1, (xm, ym, zm), (xm, yy, zm), (xx, yy, zm)))
    out.append(facet(0, 0, -1, (xm, ym, zm), (xx, yy, zm), (xx, ym, zm)))
    # +Y front
    out.append(facet(0, 1, 0, (xm, yy, zm), (xx, yy, zm), (xx, yy, zz)))
    out.append(facet(0, 1, 0, (xm, yy, zm), (xx, yy, zz), (xm, yy, zz)))
    # -Y back
    out.append(facet(0, -1, 0, (xm, ym, zm), (xm, ym, zz), (xx, ym, zz)))
    out.append(facet(0, -1, 0, (xm, ym, zm), (xx, ym, zz), (xx, ym, zm)))
    # +X right
    out.append(facet(1, 0, 0, (xx, ym, zm), (xx, yy, zm), (xx, yy, zz)))
    out.append(facet(1, 0, 0, (xx, ym, zm), (xx, yy, zz), (xx, ym, zz)))
    # -X left
    out.append(facet(-1, 0, 0, (xm, ym, zm), (xm, ym, zz), (xm, yy, zz)))
    out.append(facet(-1, 0, 0, (xm, ym, zm), (xm, yy, zz), (xm, yy, zm)))
    return out


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out_path = root / "instalacion-luz-basica.stl"
    facets: list[str] = []
    # Escala en mm: flujo en X (izquierda → derecha)
    # 1) Medidor / entrada
    facets.extend(box_to_facets(0, 15, 0, 55, 85, 70))
    # cable delgado
    facets.extend(box_to_facets(55, 44, 25, 62, 56, 35))
    # 2) Tablero + breaker (bloque más alto)
    facets.extend(box_to_facets(62, 8, 0, 160, 92, 95))
    # 3) Cable a interruptor
    facets.extend(box_to_facets(160, 44, 30, 178, 56, 40))
    # 4) Interruptor (pequeño)
    facets.extend(box_to_facets(178, 30, 0, 225, 70, 55))
    # 5) Cable switch leg
    facets.extend(box_to_facets(225, 44, 25, 238, 56, 35))
    # 6) Casquillo + parte superior del foco (bloques simples, bien soportados por visores STL)
    facets.extend(box_to_facets(238, 35, 15, 275, 65, 45))
    facets.extend(box_to_facets(248, 40, 45, 265, 60, 95))

    body = "".join(facets)
    text = "solid instalacion_luz_basica\n" + body + "endsolid instalacion_luz_basica\n"
    out_path.write_text(text, encoding="utf-8")
    print(f"Escrito: {out_path} ({len(facets)} facetas)")


if __name__ == "__main__":
    main()
