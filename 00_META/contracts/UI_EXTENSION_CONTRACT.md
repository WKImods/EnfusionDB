# EnfusionDB UI Extension Contract v1

The Classic and Concept themes are presentation modes over one application state.
Modules register panels; they do not fork or duplicate the shell.

## Module manifest

Each module exposes:

```json
{
  "id": "dependency-resolver",
  "title": {"en": "Dependency Resolver", "de": "Abhängigkeitsauflösung"},
  "version": "1.0",
  "route": "/tools/dependency-resolver",
  "icon": "graph",
  "required_api": ["dependencies", "get_object"],
  "capabilities": ["read", "export"],
  "offline": true
}
```

## Shell-owned state

- active theme: `classic-dark`, `concept-dark`, or `light-minimal`
- language
- current object and navigation history
- favorites, bookmarks and notes
- global filters
- module route

Theme changes must preserve all state and must not repeat database queries solely
because presentation changed.

## Panel layout

- left: navigation, categories, tools and project status
- center: active object/tool with tabbed detail
- right: preview, tags, modding metadata and contextual actions

Modules may provide center content and contextual right-panel cards. They may not
replace global navigation or directly open network connections.

## Security and offline requirements

- bind server to `127.0.0.1`
- no remote fonts, scripts, telemetry, CDNs or online APIs
- escape all database and user-provided text
- generated files require an explicit export action
- module failures remain isolated and appear as structured errors

## Acceptance

A module is accepted when it loads in all three themes, survives runtime theme and
language changes without losing state, uses only contract APIs, and performs no
network request.

