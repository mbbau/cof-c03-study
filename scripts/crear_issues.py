"""Crea labels, milestones e issues del plan COF-C03 a partir de PLAN.md.

Se puede correr más de una vez: lo que ya existe se saltea.

Uso (Git Bash, desde la raíz del repo, con gh logueado como mbbau):
    python scripts/crear_issues.py --dry-run    # muestra qué haría
    python scripts/crear_issues.py              # labels, milestones e issues
    python scripts/crear_issues.py --tablero    # además, el Project con los issues
"""
import json
import re
import subprocess
import sys
from pathlib import Path

OWNER = "mbbau"
REPO = f"{OWNER}/cof-c03-study"
TABLERO = "COF-C03 Study Plan"
DRY = "--dry-run" in sys.argv
PLAN = Path(__file__).resolve().parent.parent / "PLAN.md"

sys.stdout.reconfigure(encoding="utf-8")

LABELS = {
    "D1-arquitectura": ("1f77b4", "Dominio 1 · Características y arquitectura (31%)"),
    "D2-gobernanza": ("9467bd", "Dominio 2 · Cuentas y gobernanza de datos (20%)"),
    "D3-carga": ("2ca02c", "Dominio 3 · Carga, descarga y conectividad (18%)"),
    "D4-rendimiento": ("ff7f0e", "Dominio 4 · Rendimiento, consultas y transformación (21%)"),
    "D5-colaboracion": ("17becf", "Dominio 5 · Colaboración de datos (10%)"),
    "quiz": ("e377c2", "Cierra con quiz de dominio"),
    "simulacro": ("d62728", "Simulacro completo o su repaso"),
}
TITULOS = {
    1: "Diagnóstico, las 3 capas, ediciones e interfaces",
    2: "Jerarquía de objetos y parámetros",
    3: "Virtual warehouses",
    4: "Micro-partitions, tipos de tabla y de vista",
    5: "IA/ML: Cortex, Snowpark, notebooks y Streamlit + quiz D1",
    6: "Control de acceso, roles y autenticación",
    7: "Gobernanza de datos",
    8: "Costos y resource monitors + quiz D2",
    9: "Stages, formatos y COPY INTO",
    10: "Snowpipe, streams, tasks y tablas dinámicas",
    11: "Drivers, conectores e integraciones + quiz D3",
    12: "Query Profile e historial de consultas",
    13: "Servicios de optimización y las 3 cachés",
    14: "Transformación de datos + quiz D4",
    15: "Time Travel, Fail-safe, cloning y replicación",
    16: "Data sharing, Marketplace y Native Apps + quiz D5",
    17: "Simulacro 1",
    18: "Repaso del simulacro 1",
    19: "Simulacro 2",
    20: "Repaso final y go/no-go",
}


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.exit(f"Falló: gh {' '.join(args[:3])}\n{r.stderr}")
    return r.stdout


def lista(ruta):
    """Todas las páginas de un endpoint, una línea JSON por elemento."""
    return [json.loads(x) for x in gh("api", "--paginate", ruta, "--jq", ".[] | @json").splitlines() if x]


def leer_plan():
    dias, semana = [], None
    for linea in PLAN.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"## (Semana (\d) · .+)", linea):
            semana = m[1]
        elif linea.startswith("## "):
            semana = None
        elif semana and re.match(r"\| \d\d \|", linea):
            c = [x.strip() for x in linea.strip("|").split("|")]
            dd, mm = c[1].split()[1].split("/")
            dias.append(dict(n=int(c[0]), fecha=c[1], iso=f"2027-{mm}-{dd}", guia=c[2],
                             tema=c[3], lab=c[4] if len(c) > 4 else None, semana=semana))
    if [d["n"] for d in dias] != list(range(1, 21)):
        sys.exit("No pude leer los 20 días de PLAN.md: revisá el formato de las tablas.")
    return dias


def labels_de(d):
    if d["n"] >= 17:
        return ["simulacro"]
    doms = sorted({x[0] for x in re.findall(r"\d\.\d", d["guia"])})
    out = [l for l in LABELS if l[0] == "D" and l[1] in doms]
    return out + (["quiz"] if "**Quiz" in d["tema"] else [])


def cuerpo(d):
    cab = f"**{d['fecha']}** · {d['iso']}\n\n**Guía oficial:** {d['guia']}\n\n"
    if d["n"] in (17, 19):
        return cab + f"""## Actividad

{d['tema']}

## Checklist

- [ ] Hacerlo de corrido, con tiempo y sin apuntes
- [ ] Anotar el puntaje total y por dominio acá abajo
- [ ] Pasar cada error a `errores.md`
- [ ] Actualizar `BACKLOG.md`

## Resultado
"""
    if d["n"] in (18, 20):
        extra = "- [ ] Revisar los 3 criterios del go/no-go de `PLAN.md` y decidir\n" if d["n"] == 20 else ""
        return cab + f"""## Actividad

{d['tema']}

## Checklist

- [ ] Explicar por qué está mal cada opción que elegí
- [ ] Reestudiar los 2 temas más fallados
- [ ] Rehacer esas preguntas sin mirar
{extra}- [ ] Actualizar `BACKLOG.md`

## Notas
"""
    con_lab = d["lab"] and d["lab"] != "Sin lab"
    return cab + f"""## Tema

{d['tema']}

## Lab

{d['lab'] or 'Sin lab'}

## Checklist

- [ ] Repaso activo, sin mirar notas
- [ ] Tema del día
{'- [ ] Lab' + chr(10) if con_lab else ''}- [ ] Quiz y errores en `errores.md`
- [ ] Actualizar `BACKLOG.md`

## Notas
"""


def main():
    dias = leer_plan()
    if DRY:
        print("Labels:", ", ".join(LABELS))
        for d in dias:
            print(f"[{d['semana'][:8]}] Día {d['n']:02d} · {TITULOS[d['n']]}  ({d['iso']})  {labels_de(d)}")
        print("\nDry run: no se creó nada.")
        return

    usuario = gh("api", "user", "--jq", ".login").strip()
    if usuario != OWNER:
        sys.exit(f"gh está logueado como {usuario}. Corré: gh auth switch -u {OWNER}")

    hay = {x["name"] for x in lista(f"repos/{REPO}/labels?per_page=100")}
    for nombre, (color, desc) in LABELS.items():
        if nombre not in hay:
            gh("label", "create", nombre, "-R", REPO, "--color", color, "--description", desc)
            print("label     ", nombre)

    hay = {x["title"] for x in lista(f"repos/{REPO}/milestones?state=all&per_page=100")}
    for semana in dict.fromkeys(d["semana"] for d in dias):
        if semana not in hay:
            fin = max(d["iso"] for d in dias if d["semana"] == semana)
            gh("api", f"repos/{REPO}/milestones", "-f", f"title={semana}", "-f", f"due_on={fin}T12:00:00Z")
            print("milestone ", semana)

    urls = {x["title"]: x["html_url"] for x in lista(f"repos/{REPO}/issues?state=all&per_page=100")}
    for d in dias:
        titulo = f"Día {d['n']:02d} · {TITULOS[d['n']]}"
        if titulo in urls:
            continue
        args = ["issue", "create", "-R", REPO, "--title", titulo, "--body", cuerpo(d), "--milestone", d["semana"]]
        for l in labels_de(d):
            args += ["--label", l]
        urls[titulo] = gh(*args).strip().splitlines()[-1]
        print("issue     ", titulo)

    if "--tablero" in sys.argv:
        proyectos = json.loads(gh("project", "list", "--owner", OWNER, "--limit", "100", "--format", "json"))["projects"]
        num = next((str(p["number"]) for p in proyectos if p["title"] == TABLERO), None)
        if num is None:
            num = str(json.loads(gh("project", "create", "--owner", OWNER, "--title", TABLERO, "--format", "json"))["number"])
            gh("project", "link", num, "--owner", OWNER, "--repo", REPO)
        for d in dias:
            gh("project", "item-add", num, "--owner", OWNER, "--url", urls[f"Día {d['n']:02d} · {TITULOS[d['n']]}"])
        print("tablero   ", TABLERO)

    print(f"\nListo: https://github.com/{REPO}/issues")


if __name__ == "__main__":
    main()
