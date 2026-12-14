# Hybrid JSON-driven Vocabulary AI refactor

## What this refactor changes
- Keeps the existing Flutter features and native/device integrations in Dart.
- Loads application configuration from `assets/config/app_config.json`.
- Attempts to fetch `/app/config` from the Python backend at startup; remote values deep-merge over the bundled defaults.
- Uses JSON to drive navigation labels, icon identifiers, page ordering, theme colors, API base URL, feature flags and AI/sync configuration.
- Keeps existing vocabulary records and assessment data in their existing JSON/API/local persistence paths.
- Preserves the existing Firebase, voice, TTS, ML, Studio, notes, assessment, reporting and AI feature implementations.

## Important meaning of "100% dynamic JSON"
A Flutter application cannot be literally 100% JSON: JSON is data, not executable Dart. Native UI rendering, speech recognition, camera, notifications, PDF generation, authentication and ML execution require compiled Dart/plugin code. This refactor makes the configurable parts JSON-driven while retaining Dart as the runtime. Adding a brand-new executable feature still requires Dart code and a new app build.

## Configuration files
- `assets/config/app_config.json`: canonical config document.
- `theme.json`: theme tokens.
- `navigation.json`: page keys, labels and icon names. The `key` must map to a Dart page implementation.
- `features.json`: feature enablement metadata.
- `api.json`: backend URL and endpoint paths.
- `ai.json`: AI provider settings.
- `assessment.json`: assessment settings.
- `sync.json`: backend/cache policy.

The canonical `app_config.json` is what the current runtime loads. The split JSON files are editable source-of-truth companions; if you change them, mirror the changes into `app_config.json` or regenerate it.

## Backend
The Flutter client requests `GET {base_url}/app/config`. A FastAPI router is provided in `backend/app_config_api.py`. Mount it in your existing FastAPI application:
```python
from app_config_api import router as app_config_router
app.include_router(app_config_router)
```
The backend endpoint returns the same JSON schema as `assets/config/app_config.json`. Remote config is merged over the bundled defaults. If the endpoint is unavailable, the app continues with bundled configuration.

Set the backend URL using the `api.base_url` value in `assets/config/app_config.json`, or override vocabulary URL using the existing `--dart-define=VOCAB_URL=...` setting. For a physical Android device, use your computer's LAN IP, not `localhost`. Android emulator commonly uses `10.0.2.2`.

## Navigation
The `navigation` array is ordered. Supported page keys currently implemented:
`dashboard`, `test`, `voice`, `notes`, `ml_training`, `studio`, `scores`, `ai_coach`, `gemini_chat`.
Changing order/labels/icons is JSON-only. A new page key needs a Dart page implementation and mapping in `pageByKey`.

## Build
1. Run `flutter pub get`.
2. Add/mount the FastAPI router and run the backend.
3. Update `assets/config/app_config.json` with the reachable backend base URL.
4. Run `flutter run` on the desired target.

## Verification status
This environment did not have Flutter/Dart SDK execution available, so `flutter analyze`, Android build, and Chrome build have not been run. Treat this as a source-level refactor pending local build verification. Review `pubspec.yaml` dependency compatibility against your installed Flutter SDK before release.
