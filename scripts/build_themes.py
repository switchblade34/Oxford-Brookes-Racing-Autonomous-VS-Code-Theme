#!/usr/bin/env python3
"""
Single source of truth for both OBRA themes.

  python3 scripts/build_themes.py     # writes themes/*.json and prints a contrast report

Design: only keys that matter are defined. Everything else falls back to VS Code's own
defaults (derived from the base theme type). Keys are listed only when the default would be
off-brand (blue accents, orange/purple symbol icons, ...) or when we want a specific look.
Dark editor/window background is pure #000000 (OLED) - do not change.
"""
import json

# --------------------------------------------------------------------------- palettes
BRAND = dict(pink="#CD214D", ash="#C0C0C0", turquoise="#00ADAF", white="#FFFFFF", carbon="#5B6066")

DARK = dict(
    type="dark", name="Oxford Brookes Racing Autonomous Dark",
    # surfaces
    bg="#000000", side="#000000", chrome="#000000", tab_off="#000000", widget="#0E1012",
    raised="#1C2025", hover="#14171A", border="#22272E", subtle="#1E2227",
    # text
    fg="#E6E9EC", fg_side="#CBD0D6", muted="#98A1AB", dim="#7D8794", pun="#9AA4AF",
    # brand roles (T = text-safe on bg, S = solid fill that carries on_* text)
    turq="#00CCD0", turq_s="#00ADAF", on_turq="#000000",
    pink="#EE5C85", pink_s="#CD214D", on_pink="#FFFFFF",
    ash="#C0C0C0", cursor="#C0C0C0", sel="#C0C0C033", sel_off="#C0C0C014",
    # harmonised extras
    coral="#F5A27A", coral_s="#9C4A22", aqua="#52D6A2", sky="#6CBCF0", orchid="#CF8EE6", sand="#F2C99A",
    # syntax-only
    s_comment="#7D8794", s_string="#F5A27A", s_const="#6CBCF0", s_kw="#EA5A94", s_ent="#2CD3D5",
    s_store="#CF8EE6", s_var="#E3E6EA", s_sup="#52D6A2", s_inv="#FF6B81", s_mark="#F2C99A",
    ansi=dict(Black="#555C64", Red="#F25B78", Green="#52D6A2", Yellow="#F2C27A", Blue="#5AAEF0",
              Magenta="#CF8EE6", Cyan="#38E6E9", White="#C0C0C0",
              BrightBlack="#7D8794", BrightRed="#FF7D94", BrightGreen="#86E8BF", BrightYellow="#F8D9A8",
              BrightBlue="#8CC8F7", BrightMagenta="#E0AEF0", BrightCyan="#7DE5E6", BrightWhite="#FFFFFF"),
)

LIGHT = dict(
    type="light", name="Oxford Brookes Racing Autonomous Light",
    bg="#FFFFFF", side="#F5F7F9", chrome="#ECEEF1", tab_off="#E4E7EB", widget="#FFFFFF",
    raised="#DBE1E8", hover="#EBF0F4", border="#D0D6DC", subtle="#E4E8EC",
    fg="#181B1E", fg_side="#383E46", muted="#5B6066", dim="#626A73", pun="#4A525A",
    turq="#007B7D", turq_s="#007B7D", on_turq="#FFFFFF",
    pink="#CD214D", pink_s="#CD214D", on_pink="#FFFFFF",
    ash="#5B6066", cursor="#000000", sel="#00000022", sel_off="#0000000F",
    coral="#B5521A", coral_s="#B5521A", aqua="#1E7B52", sky="#1768A8", orchid="#9033A8", sand="#8B5E34",
    s_comment="#5B6066", s_string="#B5521A", s_const="#1768A8", s_kw="#B5154F", s_ent="#007B7D",
    s_store="#9033A8", s_var="#1B1F23", s_sup="#1E7B52", s_inv="#D32F2F", s_mark="#8B5E34",
    ansi=dict(Black="#181B1E", Red="#CD214D", Green="#1E7B52", Yellow="#96600F", Blue="#1768A8",
              Magenta="#9033A8", Cyan="#007B7D", White="#626A73",
              BrightBlack="#5B6066", BrightRed="#D4244F", BrightGreen="#2A9468", BrightYellow="#AB6D12",
              BrightBlue="#2A7FC4", BrightMagenta="#AB46C4", BrightCyan="#00909A", BrightWhite="#383E46"),
)

# --------------------------------------------------------------------------- UI colours
def ui(P):
    a = lambda c, al: c + al  # alpha suffix helper
    c = {}

    def put(keys, val):
        for k in keys.split():
            c[k] = val

    # --- global: the keys that stop VS Code's default blue leaking everywhere
    put("foreground icon.foreground", P["fg"])
    put("descriptionForeground", P["muted"])
    put("errorForeground", P["pink"])
    put("focusBorder", P["turq_s"])
    put("selection.background", a(P["turq_s"], "66"))
    put("textLink.foreground textLink.activeForeground", P["turq"])
    put("textPreformat.foreground", P["aqua"])
    put("textCodeBlock.background", P["widget"])
    put("textBlockQuote.background", P["side"]); put("textBlockQuote.border", P["pink_s"])
    put("textSeparator.foreground widget.border", P["border"])
    put("widget.shadow", "#00000066" if P["type"] == "dark" else "#00000026")
    put("progressBar.background", P["pink_s"])
    put("sash.hoverBorder", P["turq_s"])
    put("toolbar.hoverBackground", P["hover"])

    # --- editor
    put("editor.background", P["bg"]); put("editor.foreground", P["fg"])
    put("editorLineNumber.foreground", P["dim"]); put("editorLineNumber.activeForeground", P["turq"])
    put("editorCursor.foreground", P["cursor"])
    put("editor.selectionBackground", P["sel"]); put("editor.inactiveSelectionBackground", P["sel_off"])
    put("editor.selectionHighlightBackground editor.wordHighlightBackground", a(P["ash"], "22"))
    put("editor.wordHighlightStrongBackground", a(P["ash"], "33"))
    put("editor.findMatchBackground", a(P["turq_s"], "66")); put("editor.findMatchBorder", P["turq_s"])
    put("editor.findMatchHighlightBackground", a(P["turq_s"], "33"))
    put("editor.findRangeHighlightBackground", a(P["turq_s"], "14"))
    put("editor.lineHighlightBackground", P["hover"] if P["type"] == "light" else "#0B0D0F")
    put("editorIndentGuide.background1", a(P["ash"], "22")); put("editorIndentGuide.activeBackground1", a(P["ash"], "55"))
    put("editorWhitespace.foreground editorRuler.foreground", a(P["ash"], "26"))
    put("editorBracketMatch.background", a(P["turq_s"], "33")); put("editorBracketMatch.border", P["turq_s"])
    c["editorBracketHighlight.foreground1"] = P["pink"]
    c["editorBracketHighlight.foreground2"] = P["turq"]
    c["editorBracketHighlight.foreground3"] = P["ash"]
    c["editorBracketHighlight.foreground4"] = P["sky"]
    c["editorBracketHighlight.foreground5"] = P["coral"]
    c["editorBracketHighlight.foreground6"] = P["orchid"]
    put("editorBracketHighlight.unexpectedBracket.foreground", P["pink"])
    put("editorGutter.addedBackground", P["aqua"]); put("editorGutter.modifiedBackground", P["coral"])
    put("editorGutter.deletedBackground", P["pink"])
    put("editorLink.activeForeground", P["turq"])
    put("editorCodeLens.foreground editorGhostText.foreground", P["dim"])
    put("editorInlayHint.foreground", P["dim"]); put("editorInlayHint.background", a(P["ash"], "14"))
    put("editorLightBulb.foreground", P["coral"])
    # problems: error pink / warning coral / info turquoise
    put("editorError.foreground editorOverviewRuler.errorForeground", P["pink"])
    put("editorWarning.foreground editorOverviewRuler.warningForeground", P["coral"])
    put("editorInfo.foreground editorOverviewRuler.infoForeground", P["turq"])
    put("editorHint.foreground", P["aqua"])
    put("editorOverviewRuler.findMatchForeground", a(P["turq_s"], "CC"))
    # widgets
    put("editorWidget.background editorHoverWidget.background editorSuggestWidget.background", P["widget"])
    put("editorWidget.border editorHoverWidget.border editorSuggestWidget.border", P["border"])
    put("editorWidget.foreground editorSuggestWidget.foreground", P["fg"])
    put("editorSuggestWidget.selectedBackground", P["raised"])
    put("editorSuggestWidget.highlightForeground editorSuggestWidget.focusHighlightForeground", P["turq"])
    put("peekView.border", P["turq_s"]); put("peekViewEditor.background", P["bg"])
    put("peekViewResult.background peekViewTitle.background", P["side"])
    put("peekViewResult.selectionBackground", P["raised"])
    put("peekViewEditor.matchHighlightBackground peekViewResult.matchHighlightBackground", a(P["turq_s"], "44"))
    put("diffEditor.insertedTextBackground diffEditor.insertedLineBackground", a(P["aqua"], "22"))
    put("diffEditor.removedTextBackground diffEditor.removedLineBackground", a(P["pink_s"], "26"))

    # --- tabs, groups, breadcrumbs
    put("tab.border", P["subtle"]); put("editorGroupHeader.tabsBackground", P["tab_off"])
    put("tab.activeBackground", P["bg"]); put("tab.activeForeground", P["fg"])
    put("tab.inactiveBackground tab.unfocusedInactiveBackground", P["tab_off"])
    put("tab.inactiveForeground tab.unfocusedInactiveForeground", P["dim"] if P["type"] == "dark" else P["muted"])
    put("tab.hoverBackground", P["hover"]); put("tab.activeBorderTop tab.selectedBorderTop tab.activeBorder", P["pink_s"])
    put("tab.selectedBackground", P["bg"]); put("tab.selectedForeground", P["fg"])
    put("tab.unfocusedActiveForeground", P["fg_side"])
    put("breadcrumb.foreground", P["dim"]); put("breadcrumb.focusForeground breadcrumb.activeSelectionForeground", P["fg"])
    put("breadcrumbPicker.background", P["widget"])

    # --- window chrome
    put("titleBar.activeBackground titleBar.inactiveBackground activityBar.background statusBar.background", P["chrome"])
    put("titleBar.activeForeground", P["fg"]); put("titleBar.inactiveForeground", P["dim"])
    put("activityBar.border", P["subtle"])
    # Panel lines: neutral grey (subtle) - the same as the original look
    put("sideBar.border panel.border editorGroup.border", P["subtle"])
    # Racing stripes: a thin pink line under the title bar and turquoise above the status bar frame the editor
    put("titleBar.border", P["pink_s"]); put("statusBar.border", P["turq_s"])
    put("activityBar.foreground", P["fg"]); put("activityBar.inactiveForeground", P["dim"])
    put("activityBar.activeBorder", P["pink_s"])
    put("activityBarBadge.background badge.background", P["pink_s"]); put("activityBarBadge.foreground badge.foreground", P["on_pink"])
    put("sideBar.background", P["side"]); put("panel.background", P["bg"] if P["type"] == "dark" else P["side"])
    put("sideBar.foreground", P["fg_side"]); put("sideBarTitle.foreground sideBarSectionHeader.foreground", P["fg"])
    put("sideBarSectionHeader.background", P["chrome"]); put("sideBarSectionHeader.border", P["subtle"])
    put("panelTitle.activeForeground", P["fg"]); put("panelTitle.inactiveForeground", P["dim"])
    put("panelTitle.activeBorder", P["pink_s"])
    put("statusBar.foreground", P["fg_side"]); put("statusBar.debuggingBackground", P["pink_s"])
    put("statusBar.debuggingForeground", P["on_pink"]); put("statusBar.noFolderBackground", P["chrome"])
    # Prominent items (e.g. Copilot "Quota reached"): idle matches neighbouring items (no pill), dimmed on hover/press.
    if P["type"] == "dark":   # unchanged from VS Code defaults
        put("statusBarItem.hoverBackground", P["raised"]); put("statusBarItem.activeBackground", "#FFFFFF2E")
        put("statusBarItem.prominentBackground", "#00000080"); put("statusBarItem.prominentHoverBackground", "#0000004D")
    else:
        put("statusBarItem.hoverBackground", P["raised"]); put("statusBarItem.activeBackground", "#C9D0D8")
        put("statusBarItem.prominentBackground", "#00000000"); put("statusBarItem.prominentHoverBackground", "#C9D0D8")
    put("statusBarItem.prominentForeground statusBarItem.prominentHoverForeground", P["fg_side"])
    put("statusBarItem.remoteBackground", P["turq_s"]); put("statusBarItem.remoteForeground", P["on_turq"])
    put("extensionBadge.remoteBackground", P["turq_s"]); put("extensionBadge.remoteForeground", P["on_turq"])
    put("statusBarItem.errorBackground", P["pink_s"]); put("statusBarItem.errorForeground", P["on_pink"])
    put("statusBarItem.warningBackground", P["coral_s"]); put("statusBarItem.warningForeground", "#FFFFFF")

    # --- lists / trees
    put("list.activeSelectionBackground", P["raised"]); put("list.activeSelectionForeground", P["fg"])
    put("list.inactiveSelectionBackground", P["hover"]); put("list.inactiveSelectionForeground", P["fg"])
    put("list.hoverBackground", P["hover"]); put("list.focusBackground", P["raised"])
    put("list.highlightForeground list.focusHighlightForeground", P["turq"])
    put("list.errorForeground", P["pink"]); put("list.warningForeground", P["coral"])
    put("tree.indentGuidesStroke", P["border"])

    # --- controls
    put("input.background", P["bg"]); put("input.foreground", P["fg"]); put("input.border", P["border"])
    put("input.placeholderForeground", P["dim"])
    put("inputOption.activeBorder", P["turq_s"]); put("inputOption.activeBackground", a(P["turq_s"], "33"))
    put("inputValidation.errorBorder", P["pink_s"]); put("inputValidation.warningBorder", P["coral"])
    put("inputValidation.infoBorder", P["turq_s"])
    put("dropdown.background dropdown.listBackground", P["widget"]); put("dropdown.border", P["border"])
    put("dropdown.foreground", P["fg"])
    put("button.background extensionButton.prominentBackground", P["pink_s"])
    put("button.foreground extensionButton.prominentForeground", P["on_pink"])
    put("button.hoverBackground extensionButton.prominentHoverBackground", "#E02958" if P["type"] == "dark" else "#B8143D")
    put("button.secondaryBackground", P["raised"]); put("button.secondaryForeground", P["fg"])
    put("button.secondaryHoverBackground", P["border"])
    put("checkbox.background", P["bg"]); put("checkbox.border", P["border"]); put("checkbox.foreground", P["fg"])
    put("menu.background", P["widget"]); put("menu.foreground", P["fg"])
    put("menu.selectionBackground", P["raised"]); put("menu.selectionForeground", P["fg"])
    put("menu.separatorBackground", P["border"]); put("menu.border", P["border"])
    put("quickInput.background", P["widget"]); put("quickInput.foreground", P["fg"])
    put("quickInputList.focusBackground", P["raised"]); put("pickerGroup.foreground", P["turq"])
    put("pickerGroup.border", P["border"])
    put("notifications.background notificationCenterHeader.background", P["widget"])
    put("notifications.foreground", P["fg"]); put("notifications.border notificationToast.border", P["border"])
    put("notificationsErrorIcon.foreground", P["pink"]); put("notificationsWarningIcon.foreground", P["coral"])
    put("notificationsInfoIcon.foreground", P["turq"])
    put("scrollbarSlider.background", "#5B60662A")
    put("scrollbarSlider.hoverBackground", "#5B60664D"); put("scrollbarSlider.activeBackground", a(P["turq_s"], "66"))
    put("minimapSlider.background", "#5B60661A"); put("minimapSlider.hoverBackground", "#5B60663D")
    put("minimapSlider.activeBackground", a(P["turq_s"], "44"))
    put("minimap.findMatchHighlight", a(P["turq_s"], "AA")); put("minimap.selectionHighlight", a(P["turq_s"], "66"))
    put("minimap.errorHighlight", a(P["pink"], "CC")); put("minimap.warningHighlight", a(P["coral"], "CC"))
    put("minimapGutter.addedBackground", P["aqua"]); put("minimapGutter.modifiedBackground", P["coral"])
    put("minimapGutter.deletedBackground", P["pink"])
    put("settings.headerForeground", P["fg"]); put("settings.modifiedItemIndicator", P["turq_s"])

    # --- git decorations
    put("gitDecoration.addedResourceForeground", P["aqua"])
    put("gitDecoration.modifiedResourceForeground gitDecoration.stageModifiedResourceForeground", P["coral"])
    put("gitDecoration.deletedResourceForeground gitDecoration.stageDeletedResourceForeground", P["pink"])
    put("gitDecoration.untrackedResourceForeground", P["turq"]); put("gitDecoration.ignoredResourceForeground", P["dim"])
    put("gitDecoration.conflictingResourceForeground", P["orchid"])
    put("gitDecoration.renamedResourceForeground", P["sky"]); put("gitDecoration.submoduleResourceForeground", P["muted"])

    # --- debug / testing
    put("debugToolBar.background", P["widget"]); put("debugIcon.breakpointForeground debugIcon.stopForeground", P["pink_s"])
    put("debugIcon.startForeground debugIcon.continueForeground", P["aqua"]); put("debugIcon.pauseForeground", P["coral"])
    put("debugConsole.errorForeground", P["pink"]); put("debugConsole.warningForeground", P["coral"])
    put("debugConsole.infoForeground", P["turq"])
    put("testing.iconPassed", P["aqua"]); put("testing.iconFailed testing.iconErrored", P["pink"])
    put("testing.iconQueued", P["coral"]); put("testing.iconSkipped", P["dim"])

    # --- terminal
    put("terminal.background", P["bg"] if P["type"] == "dark" else P["side"]); put("terminal.foreground", P["fg"])
    put("terminalCursor.foreground", P["cursor"]); put("terminal.selectionBackground", P["sel"])
    put("terminal.border", P["subtle"]); put("terminal.tab.activeBorder", P["pink_s"])
    # shell-integration command dots (defaults are blue)
    put("terminalCommandDecoration.defaultBackground", P["dim"]); put("terminalCommandDecoration.successBackground", P["turq_s"])
    put("terminalCommandDecoration.errorBackground", P["pink_s"])
    put("terminal.findMatchBackground", a(P["turq_s"], "55")); put("terminal.findMatchHighlightBackground", a(P["turq_s"], "33"))
    for name, v in P["ansi"].items():
        c[f"terminal.ansi{name}"] = v

    # --- symbol icons (defaults are orange/purple/blue: remap to brand family)
    sym = {
        P["turq"]: "class interface struct enum typeParameter namespace module function method constructor",
        P["sky"]: "variable field property constant enumeratorMember",
        P["pink"]: "keyword",
        P["coral"]: "string",
        P["orchid"]: "snippet",
    }
    for col, names in sym.items():
        for n in names.split():
            c[f"symbolIcon.{n}Foreground"] = col
    return c

# --------------------------------------------------------------------------- syntax
def tokens(P):
    S = dict(comment=P["s_comment"], string=P["s_string"], const=P["s_const"], kw=P["s_kw"], ent=P["s_ent"],
             store=P["s_store"], var=P["s_var"], sup=P["s_sup"], inv=P["s_inv"], mark=P["s_mark"],
             pun=P["pun"], orchid=P["orchid"], pink=P["s_kw"], aqua=P["s_sup"], turq=P["s_ent"], sky=P["s_const"])
    rules = [
        ("Comment", "comment punctuation.definition.comment", "comment", "italic"),
        ("Comment doc keyword", "comment.block.documentation keyword storage.type.class.jsdoc", "comment", "italic bold"),
        ("String", "string punctuation.definition.string", "string", None),
        ("String interpolation", "punctuation.definition.template-expression punctuation.section.embedded meta.template.expression", "pink", None),
        ("Regex", "string.regexp", "aqua", None),
        ("Escape", "constant.character.escape constant.other.placeholder", "sky", None),
        ("Constant / number", "constant constant.numeric constant.language constant.character constant.other.caps", "const", None),
        ("Keyword", "keyword keyword.control keyword.other.using keyword.operator.new keyword.operator.delete keyword.operator.expression keyword.operator.logical.python keyword.operator.word storage.type.function.python storage.type.class.python storage.modifier", "kw", None),
        ("Operator", "keyword.operator keyword.operator.assignment keyword.operator.arithmetic keyword.operator.comparison punctuation.separator punctuation.terminator punctuation.accessor", "pun", None),
        ("Function", "entity.name.function meta.function-call entity.name.function.member support.function.any-method", "ent", None),
        ("Type / class", "entity.name.type entity.name.class entity.name.namespace entity.other.inherited-class entity.name.struct entity.name.enum", "ent", None),
        ("Storage type", "storage storage.type storage.type.built-in storage.type.primitive", "store", None),
        ("Variable", "variable variable.other variable.other.readwrite meta.definition.variable", "var", None),
        ("Parameter", "variable.parameter meta.function.parameters variable.parameter.function", "var", "italic"),
        ("self / this", "variable.language variable.parameter.function.language.special.self.python variable.language.special.self.python", "pink", "italic"),
        ("Property", "variable.other.property variable.other.object.property support.variable.property meta.object-literal.key", "var", None),
        ("Support function/class", "support support.function support.class support.type support.function.builtin support.type.primitive", "aqua", None),
        ("Support constant", "support.constant support.variable", "sky", None),
        ("Decorator / annotation", "entity.name.function.decorator meta.function.decorator support.type.decorator punctuation.definition.decorator meta.annotation", "orchid", None),
        ("Preprocessor", "meta.preprocessor keyword.control.directive punctuation.definition.directive entity.name.function.preprocessor", "orchid", None),
        ("Include path", "string.quoted.other.lt-gt.include string.quoted.double.include", "string", None),
        ("Macro", "entity.name.function.macro entity.name.function.preprocessor.cpp", "orchid", None),
        ("HTML/XML tag", "entity.name.tag punctuation.definition.tag", "pink", None),
        ("HTML attribute", "entity.other.attribute-name", "store", None),
        ("HTML entity", "constant.character.entity", "sky", None),
        ("CSS property", "support.type.property-name.css support.type.property-name.scss meta.property-name", "aqua", None),
        ("CSS class/id", "entity.other.attribute-name.class.css entity.other.attribute-name.id.css entity.name.tag.css", "turq", None),
        ("CSS value", "support.constant.property-value.css constant.numeric.css keyword.other.unit", "sky", None),
        ("JSON/YAML key", "support.type.property-name.json entity.name.tag.yaml meta.structure.dictionary.key.json", "turq", None),
        ("TOML/INI key", "support.type.property-name.toml entity.name.section.group-title.ini keyword.other.definition.ini", "turq", None),
        ("Markdown heading", "markup.heading entity.name.section.markdown punctuation.definition.heading.markdown", "pink", "bold"),
        ("Markdown bold", "markup.bold", "mark", "bold"),
        ("Markdown italic", "markup.italic", "mark", "italic"),
        ("Markdown link", "markup.underline.link string.other.link.title.markdown", "turq", "underline"),
        ("Markdown code", "markup.inline.raw markup.fenced_code.block.markdown markup.raw", "aqua", None),
        ("Markdown quote/list", "markup.quote punctuation.definition.list.begin.markdown beginning.punctuation.definition.list.markdown", "comment", None),
        ("Diff", "markup.inserted", "aqua", None),
        ("Diff removed", "markup.deleted", "pink", None),
        ("Diff changed", "markup.changed", "mark", None),
        ("MATLAB/Octave", "support.function.builtin.matlab constant.other.matlab", "aqua", None),
        ("Python builtins", "support.function.builtin.python support.type.python", "aqua", None),
        ("C/C++ namespace::", "entity.name.scope-resolution punctuation.separator.scope-resolution", "ent", None),
        ("Label / tag-like", "entity.name.label meta.label", "orchid", None),
        ("Invalid", "invalid invalid.illegal", "inv", "underline"),
        ("Deprecated", "invalid.deprecated", "comment", "strikethrough"),
    ]
    out = []
    for name, scopes, col, style in rules:
        st = {"foreground": S[col]}
        if style:
            st["fontStyle"] = style
        out.append({"name": f"OBRA {name}", "scope": scopes.split(), "settings": st})
    return out

def semantic(P):
    return {
        "enumMember": P["s_const"], "decorator": P["orchid"], "namespace": P["s_ent"],
        "selfParameter": {"foreground": P["s_kw"], "italic": True},
        "clsParameter": {"foreground": P["s_kw"], "italic": True},
        "*.defaultLibrary": P["s_sup"], "parameter": {"foreground": P["s_var"], "italic": True},
        "typeParameter": P["s_ent"],
    }

def build(P):
    return {"name": P["name"], "type": P["type"], "semanticHighlighting": True,
            "colors": ui(P), "tokenColors": tokens(P), "semanticTokenColors": semantic(P)}

# --------------------------------------------------------------------------- report
def lum(h):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = [f(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5)]
    return .2126 * r + .7152 * g + .0722 * b

def cr(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + .05) / (min(x, y) + .05)

def blend(fg, bg):
    if len(fg) == 9:
        al = int(fg[7:9], 16) / 255
        return "#%02X%02X%02X" % tuple(round(int(fg[i:i + 2], 16) * al + int(bg[i:i + 2], 16) * (1 - al)) for i in (1, 3, 5))
    return fg[:7]

PAIRS = [("editor.foreground", "editor.background"), ("editorLineNumber.foreground", "editor.background"),
         ("sideBar.foreground", "sideBar.background"), ("activityBar.inactiveForeground", "activityBar.background"),
         ("tab.inactiveForeground", "tab.inactiveBackground"), ("statusBar.foreground", "statusBar.background"),
         ("titleBar.inactiveForeground", "titleBar.inactiveBackground"), ("button.foreground", "button.background"),
         ("badge.foreground", "badge.background"), ("statusBarItem.remoteForeground", "statusBarItem.remoteBackground"),
         ("statusBarItem.warningForeground", "statusBarItem.warningBackground"),
         ("input.placeholderForeground", "input.background"), ("list.activeSelectionForeground", "list.activeSelectionBackground"),
         ("editorError.foreground", "editor.background"), ("editorWarning.foreground", "editor.background"),
         ("editorInfo.foreground", "editor.background"), ("textLink.foreground", "editor.background"),
         ("gitDecoration.ignoredResourceForeground", "sideBar.background"), ("gitDecoration.deletedResourceForeground", "sideBar.background"),
         ("gitDecoration.untrackedResourceForeground", "sideBar.background"), ("gitDecoration.modifiedResourceForeground", "sideBar.background"),
         ("breadcrumb.foreground", "editor.background")]

def report(t):
    c = t["colors"]; bg = c["editor.background"]; low = []
    for tk in t["tokenColors"]:
        r = cr(tk["settings"]["foreground"], bg)
        if r < 4.5: low.append(f"  syntax {tk['name']} {tk['settings']['foreground']} {r:.2f}")
    for a, b in PAIRS:
        bb = blend(c[b], bg); r = cr(blend(c[a], bb), bb)
        if r < 4.5: low.append(f"  ui {a} on {b} {r:.2f}")
    for k, v in c.items():
        if k.startswith("terminal.ansi") and "Black" not in k:
            r = cr(v, c["terminal.background"])
            if r < 3.5: low.append(f"  ansi {k} {v} {r:.2f}")
    print(f"{t['name']}: {len(c)} UI keys, {len(t['tokenColors'])} token rules, bg {bg}")
    print("\n".join(low) if low else "  all checked pairs >= 4.5:1 (ANSI >= 3.5:1)")

if __name__ == "__main__":
    for P, path in ((DARK, "themes/obra-dark-color-theme.json"), (LIGHT, "themes/obra-light-color-theme.json")):
        t = build(P)
        with open(path, "w") as f:
            json.dump(t, f, indent=2); f.write("\n")
        report(t)
    d = json.load(open("themes/obra-dark-color-theme.json"))["colors"]
    l = json.load(open("themes/obra-light-color-theme.json"))["colors"]
    assert d.keys() == l.keys(), "dark/light key mismatch"
    assert d["editor.background"] == "#000000" and d["sideBar.background"] != "", "dark bg must stay #000000"
    print("parity OK:", len(d), "keys in both")
