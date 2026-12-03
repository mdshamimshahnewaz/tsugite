"""What `tsugite init` leaves on disk, and the promises the shipped files make."""

import re
import shutil
import subprocess
import sys

import pytest
from conftest import REPO

ROOT_ALLOWED = {"AGENTS.md", "CLAUDE.md", ".gitignore", ".claude", "_tsugite"}
PATH_RE = re.compile(r"`((?:_tsugite|\.claude)/[^`\s]*|(?:process|foundation|ui|specs|templates|examples|solutions)/[^`\s]+)`")


def shipped_text(root):
    for p in sorted(root.rglob("*.md")):
        yield p, p.read_text(encoding="utf-8", errors="ignore")


def unresolved_paths(project):
    """Every backticked path in a shipped file, checked against the installed project."""
    missing = []
    for p, txt in shipped_text(project):
        for ref in PATH_RE.findall(HTML_free(txt)):
            if re.search(r"[<\[*]", ref) or re.match(r"_tsugite/specs/[A-Z]{4}-", ref):
                continue  # a placeholder, or the example project's own specs
            base = project if ref.startswith(("_tsugite", ".claude")) else project / "_tsugite"
            if not (base / ref.rstrip("/")).exists():
                missing.append(f"{p.relative_to(project)} → {ref}")
    return missing


def HTML_free(txt):
    return re.sub(r"<!--.*?-->", "", txt, flags=re.DOTALL)


def test_nothing_but_pointers_at_the_project_root(project):
    """The whole point of _tsugite/: the framework does not scatter itself over a project."""
    assert {p.name for p in project.iterdir()} <= ROOT_ALLOWED


def test_the_framework_lives_under_one_folder(project):
    home = project / "_tsugite"
    for rel in [
        "START-HERE.md", "START-HERE.bn.md", "AGENTS.md", "bin/tsugite.py",
        "process/workflow.md", "process/conventions.md",
        "foundation/product.md", "foundation/constitution.md", "foundation/architecture.md",
        "foundation/tech-stack.md", "foundation/decisions.md", "foundation/glossary.md",
        "ui/platform.md", "ui/tokens.md", "ui/components.md", "ui/patterns.md",
        "ui/content.md", "ui/rules.md", "specs/INDEX.md", "templates/feature-prompt.md",
        "examples/README.md", "examples/CYCLE-feature.md", "foundation/team.md",
        "specs/maintenance.md", "process/playbooks/kickoff.md", "process/playbooks/ui.md",
    ]:
        assert (home / rel).is_file(), rel


def test_root_files_are_pointers_only(project):
    for name in ("AGENTS.md", "CLAUDE.md"):
        txt = (project / name).read_text(encoding="utf-8")
        assert "_tsugite/AGENTS.md" in txt
        assert len(txt.splitlines()) < 20, f"{name} is accumulating content"


def test_project_name_is_substituted(project):
    txt = (project / "_tsugite" / "foundation" / "constitution.md").read_text(encoding="utf-8")
    assert "TestProject" in txt and "{{PROJECT_NAME}}" not in txt


def test_fresh_install_checks_clean(tool, project):
    """`init` into an empty folder must give a project whose first `check` passes."""
    assert tool.cmd_check(project, write=True) == 0


def test_fresh_install_passes_verify_before_any_check(tool, project):
    """The shipped starter INDEX.md differed from what `check` generates, so a team whose
    CI ran `check --verify` failed on the very first commit after `init`."""
    assert tool.cmd_check(project, write=False, verify=True) == 0


def test_every_path_in_every_shipped_file_resolves(project):
    """Paths once pointed one level wrong, or at files that never shipped."""
    assert unresolved_paths(project) == []


def test_no_ui_install_leaves_out_ui_and_breaks_nothing_else(tool, tmp_path):
    target = tmp_path / "api-only"
    tool.cmd_init(target, "ApiOnly", no_ui=True)
    assert not (target / "_tsugite" / "ui").exists()
    assert not (target / ".claude" / "skills" / "tsugite-ui").exists()
    ui_only = ("_tsugite/ui", "_tsugite/examples/ui", "_tsugite/examples/CYCLE-ui.md",
               ".claude/skills/tsugite-ui", ".claude/commands/ui-setup.md", "ui/", "examples/ui",
               "_tsugite/process/playbooks/ui.md", "_tsugite/process/playbooks/ui-setup.md")
    leftovers = [m for m in unresolved_paths(target) if not m.split(" → ")[1].startswith(ui_only)]
    assert leftovers == []
    assert tool.cmd_check(target, write=True) == 0


def test_the_checker_ships_inside_the_project_with_its_version(tool, project):
    """A project must be checkable with nothing installed but Python."""
    copy = (project / "_tsugite" / "bin" / "tsugite.py").read_text(encoding="utf-8")
    assert f'VERSION = "{tool.VERSION}"' in copy


def test_init_from_the_copied_checker_explains_itself(project):
    """The docs said every command ran from the copy; `init` failed there with a path."""
    out = subprocess.run([sys.executable, "_tsugite/bin/tsugite.py", "init", "x"],
                         cwd=project, capture_output=True, text=True, check=False)
    assert out.returncode == 2 and "npx tsugite init" in out.stderr


def test_guides_in_both_languages_have_the_same_shape(project):
    """The Bengali guide drifted from the English one before. Same headings, same order."""
    def shape(name):
        txt = (project / "_tsugite" / name).read_text(encoding="utf-8")
        return [ln.split(" ", 1)[0] for ln in txt.splitlines() if re.match(r"#{1,3} ", ln)]
    assert shape("START-HERE.md") == shape("START-HERE.bn.md")


STACK_WORDS = re.compile(
    r"\b(pytest|django|drf|postgres(?:ql)?|react|next\.js|tailwind|vite|jest|npm run|"
    r"node_modules|\.tsx|(?<!tsugite)\.py\b|bengali|বাংলা ফন্ট)\b", re.IGNORECASE)


def test_framework_assumes_no_stack(project):
    """Templates once named Django, Tailwind, .tsx files and a Python test runner. A stack
    belongs in the project's own tech-stack.md. Examples and the Python checker are exempt;
    the conventions file shows two languages on purpose."""
    found = []
    for p, txt in shipped_text(project / "_tsugite"):
        rel = p.relative_to(project).as_posix()
        if rel.startswith("_tsugite/examples/") or rel.endswith("START-HERE.bn.md"):
            continue
        for m in STACK_WORDS.finditer(txt):
            found.append(f"{rel}: {m.group(0)}")
    assert found == []


@pytest.mark.skipif(shutil.which("ruff") is None, reason="ruff not installed")
def test_the_tool_obeys_the_lint_rules_it_ships():
    """`bin/` used to be excluded from ruff because the checker failed it."""
    out = subprocess.run(["ruff", "check", "--no-cache", "bin/", "tests/"], cwd=REPO,
                         capture_output=True, text=True, check=False)
    assert out.returncode == 0, out.stdout
