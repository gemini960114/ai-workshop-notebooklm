"""離線測試，不連線、不讀登入資料：uv run python -m unittest discover tests"""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import comic  # noqa: E402
import immersive  # noqa: E402
import studio_common as common  # noqa: E402
import website  # noqa: E402


class FakeClient:
    def __init__(self, error=None, rows=(), body=b"", final="completed"):
        self.final = final
        self.sent = []
        self.rows, self.body = rows, body
        self.error = error
        self.notebooks = SimpleNamespace(get_source_ids=self.get_source_ids, get=self.get)
        self.artifacts = SimpleNamespace(
            _generation=SimpleNamespace(_call_generate=self.generate),
            download_audio=self.download,
            wait_for_completion=self.wait,
            _downloads=SimpleNamespace(_list_raw=self.list_raw, download_url=self.fetch),
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get(self, notebook):
        return SimpleNamespace(title="測試筆記本")

    async def wait(self, notebook, artifact, **kwargs):
        if self.final == "timeout":
            raise TimeoutError("等太久")
        return SimpleNamespace(status=self.final, error=None, is_failed=self.final == "failed")

    async def list_raw(self, notebook):
        return self.rows

    async def fetch(self, url, path):
        Path(path).write_bytes(self.body)
        return path

    async def get_source_ids(self, notebook):
        return ["s1", "s2"]

    async def generate(self, notebook, params, null_result_artifact_type=None):
        self.sent.append(params)
        if self.error:
            raise self.error
        return SimpleNamespace(task_id="abcdef123456", status="in_progress")

    async def download(self, notebook, path, artifact):
        Path(path).write_bytes(b"audio")
        return path


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.prompt = self.dir / "p.txt"
        self.prompt.write_text("廣播劇\n", encoding="utf-8")
        for name, value in {"OUTPUT": self.dir / "out", "current_notebook": lambda: "nb"}.items():
            p = mock.patch.object(common, name, value)
            p.start()
            self.addCleanup(p.stop)

    def run_cli(self, *argv, client=None, tool=immersive):
        opener = mock.Mock(side_effect=AssertionError("不該連線") if client is None else None,
                           return_value=client)
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(common, "open_client", opener), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = tool.main(list(argv))
        return code, out.getvalue(), err.getvalue(), opener


class RequestShape(unittest.TestCase):
    """預期值照 gemini-notebook-mcp-cli 的 API_REFERENCE.md 逐欄寫死。"""

    def test_minimal(self):
        self.assertEqual(
            immersive.build_params("nb", ["s1", "s2"], " 提示 "),
            [[2], "nb", [None, None, 1, [[["s1"]], [["s2"]]], None, None,
                         [None, ["提示", None, None, [["s1"], ["s2"]], "zh_Hant", None, 6, None, 5]]]],
        )

    def test_all_fields(self):
        params = immersive.build_params(
            "nb", ["s1"], "p", minutes=40, language="en",
            show="節目", voices=[("旁白", "沉穩")], sound="風聲")
        self.assertEqual(
            params[2][6][1],
            ["p", None, None, [["s1"]], "en", None, 6, None, 40, "節目", [["旁白", "沉穩"]], "風聲"])

    def test_optional_fields_keep_position(self):
        only_sound = immersive.build_params("nb", ["s1"], "p", sound="風聲")[2][6][1]
        self.assertEqual(only_sound[9:], [None, None, "風聲"])
        only_voice = immersive.build_params("nb", ["s1"], "p", voices=[("a", "b")])[2][6][1]
        self.assertEqual(only_voice[9:], [None, [["a", "b"]]])

    def test_rejects_bad_input(self):
        for kwargs in ({"prompt": " "}, {"prompt": "x" * 5001}, {"minutes": 7},
                       {"source_ids": []}, {"voices": [("a", "b")] * 11}):
            with self.subTest(kwargs=list(kwargs)), self.assertRaises(common.UsageError):
                immersive.build_params(
                    **{"notebook_id": "nb", "source_ids": ["s"], "prompt": "p", **kwargs})


class Catalog(unittest.TestCase):
    ROWS = [[1, "Deep Dive", "d"], [6, "Immersive", "d", [5, 10, 20, 30, 40]]]

    def test_both_nestings(self):
        for result in ([[self.ROWS]], [[[self.ROWS]]]):
            self.assertEqual(immersive.read_audio_catalog(result)[1],
                             (6, "Immersive", [5, 10, 20, 30, 40]))

    def test_unknown_shape_is_error(self):
        for result in (None, [], [[]], [[[]]], {"a": 1}):
            with self.subTest(result=result), self.assertRaises(common.UsageError):
                immersive.read_audio_catalog(result)


class Commands(Base):
    def test_create_defaults_to_offline(self):
        code, out, _, opener = self.run_cli("create", "--prompt-file", str(self.prompt))
        self.assertEqual(code, 0)
        opener.assert_not_called()
        self.assertIn("沒有送出", out)
        self.assertFalse((self.dir / "out").exists())

    def test_confirm_sends_once_and_records(self):
        client = FakeClient()
        code, *_ = self.run_cli("create", "--prompt-file", str(self.prompt), "--minutes", "10",
                                "--voice", "旁白=沉穩", "--confirm", client=client)
        self.assertEqual(code, 0)
        self.assertEqual(client.sent, [immersive.build_params(
            "nb", ["s1", "s2"], "廣播劇", minutes=10, voices=[("旁白", "沉穩")])])
        record = json.loads((self.dir / "out/immersive_abcdef12.json").read_text(encoding="utf-8"))
        self.assertEqual(record["artifact_id"], "abcdef123456")
        self.assertEqual(record["prompt"], "廣播劇")

    def test_failure_does_not_resend(self):
        client = FakeClient(error=RuntimeError("斷線"))
        code, _, err, _ = self.run_cli("create", "--prompt-file", str(self.prompt), "--confirm",
                                       client=client)
        self.assertEqual((code, len(client.sent)), (1, 1))
        self.assertIn("不要直接重送", err)

    def test_bad_prompt_stops_before_connecting(self):
        self.prompt.write_text("", encoding="utf-8")
        code, _, _, opener = self.run_cli("create", "--prompt-file", str(self.prompt), "--confirm")
        self.assertEqual(code, 2)
        opener.assert_not_called()

    def test_download_never_overwrites(self):
        self.assertEqual(self.run_cli("download", "abcdef123456", client=FakeClient())[0], 0)
        code, _, _, opener = self.run_cli("download", "abcdef123456")
        self.assertEqual(code, 2)
        opener.assert_not_called()


def row(type_code, slot, options, status=3):
    content = [None] * (slot + 1)
    content[0], content[2], content[4], content[slot] = "abcdef123456", type_code, status, options
    return content


URL = "https://contribution.usercontent.google.com/download?x"
COMIC_ROW = row(12, 38, [[], "標題", [], URL])
SITE_ROW = row(10, 24, ["a.html", "text/html", "https://drive.google.com/viewer", URL])


class ComicAndWebsite(Base):
    def test_comic_request(self):
        params = comic.build_params("nb", ["s1"], "p", length="long")
        content = params[2]
        self.assertEqual((params[:2], len(content)), ([[2], "nb"], 39))
        self.assertEqual(content[2:4], [12, [[["s1"]]]])
        # 與網頁版實際做出的漫畫相同；最後一格由伺服器填
        self.assertEqual(content[38],
                         [["p", "zh-Hant", 6, None, None, None, False, 3, None], ""])
        self.assertEqual([i for i, v in enumerate(content) if v is not None], [2, 3, 38])

    def test_website_request(self):
        params = website.build_params("nb", ["s1", "s2"], "p")
        content = params[2]
        self.assertEqual((params[:2], len(content)), ([[2], "nb"], 25))
        self.assertEqual(content[2:4], [10, [[["s1"]], [["s2"]]]])
        self.assertEqual(content[24], [None] * 5 + [[1, "p", "zh-Hant", True]])
        self.assertEqual([i for i, v in enumerate(content) if v is not None], [2, 3, 24])

    def test_offline_by_default(self):
        for tool in (comic, website):
            with self.subTest(tool=tool.__name__):
                code, _, _, opener = self.run_cli(
                    "create", "--prompt-file", str(self.prompt), tool=tool)
                self.assertEqual(code, 0)
                opener.assert_not_called()

    def test_confirm_sends_once_and_names_notebook(self):
        for tool in (comic, website):
            with self.subTest(tool=tool.__name__):
                client = FakeClient()
                code, out, *_ = self.run_cli("create", "--prompt-file", str(self.prompt),
                                             "--confirm", "--no-download", tool=tool,
                                             client=client)
                self.assertEqual((code, len(client.sent)), (0, 1))
                self.assertIn("測試筆記本", out)

    def test_download_checks_content(self):
        cases = ((comic, COMIC_ROW, b"%PDF-1.4", ".pdf"),
                 (website, SITE_ROW, b"<!DOCTYPE html><html>", ".html"))
        for tool, data, good, suffix in cases:
            target = self.dir / "out" / f"{tool.__name__}_abcdef12{suffix}"
            with self.subTest(tool=tool.__name__):
                bad = FakeClient(rows=[data], body=b"oops")
                self.assertEqual(
                    self.run_cli("download", "abcdef123456", tool=tool, client=bad)[0], 2)
                self.assertFalse(target.exists())
                ok = FakeClient(rows=[data], body=good)
                self.assertEqual(
                    self.run_cli("download", "abcdef123456", tool=tool, client=ok)[0], 0)
                self.assertEqual(target.read_bytes(), good)
                self.assertEqual(
                    self.run_cli("download", "abcdef123456", tool=tool)[0], 2)  # 不覆蓋
                self.assertEqual([p.name for p in target.parent.glob(".download-*")], [])

    def test_create_downloads_when_done(self):
        cases = ((immersive, [], b"", "immersive_abcdef12.m4a"),
                 (comic, [COMIC_ROW], b"%PDF-1.4", "comic_abcdef12.pdf"),
                 (website, [SITE_ROW], b"<!DOCTYPE html>", "website_abcdef12.html"))
        for tool, rows, body, name in cases:
            with self.subTest(tool=tool.__name__):
                client = FakeClient(rows=rows, body=body)
                code, *_ = self.run_cli("create", "--prompt-file", str(self.prompt), "--confirm",
                                        tool=tool, client=client)
                self.assertEqual((code, len(client.sent)), (0, 1))
                self.assertTrue((self.dir / "out" / name).exists())

    def test_failed_or_timeout_does_not_download_or_resend(self):
        for final in ("failed", "timeout"):
            with self.subTest(final=final):
                client = FakeClient(rows=[COMIC_ROW], body=b"%PDF", final=final)
                code, _, err, _ = self.run_cli(
                    "create", "--prompt-file", str(self.prompt), "--confirm",
                    tool=comic, client=client)
                self.assertEqual((code, len(client.sent)), (1, 1))
                self.assertFalse((self.dir / "out/comic_abcdef12.pdf").exists())
                if final == "timeout":
                    self.assertIn("abcdef123456", err)
                (self.dir / "out/comic_abcdef12.json").unlink()

    def test_existing_out_stops_before_sending(self):
        code, _, _, opener = self.run_cli("create", "--prompt-file", str(self.prompt), "--confirm",
                                          "--out", str(self.prompt), tool=comic)
        self.assertEqual(code, 2)
        opener.assert_not_called()

    def test_pick_url_refuses_wrong_rows(self):
        cases = ([], [SITE_ROW], [row(12, 38, None)], [row(12, 38, [[], "", [], URL], status=1)],
                 [row(12, 38, [[], "", [], URL], status=4)])
        for rows in cases:
            with self.subTest(rows=rows), self.assertRaises(common.UsageError):
                common.pick_url(rows, "abcdef123456", 12, 38)


class LibraryContract(unittest.TestCase):
    """notebooklm-py 更新後若改了內部介面，這裡會先失敗。"""

    def test_internal_send_method_exists(self):
        import inspect
        from notebooklm._web.artifact.generation import ArtifactGenerationService
        from notebooklm.rpc import RPCMethod

        sig = inspect.signature(ArtifactGenerationService._call_generate)
        self.assertEqual(list(sig.parameters)[1:],
                         ["notebook_id", "params", "null_result_artifact_type"])
        self.assertEqual(RPCMethod.CREATE_ARTIFACT.value, "R7cb6c")
        self.assertEqual(RPCMethod.GET_CUSTOMIZATION_CHOICES.value, "sqTeoe")

    def test_html_guard(self):
        from notebooklm._artifact import downloads
        from notebooklm.exceptions import ArtifactDownloadError

        original = downloads._reject_html_download
        page = SimpleNamespace(headers={"content-type": "text/html"})
        attached = SimpleNamespace(headers={"content-type": "text/html",
                                            "content-disposition": "attachment; filename=a.html"})
        with common.allow_html_attachment():
            downloads._reject_html_download(attached)
            with self.assertRaises(ArtifactDownloadError):
                downloads._reject_html_download(page)
        self.assertIs(downloads._reject_html_download, original)

    def test_create_is_never_retried(self):
        from notebooklm._web import policy
        from notebooklm.rpc import RPCMethod

        entry = policy.IDEMPOTENCY_REGISTRY.get_entry(RPCMethod.CREATE_ARTIFACT)
        self.assertEqual(entry.policy, policy.IdempotencyPolicy.NON_IDEMPOTENT_NO_RETRY)


if __name__ == "__main__":
    unittest.main()
