"""Tests that need no camera, Kafka or MongoDB. Frames are drawn, and the database is a stand-in."""
import json
import os
import sys
from unittest.mock import MagicMock, patch

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture
def processor():
    with patch("video_processor.processor.KafkaProducer"):
        from video_processor.processor import VideoProcessor
        yield VideoProcessor()


def scene(box_at=None):
    """A grey scene, with a white square in it if asked."""
    frame = np.full((240, 320, 3), 110, dtype=np.uint8)
    if box_at is not None:
        frame[80:160, box_at:box_at + 80] = 255
    return frame


def test_an_event_can_be_sent_as_json(processor):
    event = processor.process_frame(scene(), "entrance")
    assert json.loads(json.dumps(event))["zone"] == "entrance"


def test_something_moving_is_detected(processor):
    processor.process_frame(scene(20), "entrance")
    assert processor.process_frame(scene(180), "entrance")["event_type"] == "motion_detected"


def test_a_still_scene_is_not_motion(processor):
    processor.process_frame(scene(20), "entrance")
    assert processor.process_frame(scene(20), "entrance")["event_type"] != "motion_detected"


def test_a_covered_camera_is_an_anomaly(processor):
    black = np.zeros((240, 320, 3), dtype=np.uint8)
    assert processor.process_frame(black, "entrance")["metadata"]["is_anomaly"]
    assert not processor.process_frame(scene(), "entrance")["metadata"]["is_anomaly"]


def test_the_api_returns_stored_events():
    from bson import ObjectId
    from fastapi.testclient import TestClient
    import api.main as main

    stored = {"_id": ObjectId(), "event_type": "motion_detected", "zone": "lobby"}

    def find(query, fields=None):
        hidden = {k for k, keep in (fields or {}).items() if not keep}
        found = MagicMock()
        found.sort.return_value.limit.return_value = [{k: v for k, v in stored.items() if k not in hidden}]
        return found

    with patch.object(main, "collection", MagicMock(find=find)):
        reply = TestClient(main.app, raise_server_exceptions=False).get("/api/events")
    assert reply.status_code == 200
    assert reply.json() == [{"event_type": "motion_detected", "zone": "lobby"}]
