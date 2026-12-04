#!/usr/bin/env python3
"""Validate the public REHT catalogue; optionally compare selected tags to GitHub."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

SEG = r"[A-Za-z0-9._-]+"
REPO = re.compile(rf"^{SEG}/{SEG}$")
SHA = re.compile(r"^[0-9a-f]{40}$")


def need(condition, message):
    if not condition:
        raise ValueError(message)


def github_path(url):
    parsed = urlsplit(url)
    need(parsed.scheme == "https" and parsed.netloc == "github.com" and not parsed.query and not parsed.fragment,
         f"not a canonical GitHub URL: {url}")
    path = parsed.path.strip("/").split("/")
    need(len(path) >= 2 and REPO.fullmatch("/".join(path[:2])), f"invalid GitHub repo in {url}")
    return path


def validate(doc):
    need(doc.get("schema_version") == "1.0", "unsupported catalogue version")
    groups = {g["id"] for g in doc["groups"]}
    rows = doc["projects"]
    ids = set()
    for p in rows:
        ident = p["id"]
        need(isinstance(ident, str) and re.fullmatch(SEG, ident) and ident not in ids,
             f"invalid or duplicate project id: {ident}")
        ids.add(ident)
        need(p["group"] in groups, f"{ident}: unknown group")
        need(github_path(p["repository"]) == ["rrglab", ident], f"{ident}: mismatched project URL")
        access = p["model_access"]
        need(access["mode"] in {"external-agent", "optional-provider", "provider-routing", "upstream-provider", "host-plugin", "local-model"} and isinstance(access["notes"], str) and bool(access["notes"].strip()), f"{ident}: missing access mode")
        need(access["browser_url"] is None or access["browser_url"] == f"https://rrglab.github.io/{ident}/", f"{ident}: unexpected browser URL")
        guide = p["documentation"]
        for key, file in (("readme", "README.md"), ("agent_instructions", "AGENTS.md")):
            need(github_path(guide[key]) == ["rrglab", ident, "blob", guide["ref"], file],
                 f"{ident}: inconsistent {key}")
        r = p.get("release")
        if r is None:
            need(p["repository_role"] == "upstream_fork", f"{ident}: no declared release")
            continue
        need(SHA.fullmatch(r["commit"]), f"{ident}: missing exact 40-hex release commit")
        repo = github_path(r["repository"])
        need(len(repo) == 2 and (repo == ["rrglab", ident] or p["repository_role"] == "reference_mirror"),
             f"{ident}: unlabelled external release")
        need(github_path(r["url"]) == repo + ["releases", "tag", r["tag"]], f"{ident}: tag URL mismatch")
        need(github_path(r["source_start"])[:-1] == repo + ["blob", r["commit"]], f"{ident}: release guide is not pinned")
        if r.get("agent_instructions"):
            need(github_path(r["agent_instructions"]) == repo + ["blob", r["commit"], "AGENTS.md"],
                 f"{ident}: release agent guide is not pinned")
        q = p.get("quick_check")
        if q:
            need(q["commit"] == r["commit"] and q["model_credentials_required"] is False
                 and isinstance(q["steps"], list) and q["steps"] and isinstance(q["observed_result"], str),
                 f"{ident}: quick check does not match release")
    need(doc["project_count"] == len(rows) and doc["public_repository_count"] == len(rows) + 1,
         "inventory totals do not match this snapshot")
    return {p["id"]: p for p in rows}


def get(path):
    req = Request("https://api.github.com/repos/" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "rrglab-public-catalogue-verifier"})
    with urlopen(req, timeout=15) as response:
        return json.load(response)


def check_release(p, fetch=get):
    r = p.get("release")
    need(r is not None, f"{p['id']}: no REHT release to check")
    owner_repo = "/".join(github_path(r["repository"]))
    tag = quote(unquote(r["tag"]), safe="")
    live = fetch(owner_repo + "/releases/tags/" + tag)
    need(live["tag_name"] == r["tag"] and live["draft"] is False
         and live["prerelease"] == r["github_prerelease"], f"{p['id']}: GitHub release disagreement")
    commit = fetch(owner_repo + "/commits/" + tag)
    need(commit["sha"] == r["commit"], f"{p['id']}: tag no longer points at the listed commit")
    return commit["sha"]


def main():
    argp = argparse.ArgumentParser(description=__doc__)
    argp.add_argument("--catalog", type=Path, default=Path(__file__).with_name("projects.json"))
    argp.add_argument("--check-release", action="append", default=[], metavar="PROJECT",
                      help="Use the unauthenticated GitHub API for this project (two requests); repeat as needed.")
    args = argp.parse_args()
    try:
        rows = validate(json.loads(args.catalog.read_text()))
        print(f"Catalogue structure: {len(rows)} projects, {sum(bool(p.get('release')) for p in rows.values())} pinned releases.")
        for ident in args.check_release:
            print(f"{ident}: release tag points to {check_release(rows[ident])}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Catalogue check failed: {exc}", file=sys.stderr)
        return 1
    print("No project code was run. Catalogue checks are not product tests or attestations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
