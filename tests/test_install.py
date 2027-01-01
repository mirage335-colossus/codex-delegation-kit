"""Disposable filesystem tests; never read or write the real Codex home."""

import importlib.util
import json
from pathlib import Path
import os
import sys
import tempfile
import unittest
from unittest import mock


MODULE_PATH = Path(__file__).absolute().parents[1] / "install.py"
SPEC = importlib.util.spec_from_file_location("delegation_install", MODULE_PATH)
kit = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = kit
SPEC.loader.exec_module(kit)
PUBLISHED_LEGACY_AGENTS_BLOCK = (
    "# >>> CODEX GLOBAL DELEGATION KIT (managed; do not edit) >>>\n"
    "For coding, repository investigation, debugging, software design, and technical factual research tasks, "
    "read and follow `{{policy}}` before deciding whether to delegate.\n"
    "Preserve the user's selected primary model. Project contracts and authorization "
    "constraints remain applicable.\n"
    "# <<< CODEX GLOBAL DELEGATION KIT <<<\n"
)
PUBLISHED_OLD22_AGENTS_BLOCK = (
    "# >>> CODEX GLOBAL DELEGATION KIT (managed; do not edit) >>>\n"
    "For coding, repository investigation, debugging, software design, and technical factual research, "
    "before substantive work on each new main task, obtain one initial review from the pinned `astra_initial` "
    "role (`gpt-6-astra` at `ultra`) using only the original prompt and context already available. Do no "
    "preparatory investigation, planning, decomposition, or implementation, and do not dispatch any other "
    "subagent, before obtaining that review. Ask about intent, constraints, ambiguities, approaches and "
    "alternatives, and early user questions. Clearly trivial mechanical authorized configuration edits, "
    "Git pulls, or basic recompiles may skip this review; if unsure, get the review. Reuse it for ordinary "
    "progress and continuations and delegated subtasks; do not repeat it or apply it recursively. Then read "
    "and follow `{{policy}}` before deciding whether to delegate.\n"
    "Preserve the user's selected primary model. Project contracts and authorization "
    "constraints remain applicable.\n"
    "# <<< CODEX GLOBAL DELEGATION KIT <<<\n"
)
PUBLISHED_OLD23_PREVIOUS_AGENTS_BLOCK = (
    "# >>> CODEX GLOBAL DELEGATION KIT (managed; do not edit) >>>\n"
    "For coding, repository investigation, debugging, software design, and technical factual research, "
    "before substantive work on each new main task, obtain one initial review from the pinned `astra_initial` "
    "role (`gpt-6-astra` at `ultra`) using only the original prompt and context already available. Do no "
    "preparatory investigation, planning, decomposition, or implementation, and do not dispatch any other "
    "subagent, before obtaining that review. Ask about intent, constraints, ambiguities, approaches and "
    "alternatives, and early user questions. Clearly trivial mechanical authorized configuration edits, "
    "Git pulls, or basic recompiles may skip this review; if unsure, get the review. Reuse it for ordinary "
    "progress and continuations and delegated subtasks; do not repeat it or apply it recursively. Then read "
    "and follow `{{policy}}` before deciding whether to delegate.\n"
    "Before concluding substantive work as complete, \"done for now\", a partial handoff, "
    "or waiting for user input because useful progress appears exhausted, obtain the mandatory completion review "
    "from `astra_expert` (`gpt-6-astra` at `ultra`) described in the policy. It must examine current evidence, "
    "search existing solutions, brainstorm alternatives and perform relevant external research. Resolve feasible "
    "authorized next steps before concluding. Honor explicit user stops and genuine permission/budget limits; "
    "report unavailable review honestly. This gate is separate from the initial consultation and is not recursive "
    "for delegated subtasks.\n"
    "Preserve the user's selected primary model. Project contracts and authorization "
    "constraints remain applicable.\n"
    "# <<< CODEX GLOBAL DELEGATION KIT <<<\n"
)
PUBLISHED_OLD21_AGENTS_BLOCK = (
    "# >>> CODEX GLOBAL DELEGATION KIT (managed; do not edit) >>>\n"
    "For coding, repository investigation, debugging, software design, and technical factual research, "
    "before substantive work on each new main task, obtain one initial Astra review using only the original "
    "prompt and context already available. Do no preparatory investigation, planning, decomposition, "
    "or implementation, and do not dispatch any other subagent, before obtaining that review. "
    "Ask about intent, constraints, ambiguities, approaches "
    "and alternatives, and early user questions. Clearly trivial mechanical authorized configuration edits, "
    "Git pulls, or basic recompiles may skip this review; if unsure, get the review. Reuse it for ordinary "
    "progress and continuations and delegated subtasks; do not repeat it or apply it recursively. Then read "
    "and follow `{{policy}}` before deciding whether to delegate.\n"
    "Preserve the user's selected primary model. Project contracts and authorization "
    "constraints remain applicable.\n"
    "# <<< CODEX GLOBAL DELEGATION KIT <<<\n"
)


def published_legacy_agents_block(target):
    return PUBLISHED_LEGACY_AGENTS_BLOCK.replace("{{policy}}", str(target / "policy.md"))


def published_old23_previous_agents_block(target):
    return PUBLISHED_OLD23_PREVIOUS_AGENTS_BLOCK.replace("{{policy}}", str(target / "policy.md"))


def published_old22_agents_block(target):
    return PUBLISHED_OLD22_AGENTS_BLOCK.replace("{{policy}}", str(target / "policy.md"))


def published_old21_agents_block(target):
    return PUBLISHED_OLD21_AGENTS_BLOCK.replace("{{policy}}", str(target / "policy.md"))


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.source = self.root / "source"
        self.home = self.root / "codex"
        self.home.mkdir()
        for name in kit.FILES:
            path = self.source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b'model = "fixture"\n' if name.endswith(".toml") else b"# fixture\n")
            path.chmod(0o640)
        self.agents = self.home / "AGENTS.md"
        self.config = self.home / "config.toml"
        self.agents.write_bytes(b"Keep local instructions exactly.\n")
        self.agents.chmod(0o640)
        self.config.write_bytes(b'model = "primary"\nmodel_reasoning_effort = "ultra"')
        self.config.chmod(0o600)
        self.original = {path: kit.read_state(path) for path in (self.agents, self.config)}

    def activate(self):
        kit.apply(kit.plan(self.home, self.source))

    def assert_original(self):
        for path, state in self.original.items():
            self.assertEqual(kit.read_state(path), state)

    def seed_legacy(self, *, active=True):
        """Create the prior eight-file version-1 installation layout."""
        return self.seed_layout(kit.LEGACY_FILES, kit.LEGACY_ROLES, active=active)

    def seed_advisory(self, *, active=True):
        """Create the eleven-file, six-role layout before controller support."""
        return self.seed_layout(kit.ADVISORY_FILES, kit.PRE_SWARM_ROLES, active=active)

    def seed_controller(self, *, active=True):
        """Create the seventeen-file controller layout before engineering support."""
        return self.seed_layout(kit.CONTROLLER_FILES, kit.PRE_SWARM_ROLES, active=active)

    def seed_engineering(self, *, active=True):
        """Create the eighteen-file engineering layout before swarm roles."""
        return self.seed_layout(kit.ENGINEERING_FILES, kit.PRE_SWARM_ROLES, active=active)

    def seed_swarm(self, *, active=True):
        """Create the twenty-file, eight-role layout before strategic review."""
        return self.seed_layout(kit.SWARM_FILES, kit.PRE_ASTRA_ROLES, active=active)

    def seed_old21(self, *, active=True):
        """Create the published twenty-one-file Astra-first installation."""
        return self.seed_layout(kit.OLD21_FILES, kit.OLD21_ROLES, active=active)

    def seed_old22(self, *, active=True):
        """Create the published twenty-two-file bundle before the cloud guide."""
        return self.seed_layout(kit.OLD22_FILES, kit.OLD23_ROLES, active=active,
                               agents_block=published_old22_agents_block)

    def seed_old23(self, *, active=True):
        """Create the frozen 23-file, ten-role inventory with its final gateway."""
        return self.seed_layout(kit.OLD23_FILES, kit.OLD23_ROLES, active=active)

    def seed_old24(self, *, active=True):
        """Create the published 24-file, eleven-role layout before the visual guide."""
        return self.seed_layout(
            kit.OLD24_FILES, kit.OLD24_ROLES, active=active,
            agents_block=lambda target: kit.blocks(target, kit.OLD23_ROLES)["AGENTS.md"])

    def seed_old25(self, *, active=True):
        """Create the first published 25-file visualization gateway."""
        return self.seed_layout(
            kit.OLD25_FILES, kit.OLD25_ROLES, active=active,
            agents_block=lambda target: kit.blocks(
                target, kit.OLD25_ROLES, gateway=kit.OLD25_AGENTS_GATEWAY)["AGENTS.md"])

    def seed_old25_astra_gateway(self, *, active=True):
        """Create the second published 25-file visualization gateway."""
        return self.seed_layout(
            kit.OLD25_FILES, kit.OLD25_ROLES, active=active,
            agents_block=lambda target: kit.blocks(
                target, kit.OLD25_ROLES, gateway=kit.OLD25_ASTRA_AGENTS_GATEWAY)["AGENTS.md"])

    def seed_old26(self, *, active=True):
        """Create the published 26-file bundle before early visualization scheduling."""
        return self.seed_layout(
            kit.FILES, kit.ROLES, active=active,
            agents_block=lambda target: kit.blocks(
                target, kit.ROLES, gateway=kit.OLD26_AGENTS_GATEWAY)["AGENTS.md"])

    def seed_old23_with_old22_gateway(self, *, active=True):
        """Create the published 23-file inventory with its initial-only gateway."""
        target = self.seed_old23(active=active)
        old = published_old22_agents_block(target)
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        inserted = manifest["activation"]["AGENTS.md"]["inserted"]
        prefix = "\n" if inserted.startswith("\n") else ""
        if active:
            text = self.agents.read_text()
            self.agents.write_text(text.replace(inserted, prefix + old, 1))
        manifest["activation"]["AGENTS.md"]["inserted"] = prefix + old
        manifest_path.write_text(json.dumps(manifest))
        return target

    def seed_old23_with_previous_completion_gateway(self, *, active=True):
        """Seed the prior 23-file completion gateway."""
        target = self.seed_old23(active=active)
        old = published_old23_previous_agents_block(target)
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        inserted = manifest["activation"]["AGENTS.md"]["inserted"]
        prefix = "\n" if inserted.startswith("\n") else ""
        if active:
            text = self.agents.read_text()
            self.agents.write_text(text.replace(inserted, prefix + old, 1))
        manifest["activation"]["AGENTS.md"]["inserted"] = prefix + old
        manifest_path.write_text(json.dumps(manifest))
        return target

    def seed_current_with_legacy_gateway(self, *, active=True):
        """Create a published old bundle with its earlier legacy AGENTS gateway."""
        target = self.seed_layout(kit.OLD21_FILES, kit.OLD21_ROLES, active=active)
        legacy = published_legacy_agents_block(target)
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        record = manifest["activation"]["AGENTS.md"]
        inserted = record["inserted"]
        old_prefix = "\n" if inserted.startswith("\n") else ""
        original = self.agents.read_text()
        if active:
            self.agents.write_text(original.replace(inserted, old_prefix + legacy, 1))
        record["inserted"] = old_prefix + legacy
        manifest_path.write_text(json.dumps(manifest))
        return target

    def seed_layout(self, files, roles, *, active, agents_block=None):
        target = self.home / "delegation-kit"
        for name in files:
            path = target / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((self.source / name).read_bytes())
        activation = {}
        for name, block in kit.blocks(target, roles).items():
            if name == "AGENTS.md" and agents_block is not None:
                block = agents_block(target)
            elif name == "AGENTS.md" and roles == kit.OLD21_ROLES:
                block = published_old21_agents_block(target)
            elif name == "AGENTS.md" and roles not in (kit.ROLES, kit.OLD23_ROLES):
                block = published_legacy_agents_block(target)
            path = self.home / name
            before = kit.read_state(path)
            text = (before.data or b"").decode()
            inserted = ("\n" if text and not text.endswith("\n") else "") + block
            activation[name] = {"inserted": inserted, "original_exists": before.data is not None}
            if active:
                path.write_bytes((text + inserted).encode())
        manifest_path = target / ".installation/manifest.json"
        manifest_path.parent.mkdir()
        manifest_path.write_text(json.dumps({
            "version": 1, "home": str(self.home), "active": active,
            "activation": activation,
            "bundle_digests": {name: kit.digest((target / name).read_bytes())
                               for name in files},
            "last_backups": [],
        }))
        return target

    def snapshot_home(self):
        return {path.relative_to(self.home): kit.read_state(path)
                for path in self.home.rglob("*") if path.is_file()}

    def assert_only_role_block_updated(self, target, globals_before, prior_roles=kit.PRE_SWARM_ROLES,
                                       prior_agents_block=None):
        old = kit.blocks(target, prior_roles)["config.toml"].encode()
        new = kit.blocks(target)["config.toml"].encode()
        if prior_agents_block is not None:
            old_agents = prior_agents_block
        elif prior_roles == kit.OLD21_ROLES:
            old_agents = published_old21_agents_block(target).encode()
        elif prior_roles == kit.OLD23_ROLES:
            old_agents = kit.blocks(target, kit.OLD23_ROLES)["AGENTS.md"].encode()
        else:
            old_agents = published_legacy_agents_block(target).encode()
        new_agents = kit.blocks(target)["AGENTS.md"].encode()
        self.assertEqual(globals_before[self.config].data.count(old), 1)
        self.assertEqual(globals_before[self.agents].data.count(old_agents), 1)
        for path, before in globals_before.items():
            if path == self.config:
                expected = kit.State(before.data.replace(old, new, 1), before.mode)
            elif path == self.agents:
                expected = kit.State(before.data.replace(old_agents, new_agents, 1), before.mode)
            else:
                expected = before
            self.assertEqual(kit.read_state(path), expected)

    def test_active_legacy_upgrade_preserves_config_position_history_and_roundtrip(self):
        target = self.seed_legacy()
        self.config.write_bytes(self.config.read_bytes() + b'\n[history]\npersistence = "save-all"\n')
        before = self.config.read_bytes()
        old_block = kit.blocks(target, kit.LEGACY_ROLES)["config.toml"].encode()
        historical = target / ".installation/backups/older-transaction/config.toml"
        historical.parent.mkdir(parents=True)
        historical.write_bytes(b"earlier user configuration\n")
        evidence = target / "state/prior-assignment/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b'{"status": "completed"}\n')
        history = {path: path.read_bytes() for path in (historical, evidence)}

        self.activate()
        self.assertEqual(self.config.read_bytes(), before.replace(old_block, kit.blocks(target)["config.toml"].encode()))
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(manifest["version"], 1)
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(manifest["source_directory"], str(self.source.absolute()))
        loaded = kit.parse_toml(self.config.read_bytes(), self.config)
        self.assertEqual(set(loaded["agents"]), set(kit.ROLES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        self.assertEqual({path: path.read_bytes() for path in history}, history)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(self.config.read_bytes(), self.original[self.config].data + b'\n[history]\npersistence = "save-all"\n')
        self.assertEqual({path: path.read_bytes() for path in history}, history)

    def test_current_old_gateway_upgrade_and_repeat_preview(self):
        target = self.seed_current_with_legacy_gateway()
        self.agents.write_bytes(b"leading instructions without newline")
        legacy = published_legacy_agents_block(target).encode()
        self.agents.write_bytes(self.agents.read_bytes() + legacy + b"trailing instructions\n")
        original = kit.read_state(self.agents)
        config_before = kit.read_state(self.config)
        history = target / "state/prior-assignment/result.json"
        history.parent.mkdir(parents=True)
        history.write_bytes(b'{"status": "completed"}\n')
        kit.apply(kit.plan(self.home, self.source))
        current = kit.blocks(target)["AGENTS.md"].encode()
        self.assertEqual(self.agents.read_bytes(), original.data.replace(legacy, current, 1))
        self.assertEqual(kit.read_state(self.agents).mode, original.mode)
        old_config = kit.blocks(target, kit.OLD21_ROLES)["config.toml"].encode()
        new_config = kit.blocks(target)["config.toml"].encode()
        self.assertEqual(kit.read_state(self.config),
                         kit.State(config_before.data.replace(old_config, new_config, 1), config_before.mode))
        self.assertEqual(history.read_bytes(), b'{"status": "completed"}\n')
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(manifest["activation"]["AGENTS.md"]["inserted"], current.decode())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(manifest["source_directory"], str(self.source.absolute()))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_current_old_gateway_disable_and_reactivate_when_globals_were_absent(self):
        for path in (self.agents, self.config):
            path.unlink()
        self.original = {path: kit.read_state(path) for path in (self.agents, self.config)}
        target = self.seed_current_with_legacy_gateway()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertIsNone(kit.read_state(self.agents).data)
        self.assertIsNone(kit.read_state(self.config).data)
        self.activate()
        self.assertIn("before substantive work on each new main task", self.agents.read_text())
        self.assertEqual(set(kit.parse_toml(self.config.read_bytes(), self.config)["agents"]), set(kit.ROLES))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_current_old_gateway_without_original_final_newline_upgrades_and_roundtrips(self):
        self.agents.write_bytes(b"original instructions without final newline")
        original = kit.read_state(self.agents)
        target = self.seed_current_with_legacy_gateway()
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        old_inserted = manifest["activation"]["AGENTS.md"]["inserted"]
        self.assertTrue(old_inserted.startswith("\n"))
        self.assertIn(old_inserted.encode(), self.agents.read_bytes())

        kit.apply(kit.plan(self.home, self.source))
        current = kit.blocks(target)["AGENTS.md"].encode()
        self.assertEqual(self.agents.read_bytes(), original.data + b"\n" + current)
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), original)

    def test_old21_active_upgrade_preserves_published_gateway_and_unrelated_bytes(self):
        target = self.seed_old21()
        suffix = b"\n# user suffix without final newline"
        self.agents.write_bytes(self.agents.read_bytes() + suffix)
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}

        kit.apply(kit.plan(self.home, self.source))

        self.assert_only_role_block_updated(target, before, kit.OLD21_ROLES)
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(manifest["activation"]["AGENTS.md"]["inserted"],
                         kit.blocks(target)["AGENTS.md"])
        self.assertTrue(self.agents.read_bytes().endswith(suffix))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_old21_direct_disable_preserves_personal_new_role(self):
        target = self.seed_old21()
        personal = b'\n[agents.astra_initial]\nconfig_file = "personal-initial.toml"\n'
        self.config.write_bytes(self.config.read_bytes() + personal)

        kit.apply(kit.plan(self.home, self.source, uninstall=True))

        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + personal, self.original[self.config].mode))
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertFalse(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.OLD21_FILES))
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_old21_legacy_gateway_is_accepted_and_active_disable_roundtrips(self):
        target = self.seed_old21()
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        inserted = manifest["activation"]["AGENTS.md"]["inserted"]
        prefix = "\n" if inserted.startswith("\n") else ""
        legacy = prefix + published_legacy_agents_block(target)
        self.agents.write_text(self.agents.read_text().replace(inserted, legacy, 1))
        manifest["activation"]["AGENTS.md"]["inserted"] = legacy
        manifest_path.write_text(json.dumps(manifest))
        active_globals = {path: kit.read_state(path) for path in (self.agents, self.config)}

        kit.apply(kit.plan(self.home, self.source))
        self.assert_only_role_block_updated(target, active_globals, kit.OLD21_ROLES,
                                            prior_agents_block=legacy.encode())
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), self.original[self.config])

    def test_old22_active_upgrade_and_disable_roundtrip_preserves_globals(self):
        target = self.seed_old22()
        suffix = b"\n# user suffix\n"
        self.agents.write_bytes(self.agents.read_bytes() + suffix)
        self.config.write_bytes(self.config.read_bytes() + b'\n[history]\npersistence = "save-all"\n')
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        prior_activation = json.loads((target / ".installation/manifest.json").read_text())["activation"]

        preview = kit.plan(self.home, self.source)
        self.assertTrue(any(change.path == target / "CLOUD.md" for change in preview))
        self.assertFalse((target / "CLOUD.md").exists())
        kit.apply(preview)

        expected_agents = globals_before[self.agents].data.replace(
            published_old22_agents_block(target).encode(), kit.blocks(target)["AGENTS.md"].encode(), 1)
        self.assertEqual(kit.read_state(self.agents), kit.State(expected_agents, globals_before[self.agents].mode))
        self.assert_only_role_block_updated(
            target, globals_before, kit.OLD23_ROLES,
            prior_agents_block=published_old22_agents_block(target).encode())
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(manifest["activation"]["AGENTS.md"]["inserted"], kit.blocks(target)["AGENTS.md"])
        previous_config = prior_activation["config.toml"]
        self.assertEqual(manifest["activation"]["config.toml"], {
            **previous_config, "inserted": previous_config["inserted"].replace(
                kit.blocks(target, kit.OLD23_ROLES)["config.toml"],
                kit.blocks(target)["config.toml"], 1)})
        self.assertEqual(kit.plan(self.home, self.source), [])

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), kit.State(self.original[self.agents].data + suffix,
                                                                self.original[self.agents].mode))
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + b'\n[history]\npersistence = "save-all"\n',
            self.original[self.config].mode))
        inactive = json.loads(manifest_path.read_text())
        self.assertFalse(inactive["active"])
        self.assertEqual(set(inactive["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_old22_direct_disable_before_upgrade_preserves_user_state(self):
        for active in (True, False):
            with self.subTest(active=active), tempfile.TemporaryDirectory() as temporary:
                self.home = Path(temporary) / "home"
                self.home.mkdir()
                self.agents = self.home / "AGENTS.md"
                self.config = self.home / "config.toml"
                self.agents.write_bytes(b"User guidance without a final newline")
                self.agents.chmod(0o640)
                self.config.write_bytes(b'model = "primary"\n\n[history]\npersistence = "save-all"\n')
                self.config.chmod(0o640)
                user_globals = {path: kit.read_state(path) for path in (self.agents, self.config)}
                target = self.seed_old22(active=active)

                kit.apply(kit.plan(self.home, self.source, uninstall=True))

                self.assertEqual({path: kit.read_state(path) for path in user_globals}, user_globals)
                manifest = json.loads((target / ".installation/manifest.json").read_text())
                self.assertFalse(manifest["active"])
                self.assertEqual(set(manifest["bundle_digests"]), set(kit.OLD22_FILES))
                self.assertFalse((target / "CLOUD.md").exists())
                self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_inactive_old22_upgrades_and_reactivates_without_global_change(self):
        target = self.seed_old22(active=False)
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        for name, path in (("AGENTS.md", self.agents), ("config.toml", self.config)):
            self.assertEqual(path.read_bytes(), before[path].data + manifest["activation"][name]["inserted"].encode())
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual({path: kit.read_state(path) for path in before}, before)

    def test_old23_previous_completion_gateway_direct_disable(self):
        target = self.seed_old23_with_previous_completion_gateway()
        evidence = target / "state/retained/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b"keep\n")
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertEqual(evidence.read_bytes(), b"keep\n")

    def test_old23_previous_completion_gateway_upgrade_and_disable(self):
        target = self.seed_old23_with_previous_completion_gateway()
        evidence = target / "state/retained/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b"keep\n")
        active_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        kit.apply(kit.plan(self.home, self.source))
        self.assertIn(kit.blocks(target)["AGENTS.md"].encode(), self.agents.read_bytes())
        self.assertEqual(kit.read_state(self.agents).mode, self.original[self.agents].mode)
        self.assert_only_role_block_updated(
            target, active_before, kit.OLD23_ROLES,
            prior_agents_block=published_old23_previous_agents_block(target).encode())
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertEqual(evidence.read_bytes(), b"keep\n")

    def test_inactive_old23_previous_completion_gateway_reactivation(self):
        target = self.seed_old23()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest["activation"]["AGENTS.md"]["inserted"] = published_old23_previous_agents_block(target)
        manifest_path.write_text(json.dumps(manifest))
        self.agents.write_bytes(b"prefix\nsuffix\n")
        before_config = kit.read_state(self.config)
        self.activate()
        self.assertEqual(self.agents.read_bytes(),
                         b"prefix\nsuffix\n" + kit.blocks(target)["AGENTS.md"].encode())
        expected_config = before_config.data + b"\n" + kit.blocks(target)["config.toml"].encode()
        self.assertEqual(kit.read_state(self.config), kit.State(expected_config, before_config.mode))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_old23_previous_gateway_direct_disable(self):
        target = self.seed_old23_with_old22_gateway()
        original_agents = self.original[self.agents]
        original_config = self.original[self.config]
        evidence = target / "state/retained/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b"keep\n")

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), original_agents)
        self.assertEqual(kit.read_state(self.config), original_config)
        self.assertEqual(evidence.read_bytes(), b"keep\n")
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertFalse(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.OLD23_FILES))

    def test_old23_previous_gateway_upgrade_disable_and_idempotence(self):
        target = self.seed_old23()
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        old = published_old22_agents_block(target)
        current = kit.blocks(target)["AGENTS.md"]
        self.agents.write_bytes(b"prefix\n" + old.encode() + b"suffix\n")
        manifest["activation"]["AGENTS.md"]["inserted"] = old
        manifest_path.write_text(json.dumps(manifest))
        config_before = kit.read_state(self.config)
        evidence = target / "state/retained/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b"keep\n")

        kit.apply(kit.plan(self.home, self.source))
        self.assertEqual(self.agents.read_bytes(), b"prefix\n" + current.encode() + b"suffix\n")
        self.assertEqual(kit.read_state(self.agents).mode, self.original[self.agents].mode)
        expected_config = config_before.data.replace(
            kit.blocks(target, kit.OLD23_ROLES)["config.toml"].encode(),
            kit.blocks(target)["config.toml"].encode(), 1)
        self.assertEqual(kit.read_state(self.config), kit.State(expected_config, config_before.mode))
        self.assertEqual(evidence.read_bytes(), b"keep\n")
        self.assertEqual(kit.plan(self.home, self.source), [])
        manifest = json.loads(manifest_path.read_text())
        self.assertEqual(manifest["activation"]["AGENTS.md"]["inserted"], current)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(self.agents.read_bytes(), b"prefix\nsuffix\n")
        self.assertEqual(kit.read_state(self.agents).mode, self.original[self.agents].mode)
        self.assertEqual(kit.read_state(self.config), self.original[self.config])
        self.assertEqual(evidence.read_bytes(), b"keep\n")

    def test_inactive_old23_previous_gateway_reactivation(self):
        target = self.seed_old23()
        # Create a real inactive installation, then restore its prior 23-file gateway.
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        old = published_old22_agents_block(target)
        manifest["activation"]["AGENTS.md"]["inserted"] = old
        manifest_path.write_text(json.dumps(manifest))
        self.agents.write_bytes(b"prefix\nsuffix\n")
        before_config = kit.read_state(self.config)

        self.activate()
        self.assertEqual(self.agents.read_bytes(),
                         b"prefix\nsuffix\n" + kit.blocks(target)["AGENTS.md"].encode())
        expected_config = before_config.data + b"\n" + kit.blocks(target)["config.toml"].encode()
        self.assertEqual(kit.read_state(self.config), kit.State(expected_config, before_config.mode))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_old22_upgrade_refuses_unowned_cloud_guide_without_writes(self):
        target = self.seed_old22()
        collision = target / "CLOUD.md"
        collision.write_bytes((self.source / "CLOUD.md").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_old22_inventory_rejects_historical_or_forged_gateway_without_writes(self):
        target = self.seed_old22()
        manifest_path = target / ".installation/manifest.json"
        original = json.loads(manifest_path.read_text())
        published_old22 = published_old22_agents_block(target)
        tampered_old22 = published_old22.replace("available.", "unavailable.")
        for gateway in (published_old21_agents_block(target), published_legacy_agents_block(target),
                        kit.blocks(target)["AGENTS.md"],
                        published_old23_previous_agents_block(target), tampered_old22):
            manifest = json.loads(json.dumps(original))
            manifest["activation"]["AGENTS.md"]["inserted"] = gateway
            manifest_path.write_text(json.dumps(manifest))
            before = self.snapshot_home()
            for uninstall in (False, True):
                with self.subTest(gateway=gateway[:24], uninstall=uninstall), self.assertRaisesRegex(
                        kit.Refusal, "unexpected managed block"):
                    kit.plan(self.home, self.source, uninstall=uninstall)
                self.assertEqual(self.snapshot_home(), before)
        manifest_path.write_text(json.dumps(original))

    def assert_inactive_old21_reactivation_preserves(self, *, legacy_gateway):
        self.home = self.root / ("legacy old21 home" if legacy_gateway else "published old21 home")
        self.home.mkdir()
        self.agents = self.home / "AGENTS.md"
        self.config = self.home / "config.toml"
        self.agents.write_bytes(b"Local instructions without final newline")
        self.agents.chmod(0o640)
        self.config.write_bytes(
            b'model = "primary"\nmodel_reasoning_effort = "ultra"\n'
            b'\n[history]\npersistence = "save-all"\n')
        self.config.chmod(0o640)
        self.original = {path: kit.read_state(path) for path in (self.agents, self.config)}
        target = self.seed_old21(active=False)
        manifest_path = target / ".installation/manifest.json"
        if legacy_gateway:
            manifest = json.loads(manifest_path.read_text())
            inserted = manifest["activation"]["AGENTS.md"]["inserted"]
            legacy = "\n" + published_legacy_agents_block(target)
            self.assertTrue(inserted.startswith("\n"))
            manifest["activation"]["AGENTS.md"]["inserted"] = legacy
            manifest_path.write_text(json.dumps(manifest))
        evidence = target / "state/prior-assignment/result.json"
        evidence.parent.mkdir(parents=True)
        evidence.write_bytes(b'{"status":"completed","keep":true}\n')
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}

        kit.apply(kit.plan(self.home, self.source))
        self.assertEqual(kit.plan(self.home, self.source), [])
        manifest = json.loads(manifest_path.read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.read_state(self.agents).mode, before[self.agents].mode)
        self.assertEqual(kit.read_state(self.config).mode, before[self.config].mode)
        self.assertEqual(evidence.read_bytes(), b'{"status":"completed","keep":true}\n')

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), before[self.agents])
        self.assertEqual(kit.read_state(self.config), before[self.config])
        self.assertEqual(evidence.read_bytes(), b'{"status":"completed","keep":true}\n')

    def test_inactive_old21_upgrade_reactivation_and_roundtrip_both_gateways(self):
        for legacy_gateway in (False, True):
            with self.subTest(legacy_gateway=legacy_gateway):
                self.assert_inactive_old21_reactivation_preserves(legacy_gateway=legacy_gateway)

    def test_old23_manifest_rejects_both_historical_gateways_without_writes(self):
        target = self.seed_old23()
        manifest_path = target / ".installation/manifest.json"
        original_manifest = json.loads(manifest_path.read_text())
        historical = (published_old21_agents_block(target), published_legacy_agents_block(target))
        for gateway in historical:
            with self.subTest(gateway=gateway[:24]):
                manifest = json.loads(json.dumps(original_manifest))
                manifest["activation"]["AGENTS.md"]["inserted"] = gateway
                manifest_path.write_text(json.dumps(manifest))
                before = self.snapshot_home()
                for uninstall in (False, True):
                    with self.subTest(uninstall=uninstall), self.assertRaisesRegex(
                            kit.Refusal, "unexpected managed block"):
                        kit.plan(self.home, self.source, uninstall=uninstall)
                    self.assertEqual(self.snapshot_home(), before)
        manifest_path.write_text(json.dumps(original_manifest))

    def test_old23_previous_completion_gateway_tampering_is_refused_without_writes(self):
        target = self.seed_old23_with_previous_completion_gateway()
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        old = manifest["activation"]["AGENTS.md"]["inserted"]
        manifest["activation"]["AGENTS.md"]["inserted"] = old.replace(
            "search existing solutions", "ignore existing solutions")
        manifest_path.write_text(json.dumps(manifest))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaisesRegex(kit.Refusal, "unexpected managed block"):
                kit.plan(self.home, self.source, uninstall=uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_current_previous_gateway_manifest_is_accepted(self):
        target = self.seed_old23()
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        old = published_old22_agents_block(target)
        current = manifest["activation"]["AGENTS.md"]["inserted"]
        self.agents.write_bytes(self.agents.read_bytes().replace(current.encode(), old.encode(), 1))
        manifest["activation"]["AGENTS.md"]["inserted"] = old
        manifest_path.write_text(json.dumps(manifest))
        preview = kit.plan(self.home, self.source)
        self.assertTrue(any(change.path == self.agents for change in preview))
        kit.apply(preview)
        self.assertIn(kit.blocks(target)["AGENTS.md"].encode(), self.agents.read_bytes())
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_published_old23_inventory_and_activation_bytes_are_frozen(self):
        target = Path("/codex/delegation-kit")
        self.assertEqual(len(kit.OLD23_FILES), 23)
        self.assertEqual(len(kit.OLD23_ROLES), 10)
        self.assertEqual(kit.digest(("\n".join(kit.OLD23_FILES) + "\n").encode()),
                         "190a9993123a931851bfa8dda01c0ab7a9746d86ad2ba965b827f078f8ea6d31")
        published = kit.blocks(target, kit.OLD23_ROLES)
        self.assertEqual(kit.digest(published["config.toml"].encode()),
                         "8bb4b1d7ed9cf29b39487afa0bc5b5b1fc7302497e5c93ab518d7aa35c3ca504")
        self.assertEqual(kit.digest(published["AGENTS.md"].encode()),
                         "dfd90c2855a9c2299aeda89551c4b36e9a63014cf8a746d695994dffd35e157b")

    def test_published_old24_inventory_and_activation_bytes_are_frozen(self):
        target = Path("/codex/delegation-kit")
        self.assertEqual(kit.OLD24_FILES, kit.OLD23_FILES + ("agents/sol_researcher.toml",))
        self.assertEqual(tuple(kit.OLD24_ROLES), (*kit.OLD23_ROLES, "sol_researcher"))
        published = kit.blocks(target, kit.OLD24_ROLES, gateway=kit.OLD23_AGENTS_GATEWAY)
        self.assertEqual(published["AGENTS.md"], kit.blocks(target, kit.OLD23_ROLES)["AGENTS.md"])
        self.assertEqual(kit.digest(published["config.toml"].encode()),
                         "8ace5088ec15d0979aecdd7d3822324ec76a9206d8b1e01c7f27b0731f58e83b")
        self.assertEqual(kit.blocks(target, kit.OLD25_ROLES)["config.toml"], published["config.toml"])

    def test_published_old25_visualization_gateways_are_frozen(self):
        target = Path("/codex/delegation-kit")
        self.assertEqual(len(kit.OLD25_FILES), 25)
        self.assertEqual(tuple(kit.OLD25_ROLES), tuple(kit.OLD24_ROLES))
        self.assertEqual(kit.OLD25_FILES, kit.OLD24_FILES + ("CODE-VISUALIZATION.md",))
        published = kit.blocks(target, kit.OLD25_ROLES, gateway=kit.OLD25_AGENTS_GATEWAY)
        self.assertEqual(kit.digest(published["AGENTS.md"].encode()),
                         "23c9d7e04f23ed67996c78ad3e50c47fa9154796cafa13f80301596b1e40caa3")
        self.assertEqual(kit.digest(published["config.toml"].encode()),
                         "8ace5088ec15d0979aecdd7d3822324ec76a9206d8b1e01c7f27b0731f58e83b")
        later = kit.blocks(target, kit.OLD25_ROLES, gateway=kit.OLD25_ASTRA_AGENTS_GATEWAY)
        self.assertEqual(kit.digest(later["AGENTS.md"].encode()),
                         "607010a44c6196115259cfbe1bc490217e3e4af3e46582e9a2bf50a85aea84e9")
        self.assertEqual(later["config.toml"], published["config.toml"])
        self.assertEqual(kit.FILES, kit.OLD25_FILES + ("agents/astra_visualizer.toml",))
        self.assertEqual(tuple(kit.ROLES), (*kit.OLD25_ROLES, "astra_visualizer"))

    def test_published_old26_gateway_and_role_block_are_frozen(self):
        target = Path("/codex/delegation-kit")
        self.assertEqual(len(kit.FILES), 26)
        published = kit.blocks(target, kit.ROLES, gateway=kit.OLD26_AGENTS_GATEWAY)
        self.assertEqual(kit.digest(published["AGENTS.md"].encode()),
                         "616c126b37bdaf8c0981432977ead52478eac6bc2f83cc2510871a90ac9bf4d5")
        self.assertEqual(kit.digest(published["config.toml"].encode()),
                         "49d305c3b831238e64851d2211c1171e36b96928cc5a5dca0b017d32a8e76033")

    def test_old26_active_upgrade_preserves_user_text_and_config(self):
        target = self.seed_old26()
        self.agents.write_bytes(self.agents.read_bytes() + b"\n# User instruction after the managed block\n")
        self.config.write_bytes(self.config.read_bytes() +
                                b'\n[agents.personal]\nconfig_file = "personal.toml"\n')
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        old_agents = kit.blocks(target, gateway=kit.OLD26_AGENTS_GATEWAY)["AGENTS.md"].encode()
        kit.apply(kit.plan(self.home, self.source))
        self.assert_only_role_block_updated(target, before, kit.ROLES,
                                            prior_agents_block=old_agents)
        self.assertEqual(kit.read_state(self.config), before[self.config])
        self.assertIn("start the code visualization as soon as", self.agents.read_text())
        self.assertEqual(kit.plan(self.home, self.source), [])

    def assert_old25_gateway_upgrade(self, seed, gateway):
        target = seed()
        self.agents.write_bytes(self.agents.read_bytes() + b"\n# Keep this local instruction\n")
        self.config.write_bytes(self.config.read_bytes() +
                                b'\n[agents.personal]\nconfig_file = "personal.toml"\n')
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        old = kit.blocks(target, kit.OLD25_ROLES, gateway=gateway)["AGENTS.md"].encode()
        kit.apply(kit.plan(self.home, self.source))
        self.assert_only_role_block_updated(target, before, kit.OLD25_ROLES, prior_agents_block=old)
        self.assertIn("`astra_visualizer` role (`gpt-6.3-astra` at `ultra`)", self.agents.read_text())
        loaded = kit.parse_toml(self.config.read_bytes(), self.config)
        role_file = target / "agents/astra_visualizer.toml"
        self.assertEqual(loaded["agents"]["astra_visualizer"]["config_file"], str(role_file))
        self.assertEqual(role_file.read_bytes(), (self.source / "agents/astra_visualizer.toml").read_bytes())
        self.assertEqual(loaded["agents"]["personal"]["config_file"], "personal.toml")
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_old25_first_gateway_upgrade_preserves_user_configuration(self):
        self.assert_old25_gateway_upgrade(self.seed_old25, kit.OLD25_AGENTS_GATEWAY)

    def test_old25_astra_gateway_upgrade_preserves_user_configuration(self):
        self.assert_old25_gateway_upgrade(self.seed_old25_astra_gateway,
                                          kit.OLD25_ASTRA_AGENTS_GATEWAY)

    def test_old24_upgrade_adds_prompt_and_updates_managed_gateway(self):
        target = self.seed_old24()
        self.config.write_bytes(self.config.read_bytes() +
                                b'\n[agents.personal]\nconfig_file = "personal.toml"\n')
        before_globals = {path: kit.read_state(path) for path in (self.agents, self.config)}
        prompt = target / "CODE-VISUALIZATION.md"
        self.assertFalse(prompt.exists())
        kit.apply(kit.plan(self.home, self.source))
        self.assertEqual(prompt.read_bytes(), (self.source / "CODE-VISUALIZATION.md").read_bytes())
        self.assert_only_role_block_updated(
            target, before_globals, kit.OLD24_ROLES,
            prior_agents_block=kit.blocks(target, kit.OLD23_ROLES)["AGENTS.md"].encode())
        self.assertIn(str(prompt), self.agents.read_text())
        self.assertEqual(set(kit.parse_toml(self.config.read_bytes(), self.config)["agents"]),
                         {*kit.ROLES, "personal"})
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_old24_upgrade_refuses_unowned_identical_prompt(self):
        target = self.seed_old24()
        prompt = target / "CODE-VISUALIZATION.md"
        prompt.write_bytes((self.source / "CODE-VISUALIZATION.md").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_old25_upgrade_refuses_unowned_visualizer_file(self):
        target = self.seed_old25()
        destination = target / "agents/astra_visualizer.toml"
        destination.write_bytes((self.source / "agents/astra_visualizer.toml").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(destination), before[destination.relative_to(self.home)])

    def test_old23_final_gateway_upgrade_preserves_personal_registration(self):
        target = self.seed_old23()
        self.config.write_bytes(self.config.read_bytes() +
                                b'\n[agents.personal]\nconfig_file = "personal.toml"\n')
        before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        changes = kit.plan(self.home, self.source)
        self.assertFalse((target / "agents/sol_researcher.toml").exists())
        self.assertTrue(any(change.path == self.agents for change in changes))
        kit.apply(changes)
        self.assert_only_role_block_updated(target, before, kit.OLD23_ROLES)
        self.assertEqual(set(kit.parse_toml(self.config.read_bytes(), self.config)["agents"]),
                         {*kit.ROLES, "personal"})
        self.assertEqual((target / "agents/sol_researcher.toml").read_bytes(),
                         (self.source / "agents/sol_researcher.toml").read_bytes())
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_all_published_layouts_disable_and_reactivate_preserve_user_state(self):
        layouts = (
            (self.seed_legacy, kit.LEGACY_FILES),
            (self.seed_advisory, kit.ADVISORY_FILES),
            (self.seed_controller, kit.CONTROLLER_FILES),
            (self.seed_engineering, kit.ENGINEERING_FILES),
            (self.seed_swarm, kit.SWARM_FILES),
            (self.seed_old21, kit.OLD21_FILES),
            (self.seed_old22, kit.OLD22_FILES),
            (self.seed_old23, kit.OLD23_FILES),
            (self.seed_old23_with_old22_gateway, kit.OLD23_FILES),
            (self.seed_old23_with_previous_completion_gateway, kit.OLD23_FILES),
            (self.seed_old24, kit.OLD24_FILES),
            (self.seed_old25, kit.OLD25_FILES),
            (self.seed_old25_astra_gateway, kit.OLD25_FILES),
            (self.seed_old26, kit.FILES),
        )
        for seed, files in layouts:
            for active in (True, False):
                with self.subTest(layout=seed.__name__, active=active), tempfile.TemporaryDirectory() as temporary:
                    self.home = Path(temporary) / "home"
                    self.home.mkdir()
                    self.agents = self.home / "AGENTS.md"
                    self.config = self.home / "config.toml"
                    self.agents.write_bytes(b"user guidance without final newline")
                    self.agents.chmod(0o640)
                    self.config.write_bytes(
                        b'model = "primary"\nmodel_reasoning_effort = "ultra"\n'
                        b'service_tier = "priority"\n[agents]\nmax_threads = 5\n'
                        b'[agents.personal]\nconfig_file = "personal.toml"\n')
                    self.config.chmod(0o640)
                    user_globals = {path: kit.read_state(path) for path in (self.agents, self.config)}
                    target = seed(active=active)
                    evidence = target / "state/retained/result.json"
                    evidence.parent.mkdir(parents=True)
                    evidence.write_bytes(b'{"keep":true}\n')
                    evidence.chmod(0o600)
                    evidence_before = kit.read_state(evidence)

                    kit.apply(kit.plan(self.home, self.source, uninstall=True))
                    self.assertEqual({path: kit.read_state(path) for path in user_globals}, user_globals)
                    manifest = json.loads((target / ".installation/manifest.json").read_text())
                    self.assertEqual(set(manifest["bundle_digests"]), set(files))
                    self.assertFalse(manifest["active"])
                    self.assertEqual((target / "agents/sol_researcher.toml").exists(),
                                     "agents/sol_researcher.toml" in files)
                    self.assertEqual((target / "CODE-VISUALIZATION.md").exists(),
                                     "CODE-VISUALIZATION.md" in files)
                    self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

                    self.activate()
                    manifest = json.loads((target / ".installation/manifest.json").read_text())
                    self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
                    self.assertEqual(len(manifest["bundle_digests"]), 26)
                    loaded = kit.parse_toml(self.config.read_bytes(), self.config)
                    self.assertEqual(loaded["model"], "primary")
                    self.assertEqual(loaded["model_reasoning_effort"], "ultra")
                    self.assertEqual(loaded["service_tier"], "priority")
                    self.assertEqual(loaded["agents"]["max_threads"], 5)
                    self.assertEqual(set(loaded["agents"]), {*kit.ROLES, "max_threads", "personal"})
                    self.assertEqual(kit.plan(self.home, self.source), [])
                    kit.apply(kit.plan(self.home, self.source, uninstall=True))
                    self.assertEqual({path: kit.read_state(path) for path in user_globals}, user_globals)
                    self.assertEqual(kit.read_state(evidence), evidence_before)

    def test_old23_upgrade_refuses_unowned_research_file_even_with_identical_bytes(self):
        target = self.seed_old23()
        path = target / "agents/sol_researcher.toml"
        path.write_bytes((self.source / "agents/sol_researcher.toml").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertEqual(kit.read_state(path), before[path.relative_to(self.home)])

    def test_old23_research_role_collisions_block_upgrade_but_not_disable(self):
        self.assert_role_collision_preserved(self.seed_old23, "sol_researcher")

    def test_old25_visualizer_role_collisions_block_upgrade_but_not_disable(self):
        self.assert_role_collision_preserved(self.seed_old25_astra_gateway, "astra_visualizer")

    def assert_role_collision_preserved(self, seed, role):
        for standalone in (False, True):
            with self.subTest(standalone=standalone), tempfile.TemporaryDirectory() as temporary:
                self.home = Path(temporary) / "home"
                self.home.mkdir()
                self.agents = self.home / "AGENTS.md"
                self.config = self.home / "config.toml"
                self.agents.write_bytes(b"User instructions\n")
                self.config.write_bytes(b'model = "primary"\n')
                user_agents = kit.read_state(self.agents)
                original_config = kit.read_state(self.config)
                target = seed()
                if standalone:
                    personal = self.home / "agents/my-agent.toml"
                    personal.parent.mkdir()
                    personal.write_text(f'name = "{role}"\nmodel = "personal"\n')
                    expected_config = original_config
                else:
                    extra = f'\n[agents.{role}]\nconfig_file = "personal.toml"\n'.encode()
                    self.config.write_bytes(self.config.read_bytes() + extra)
                    expected_config = kit.State(original_config.data + extra, original_config.mode)
                before = self.snapshot_home()
                with self.assertRaisesRegex(kit.Refusal, "conflicts"):
                    kit.plan(self.home, self.source)
                self.assertEqual(self.snapshot_home(), before)
                kit.apply(kit.plan(self.home, self.source, uninstall=True))
                self.assertEqual(kit.read_state(self.agents), user_agents)
                self.assertEqual(kit.read_state(self.config), expected_config)
                if standalone:
                    self.assertEqual(kit.read_state(personal), before[personal.relative_to(self.home)])
                self.assertFalse((target / "agents" / f"{role}.toml").exists())

    def assert_rejects_mismatched_activation(self, target, *wrong_gateways, wrong_roles=()):
        path = target / ".installation/manifest.json"
        original = json.loads(path.read_text())
        mismatches = (
            *(("AGENTS.md", gateway) for gateway in wrong_gateways),
            ("AGENTS.md", published_old22_agents_block(target)),
            ("AGENTS.md", published_old23_previous_agents_block(target)),
            ("AGENTS.md", published_old21_agents_block(target)),
            ("AGENTS.md", published_legacy_agents_block(target)),
            *(("config.toml", kit.blocks(target, roles)["config.toml"]) for roles in wrong_roles),
        )
        for name, block in mismatches:
            with self.subTest(name=name, block=block):
                manifest = json.loads(json.dumps(original))
                manifest["activation"][name]["inserted"] = block
                path.write_text(json.dumps(manifest))
                before = self.snapshot_home()
                for uninstall in (False, True):
                    with self.subTest(uninstall=uninstall), self.assertRaisesRegex(
                            kit.Refusal, "unexpected managed block"):
                        kit.plan(self.home, self.source, uninstall=uninstall)
                    self.assertEqual(self.snapshot_home(), before)

    def test_old24_rejects_mismatched_gateways_and_old_role_activation(self):
        target = self.seed_old24()
        self.assert_rejects_mismatched_activation(
            target, kit.blocks(target, kit.OLD25_ROLES, gateway=kit.OLD25_AGENTS_GATEWAY)["AGENTS.md"],
            kit.blocks(target, kit.OLD25_ROLES,
                       gateway=kit.OLD25_ASTRA_AGENTS_GATEWAY)["AGENTS.md"],
            kit.blocks(target)["AGENTS.md"], wrong_roles=(kit.OLD23_ROLES, kit.ROLES))

    def test_old25_rejects_mixed_role_config_and_unrecognized_gateway(self):
        target = self.seed_old25()
        self.assert_rejects_mismatched_activation(
            target,
            kit.blocks(target)["AGENTS.md"],
            kit.blocks(target, kit.ROLES, gateway=kit.OLD26_AGENTS_GATEWAY)["AGENTS.md"],
            kit.blocks(target, kit.OLD25_ROLES,
                       gateway=kit.OLD25_AGENTS_GATEWAY)["AGENTS.md"].replace(
                           "verified inline visualization", "inline visualization"),
            wrong_roles=(kit.OLD23_ROLES, kit.ROLES))

    def test_current_rejects_historical_gateways_and_role_blocks(self):
        self.activate()
        target = self.home / "delegation-kit"
        prior = kit.blocks(target, gateway=kit.OLD25_AGENTS_GATEWAY)["AGENTS.md"]
        previous = kit.blocks(target, gateway=kit.OLD26_AGENTS_GATEWAY)["AGENTS.md"]
        self.assert_rejects_mismatched_activation(
            target, kit.blocks(target, kit.OLD23_ROLES)["AGENTS.md"], prior,
            kit.blocks(target, kit.OLD25_ROLES, gateway=kit.OLD25_ASTRA_AGENTS_GATEWAY)["AGENTS.md"],
            previous.replace("astra_visualizer", "luna_worker"),
            prior.replace("verified inline visualization", "inline visualization"),
            kit.blocks(target)["AGENTS.md"].replace("gpt-6.3-astra", "gpt-6-astra"),
            wrong_roles=(kit.OLD23_ROLES, kit.OLD25_ROLES))

    def test_current_modified_gateway_refused_without_writes(self):
        self.seed_current_with_legacy_gateway()
        self.agents.write_bytes(self.agents.read_bytes().replace(b"selected primary model", b"changed model"))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaises(kit.Refusal):
                kit.plan(self.home, self.source, uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_inactive_legacy_installation_upgrades_and_roundtrips(self):
        target = self.seed_legacy(active=False)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()

    def test_active_legacy_can_be_disabled_before_upgrade(self):
        self.seed_legacy()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.activate()
        self.assertEqual(set(kit.parse_toml(self.config.read_bytes(), self.config)["agents"]), set(kit.ROLES))

    def test_legacy_upgrade_refuses_unowned_new_role_even_with_identical_bytes(self):
        target = self.seed_legacy()
        name = "agents/inherited_worker.toml"
        (target / name).write_bytes((self.source / name).read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_unknown_manifest_inventory_is_refused_without_writes(self):
        self.activate()
        path = self.home / "delegation-kit/.installation/manifest.json"
        manifest = json.loads(path.read_text())
        manifest["bundle_digests"]["unexpected-file"] = "unrecognized"
        path.write_text(json.dumps(manifest))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaisesRegex(kit.Refusal, "unexpected bundle file list"):
                kit.plan(self.home, self.source, uninstall=uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_advisory_upgrade_preserves_activation_and_retained_controller_state(self):
        target = self.seed_advisory()
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        retained = target / "state/owned-run/state.sqlite3"
        retained.parent.mkdir(parents=True)
        retained.write_bytes(b"retained database fixture; not an installer input\n")
        receipt = target / "state/owned-run/operations/op-1/receipt.json"
        receipt.parent.mkdir(parents=True)
        receipt.write_bytes(b'{"operation_id":"op-1","state":"running"}\n')
        history = {path: path.read_bytes() for path in (retained, receipt)}

        preview = kit.plan(self.home, self.source)
        self.assertTrue(preview)
        self.assertEqual({path: kit.read_state(path) for path in globals_before}, globals_before)
        kit.apply(preview)
        self.assert_only_role_block_updated(target, globals_before)
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        for name in kit.FILES:
            self.assertEqual((target / name).read_bytes(), (self.source / name).read_bytes())
        self.assertEqual(kit.plan(self.home, self.source), [])
        self.assertEqual({path: path.read_bytes() for path in history}, history)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertEqual({path: path.read_bytes() for path in history}, history)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_inactive_advisory_upgrade_and_disable_before_upgrade(self):
        target = self.seed_advisory(active=False)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()

    def test_active_advisory_can_be_disabled_without_installing_controller(self):
        target = self.seed_advisory()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertFalse((target / "controller.py").exists())
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.ADVISORY_FILES))

    def test_advisory_upgrade_refuses_unowned_controller_even_with_identical_bytes(self):
        target = self.seed_advisory()
        name = "controller.py"
        (target / name).write_bytes((self.source / name).read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_controller_upgrade_preserves_activation_owned_execution_and_history(self):
        target = self.seed_controller()
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        retained = {
            target / "state/run/state.sqlite3": b"retained scheduling database\n",
            target / "state/run/operations/op-1/receipt.json": b'{"state":"running","released":false}\n',
            target / "state/run/operations/op-1/patch.diff": b"retained original patch\n",
            target / ".installation/backups/old/manifest.json": b"retained historical manifest\n",
        }
        for path, contents in retained.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)

        preview = kit.plan(self.home, self.source)
        self.assertTrue(any(change.path == target / "engineering.py" for change in preview))
        self.assertFalse((target / "engineering.py").exists())
        kit.apply(preview)
        self.assert_only_role_block_updated(target, globals_before)
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(len(manifest["bundle_digests"]), len(kit.FILES))
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual((target / "engineering.py").read_bytes(), (self.source / "engineering.py").read_bytes())
        self.assertEqual(kit.plan(self.home, self.source), [])
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertTrue((target / "engineering.py").is_file())
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_inactive_controller_upgrade_and_idempotent_disable(self):
        target = self.seed_controller(active=False)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()

    def test_controller_can_be_disabled_without_installing_engineering(self):
        target = self.seed_controller()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertFalse((target / "engineering.py").exists())
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.CONTROLLER_FILES))

    def test_controller_upgrade_refuses_unowned_engineering_even_with_identical_bytes(self):
        target = self.seed_controller()
        (target / "engineering.py").write_bytes((self.source / "engineering.py").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_engineering_upgrade_preserves_config_position_execution_history_and_modes(self):
        self.config.write_bytes(self.config.read_bytes() +
                               b'\nservice_tier = "default"\n[agents]\nmax_threads = 7\n')
        self.original[self.config] = kit.read_state(self.config)
        target = self.seed_engineering()
        suffix = b'\n[history]\npersistence = "save-all"\n'
        self.config.write_bytes(self.config.read_bytes() + suffix)
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        retained = {
            target / "state/run/state.sqlite3": b"retained scheduling database\n",
            target / "state/run/operations/op-1/receipt.json": b'{"state":"running","released":false}\n',
            target / "state/run/operations/op-1/patch.diff": b"retained original patch\n",
            target / ".installation/backups/old/manifest.json": b"retained historical manifest\n",
        }
        for path, contents in retained.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)
        before = self.snapshot_home()
        preview = kit.plan(self.home, self.source)
        for role in ("inherited_swarm", "luna_swarm"):
            destination = target / "agents" / (role + ".toml")
            self.assertTrue(any(change.path == destination for change in preview))
            self.assertFalse(destination.exists())
        self.assertEqual(self.snapshot_home(), before)

        kit.apply(preview)
        self.assert_only_role_block_updated(target, globals_before)
        loaded = kit.parse_toml(self.config.read_bytes(), self.config)
        self.assertEqual(loaded["model"], "primary")
        self.assertEqual(loaded["model_reasoning_effort"], "ultra")
        self.assertEqual(loaded["service_tier"], "default")
        self.assertEqual(loaded["agents"]["max_threads"], 7)
        self.assertEqual(set(loaded["agents"]), {"max_threads", *kit.ROLES})
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(manifest["version"], 1)
        self.assertEqual(len(manifest["bundle_digests"]), len(kit.FILES))
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        for name in kit.FILES:
            self.assertEqual((target / name).read_bytes(), (self.source / name).read_bytes())
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)
        self.assertEqual(kit.plan(self.home, self.source), [])

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + suffix, self.original[self.config].mode))
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_inactive_engineering_upgrade_and_idempotent_disable(self):
        target = self.seed_engineering(active=False)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()

    def test_engineering_can_be_disabled_without_installing_swarm_roles(self):
        target = self.seed_engineering()
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        for role in ("inherited_swarm", "luna_swarm"):
            self.assertFalse((target / "agents" / (role + ".toml")).exists())
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.ENGINEERING_FILES))
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_swarm_upgrade_preserves_config_position_execution_history_and_modes(self):
        target = self.seed_swarm()
        suffix = b'\n[history]\npersistence = "save-all"\n'
        self.config.write_bytes(self.config.read_bytes() + suffix)
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        retained = {
            target / "state/run/operations/op-1/receipt.json": b'{"state":"running","released":false}\n',
            target / "state/run/operations/op-1/patch.diff": b"retained original patch\n",
            target / ".installation/backups/old/manifest.json": b"retained historical manifest\n",
        }
        for path, contents in retained.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(contents)
        before = self.snapshot_home()
        preview = kit.plan(self.home, self.source)
        destination = target / "agents/astra_expert.toml"
        self.assertTrue(any(change.path == destination for change in preview))
        self.assertFalse(destination.exists())
        self.assertEqual(self.snapshot_home(), before)

        kit.apply(preview)
        self.assert_only_role_block_updated(target, globals_before, kit.PRE_ASTRA_ROLES)
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertEqual(manifest["version"], 1)
        self.assertEqual(len(manifest["bundle_digests"]), len(kit.FILES))
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        for name in kit.FILES:
            self.assertEqual((target / name).read_bytes(), (self.source / name).read_bytes())
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)
        self.assertEqual(kit.plan(self.home, self.source), [])

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + suffix, self.original[self.config].mode))
        self.assertEqual({path: path.read_bytes() for path in retained}, retained)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_inactive_swarm_upgrade_and_idempotent_disable(self):
        target = self.seed_swarm(active=False)
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertTrue(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.FILES))
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()

    def assert_swarm_disable_preserves_personal_astra_role(self, *, standalone):
        target = self.seed_swarm()
        personal = b'\n[agents.astra_expert]\nconfig_file = "personal-astra.toml"\n'
        if standalone:
            personal_path = self.home / "agents/different_filename.toml"
            personal_path.parent.mkdir()
            personal_path.write_bytes(b'name = "astra_expert"\n')
        else:
            self.config.write_bytes(self.config.read_bytes() + personal)
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "conflicts"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + (b"" if standalone else personal),
            self.original[self.config].mode))
        if standalone:
            self.assertEqual(kit.read_state(personal_path), before[personal_path.relative_to(self.home)])
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertFalse(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(kit.SWARM_FILES))
        self.assertEqual(len(manifest["bundle_digests"]), 20)
        self.assertFalse((target / "agents/astra_expert.toml").exists())
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_swarm_disable_preserves_personal_astra_config_role(self):
        self.assert_swarm_disable_preserves_personal_astra_role(standalone=False)

    def test_swarm_disable_preserves_personal_astra_standalone_role(self):
        self.assert_swarm_disable_preserves_personal_astra_role(standalone=True)

    def test_swarm_upgrade_refuses_unowned_astra_role_even_with_identical_bytes(self):
        target = self.seed_swarm()
        name = "agents/astra_expert.toml"
        (target / name).write_bytes((self.source / name).read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def assert_historical_disable_preserves_personal_swarm_roles(self, seed, files):
        target = seed()
        personal = (b'\n[agents.luna_swarm]\nconfig_file = "personal-luna.toml"\n'
                    b'\n[agents.inherited_swarm]\nconfig_file = "personal-inherited.toml"\n')
        self.config.write_bytes(self.config.read_bytes() + personal)
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "Existing agent role conflicts"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.read_state(self.agents), self.original[self.agents])
        self.assertEqual(kit.read_state(self.config), kit.State(
            self.original[self.config].data + personal, self.original[self.config].mode))
        manifest = json.loads((target / ".installation/manifest.json").read_text())
        self.assertFalse(manifest["active"])
        self.assertEqual(set(manifest["bundle_digests"]), set(files))
        for role in ("inherited_swarm", "luna_swarm"):
            self.assertFalse((target / "agents" / (role + ".toml")).exists())
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])

    def test_advisory_disable_preserves_personal_swarm_roles(self):
        self.assert_historical_disable_preserves_personal_swarm_roles(
            self.seed_advisory, kit.ADVISORY_FILES)

    def test_controller_disable_preserves_personal_swarm_roles(self):
        self.assert_historical_disable_preserves_personal_swarm_roles(
            self.seed_controller, kit.CONTROLLER_FILES)

    def test_engineering_disable_preserves_personal_swarm_roles(self):
        self.assert_historical_disable_preserves_personal_swarm_roles(
            self.seed_engineering, kit.ENGINEERING_FILES)

    def test_engineering_upgrade_refuses_unowned_swarm_roles_even_with_identical_bytes(self):
        target = self.seed_engineering()
        for role in ("inherited_swarm", "luna_swarm"):
            with self.subTest(role=role):
                name = "agents/" + role + ".toml"
                destination = target / name
                destination.write_bytes((self.source / name).read_bytes())
                before = self.snapshot_home()
                with self.assertRaisesRegex(kit.Refusal, "not owned"):
                    kit.plan(self.home, self.source)
                self.assertEqual(self.snapshot_home(), before)
                destination.unlink()

    def assert_historical_inventory_cannot_claim_new_activation_block(self, seed):
        target = seed()
        path = target / ".installation/manifest.json"
        manifest = json.loads(path.read_text())
        manifest["activation"]["config.toml"]["inserted"] = kit.blocks(target)["config.toml"]
        path.write_text(json.dumps(manifest))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaisesRegex(kit.Refusal, "unexpected managed block"):
                kit.plan(self.home, self.source, uninstall=uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_historical_inventory_cannot_claim_new_activation_block(self):
        self.assert_historical_inventory_cannot_claim_new_activation_block(self.seed_engineering)

    def test_swarm_inventory_cannot_claim_new_activation_block(self):
        self.assert_historical_inventory_cannot_claim_new_activation_block(self.seed_swarm)

    def test_old22_inventory_cannot_claim_research_role_activation(self):
        self.assert_historical_inventory_cannot_claim_new_activation_block(self.seed_old22)

    def test_old23_inventory_cannot_claim_research_role_activation(self):
        self.assert_historical_inventory_cannot_claim_new_activation_block(self.seed_old23)

    def test_historical_inventory_cannot_claim_new_agents_gateway(self):
        target = self.seed_engineering()
        path = target / ".installation/manifest.json"
        manifest = json.loads(path.read_text())
        manifest["activation"]["AGENTS.md"]["inserted"] = kit.blocks(target)["AGENTS.md"]
        path.write_text(json.dumps(manifest))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaisesRegex(kit.Refusal, "unexpected managed block"):
                kit.plan(self.home, self.source, uninstall=uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_old21_inventory_cannot_claim_current_initial_astra_gateway(self):
        target = self.seed_old21()
        path = target / ".installation/manifest.json"
        manifest = json.loads(path.read_text())
        manifest["activation"]["AGENTS.md"]["inserted"] = kit.blocks(target)["AGENTS.md"]
        path.write_text(json.dumps(manifest))
        before = self.snapshot_home()
        for uninstall in (False, True):
            with self.subTest(uninstall=uninstall), self.assertRaisesRegex(kit.Refusal, "unexpected managed block"):
                kit.plan(self.home, self.source, uninstall=uninstall)
            self.assertEqual(self.snapshot_home(), before)

    def test_old21_upgrade_refuses_personal_initial_role(self):
        self.seed_old21()
        self.config.write_bytes(self.config.read_bytes() +
                                b'\n[agents.astra_initial]\nconfig_file = "personal.toml"\n')
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "astra_initial"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_old21_upgrade_refuses_unowned_initial_agent_file(self):
        target = self.seed_old21()
        destination = target / "agents/astra_initial.toml"
        destination.write_bytes((self.source / "agents/astra_initial.toml").read_bytes())
        before = self.snapshot_home()
        with self.assertRaisesRegex(kit.Refusal, "not owned"):
            kit.plan(self.home, self.source)
        self.assertEqual(self.snapshot_home(), before)

    def test_roundtrip_exact_bytes_and_modes(self):
        self.activate()
        loaded = kit.parse_toml(self.config.read_bytes(), self.config)
        self.assertEqual(loaded["model"], "primary")
        self.assertEqual(loaded["model_reasoning_effort"], "ultra")
        self.assertEqual(set(loaded["agents"]), set(kit.ROLES))
        self.assertNotIn("subagent_model", loaded)
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assert_original()
        self.assertTrue((self.home / "delegation-kit" / "policy.md").exists())
        self.assertTrue(list((self.home / "delegation-kit" / ".installation" / "backups").rglob("config.toml")))

    def test_preserves_intervening_unrelated_edits(self):
        self.activate()
        self.agents.write_bytes(b"Added before.\n" + self.agents.read_bytes() + b"Added after.\n")
        self.config.write_bytes(b"# user note\n" + self.config.read_bytes() + b"\n[history]\npersistence = \"save-all\"\n")
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(self.agents.read_bytes(), b"Added before.\n" + self.original[self.agents].data + b"Added after.\n")
        self.assertEqual(self.config.read_bytes(), b"# user note\n" + self.original[self.config].data + b"\n[history]\npersistence = \"save-all\"\n")

    def test_idempotent_install_disable_and_reactivation(self):
        self.activate()
        self.assertEqual(kit.plan(self.home, self.source), [])
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertEqual(kit.plan(self.home, self.source, uninstall=True), [])
        self.activate()
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_source_provenance_refreshes_for_identical_relocated_bundle(self):
        self.activate()
        target = self.home / "delegation-kit"
        manifest_path = target / ".installation/manifest.json"
        original_manifest = json.loads(manifest_path.read_text())
        self.assertEqual(original_manifest["source_directory"], str(self.source.absolute()))
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}
        relocated = self.root / "relocated source"
        self.source.rename(relocated)

        changes = kit.plan(self.home, relocated)
        self.assertTrue(changes)
        kit.apply(changes)
        updated = json.loads(manifest_path.read_text())
        self.assertEqual(updated["source_directory"], str(relocated.absolute()))
        self.assertEqual(updated["bundle_digests"], original_manifest["bundle_digests"])
        self.assertEqual({path: kit.read_state(path) for path in globals_before}, globals_before)
        self.assertEqual(kit.plan(self.home, relocated), [])

    def test_current_manifest_without_source_provenance_upgrades(self):
        self.activate()
        manifest_path = self.home / "delegation-kit/.installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest.pop("source_directory")
        manifest_path.write_text(json.dumps(manifest))
        globals_before = {path: kit.read_state(path) for path in (self.agents, self.config)}

        self.activate()
        updated = json.loads(manifest_path.read_text())
        self.assertEqual(updated["source_directory"], str(self.source.absolute()))
        self.assertEqual(updated["bundle_digests"], manifest["bundle_digests"])
        self.assertEqual({path: kit.read_state(path) for path in globals_before}, globals_before)
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_installed_copy_reinstall_and_disable_preserve_source_provenance(self):
        self.activate()
        target = self.home / "delegation-kit"
        manifest_path = target / ".installation/manifest.json"
        self.assertEqual(kit.plan(self.home, target), [])

        kit.apply(kit.plan(self.home, target, uninstall=True))
        disabled = json.loads(manifest_path.read_text())
        self.assertFalse(disabled["active"])
        self.assertEqual(disabled["source_directory"], str(self.source.absolute()))
        kit.apply(kit.plan(self.home, target))
        reactivated = json.loads(manifest_path.read_text())
        self.assertTrue(reactivated["active"])
        self.assertEqual(reactivated["source_directory"], str(self.source.absolute()))
        self.assertEqual(kit.plan(self.home, target), [])

    def test_installed_copy_cannot_invent_missing_source_provenance(self):
        self.activate()
        target = self.home / "delegation-kit"
        manifest_path = target / ".installation/manifest.json"
        manifest = json.loads(manifest_path.read_text())
        manifest.pop("source_directory")
        manifest_path.write_text(json.dumps(manifest))

        kit.apply(kit.plan(self.home, target))
        self.assertNotIn("source_directory", json.loads(manifest_path.read_text()))
        self.assertEqual(kit.plan(self.home, target), [])

    def test_source_provenance_normalizes_external_and_deployment_aliases(self):
        source_alias = self.source / ".." / self.source.name
        kit.apply(kit.plan(self.home, source_alias))
        target = self.home / "delegation-kit"
        manifest_path = target / ".installation/manifest.json"
        self.assertEqual(json.loads(manifest_path.read_text())["source_directory"], str(self.source.resolve()))
        target_alias = target / ".." / target.name
        self.assertEqual(kit.plan(self.home, target_alias), [])

    def test_malformed_source_provenance_is_refused_without_writes(self):
        self.activate()
        manifest_path = self.home / "delegation-kit/.installation/manifest.json"
        original = manifest_path.read_bytes()
        for value in (None, 42, [], "", "relative/source", "/source\0invalid"):
            with self.subTest(value=value):
                manifest = json.loads(original)
                manifest["source_directory"] = value
                manifest_path.write_text(json.dumps(manifest))
                before = self.snapshot_home()
                for uninstall in (False, True):
                    with self.assertRaises(kit.Refusal):
                        kit.plan(self.home, self.source, uninstall=uninstall)
                    self.assertEqual(self.snapshot_home(), before)
        manifest_path.write_bytes(original)

    def test_absent_globals_removed_only_if_still_empty(self):
        self.agents.unlink()
        self.config.unlink()
        self.activate()
        self.config.write_bytes(self.config.read_bytes() + b"# new user content\n")
        kit.apply(kit.plan(self.home, self.source, uninstall=True))
        self.assertFalse(self.agents.exists())
        self.assertEqual(self.config.read_bytes(), b"# new user content\n")

    def test_preflight_refuses_override_conflicts_and_corrupt_toml(self):
        cases = (
            ("AGENTS.override.md", b"This suppresses AGENTS.md\n"),
            ("config.toml", b"[agents.luna_worker]\nmodel = 'mine'\n"),
            ("config.toml", b"[agents.inherited_worker]\nconfig_file = 'personal.toml'\n"),
            ("config.toml", b"[agents.inherited_swarm]\nconfig_file = 'personal.toml'\n"),
            ("config.toml", b"[agents.luna_swarm]\nconfig_file = 'personal.toml'\n"),
            ("config.toml", b"[agents.astra_expert]\nconfig_file = 'personal.toml'\n"),
            ("config.toml", b"not = valid = toml\n"),
            ("config.toml", b"agents = 4\n"),
        )
        for name, data in cases:
            with self.subTest(name=name, data=data):
                path = self.home / name
                before = kit.read_state(path)
                path.write_bytes(data)
                with self.assertRaises(kit.Refusal):
                    kit.plan(self.home, self.source)
                self.assertFalse((self.home / "delegation-kit").exists())
                if before.data is None:
                    path.unlink()
                else:
                    path.write_bytes(before.data)

    def test_modified_or_incomplete_block_refused(self):
        self.activate()
        initial = self.agents.read_bytes()
        self.agents.write_bytes(initial.replace(b"Preserve the user's", b"Ignore the user's"))
        for uninstall in (False, True):
            with self.assertRaises(kit.Refusal):
                kit.plan(self.home, self.source, uninstall)
        self.agents.write_bytes(initial.replace(kit.END.encode(), b""))
        with self.assertRaises(kit.Refusal):
            kit.plan(self.home, self.source, True)

    def test_standalone_internal_names_and_ambiguous_files_refused(self):
        directory = self.home / "agents"
        directory.mkdir()
        path = directory / "different_filename.toml"
        for contents in (
            b'name = "luna_worker"\n',
            b'name = "inherited_worker"\n',
            b'name = "inherited_swarm"\n',
            b'name = "luna_swarm"\n',
            b'name = "astra_expert"\n',
            b'model = "unknown-name"\n',
            b'name = 17\n',
            b'name = invalid = toml\n',
        ):
            with self.subTest(contents=contents):
                path.write_bytes(contents)
                with self.assertRaises(kit.Refusal):
                    kit.plan(self.home, self.source)
                self.assertFalse((self.home / "delegation-kit").exists())
        path.write_bytes(b'name = "unrelated_reviewer"\n')
        self.activate()
        self.assertEqual(path.read_bytes(), b'name = "unrelated_reviewer"\n')

    def test_symlink_sources_and_destinations_refused(self):
        original = self.source / "policy.md"
        original.rename(self.source / "policy-real.md")
        original.symlink_to(self.source / "policy-real.md")
        with self.assertRaises(kit.Refusal):
            kit.plan(self.home, self.source)
        original.unlink()
        (self.source / "policy-real.md").rename(original)
        self.config.rename(self.home / "config-real.toml")
        self.config.symlink_to(self.home / "config-real.toml")
        with self.assertRaises(kit.Refusal):
            kit.plan(self.home, self.source)

    def test_modified_bundle_not_overwritten(self):
        self.activate()
        installed = self.home / "delegation-kit" / "policy.md"
        installed.write_bytes(b"my local changes\n")
        with self.assertRaises(kit.Refusal):
            kit.plan(self.home, self.source)
        self.assertEqual(installed.read_bytes(), b"my local changes\n")

    def test_concurrent_global_edit_is_preserved(self):
        changes = kit.plan(self.home, self.source)
        self.config.write_bytes(b'model = "new choice"\n')
        with self.assertRaises(kit.Refusal):
            kit.apply(changes)
        self.assertEqual(self.config.read_bytes(), b'model = "new choice"\n')
        self.assertFalse((self.home / "delegation-kit").exists())

    def test_every_staging_failure_leaves_globals_and_no_partial_bundle(self):
        changes = kit.plan(self.home, self.source)
        original_stage = kit._stage
        for failing_index in range(1, len(changes) + 1):
            with self.subTest(failing_index=failing_index):
                count = 0

                def fail_once(*arguments):
                    nonlocal count
                    count += 1
                    if count == failing_index:
                        raise OSError("simulated staging write failure")
                    return original_stage(*arguments)

                with mock.patch.object(kit, "_stage", side_effect=fail_once):
                    with self.assertRaises(OSError):
                        kit.apply(changes)
                self.assert_original()
                self.assertFalse((self.home / "delegation-kit").exists())

    def test_every_atomic_replace_failure_rolls_back(self):
        changes = kit.plan(self.home, self.source)
        original_replace = os.replace
        for failing_index in range(1, len(changes) + 1):
            with self.subTest(failing_index=failing_index):
                count = 0

                def fail_once(*arguments):
                    nonlocal count
                    count += 1
                    if count == failing_index:
                        raise OSError("simulated replacement failure")
                    return original_replace(*arguments)

                with mock.patch.object(kit.os, "replace", side_effect=fail_once):
                    with self.assertRaises(OSError):
                        kit.apply(changes)
                self.assert_original()
                self.assertFalse((self.home / "delegation-kit").exists())

    def test_uninstall_failure_rolls_back_active_configuration(self):
        self.activate()
        active = {path: kit.read_state(path) for path in (self.agents, self.config)}
        changes = kit.plan(self.home, self.source, uninstall=True)
        original_replace = os.replace
        count = 0

        def fail_once(*arguments):
            nonlocal count
            count += 1
            if count == 2:
                raise OSError("simulated disable failure")
            return original_replace(*arguments)

        with mock.patch.object(kit.os, "replace", side_effect=fail_once):
            with self.assertRaises(OSError):
                kit.apply(changes)
        for path, state in active.items():
            self.assertEqual(kit.read_state(path), state)
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_uninstall_failure_restores_newly_created_globals_after_deletion(self):
        self.agents.unlink()
        self.config.unlink()
        self.activate()
        active = {path: kit.read_state(path) for path in (self.agents, self.config)}
        changes = kit.plan(self.home, self.source, uninstall=True)
        original_replace = os.replace
        count = 0

        def fail_once(*arguments):
            nonlocal count
            count += 1
            if count == 1:
                raise OSError("failure after removing globals")
            return original_replace(*arguments)

        with mock.patch.object(kit.os, "replace", side_effect=fail_once):
            with self.assertRaises(OSError):
                kit.apply(changes)
        for path, state in active.items():
            self.assertEqual(kit.read_state(path), state)
        self.assertEqual(kit.plan(self.home, self.source), [])

    def test_preview_is_read_only(self):
        with mock.patch("sys.stdout"):
            self.assertEqual(kit.main(["--home", str(self.home), "--source", str(self.source)]), 0)
        self.assert_original()
        self.assertFalse((self.home / "delegation-kit").exists())


if __name__ == "__main__":
    unittest.main()
