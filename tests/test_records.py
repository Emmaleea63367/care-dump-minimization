"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_raw_ranges_and_historical_references(self):
        raw = {r["dump"]:r for r in self.stream("raw")}
        cases = {(r["case"],r["rev"]):r for r in self.stream("cases")}
        for observation in (*self.stream("objects"), *self.stream("classification")):
            source = raw[observation["dump"]]
            self.assertEqual((source["boot"], source["build"]), (observation["boot"], observation["build"]))
            spans = observation.get("mappings", observation.get("regions"))
            self.assertTrue(all(r["offset"]+r["length"] <= len(bytes.fromhex(source["hex"])) for r in spans))
        for delivery in self.stream("delivery"):
            self.assertIn((delivery["case"], delivery["revision"]), cases)
