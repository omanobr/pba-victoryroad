#!/usr/bin/env python3
"""Publishes here the current PK Builder of each console: PBA-<version>-PS5.zip and PBA-<version>-NSW.zip.

The builds are made in each console's own (private) repository. This takes the newest release of each, checks
that its zip carries nothing of the game, gives it its public name and makes a release here with both, so the
Latest release always has the current build of each console. A test build (a pre-release there, newer than the
last normal one) becomes a pre-release here with only that console's zip. Nothing is published when nothing
changed, so it can run every hour.

Runs in the "Publicar as builds" workflow (.github/workflows/publish.yml) with the PBA_READ_TOKEN secret (reads
the private repositories; the workflow's own token writes the releases here), or on a PC where gh is logged in:
  python scripts/publish.py [--dry-run]
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

PUBLIC = "omanobr/pba-victoryroad"
CONSOLES = {  # public suffix: where the builds come from and the name of the PK Builder zip there
    "PS5": ("PS5", "omanobr/victoryroad-pba-ps5", re.compile(r"^PK-Builder-PS5-(?P<v>\d+(?:\.\d+)+)\.zip$")),
    "NSW": ("Switch", "omanobr/victoryroad-pba", re.compile(r"^victoryroad-pba-v(?P<v>\d+(?:\.\d+)+)\.zip$")),
}
# Never published, inside a zip (under its top folder): notes about the game, diffs over its code, test drivers.
NOT_PUBLIC = ("pipeline/game_patches/", "pipeline/bench/", "CLAUDE.md", "docs/DESCOBERTAS")
DRY = "--dry-run" in sys.argv


def gh(*args: str, public: bool = False) -> str:
    env = dict(os.environ)
    if public and env.get("GH_PUBLIC_TOKEN"):
        env["GH_TOKEN"] = env["GH_PUBLIC_TOKEN"]
    r = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", env=env)
    if r.returncode:
        raise SystemExit(f"gh {' '.join(args[:3])}: {r.stderr.strip()}")
    return r.stdout


def releases(repo: str, public: bool = False) -> list[dict]:
    return json.loads(gh("api", f"repos/{repo}/releases?per_page=50", public=public))


def builds(repo: str, pattern: re.Pattern) -> tuple[list[dict], dict | None]:
    """(the normal builds, newest first; the newest test build if it is newer than all of them), each as
    {version, tag, asset, notes}."""
    normals, test = [], None
    for rel in releases(repo):  # newest first
        if rel["draft"]:
            continue
        asset = next((a["name"] for a in rel["assets"] if pattern.match(a["name"])), None)
        if not asset:
            continue  # engine/runtime pre-releases have other assets
        b = {"version": pattern.match(asset)["v"], "tag": rel["tag_name"], "asset": asset, "notes": rel["body"] or ""}
        if rel["prerelease"]:
            if not normals and test is None:
                test = b
        else:
            normals.append(b)
    return normals, test


def public_notes(text: str) -> str:
    lines = [ln for ln in text.splitlines()
             if "Full Changelog" not in ln and "github.com/omanobr/victoryroad" not in ln and "Generated with" not in ln]
    text = "\n".join(lines).strip()
    if text.startswith("#"):  # a title of its own: the section here already has one
        text = text.split("\n", 1)[1].strip() if "\n" in text else ""
    return re.sub(r"Pok[eé]mon Battle Advanced", "PBA", text) or "Veja o LEIA-ME dentro do zip."


def section(key: str, normals: list[dict], before: str | None) -> str:
    """A console's part of the release notes: what changed since the version the last public release had (every
    version in between, when several came out), or its notes folded away when it did not change."""
    name, cur = CONSOLES[key][0], normals[0]
    if before == cur["version"]:
        return (f"## {name} {cur['version']} (sem mudança)\n\nO mesmo da release anterior.\n\n<details><summary>"
                f"O que a {cur['version']} trouxe</summary>\n\n{public_notes(cur['notes'])}\n\n</details>")
    new = []
    for b in normals:
        if b["version"] == before or len(new) == 5:
            break
        new.append(b)
    if before is None or len(new) == 1:  # first time here, or one version since the last release
        return f"## {name} {cur['version']}\n\n{public_notes(cur['notes'])}"
    return f"## {name} {cur['version']}\n\nNovidades desde a {before}:\n\n" + "\n\n".join(
        f"### {b['version']}\n\n{public_notes(b['notes'])}" for b in new)


def fetch(key: str, b: dict, folder: Path) -> Path | None:
    """The build's zip under its public name, or None when it carries something that is not public."""
    _, repo, _ = CONSOLES[key]
    gh("release", "download", b["tag"], "--repo", repo, "--pattern", b["asset"], "--dir", str(folder), "--clobber")
    src = folder / b["asset"]
    names = zipfile.ZipFile(src).namelist()
    inner = [n.split("/", 1)[1] if "/" in n else n for n in names]
    bad = sorted({n for n in inner if n.startswith(NOT_PUBLIC)})
    if bad:
        print(f"  {key} {b['version']}: NÃO publicado, o zip traz {len(bad)} arquivo(s) que não são públicos "
              f"(ex.: {bad[0]})")
        return None
    out = folder / f"PBA-{b['version']}-{key}.zip"
    src.replace(out)
    return out


def main() -> int:
    if os.environ.get("CI") and not os.environ.get("GH_TOKEN"):
        print("sem o segredo PBA_READ_TOKEN: nada a fazer (veja o README, seção Publicação)")
        return 0
    public = releases(PUBLIC, public=True)
    have = {r["tag_name"] for r in public}
    # The versions the last normal public release has (its tag: "ps5-0.4.4_nsw-0.4.0").
    last = next((r["tag_name"] for r in public if not r["draft"] and not r["prerelease"]), "")
    before = dict(part.split("-", 1) for part in last.split("_") if "-" in part)
    found = {key: builds(repo, pat) for key, (_, repo, pat) in CONSOLES.items()}
    for key, (normals, test) in found.items():
        print(f"{CONSOLES[key][0]}: normal {normals[0]['version'] if normals else None}, "
              f"teste {test and test['version']}, na última release daqui {before.get(key.lower())}")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        # The normal release: the current build of every console.
        normal = {k: ns[0] for k, (ns, _) in found.items() if ns}
        tag = "_".join(f"{k.lower()}-{b['version']}" for k, b in normal.items())
        if normal and tag not in have:
            files = {k: fetch(k, b, folder) for k, b in normal.items()}
            files = {k: f for k, f in files.items() if f}
            tag = "_".join(f"{k.lower()}-{normal[k]['version']}" for k in files)
            if files and tag not in have:
                title = " · ".join(f"{CONSOLES[k][0]} {normal[k]['version']}" for k in files)
                notes = "Os PK Builders atuais. Baixe o do seu console; o tutorial está no README.\n\n" + "\n\n".join(
                    section(k, found[k][0], before.get(k.lower())) for k in files)
                notes += "\n\nNenhum dos arquivos traz o jogo: baixe-o em https://thedaigan.itch.io/pba"
                notes += "\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)"
                print(f"publicando {tag}: {', '.join(f.name for f in files.values())}")
                if DRY:
                    print("---- notas ----\n" + notes + "\n---------------")
                else:
                    (folder / "notes.md").write_text(notes, encoding="utf-8")
                    gh("release", "create", tag, *map(str, files.values()), "--repo", PUBLIC, "--title", title,
                       "--notes-file", str(folder / "notes.md"), "--latest", public=True)
        # Test builds: a pre-release each, not Latest.
        for key, (_, test) in found.items():
            if not test:
                continue
            ttag = f"{key.lower()}-{test['version']}-teste"
            if ttag in have:
                continue
            f = fetch(key, test, folder)
            if f:
                print(f"publicando {ttag} (teste): {f.name}")
                if not DRY:
                    (folder / "notes.md").write_text(
                        f"Versão de teste do {CONSOLES[key][0]}. A versão normal é a da release Latest.\n\n"
                        + public_notes(test["notes"]), encoding="utf-8")
                    gh("release", "create", ttag, str(f), "--repo", PUBLIC, "--title",
                       f"{CONSOLES[key][0]} {test['version']} (teste)", "--notes-file", str(folder / "notes.md"),
                       "--prerelease", "--latest=false", public=True)
    print("pronto")
    return 0


if __name__ == "__main__":
    sys.exit(main())
