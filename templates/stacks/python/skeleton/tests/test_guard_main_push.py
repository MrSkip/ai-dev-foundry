"""Decision matrix for the push guard.

The guard is enforcement machinery — an agent cannot be trusted to reason about
its own restraints, so the restraint has a test. Loaded by path because
`.claude/hooks/` sits outside the importable module tree.
"""

import importlib.util
import json
import pathlib
import subprocess
from collections.abc import Callable
from types import ModuleType

import pytest

HOOK = pathlib.Path(__file__).resolve().parents[1] / ".claude" / "hooks" / "guard_main_push.py"


def load_guard() -> ModuleType:
    spec = importlib.util.spec_from_file_location("guard_main_push", HOOK)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GUARD = load_guard()


def denies(command: str, cwd: str = "") -> bool:
    decision: object = GUARD.pushes_to_main(command, cwd)
    assert isinstance(decision, bool)
    return decision


@pytest.fixture
def repo_on(tmp_path: pathlib.Path) -> Callable[[str], str]:
    """Make a throwaway git repo checked out on the given branch."""

    def make(branch: str) -> str:
        path = tmp_path / branch.replace("/", "_")
        path.mkdir()
        subprocess.run(["git", "init", "-b", branch, str(path)], check=True, capture_output=True)
        return str(path)

    return make


@pytest.mark.parametrize(
    "command",
    [
        "git push -u origin main",
        "git push origin main",
        "git push --force origin main",
        "git push origin HEAD:main",
        "git push origin feature:main",
        "git push origin :main",  # deleting main is still touching main
        "git push --delete origin main",
        "git push origin refs/heads/main",
        "git push --mirror origin",  # pushes every branch, main included
        "git push --all origin",
    ],
)
def test_denies_every_spelling_of_pushing_main(command: str) -> None:
    assert denies(command) is True


@pytest.mark.parametrize(
    "command",
    [
        "git push -u origin feature/x",
        "git push origin HEAD:refs/heads/feature",
        "git push origin main:backup",  # main's content, but main is not the destination
        "git commit -m 'push to main'",  # not a push at all
        "git -C /somewhere/else push origin feature",
        "git checkout -b push-to-main-fix",  # 'push' in a branch name is prose
        "gh pr create --fill",
    ],
)
def test_allows_work_that_does_not_land_on_main(command: str) -> None:
    assert denies(command) is False


def test_denies_main_behind_gits_own_options() -> None:
    assert denies("git -C /repo push origin main") is True
    assert denies("git -c user.name=x push origin main") is True


def test_heredoc_bodies_are_data_not_commands() -> None:
    """A commit message describing a push is not a push — the guard blocked itself on one."""
    message = "git commit -F - <<'MSG'\nfix: stop denying `git push origin main`\nMSG"
    assert denies(message) is False
    # …but a real push before the heredoc is still caught.
    assert denies("git push origin main && git commit -F - <<'MSG'\nnote\nMSG") is True


def test_bare_push_is_judged_by_the_current_branch(repo_on: Callable[[str], str]) -> None:
    assert denies("git push", cwd=repo_on("main")) is True
    assert denies("git push", cwd=repo_on("feature")) is False


def test_explicit_branch_is_allowed_from_a_main_checkout(repo_on: Callable[[str], str]) -> None:
    """The regression this test exists for: a feature push blocked while on main."""
    assert denies("git push -u origin feature/x", cwd=repo_on("main")) is False


def test_cd_prefix_is_judged_where_the_push_runs(repo_on: Callable[[str], str]) -> None:
    """Working in one repo while pushing another must not consult the wrong HEAD."""
    assert denies(f"cd {repo_on('feature')} && git push", cwd="/nonexistent") is False


def run_hook(command: str, cwd: str) -> str:
    """Invoke the hook exactly as .claude/settings.json does: system python3, JSON on stdin."""
    payload = json.dumps({"tool_input": {"command": command}, "cwd": cwd})
    result = subprocess.run(
        ["python3", str(HOOK)], input=payload, capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_hook_runs_under_the_system_interpreter(repo_on: Callable[[str], str]) -> None:
    """A hook that crashes fails *open* — the guard vanishes and nothing says so.

    The system python3 is older than the project's (3.9 on macOS), so this runs
    the file as a subprocess rather than importing it into the 3.12 test venv.
    """
    on_main = repo_on("main")
    denial = json.loads(run_hook("git push origin main", on_main))
    assert denial["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert run_hook("git push -u origin feature/x", on_main) == ""
