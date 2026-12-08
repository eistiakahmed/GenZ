# Flutter & Mobile Playbook

- **State & Architecture**: Clean separation (`presentation/` → `application/` Bloc or Riverpod → `domain/` → `data/` repositories). Use immutable state models.
- **Performance**: Prefer `const` constructors, `ListView.builder` for long lists, and `RepaintBoundary` around heavy animations to maintain 60/120fps.
- **Platform Craft**: Respect iOS/Android safe areas, keyboard avoidance, `>= 44x44` tap targets, and offline/retry states.
- **Verification**: `flutter analyze` and `flutter test`.
