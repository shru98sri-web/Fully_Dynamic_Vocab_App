# Refactor report

Input archive: admin_vocab_11-main.zip
Flutter entry module: lib/main.dart (11,769 lines in this archive)

Changes:
1. Added backend-first runtime JSON config loading with bundled asset fallback.
2. Added deep merge of backend config over bundled config.
3. Made application title, theme color tokens and backend base URL configurable.
4. Made navigation labels, icon identifiers, page ordering and page selection JSON-driven for existing implemented page keys.
5. Added JSON config documents for theme, navigation, features, API, AI, assessment and sync.
6. Added a FastAPI `/app/config` router example.
7. Preserved existing Dart feature implementations and project files.

Not literal 100% JSON:
Dart remains necessary for executable behavior and native plugin integration. New feature behavior cannot be introduced by JSON alone.
