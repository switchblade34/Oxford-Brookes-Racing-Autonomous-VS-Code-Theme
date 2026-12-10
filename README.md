# Oxford Brookes Racing Autonomous — VS Code Theme

<p align="center">
  <img src="https://raw.githubusercontent.com/switchblade34/Oxford-Brookes-Racing-Autonomous-VS-Code-Theme/main/images/obra_icon.png" alt="OBRA theme icon" width="128" height="128" />
</p>

Dark and Light themes for **Oxford Brookes Racing Autonomous (OBRA)**, the Formula Student UK driverless team. Colours come from the team's brand guidelines: Racing Pink, Neo Turquoise, Ash and Carbon Grey.

**[Install from the VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=switchblade34.oxford-brookes-racing-autonomous-theme)**

## Themes

| Theme | Description |
| :--- | :--- |
| **Oxford Brookes Racing Autonomous Dark** | True black (`#000000`) editor, side bars, panels and terminal, so it works well on OLED screens. |
| **Oxford Brookes Racing Autonomous Light** | White editor with soft grey surfaces and deeper brand colours that stay readable on light backgrounds. |

Switch themes with **Cmd+K Cmd+T** (macOS) or **Ctrl+K Ctrl+T** (Windows and Linux).

## Brand colours

| Colour | Hex | Used for |
| :--- | :---: | :--- |
| Racing Pink | `#CD214D` | Buttons, badges, active tab line, errors, debugging status bar, keywords |
| Neo Turquoise | `#00ADAF` | Focus rings, links, functions and classes, find matches, status accents |
| Ash | `#C0C0C0` | Cursor, selection, bracket level 3 (dark theme) |
| Carbon Grey | `#5B6066` | Comments, line numbers, muted UI text (light theme) |
| Glacier White | `#FFFFFF` | Editor background (light theme), bright text (dark theme) |

The syntax colours add a few shades in the same family (coral, ice blue, orchid and aqua-mint) so code stays easy to read. Syntax colours meet at least 4.5:1 contrast in both themes.

## What is covered

- **Languages:** highlighting is tuned and checked on Python, C and C++, MATLAB, shell, Dockerfile, CMake, HTML, CSS, JSON, YAML, XML (ROS launch files) and Markdown.
- **Editor extras:** six-colour bracket pair colorization, inlay hints, error and warning squiggles in separate colours, and diff views.
- **Workbench:** terminal (16 ANSI colours), source control, debugging, search, notifications and status bar.

> **CMake:** VS Code has no built-in CMake support. Install a CMake language extension (for example *CMake* or *CMake Tools*) to get syntax highlighting.

## Recommended settings

```jsonc
{
  "workbench.colorTheme": "Oxford Brookes Racing Autonomous Dark",
  "editor.bracketPairColorization.enabled": true,
  "editor.semanticHighlighting.enabled": true
}
```

The themes work with whatever font you already use. Comments are italic, and some fonts slant characters such as `|` in their italic style. To keep comments upright, add this to your settings:

```jsonc
"editor.tokenColorCustomizations": {
  "textMateRules": [{ "scope": "comment", "settings": { "fontStyle": "" } }]
}
```

## Install

- **Marketplace:** [install it from the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=switchblade34.oxford-brookes-racing-autonomous-theme), or search for *Oxford Brookes Racing Autonomous Theme* in the Extensions view.
- **From a file:** download the `.vsix` and run `code --install-extension oxford-brookes-racing-autonomous-theme-1.0.1.vsix`, or use **Extensions → … → Install from VSIX**.

## Development

The two theme files are generated from one palette, so edit `scripts/build_themes.py` rather than the JSON files.

```bash
python3 scripts/build_themes.py     # writes themes/*.json and prints a contrast report
python3 scripts/package_vsix.py     # builds the .vsix (no Node.js needed)
```

## Licence

Copyright (c) 2026 Mihir Gohad. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). See [LICENSE](LICENSE).

The Oxford Brookes Racing Autonomous name, logo and brand colours belong to the team.
