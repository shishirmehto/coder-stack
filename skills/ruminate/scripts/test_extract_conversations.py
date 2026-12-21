import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("extract_conversations.py")


def write_jsonl(path, entries):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(entry) for entry in entries) + "\n", encoding="utf-8")


def codex_chat(text, cwd=None):
    meta = {"type": "session_meta", "payload": {"cwd": cwd} if cwd else {}}
    content = [{"type": "input_text", "text": text}]
    return [meta, {"type": "response_item", "payload": {"type": "message", "role": "user", "content": content}}]


class ExtractConversationsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "out"

    def run_script(self, *args):
        command = [sys.executable, str(SCRIPT), str(self.out), "--min-size", "0", *map(str, args)]
        return subprocess.run(command, capture_output=True, text=True)

    def extracted(self):
        return "\n".join(path.read_text(encoding="utf-8") for path in self.out.glob("*.txt"))

    def test_claude_chat_keeps_messages_and_drops_meta_and_tool_results(self):
        tool_result = [{"type": "tool_result", "content": "tool output text"}]
        write_jsonl(self.root / "claude/a.jsonl", [
            {"type": "user", "cwd": "/work/app", "message": {"content": "please never use mocks here"}},
            {"type": "user", "isMeta": True, "message": {"content": "hidden meta message"}},
            {"type": "user", "message": {"content": tool_result}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "I will use the real database"}]}},
        ])
        self.assertEqual(self.run_script("--claude-dir", self.root / "claude").returncode, 0)
        text = self.extracted()
        self.assertIn("[USER]: please never use mocks here", text)
        self.assertIn("[ASSISTANT]: I will use the real database", text)
        self.assertNotIn("hidden meta message", text)
        self.assertNotIn("tool output text", text)

    def test_codex_chats_from_other_or_unknown_projects_are_excluded(self):
        write_jsonl(self.root / "codex/1/mine.jsonl", codex_chat("message from this project", "/work/app"))
        write_jsonl(self.root / "codex/2/other.jsonl", codex_chat("message from another project", "/work/other"))
        write_jsonl(self.root / "codex/3/unknown.jsonl", codex_chat("message with no directory"))
        self.assertEqual(self.run_script("--codex-dir", self.root / "codex", "--cwd", "/work/app").returncode, 0)
        text = self.extracted()
        self.assertIn("message from this project", text)
        self.assertNotIn("message from another project", text)
        self.assertNotIn("message with no directory", text)

    def test_codex_without_cwd_is_refused(self):
        self.assertNotEqual(self.run_script("--codex-dir", self.root / "codex").returncode, 0)

    def test_every_chat_lands_in_exactly_one_batch(self):
        for number in range(5):
            entry = {"type": "user", "cwd": "/work/app", "message": {"content": f"conversation number {number}"}}
            write_jsonl(self.root / f"claude/{number}.jsonl", [entry])
        self.assertEqual(self.run_script("--claude-dir", self.root / "claude", "--batches", "2").returncode, 0)
        listed = [line for path in (self.out / "batches").iterdir() for line in path.read_text().splitlines()]
        self.assertEqual(sorted(listed), sorted(map(str, self.out.glob("*.txt"))))
        self.assertEqual(len(listed), 5)


if __name__ == "__main__":
    unittest.main()
