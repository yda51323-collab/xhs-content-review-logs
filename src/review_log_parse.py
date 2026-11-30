# -*- coding: utf-8 -*-
"""小红书内容审核队列日志解析与指标回算。"""
import re
import sys
from collections import Counter

APP = "xiaohongshu"
QUEUE = "xhs-content-review"
LINE = re.compile(r"^\S+ \S+ \w+\s+\[(?P<svc>[^,\]]+),trace=(?P<trace>[0-9a-f]+)\] (?P<rest>.*)$")
KV = re.compile(r"(\w+)=([^\s]+)")


class XhsReviewLogParser(object):
    def __init__(self, path):
        self.path = path
        self.records = []

    def load(self):
        with open(self.path, encoding="utf-8") as f:
            for ln in f:
                m = LINE.match(ln.strip())
                if not m:
                    continue
                d = dict(KV.findall(m.group("rest")))
                d["trace"] = m.group("trace")
                if d.get("verdict") == "DEFER":
                    continue
                self.records.append(d)
        return self.records

    def verdict_dist(self):
        return Counter(r.get("verdict") for r in self.records)

    def reason_top(self, n=5):
        return Counter(r.get("reason") for r in self.records).most_common(n)


if __name__ == "__main__":
    p = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else "logs/content-review-2026-11-28.log"
    pa = XhsReviewLogParser(p)
    pa.load()
    print("%s queue=%s 有效报文 %d 条" % (APP, QUEUE, len(pa.records)))
    for k, v in pa.verdict_dist().items():
        print("  %-8s %d" % (k, v))
    for k, v in pa.reason_top():
        print("  原因 %-20s %d" % (k, v))
