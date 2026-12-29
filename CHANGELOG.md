# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-04-01

### Added
- Initial release
- Real-time video processing and event detection
- Face and body detection using OpenCV
- Motion detection and analysis
- Real-time dashboard with live camera feed
- Event statistics and analytics
- Alert system for high-confidence events
- RESTful API for data access
- MongoDB integration for event storage
- Kafka for event streaming
- Comprehensive documentation
- Development guidelines
- CI/CD pipeline with GitHub Actions

### Changed
- None (initial release)

### Deprecated
- None (initial release)

### Removed
- None (initial release)

### Fixed
- None (initial release)

### Security
- None (initial release)

## [Unreleased]

### Fixed
- Video events could not be sent to Kafka, because one value was not valid JSON
- Motion was never detected, because the threshold was above the highest possible score
- `/api/events` crashed as soon as one event was stored
- `requirements.txt` and `docker-compose.yml` were missing, because `.gitignore` blocked them

### Added
- Tests that need no camera, Kafka or MongoDB

### Removed
- Automatic publishing to PyPI
