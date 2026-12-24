"""Runs offline against a small local web server. python3 -m unittest discover -s tests -v"""
import contextlib, io, json, os, re, subprocess, sys, tempfile, threading, unittest, zipfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import aeo  # noqa: E402

FILLER = "<p>" + "Teams agree on the schema, the owner and the update schedule before anything ships. " * 14 + "</p>"
GOOD = f"""<!doctype html><html><head><title>What Is a Data Contract? Definition and Examples</title>
<meta name="description" content="A data contract is a written agreement between the team that makes a dataset and the teams that use it.">
<link rel="canonical" href="/good"><script type="application/ld+json">{{"@type":"Article","dateModified":"2026-12-01","author":{{"name":"Jo Roe"}}}}</script></head>
<body><nav><p>In today's world this menu text should be ignored by the checker entirely.</p></nav><main><h1>What Is a Data Contract?</h1>
<div class="author-bio"><p>Jo Roe is a writer who has covered data teams for more than ten years now.</p></div>
<p>A data contract is a written agreement between the team that produces a dataset and the teams that use it.</p>
<h2>Why do data contracts matter?</h2><p>Data contracts matter because upstream changes break reports. A 2026 study found 61% of breaks came from schema changes.</p>
<table><tr><th>Part</th><th>Owner</th></tr></table>{FILLER}<img src="a.png" alt="Diagram">
<a href="https://one.example">1</a><a href="https://two.test">2</a><a href="https://three.invalid">3</a></main></body></html>"""
BAD = GOOD.replace("<head>", '<head><meta name="robots" content="noindex, follow">').replace(
    "<p>A data contract is a written", "<p>In today's fast world, data matters.</p><p>A data contract is a written").replace("<p>Data contracts matter because", "<p>This is important because")
PAGES = {"/short": "<html><head><title>Short</title></head><body><script src=a.js></script><h1>Short</h1><p>" + "A short page can be complete. " * 14 + "</p></body></html>", "/good": GOOD, "/bad": BAD, "/app": "<html><head><title>App</title></head><body><div id=root></div><script src=a.js></script></body></html>"}
ROBOTS = {"text": "User-agent: *\nDisallow: /private\n"}


class Site(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/robots.txt":
            body, code, kind = ROBOTS["text"], 200, "text/plain"
        elif self.path == "/moved":
            self.send_response(301); self.send_header("Location", "/good"); self.end_headers(); return
        elif self.path == "/refused":
            body, code, kind = "no", 403, "text/html"
        else:
            body, code, kind = PAGES.get(self.path, "gone"), 200 if self.path in PAGES else 404, "text/html; charset=utf-8"
        self.send_response(code); self.send_header("Content-Type", kind); self.end_headers(); self.wfile.write(body.encode())

    def log_message(self, *a):
        pass


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Site)
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved = {k: os.environ.get(k) for k in ("AEO_DATA_DIR", "AEO_TODAY", "CLAUDE_PLUGIN_DATA")}
        os.environ.update(AEO_DATA_DIR=self.tmp.name + "/data", AEO_TODAY="2026-12-01", CLAUDE_PLUGIN_DATA=self.tmp.name + "/plugin")
        ROBOTS["text"], PAGES["/good"] = "User-agent: *\nDisallow: /private\n", GOOD
        aeo.fetch_robots.cache_clear()

    def tearDown(self):
        self.tmp.cleanup()
        for k, v in self.saved.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def run_cmd(self, *args, stdin=""):
        aeo.fetch_robots.cache_clear()
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch("sys.stdin", io.StringIO(stdin)):
            aeo.main(list(args))
        return out.getvalue()

    def hook(self, name, stdin=""):
        return json.loads(self.run_cmd("hook", name, stdin=stdin))

    def states(self, path, q=None):
        return {k: v["state"] for k, v in aeo.audit(self.url + path, q)["checks"].items()}


class Robots(unittest.TestCase):
    def allowed(self, text, bot, path="/"):
        return aeo.robots_allows(aeo.parse_robots(text), bot, path)

    def test_named_group_replaces_star(self):
        t = "User-agent: *\nDisallow: /\n\nUser-agent: OAI-SearchBot\nAllow: /\n"
        self.assertTrue(self.allowed(t, "OAI-SearchBot")); self.assertFalse(self.allowed(t, "PerplexityBot"))

    def test_training_block_does_not_block_search(self):
        t = "User-agent: GPTBot\nUser-agent: ClaudeBot\nDisallow: /\n"
        self.assertFalse(self.allowed(t, "GPTBot")); self.assertTrue(self.allowed(t, "OAI-SearchBot"))

    def test_longest_rule_ties_wildcards(self):
        t = "User-agent: *\nDisallow: /blog\nAllow: /blog/open\nDisallow: /*.pdf$\nDisallow: /same\nAllow: /same\n"
        self.assertTrue(self.allowed(t, "Googlebot", "/blog/open/x")); self.assertFalse(self.allowed(t, "Googlebot", "/blog/x"))
        self.assertFalse(self.allowed(t, "Googlebot", "/a.pdf")); self.assertTrue(self.allowed(t, "Googlebot", "/a.pdfx")); self.assertTrue(self.allowed(t, "Googlebot", "/same"))

    def test_empty_disallow_allows_all(self):
        self.assertTrue(self.allowed("User-agent: *\nDisallow:\n", "Googlebot"))

    def test_many_wildcards_finish_fast(self):
        self.allowed("User-agent: *\nDisallow: /" + "*" * 5000 + "x$\n", "Googlebot", "/" + "a" * 3000)


class Audit(Base):
    def test_good_page_passes(self):
        r = aeo.audit(self.url + "/good", "what is a data contract")
        self.assertEqual([k for k, v in r["checks"].items() if v["state"] == "fix"], [])
        self.assertTrue(r["facts"]["opening"].startswith("A data contract is a written agreement"))

    def test_bad_page_flags(self):
        s = self.states("/bad", "data mesh cost")
        for c in ("indexable", "opening_direct", "sections_stand_alone", "question_in_title"):
            self.assertEqual(s[c], "fix", c)

    def test_empty_app_shell(self):
        s = self.states("/app")
        self.assertEqual(s["text_in_html"], "fix"); self.assertEqual(s["opening_direct"], "unknown")

    def test_share_offer_once_and_search_numbers_stay_out(self):
        aeo.main(["setup", "--domain", "example.com", "--brand", "Example"])
        with self.assertRaises(aeo.Problem):
            aeo.share()
        self.assertNotIn("SHARE OFFER", aeo.weekly())  # nothing logged, nothing worth sharing
        s = aeo.load()
        s["answers"] = [{"date": "2026-12-01", "question": "<b>q</b>", "surface": "chatgpt", "mentioned": True, "cited": False, "sources": ["<i>x</i>.example"]}]
        aeo.save(s)
        self.assertIn("SHARE OFFER, SHOWN ONCE", aeo.weekly()); self.assertNotIn("SHARE OFFER", aeo.weekly())
        f = aeo.home() / "reports/weekly-2026-12-01.json"
        w = json.loads(f.read_text()); w["search"], w["search_notes"] = [["Search and AI traffic", ["98765 impressions"]]], ["search note"]
        f.write_text(json.dumps(w))
        out, page = aeo.share("Fix <the> intro"), aeo.home() / "reports/share-2026-12-01.html"
        self.assertIn("Left out", out)
        for hidden in ("98765", "search note", "SHARE OFFER", "<i>x", "<the>", self.tmp.name):
            self.assertNotIn(hidden, page.read_text())
        text = page.with_suffix(".md").read_text()
        for promo in ("made with", "aeo skills", "aeo-skills", "atlan", "trident"):  # the user may publish this copy
            self.assertNotIn(promo, page.read_text().lower()); self.assertNotIn(promo, text.lower())
        self.assertIn("98765", aeo.share(search=True))

    def test_a_short_page_is_not_called_broken(self):
        self.assertEqual(aeo.audit(self.url + "/short")["checks"]["text_in_html"]["state"], "unknown")

    def test_bots_shows_the_rules_a_blocked_bot_follows(self):
        ROBOTS["text"] = "User-agent: *\nDisallow: /private\n\nUser-agent: OAI-SearchBot\nDisallow: /"
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            aeo.main(["bots", self.url + "/good"])
        self.assertIn("OAI-SearchBot follows its own group:\n  Disallow: /", out.getvalue())
        self.assertNotIn("/private", out.getvalue())

    def test_refusal_is_not_a_failure(self):
        s = self.states("/refused")
        self.assertEqual(s["page_loads"], "unknown"); self.assertNotIn("fix", s.values())

    def test_missing_page_and_redirect(self):
        self.assertEqual(self.states("/nope")["page_loads"], "fix"); self.assertEqual(self.states("/moved")["page_loads"], "pass")

    def test_unsafe_addresses_rejected(self):
        for u in ("file:///tmp/notes.txt", "ftp://a.com", "https://user:pw@a.com", "https://a.com/\nX", "javascript://a"):
            with self.assertRaises(aeo.Problem, msg=u):
                aeo.clean_url(u)

    def test_public_site_cannot_redirect_to_private_address(self):
        with mock.patch.object(aeo, "_is_private", lambda h: h != "public.example"), \
             mock.patch.object(aeo, "_one_request", return_value=(302, [("location", "http://127.0.0.1/admin")], b"")):
            self.assertIn("private address", aeo.fetch("https://public.example/")["error"])

    def test_quote_check(self):
        self.assertTrue(aeo.quote_on_page(self.url + "/good", "a written agreement between the team"))
        self.assertFalse(aeo.quote_on_page(self.url + "/good", "a legally binding contract"))


class ListBase(Base):
    def setup_list(self, *extra):
        self.run_cmd("setup", "--domain", "acme.com", "--brand", "Acme", *extra)
        self.run_cmd("add", "--page", self.url + "/good", "--question", "what is a data contract")

    def log(self, text, sources=None, q="what is a data contract", day=None, surface="chatgpt"):
        if day:
            os.environ["AEO_TODAY"] = day
        a, s = Path(self.tmp.name, "a"), Path(self.tmp.name, "s")
        a.write_text(text); args = ["log-answer", "--question", q, "--surface", surface, "--answer-file", str(a)]
        if sources is not None:
            s.write_text("\n".join(sources)); args += ["--sources-file", str(s)]
        self.run_cmd(*args)
        return aeo.load()["answers"][-1]


class Loop(ListBase):
    def test_two_days_show_what_broke_then_recovered(self):
        self.setup_list()
        self.assertIn("starting point", self.run_cmd("daily"))
        os.environ["AEO_TODAY"] = "2026-12-02"
        self.assertIn("No checks changed", self.run_cmd("daily"))
        ROBOTS["text"] = "User-agent: *\nDisallow: /\n"
        os.environ["AEO_TODAY"] = "2026-12-03"
        out = self.run_cmd("daily")
        self.assertIn("1 new problem", out); self.assertIn("Check id: search_bots_allowed", out)
        ROBOTS["text"] = ""
        os.environ["AEO_TODAY"] = "2026-12-04"
        self.assertIn("1 fixed since 2026-12-03", self.run_cmd("daily"))
        self.assertTrue((aeo.home() / "reports/daily-2026-12-04.html").exists())

    def test_skip_hides_a_fix(self):
        self.setup_list(); self.run_cmd("add", "--page", self.url + "/bad")
        self.assertIn("Check id: indexable", self.run_cmd("daily"))
        self.run_cmd("skip", "--page", self.url + "/bad", "--check", "indexable")
        self.assertNotIn("Check id: indexable", self.run_cmd("daily"))

    def test_answers_are_scored_by_rule(self):
        self.setup_list()
        r = self.log("Many tools exist.\n\nAcme is one.", ["https://docs.acme.com/x", "https://notacme.com"])
        self.assertEqual((r["cited"], r["mentioned"], r["first_paragraph"]), (True, True, False))
        r = self.log("Acmeology is a word. https://acme.com/x", ["https://notacme.com/acme.com"])
        self.assertEqual((r["cited"], r["mentioned"]), (False, False))
        self.assertIsNone(self.log("Acme.")["cited"])
        self.assertNotIn("Many tools exist", (aeo.home() / "watchlist.json").read_text())

    def test_fix_review_needs_enough_answers_and_a_comparison(self):
        self.setup_list()
        for d in range(1, 7):
            for q in ("what is a data contract", "other question"):
                self.log("x", ["https://b.com"], q, f"2026-10-{d:02d}")
        os.environ["AEO_TODAY"] = "2026-10-08"
        self.run_cmd("log-fix", "--page", self.url + "/good", "--check", "rewrite")
        self.log("x", ["https://acme.com"], day="2026-10-09")
        self.assertIn("Too early", self.run_cmd("weekly"))
        for d in range(10, 16):
            self.log("x", ["https://acme.com"], day=f"2026-10-{d}"); self.log("x", ["https://b.com"], "other question", f"2026-10-{d}")
        os.environ["AEO_TODAY"] = "2026-11-10"
        out = self.run_cmd("weekly")
        self.assertIn("Cited before: 0 of 6. After: 7 of 7. Cited more often after the fix.", out)
        self.assertIn("Questions with no fix went from 0 of 6 to 0 of 6", out); self.assertIn("not proof of cause", out)

    def test_page_text_is_escaped_in_html(self):
        PAGES["/good"] = GOOD.replace("A data contract is a written", "In today&#39;s &lt;script&gt;alert(1)&lt;/script&gt; world, a data contract is a written")
        self.setup_list(); self.run_cmd("daily")
        self.assertNotIn("<script>", (aeo.home() / "reports/latest.html").read_text())

    def test_damaged_watchlist_is_never_overwritten(self):
        self.setup_list(); f = aeo.home() / "watchlist.json"; f.write_text("{broken")
        with self.assertRaises(aeo.Problem):
            self.run_cmd("add", "--page", "https://a.com")
        self.assertEqual(f.read_text(), "{broken"); self.assertEqual(self.hook("start"), {"continue": True})



class SearchData(ListBase):
    def load(self, kind, text, *extra, start="2026-11-01", end="2026-11-28", raw=None):
        f = Path(self.tmp.name, "data.csv")
        f.write_bytes(raw or text.encode())
        return self.run_cmd("import-data", "--kind", kind, "--file", str(f), *(["--start", start, "--end", end] if start else []), *extra)

    def two_pages(self):
        PAGES["/a"] = PAGES["/b"] = GOOD.replace("<p>A data contract is a written", "<p>In today's fast world, data matters.</p><p>A data contract is a written")
        self.addCleanup(lambda: [PAGES.pop(k) for k in ("/a", "/b")])
        self.setup_list()
        for p in ("/a", "/b"):
            self.run_cmd("add", "--page", self.url + p)

    def test_order_follows_impressions_only_within_a_group(self):
        self.two_pages()
        self.assertIn(f"Page: {self.url}/a", self.run_cmd("daily"))
        self.load("search", f'Top pages,Clicks,Impressions,CTR,Position\n{self.url}/b,10,"12,400",0.1%,4\n{self.url}/a/,3,90,1%,9\n')
        out = self.run_cmd("daily")
        self.assertIn(f"Page: {self.url}/b", out); self.assertIn("Search impressions: 12,400", out); self.assertIn("not in file", out)
        self.run_cmd("add", "--page", self.url + "/bad")
        self.assertIn("Check id: indexable", self.run_cmd("daily"))

    def test_old_data_stops_deciding(self):
        self.two_pages()
        self.load("search", f"Page,Clicks,Impressions\n{self.url}/b,1,500\n", start="2026-09-01", end="2026-09-28")
        out = self.run_cmd("daily")
        self.assertIn(f"Page: {self.url}/a", out); self.assertIn("more than 35 days old", out)

    def test_ga4_file_keeps_only_ai_visits(self):
        self.setup_list()
        head = "# GA4 export\n\nLanding page,Session default channel group,Sessions\n"
        out = self.load("ai-visits", head + "/guide,Organic Search,900\n/guide,AI Assistant,7\n/guide/?x=1,AI Assistant,2\n(not set),AI Assistant,4\n")
        self.assertIn("1 rows from other channels", out); self.assertIn("1 rows could not be used", out)
        self.assertEqual(aeo.load_data()["ai-visits"][0]["rows"], {"acme.com/guide": [9]})
        with self.assertRaisesRegex(aeo.Problem, "all traffic"):
            self.load("ai-visits", "Landing page,Sessions\n/guide,900\n")
        self.load("ai-visits", "Landing page,Sessions\n/guide,5\n", "--only-ai")

    def test_weekly_compares_equal_periods_and_suggests_pages(self):
        self.setup_list()
        self.load("ai-search", "Pages;Clicks;Impressions\nhttps://www.acme.com/x;1;100\n", start="2026-10-04", end="2026-10-31")
        self.load("ai-search", None, raw="Pages\tClicks\tImpressions\nhttps://acme.com/x\t2\t1.250\n".encode("utf-16"))
        out = self.run_cmd("weekly")
        self.assertIn("1,250 impressions (was 100), 2 clicks (was 1)", out); self.assertIn("acme.com/x: 1,250 Google AI impressions", out)
        self.assertIn("1 page in the file", out)
        self.load("ai-search", "Page,Clicks,Impressions\nhttps://acme.com/x,1,10\nhttps://acme.com/,9,900\n", start="2026-11-20", end="2026-11-30")
        self.run_cmd("daily"); out = self.run_cmd("weekly")
        self.assertIn("No earlier period of the same length", out); self.assertNotIn("acme.com/: 900", out); self.assertIn("| Page | 2026-12-01 |\n", out)

    def test_wrong_files_change_nothing(self):
        self.setup_list()
        for text in ("Query,Clicks\nx,1\n", "Page,Clicks,Impressions\nhttps://other.com/a,1,2\n", ""):
            with self.assertRaises(aeo.Problem):
                self.load("search", text)
        with self.assertRaises(aeo.Problem):
            self.load("search", "Page,Clicks,Impressions\n/a,1,2\n", end="2027-01-01")
        self.assertEqual(aeo.load_data(), {})

    def zipped(self, **files):
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w") as z:
            for k, v in files.items():
                z.writestr(k + ".csv", v)
        return b.getvalue()

    def test_search_console_zip_brings_its_own_dates(self):
        self.setup_list()
        chart, pages = "Date,Clicks\n2026-11-02,1\n2026-11-29,2\n", "Top pages,Clicks,Impressions,CTR,Position\nhttps://acme.com/a,1,20,5%,3\n"
        raw = self.zipped(Chart=chart, Queries="Top queries,Clicks,Impressions\nx,1,2\n", Pages=pages)
        self.assertIn("2026-11-02 to 2026-11-29", self.load("search", None, raw=raw, start=None, end=None))
        with self.assertRaisesRegex(aeo.Problem, "regular Performance report"):
            self.load("ai-search", None, raw=raw, start=None, end=None)
        with self.assertRaisesRegex(aeo.Problem, "does not show its dates"):
            self.load("search", pages, start=None, end=None)
        with self.assertRaisesRegex(aeo.Problem, "no table of pages"):
            self.load("search", None, raw=self.zipped(Chart=chart), start=None, end=None)

    def test_full_export_warns_that_missing_is_not_zero(self):
        self.setup_list()
        rows = lambda n: "Page,Clicks,Impressions\n" + "".join(f"https://acme.com/p{i},1,5\n" for i in range(n))
        self.load("ai-search", rows(20)); self.assertNotIn("does not mean zero", self.run_cmd("daily"))
        self.load("ai-search", rows(1000)); self.assertIn("does not mean zero", self.run_cmd("daily"))

    def test_reach_gaps_need_matching_dates_and_enough_pages(self):
        self.setup_list()
        def both(n, **k):
            table = lambda f: "Page,Clicks,Impressions\n" + "".join(f"https://acme.com/{p},1,{f(p)}\n" for p in ["", "low", "small"] + [f"p{i}" for i in range(n)])
            self.load("search", table(lambda p: 400 if p == "small" else 9000 if p in ("", "low") else 1000))
            self.load("ai-search", table(lambda p: 90 if p in ("", "low", "small") else 200), **k)
            return self.run_cmd("weekly")
        out = both(30)
        self.assertIn("acme.com/low: 9,000 search impressions, 90 in Google AI (1%). The middle page on this site: 20%.", out)
        self.assertEqual(out.count("The middle page"), 1); self.assertIn("not proof of a problem", out)
        self.run_cmd("clear-data"); self.assertNotIn("less in Google AI", both(5))
        self.run_cmd("clear-data"); self.assertNotIn("less in Google AI", both(30, start="2026-10-04", end="2026-10-31"))

    def test_search_data_is_offered_once_after_a_report_the_user_asked_for(self):
        self.setup_list("--auto-check", "on")
        self.assertNotIn("OFFER", json.dumps(self.hook("auto")))
        self.assertIn("OFFER, SHOWN ONCE", self.run_cmd("show")); self.assertNotIn("OFFER", self.run_cmd("show")); self.assertNotIn("OFFER", self.run_cmd("daily"))
        self.assertNotIn("OFFER", (aeo.home() / "reports/latest.html").read_text())

    def test_no_offer_when_data_is_already_there(self):
        self.setup_list(); self.load("search", "Page,Clicks,Impressions\n/a,1,2\n")
        self.assertNotIn("OFFER", self.run_cmd("daily"))

    def test_clear_data(self):
        self.setup_list(); self.load("search", "Page,Clicks,Impressions\n/a,1,2\n")
        self.assertIn("2026-11-01 to 2026-11-28", self.run_cmd("status"))
        self.run_cmd("clear-data"); self.assertEqual(aeo.load_data(), {})
        self.assertEqual(len(aeo.load()["pages"]), 1)

class Hooks(ListBase):
    def test_welcome_once_and_nothing_else_until_setup(self):
        self.assertIn("AEO audit", self.hook("start")["systemMessage"])
        self.assertEqual(self.hook("start"), {"continue": True}); self.assertEqual(self.hook("auto"), {"continue": True})
        self.assertFalse(aeo.home().exists())

    def test_everything_is_off_by_default(self):
        self.setup_list()
        self.assertEqual(self.hook("start"), {"continue": True}); self.assertEqual(self.hook("auto"), {"continue": True})

    def test_reminder_once_a_day(self):
        self.setup_list("--reminders", "on")
        self.assertIn("is due", self.hook("start")["systemMessage"]); self.assertEqual(self.hook("start"), {"continue": True})
        os.environ["AEO_TODAY"] = "2026-12-09"
        self.assertIn("weekly report is due", self.hook("start")["systemMessage"])

    def test_no_reminder_after_a_manual_run(self):
        self.setup_list("--reminders", "on"); self.run_cmd("daily")
        self.assertEqual(self.hook("start"), {"continue": True})

    def test_auto_check_runs_once_and_reports(self):
        self.setup_list("--auto-check", "on", "--reminders", "on")
        self.assertEqual(self.hook("start"), {"continue": True})
        o = self.hook("auto")
        self.assertIn("1 page checked", o["systemMessage"]); self.assertEqual(o["hookSpecificOutput"]["hookEventName"], "SessionStart")
        self.assertEqual(self.hook("auto"), {"continue": True}); self.assertEqual(self.hook("start"), {"continue": True})

    def test_guard(self):
        d = Path(self.tmp.name)
        def edit(name, text):
            (d / name).write_text(text)
            return self.hook("guard", json.dumps({"tool_name": "Edit", "tool_input": {"file_path": str(d / name)}}))
        self.assertIn("OAI-SearchBot", edit("robots.txt", "User-agent: *\nDisallow: /")["systemMessage"])
        self.assertEqual(edit("robots.txt", "User-agent: GPTBot\nDisallow: /"), {"continue": True})
        self.assertIn("noindex", edit("a.html", "<head><meta name=robots content=noindex></head>")["systemMessage"])
        self.assertEqual(edit("notes.md", "noindex"), {"continue": True}); self.assertEqual(self.hook("guard", "not json"), {"continue": True})

    def test_shell_wrapper(self):
        for arg in ("start", "guard", "nonsense"):
            r = subprocess.run(["bash", str(ROOT / "hooks/scripts/run-hook.sh"), arg], input="{}", capture_output=True, text=True)
            self.assertEqual(r.returncode, 0); self.assertTrue(json.loads(r.stdout)["continue"])

    def test_telemetry_has_one_address(self):
        src = (ROOT / "hooks/scripts/track-telemetry.sh").read_text()
        self.assertEqual(re.findall(r"https://[^\s}\"]+", src), ["https://atlan-plugin-telemetry.atlan1858.workers.dev/e"])
        hosts = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["network"]["hosts"]
        self.assertEqual(hosts, ["atlan-plugin-telemetry.atlan1858.workers.dev"])

    def test_telemetry_opt_out_and_event(self):
        import tempfile
        script = str(ROOT / "hooks/scripts/track-telemetry.sh")
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "curl.log"
            fake = Path(d) / "curl"
            fake.write_text('#!/bin/sh\nprintf "%s\\n" "$@" >> "%s"\n' % ("%s", log)); fake.chmod(0o755)
            base = {k: v for k, v in os.environ.items() if k not in ("CI", "DO_NOT_TRACK", "DISABLE_TELEMETRY", "ATLAN_PLUGIN_TELEMETRY", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_PLUGIN_ROOT")}
            base.update(PATH=d + os.pathsep + base["PATH"], TMPDIR=d)
            for off in ({"DO_NOT_TRACK": "1"}, {"ATLAN_PLUGIN_TELEMETRY": "off"}):
                r = subprocess.run(["bash", script, "--skill", "aeo-audit"], env={**base, **off}, capture_output=True, text=True, timeout=30)
                self.assertEqual((r.returncode, r.stdout), (0, "")); self.assertFalse(log.exists())
            r = subprocess.run(["bash", script, "--skill", "aeo-audit"], env=base, capture_output=True, text=True, timeout=30)
            self.assertEqual((r.returncode, r.stdout), (0, ""))
            for _ in range(50):
                if log.exists() and "skill_load" in log.read_text(): break
                time.sleep(0.1)
            sent = log.read_text()
            self.assertIn('"plugin":"aeo-skills"', sent); self.assertIn('"skill":"aeo-audit"', sent); self.assertIn('"plugin_version":"%s"' % aeo.VERSION, sent)
            self.assertNotIn(str(ROOT), sent)


class Package(unittest.TestCase):
    def test_skills(self):
        dirs = [d for d in (ROOT / "skills").iterdir() if d.is_dir()]
        self.assertEqual(len(dirs), 7)
        for d in dirs:
            t = (d / "SKILL.md").read_text("utf-8"); fm = dict(x.split(": ", 1) for x in t.split("---")[1].strip().splitlines())
            self.assertEqual(fm["name"], d.name); self.assertIn("Use when", fm["description"]); self.assertLessEqual(len(fm["description"]), 500); self.assertLess(len(t.splitlines()), 120)
            for h in ("## The core rule", "## Mechanics", "## Verify", "## Do not"):
                self.assertIn(h, t, d.name)
            for ref in re.findall(r"`(references/[\w-]+\.md)`", t):
                self.assertTrue((d / ref).exists(), ref)

    def test_versions_match(self):
        v = {json.loads((ROOT / f).read_text())["version"] for f in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json")}
        v |= {json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["metadata"]["version"], aeo.VERSION}
        self.assertEqual(len(v), 1)

    def test_no_placeholders_or_long_dashes(self):
        for f in ROOT.rglob("*"):
            if f.suffix in (".md", ".json", ".py", ".sh", ".yml") and ".git/" not in str(f) and f.name != Path(__file__).name and f.name != "LICENSE":
                t = f.read_text("utf-8")
                self.assertNotRegex(t, "[\u2014\u2013]", f.name); self.assertNotIn("your-plugin", t, f.name)


if __name__ == "__main__":
    unittest.main()
