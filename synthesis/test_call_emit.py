"""Onboarding and intro calls reach the post-call form. Run: python synthesis/test_call_emit.py"""
import os
import sys
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nurture_emit as ne
from utils import detect_meeting_type

CONFIG = SimpleNamespace(call_ingest_url="https://form.test/", call_ingest_secret="s")
CALL = dict(source_meeting_id="m1", meeting_type="onboarding", meeting_datetime="2026-12-30T18:00:00+00:00", outcome="COMPLETED",
            recording_owner="rep@trovatrip.com", synthesis={"summary": "x"}, contacts=[{"email": "a@b.co"}], transcript="hello")


def sent(config=CONFIG, status=200, **changes):
    with mock.patch.object(ne.requests, "post", return_value=SimpleNamespace(status_code=status)) as post, mock.patch.object(ne.time, "sleep"):
        ne.emit_call_for_logging(config, **{**CALL, **changes})
    return post.call_args_list


assert detect_meeting_type("TrovaTrip Onboarding: Host and Rep") == ("onboarding", "parsed")
assert detect_meeting_type("TrovaTrip Intro Call: Host and Rep") == ("intro", "parsed")
assert len(sent()) == 1 and sent()[0].args[0] == "https://form.test/api/calls" and b"hello" in sent()[0].kwargs["data"]
assert len(sent(meeting_type="intro")) == 1
assert not sent(meeting_type="planning") and not sent(outcome="NO_SHOW") and not sent(config=SimpleNamespace())
assert len(sent(status=500)) == 3
print("ok")
