# Surveillance Video Event Detection

**An early project that watches video, notes faces, bodies, motion and covered cameras, and stores each event for a dashboard.**

It uses OpenCV's older ready-made detectors, not a trained model of mine. Use it only on video you have the right to record. It uses no footage, procedures or data from any employer.

## How it works

1. **Video processor:** checks every 30th frame for faces, bodies, motion and unusual lighting
2. **Kafka:** passes each event along
3. **Event processor:** saves events in MongoDB
4. **API and dashboard:** show what was saved

## What the tests caught

The project looked finished, but its main path had never been tested. Three tests failed on the original code:

- **No video event could be sent.** One value was a type that JSON cannot store, so the first frame crashed.
- **Motion was never detected.** The alarm level was 1,000, and the highest possible score is 255. It is like a smoke alarm set to go off at a temperature the room cannot reach.
- **The events page of the API crashed** as soon as one event was stored.

All three are fixed. The setup files were also missing, because `.gitignore` blocked every `.txt` and `.yml` file.

## Run it

Needs Python 3.11 or later, and Docker for Kafka and MongoDB.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
```

Then, each in its own terminal:

```bash
python event_processor/processor.py                            # saves events
python data_generator/generator.py                             # sends random events, no camera needed
uvicorn api.main:app --reload                                  # API, with docs at localhost:8000/docs
streamlit run dashboard/app.py                                 # dashboard
```

To use real video instead of random events:

```bash
python scripts/process_video.py path/to/video.mp4 entrance
python scripts/stream_camera.py --zone entrance
```

The API has `/api/events`, `/api/events/stats` and `/api/events/trends`.

## Test it

```bash
pytest
```

The tests need no camera, Kafka or MongoDB.

## Limitations

- The tests cover the video processor and one API page. The full chain with Kafka, MongoDB, a camera and the dashboards has not been run since these fixes.
- "Confidence" is only the number of faces and bodies divided by ten. It is not a probability, and a high-confidence alert needs nine or more people in view.
- Accuracy has never been measured. These detectors miss people who are side-on, far away or partly hidden, and may not work equally well for every skin tone.
- The lighting check compares each frame with a fixed level, so a camera that is dark every night raises an alert every night.
- The API has no login. Keep it on your own computer.

Built by Abdoul Kader Camara
