#!/usr/bin/env python3
"""唯讀 Phase 3F.2 元件契約、CP06 盤點、相容性及回歸驗證。"""

import argparse
from collections import Counter
from copy import deepcopy
from pathlib import Path
import re
import subprocess
import sys

from validate_shared_tokens import (
    Invalid, OUTER_HOSTS, STYLE_PATHS, THEMES, contrast_ratio, dump, fields, load,
    fingerprint, parse_json, read_raws, require, resolve_semantic, validate_catalog, validate_sources, working_sources,
)

CP06 = "60f281e2b94f5b8d27f76ec39c3d204712b602ff"
SHARED = Path("design-system/shared-components")
RESEARCH = Path("research/phase-3f")
FAMILIES = (
    "primaryButton", "secondaryButton", "link", "card", "input", "tab",
    "badge", "tooltip", "dataTable", "chartContainer",
)
STATES = (
    "default", "hover", "active", "focusVisible", "selected", "disabled",
    "error", "errorFocusVisible", "positive", "warning", "negative", "information",
)
COMPOSITES = ("selected+focusVisible", "hover+selected", "active+selected", "error+focusVisible")
SLOT_TYPES = {
    "fg": "TEXT_COLOR", "bg": "OPAQUE_SURFACE_COLOR", "border": "BOUNDARY_COLOR",
    "marker": "SEMANTIC_MARK_COLOR", "focus": "FOCUS_COLOR", "hint": "TEXT_COLOR",
    "messageFg": "ERROR_TEXT_COLOR", "messageBg": "OPAQUE_SURFACE_COLOR",
    "grid": "DECORATIVE_LINE_COLOR", "separator": "DECORATIVE_LINE_COLOR",
}
HINT = "color.text.secondary"
TOOLTIP = {"fg": "color.tooltip.text", "bg": "color.tooltip.surface", "border": "color.tooltip.border"}
SCENE = {"color.scene.text", "color.scene.safe"}
MESSAGE_HOST = "color.surface.primary"
OPAQUE = re.compile(r"#[0-9A-Fa-f]{6}")
COMPOSITE_FAMILIES = {
    "selected+focusVisible": ("tab", "dataTable"), "hover+selected": ("tab", "dataTable"),
    "active+selected": ("tab",), "error+focusVisible": ("input",),
}

FAMILY_PROFILES = dict(zip(FAMILIES, (
    "filledControl", "borderedControl", "link", "group", "input", "borderedControl",
    "group", "tooltip", "table", "chart",
)))
FAMILY_STATES = {
    "primaryButton": "default hover active focusVisible disabled",
    "secondaryButton": "default hover active focusVisible disabled",
    "link": "default hover active focusVisible",
    "card": "default",
    "input": "default hover active focusVisible disabled error errorFocusVisible",
    "tab": "default hover active focusVisible disabled selected",
    "badge": "default positive warning negative information",
    "tooltip": "default",
    "dataTable": "default hover selected focusVisible",
    "chartContainer": "default",
}
HINT_STATES = ("hover", "active", "focusVisible")
MIGRATION_STYLES = ("S01", "S02", "S03")


def git_baseline(root, relative):
    result = subprocess.run(
        ["git", "--no-replace-objects", "-C", str(root), "show", f"{CP06}:{relative}"],
        capture_output=True, check=False,
    )
    require(result.returncode == 0, "CP06_OBJECT_UNAVAILABLE", relative)
    return result.stdout


def migrated_source(style, baseline):
    raw = deepcopy(baseline)
    if style in MIGRATION_STYLES:
        components = raw["component"]
        for state in HINT_STATES:
            key = f"input.{state}"
            target = components[key]["componentRef"]
            slots = deepcopy(components[target])
            slots["hint"] = {"ref": HINT}
            components[key] = slots
        if style == "S01":
            error = {
                "classification": "PROPOSED", "fg": {"ref": "color.text.primary"}, "bg": {"ref": MESSAGE_HOST},
                **{slot: {"ref": "color.semantic.negative"} for slot in ("border", "marker", "messageFg")},
            }
            components["input.error"] = error
            components["input.errorFocusVisible"] = {**error, "focus": {"ref": "color.focus.indicator"}}
    return raw


def require_sources(raws, baselines, transition):
    for style, (relative, raw) in raws.items():
        baseline = baselines[style][1]
        expected = baseline if transition else migrated_source(style, baseline)
        require(fingerprint(raw) == fingerprint(expected), "CP06_SOURCE_DRIFT", f"{style}:{relative}")


def approved_pairings(style, baseline, transition):
    if transition or style not in MIGRATION_STYLES:
        return baseline
    surfaces = ("color.action.secondary.hover", "color.action.secondary.active", "color.action.secondary.fill")
    extra = {(theme, HINT, surface) for theme in THEMES for surface in surfaces}
    if style == "S01":
        extra |= {(theme, "color.semantic.negative", host)
                  for theme in THEMES for host in ("color.background.primary", MESSAGE_HOST)}
    return baseline | extra


def required_slots(family, state):
    slots = {"fg", "bg"}
    if family in {"secondaryButton", "input", "tab", "tooltip"} and state != "disabled":
        slots.add("border")
    if state in {"focusVisible", "errorFocusVisible"}:
        slots.add("focus")
    if state == "selected":
        slots.add("marker")
    if state in {"error", "errorFocusVisible"}:
        slots.update(("marker", "messageFg"))
    return slots



def by_family(binding, model):
    name, state = binding.split(".")
    return model["sourceFamilyNames"].get(name, name), state


def binding_name(family, state):
    return f"{'textLink' if family == 'link' else family}.{state}"


def pointer(*parts):
    return "/" + "/".join(part.replace("~", "~0").replace("/", "~1") for part in parts)


def expected_migrations():
    for state in ("error", "errorFocusVisible"):
        slots = ["fg", "bg", "border", "marker", "messageFg"]
        if state == "errorFocusVisible":
            slots.append("focus")
        yield {"style": "S01", "binding": f"input.{state}", "gap": "MISSING_STATE", "slots": slots}
    for style in ("S01", "S02", "S03"):
        for state in ("hover", "active", "focusVisible"):
            yield {"style": style, "binding": f"input.{state}",
                   "gap": "MISSING_HINT_BINDING", "slots": ["hint"]}


def validate_model(schema):
    model = schema["x-prism"]
    require(model["version"] == 1 and model["sourceSchemaVersion"] == 2 and
            model["themes"] == list(THEMES) and tuple(model["families"]) == FAMILIES and
            model["sourceFamilyNames"] == {"textLink": "link"} and model["slotTypes"] == SLOT_TYPES,
            "COMPONENT_SCHEMA", "x-prism")
    require(model["locales"] == ["en", "zh-Hant", "zh-Hant-HK", "zh-Hans", "ja", "ko"] and
            model["modes"] == ["slide16x9", "scrollingPresentation", "interactiveReport"],
            "APPLICABILITY_COVERAGE", "locales/modes")
    profiles = model["hostProfiles"]
    require(all(len(hosts) == len(set(hosts)) and hosts and set(hosts) <= set(OUTER_HOSTS)
                for hosts in profiles.values()) and set(model["sceneOnly"]) == SCENE,
            "HOST_PROFILE", "hostProfiles")
    require(profiles["link"] == ["color.surface.primary"] and
            all(hosts == list(OUTER_HOSTS) for key, hosts in profiles.items() if key != "link"),
            "HOST_PROFILE", "fixed CP06 hosts")
    require(model["contrastThresholds"] == {"text": 4.5, "largeText": 3, "meaningfulNonText": 3}
            and model["focus"] == {"role": "color.focus.indicator", "widthRole": "border.focus",
                                    "gap": "sameOpaqueHostOnBothSides"}, "CONTRAST_POLICY", "x-prism")
    require(model["precedence"] == {
        "interaction": ["disabled", "active", "hover", "default"], "persistent": ["error", "selected"],
        "focus": "overlayOnly", "disabled": "suppressInteractionKeepEssentialContent",
    }, "COMPOSITE_PRECEDENCE", "precedence")
    require(model["semantics"]["error"].get("aria-invalid") is True, "MISSING_ARIA_INVALID", "input.error")
    require(model["semantics"]["error"].get("aria-describedby") == "referencesVisibleErrorAndRetainsHint",
            "MISSING_ARIA_DESCRIBEDBY", "input.error")
    require(model["semantics"]["error"].get("errorText") == "visibleCorrectiveMessage",
            "MISSING_ERROR_MESSAGE", "input.error")
    require(model["semantics"]["selected"] == {"selectionState": "roleAppropriateProgrammaticState",
                                             "selectionCue": "visibleNonColorCue"},
            "SELECTION_SEMANTICS", "selected")
    require(model["semantics"]["disabled"] == {
        "activation": "blocked", "opacityOnly": False, "essentialText": "retainedReadable",
        "programmatic": "nativeDisabledOrAriaDisabledWithBlockedActivation",
    }, "DISABLED_SEMANTICS", "disabled")
    tooltip = model["tooltip"]
    require(tooltip["hosts"] == list(OUTER_HOSTS) == profiles["tooltip"], "TOOLTIP_HOST", "tooltip")
    require(tooltip["conditional"] is True and tooltip["opaque"] is True and
            tooltip["trigger"] == ["focus", "hover", "touchEquivalent"] and
            tooltip["dismissal"] == ["Escape", "leaveTriggerAndTooltip", "blur"] and
            tooltip["focus"] == "staysOnTrigger" and tooltip["essentialContent"] == "persistentEquivalent" and
            tooltip.get("persistence") == "whileFocusOrPointerOrTouchHolds" and
            tooltip.get("retrigger") == "explicitEntryAfterDismissal" and
            tooltip.get("description") == "triggerDescribesNonInteractiveTooltip",
            "TOOLTIP_BEHAVIOR", "tooltip")
    require(tuple(model["composites"]) == COMPOSITES, "COMPOSITE_PRECEDENCE", "composites")
    for name, rule in model["composites"].items():
        require(rule["families"] == list(COMPOSITE_FAMILIES[name]), "COMPOSITE_FAMILY", name)
        base, overlay = (("error", "focusVisible") if name.startswith("error") else
                         ("selected", next(state for state in name.split("+") if state != "selected")))
        require((rule["base"], rule["overlay"]) == (base, overlay), "COMPOSITE_PRECEDENCE", name)
        protected = ({"fg", "bg", "border", "marker", "messageFg", "messageBg", "hint"}
                     if base == "error" else {"fg", "bg", "marker", "border"})
        semantic = set(model["semantics"][base])
        require(set(rule["protect"]) == protected and set(rule["semantics"]) == semantic,
                "COMPOSITE_PROTECTION", name)
        cue = {"focusVisible": "independentFocusRing", "hover": "nonColorHoverCue", "active": "nonColorPressCue"}
        require(rule["cue"] == cue[overlay], "COMPOSITE_CUE", name)
    require("declaredMigrations" not in model, "MIGRATION_INVENTORY", "source mode owns the ledger")
    expected_names = set()
    for family, row in model["families"].items():
        require(row["hostProfile"] == FAMILY_PROFILES[family], "HOST_PROFILE", family)
        require(set(row["states"]) == set(FAMILY_STATES[family].split()), "STATE_NAME", family)
        for state, slots in row["states"].items():
            name = binding_name(family, state)
            expected_names.add(name)
            require(state in STATES and fields(slots, {"required", "optional", "conditional"}),
                    "STATE_NAME", name)
            require(not (slots["required"].keys() & slots["optional"].keys()
                         or slots["required"].keys() & slots["conditional"].keys()
                         or slots["optional"].keys() & slots["conditional"].keys()),
                    "COMPONENT_SCHEMA", name)
            flat = slots["required"] | slots["optional"] | slots["conditional"]
            require(set(flat) <= SLOT_TYPES.keys() and {"fg", "bg"} <= slots["required"].keys(),
                    "COMPONENT_SCHEMA", name)
            for slot, role in flat.items():
                require(isinstance(role, str) and role.startswith("color.") and role not in SCENE,
                        "SLOT_ROLE", f"{name}:{slot}")
            require(set(slots["required"]) == required_slots(family, state), "REQUIRED_STATE_SLOTS", name)
            if family == "input" and state in {"default", *HINT_STATES, "disabled", "error", "errorFocusVisible"}:
                require(slots["conditional"] == {"hint": HINT}, "CONDITIONAL_STATE_SLOTS", name)
            direct = {
                "type": "object", "additionalProperties": False,
                "required": ["classification", *slots["required"]],
                "properties": {"classification": {"const": "PROPOSED"}, **{
                    slot: {"type": "object", "additionalProperties": False, "required": ["ref"],
                           "properties": {"ref": {"const": role}}}
                    for slot, role in flat.items()
                }},
            }
            targets = model["aliases"].get(name)
            definition = direct if targets is None else {"oneOf": [direct, {
                "type": "object", "additionalProperties": False, "required": ["classification", "componentRef"],
                "properties": {"classification": {"const": "PROPOSED"}, "componentRef": {"enum": targets}},
            }]}
            require(schema["$defs"][name] == definition, "SCHEMA_MODEL_DRIFT", name)
    require(len(schema["required"]) == len(expected_names) - 1 and
            set(schema["required"]) == expected_names - {"tooltip.default"} and set(schema["$defs"]) == expected_names and
            schema["properties"] == {key: {"$ref": f"#/$defs/{key}"} for key in expected_names} and
            schema["type"] == "object" and schema["additionalProperties"] is False and
            set(model["aliases"]) <= expected_names and
            all(targets and len(targets) == len(set(targets)) and set(targets) <= expected_names
                for targets in model["aliases"].values()), "SCHEMA_MODEL_DRIFT", "component map")
    return model


def expand(binding, components, model, trail=()):
    require(binding not in trail, "ALIAS_CYCLE", " → ".join((*trail, binding)))
    require(binding in components, "ALIAS_TARGET_MISSING", binding)
    source = components[binding]
    require(isinstance(source, dict) and source.get("classification") == "PROPOSED",
            "COMPONENT_SHAPE", binding)
    if "componentRef" not in source:
        slots = {slot: value for slot, value in source.items() if slot != "classification"}
        require(slots and set(slots) <= SLOT_TYPES.keys(), "SLOT_NAME", binding)
        return slots, (*trail, binding)
    alias = source["componentRef"]
    require(fields(source, {"classification", "componentRef"}), "ALIAS_SLOT_OVERRIDE", binding)
    require(isinstance(alias, str), "ALIAS_TARGET_SHAPE", binding)
    require(not re.match(r"^S[0-9]{2}[:/\.]", alias), "CROSS_STYLE_ALIAS", f"{binding} → {alias}")
    require(re.fullmatch(r"[A-Za-z]+\.[A-Za-z]+", alias), "ALIAS_TARGET_SHAPE", alias)
    slots, chain = expand(alias, components, model, (*trail, binding))
    require(alias in model["aliases"].get(binding, ()), "ALIAS_SCOPE", f"{binding} → {alias}")
    return slots, chain


def resolve_slots(style, binding, slots, rules, raw, catalog):
    reference_roles = rules["required"] | rules["optional"] | rules["conditional"]
    resolved = {}
    for slot, value in slots.items():
        at = f"{style}:{binding}.{slot}"
        require(slot in reference_roles, "STATE_SLOT", at)
        require(fields(value, {"ref"}) and isinstance(value["ref"], str), "SLOT_REFERENCE", at)
        role = value["ref"]
        require(role not in SCENE, "SCENE_COMPONENT_HOST", at)
        require(role in raw["semantic"] and role in catalog and catalog[role]["type"] == "COLOR",
                "SLOT_SEMANTIC_TYPE", at)
        require(catalog[role]["classification"] != "STYLE_EXTENSION", "EXTENSION_SCOPE", at)
        require(role == reference_roles[slot], "SLOT_ROLE", at)
        resolved[slot] = {theme: resolve_semantic(role, raw, catalog, theme, at) for theme in THEMES}
        require(all(OPAQUE.fullmatch(item["value"]) for item in resolved[slot].values()),
                "OPAQUE_COLOR_REQUIRED", at)
    return resolved


def compose(model, family, name, bindings, *, focusable_disabled=False):
    states = name.split("+") if isinstance(name, str) else list(name)
    flags = set(states)
    family_states = model["families"].get(family, {}).get("states", {})
    pair = next(((combo, rule) for combo, rule in model["composites"].items()
                 if {rule["base"], rule["overlay"]} == flags), None)
    if pair:
        require(family in pair[1]["families"], "COMPOSITE_FAMILY", f"{family}:{pair[0]}")
    require(flags and len(flags) == len(states) and flags <= family_states.keys(),
            "UNSUPPORTED_STATE_COMBINATION", f"{family}:{'+'.join(states)}")
    interaction = {"default", "hover", "active", "focusVisible", "selected", "error", "disabled"}
    if not flags <= interaction:
        require(len(flags) == 1, "UNSUPPORTED_STATE_COMBINATION", f"{family}:{'+'.join(states)}")
        base_state = states[0]
    elif "disabled" in flags:
        require("focusVisible" not in flags or focusable_disabled,
                "DISABLED_FOCUS", family)
        base_state = next(state for state in ("error", "selected", "disabled") if state in flags)
    else:
        base_state = next((state for state in ("error", "selected", "active", "hover") if state in flags), "default")
        if base_state == "selected" and "active" in flags:
            require(family in COMPOSITE_FAMILIES["active+selected"], "COMPOSITE_FAMILY", family)
    base_key = binding_name(family, base_state)
    require(base_key in bindings, "COMPOSITE_BINDING_MISSING", base_key)
    base = bindings[base_key]
    result = base.copy()
    if "focusVisible" in flags:
        focus_key = binding_name(family, "focusVisible")
        require(focus_key in bindings, "COMPOSITE_BINDING_MISSING", focus_key)
        focus = bindings[focus_key].get("focus")
        require(focus == {"ref": "color.focus.indicator"}, "FOCUS_SLOT", family)
        result["focus"] = focus

    if pair:
        combo, rule = pair
        for slot in rule["importSlots"]:
            overlay = bindings.get(binding_name(family, rule["overlay"]), {})
            if slot in overlay:
                result[slot] = overlay[slot]
        check_preservation(combo, base, result, rule["protect"])
        require(rule["importSlots"] == (["focus"] if rule["overlay"] == "focusVisible" else []),
                "COMPOSITE_OVERLAY_SCOPE", combo)
    semantics = model["semantics"].get(base_state, {}).copy()
    if "disabled" in flags:
        semantics.update(model["semantics"]["disabled"])
    cues = []
    if base_state == "selected" and "disabled" not in flags:
        if "active" in flags:
            cues.append("nonColorPressCue")
        elif "hover" in flags:
            cues.append("nonColorHoverCue")
    if "focusVisible" in flags:
        cues.append("independentFocusRing")
    return {"slots": result, "semantics": semantics, "cues": cues}


def tooltip_visibility(event, *, dismissed, focused, pointer_inside, touch_open):
    """Reference visibility rule for a non-interactive tooltip."""
    require(event in {"escape", "triggerFocusEnter", "triggerPointerEnter", "touchOpen", "update"},
            "TOOLTIP_EVENT", event)
    if event == "escape":
        return False, True
    if event != "update":
        dismissed = False
    return not dismissed and (focused or pointer_inside or touch_open), dismissed


def check_preservation(name, source, result, protected):
    if name == "error+focusVisible":
        require(result.get("border") == source.get("border") and "border" in result,
                "ERROR_BORDER_LOST", name)
        require(result.get("messageFg") == source.get("messageFg") and "messageFg" in result,
                "ERROR_MESSAGE_LOST", name)
        code = "ERROR_FOCUS_ERASES_ERROR"
    else:
        code = "SELECTED_STATE_ERASED"
    require(all(result.get(slot) == source.get(slot) for slot in protected), code, name)


def declared_pairings(content):
    approved = set()
    for line in content.splitlines():
        if not line.startswith(("| light |", "| dark |")):
            continue
        theme, fg, bg, *rest = [field.strip().strip("`") for field in line.strip("|").split("|")]
        if rest[-1] == "PASS":
            approved.add((theme, "color." + fg, "color." + bg))
    return approved


def contrast_requirements(model, family, state, slots):
    profile = model["families"][family]["hostProfile"]
    hosts = model["hostProfiles"][profile]
    if state == "disabled":
        return
    surface = slots["bg"]["ref"]
    yield "text", slots["fg"]["ref"], surface, 4.5
    if profile == "filledControl":
        for host in hosts:
            yield "fillAgainstOuterHost", surface, host, 3
    if "border" in slots:
        edge = slots["border"]["ref"]
        yield "borderAgainstInnerSurface", edge, surface, 3
        for host in hosts:
            yield "borderAgainstOuterHost", edge, host, 3
    if "focus" in slots:
        for host in hosts:
            yield "focusAgainstBothSidesWithGap", slots["focus"]["ref"], host, 3
    message_host = slots.get("messageBg", {"ref": MESSAGE_HOST})["ref"]
    if "marker" in slots:
        marker_host = message_host if state.startswith("error") else surface
        yield "meaningfulMarker", slots["marker"]["ref"], marker_host, 3
    if "messageFg" in slots:
        yield "errorMessage", slots["messageFg"]["ref"], message_host, 4.5
    if "hint" in slots:
        yield "hint", slots["hint"]["ref"], surface, 4.5
    if profile == "input":
        yield "persistentExternalHint", HINT, MESSAGE_HOST, 4.5


def contrast_records(model, style, family, state, slots, raw, catalog, approved):
    records = []
    for usage, fg, bg, minimum in contrast_requirements(model, family, state, slots):
        for theme in THEMES:
            at = f"{style}:{family}.{state}:{theme}:{usage}:{fg}/{bg}"
            colors = [resolve_semantic(role, raw, catalog, theme, at)["value"] for role in (fg, bg)]
            require(all(OPAQUE.fullmatch(color) for color in colors), "OPAQUE_HOST_REQUIRED", at)
            ratio = contrast_ratio(*colors)
            require(ratio >= minimum, "STATIC_CONTRAST", at)
            listed = (theme, fg, bg) in approved
            require(listed, "UNAPPROVED_PAIRING", at)
            records.append({"use": usage, "theme": theme, "fg": fg, "bg": bg, "min": minimum,
                            "ratio": round(ratio, 6), "sourcePairDeclared": listed})
    return records


def analyze(style, path, raw, model, catalog, approved):
    require(raw["style"] == style and raw["schema_version"] == model["sourceSchemaVersion"],
            "SOURCE_SCHEMA", style)
    require(raw["themes"] == list(THEMES), "THEME_COVERAGE", style)
    components = raw["component"]
    require(isinstance(components, dict), "COMPONENT_SHAPE", style)
    for key in components:
        require(re.fullmatch(r"[A-Za-z]+\.[A-Za-z]+", key), "COMPONENT_NAME", key)
        family, state = by_family(key, model)
        require(family in FAMILIES and key == binding_name(family, state), "COMPONENT_FAMILY", key)
        require(state in model["families"][family]["states"], "STATE_NAME", key)
    for theme in THEMES:
        require("border.focus" in raw["semantic"], "FOCUS_WIDTH_ROLE", style)
        resolve_semantic("border.focus", raw, catalog, theme, f"{style}:border.focus.{theme}")
    tooltip_roles = set(TOOLTIP.values()) & raw["semantic"].keys()
    require(tooltip_roles == (set(TOOLTIP.values()) if "tooltip.default" in components else set()),
            "TOOLTIP_CAPABILITY", style)

    rows, gaps, expanded = {}, [], {}
    for family, family_rule in model["families"].items():
        for state, rules in family_rule["states"].items():
            key = binding_name(family, state)
            if key not in components:
                if family != "tooltip":
                    gaps.append({"style": style, "binding": key, "gap": "MISSING_STATE",
                                 "slots": list(rules["required"])})
                continue
            slots, trail = expand(key, components, model)
            if key == "tooltip.default":
                require(set(TOOLTIP) <= slots.keys(), "TOOLTIP_REQUIRED_SLOTS", style)
            missing = rules["required"].keys() - slots.keys()
            if missing:
                at = f"{style}:{key}:{','.join(sorted(missing))}"
                require(False, "MISSING_SELECTED_MARKER" if state == "selected" and "marker" in missing
                        else "REQUIRED_SLOT", at)
            if family == "input" and state in ("hover", "active", "focusVisible") and "hint" not in slots:
                gaps.append({"style": style, "binding": key, "gap": "MISSING_HINT_BINDING", "slots": ["hint"]})
            effective = resolve_slots(style, key, slots, rules, raw, catalog)
            profile = family_rule["hostProfile"]
            info = []
            for slot, reference in slots.items():
                semantic = reference["ref"]
                classification = next(label for bucket, label in (
                    ("required", "REQUIRED_FOR_COMPONENT" if slot in ("fg", "bg") else
                     "REQUIRED_WHEN_STATE_ACTIVE"),
                    ("conditional", "REQUIRED_WHEN_STATE_ACTIVE"), ("optional", "OPTIONAL_VISUAL"),
                ) if slot in rules[bucket])
                info.append({
                    "slot": slot, "semantic": semantic, "type": SLOT_TYPES[slot],
                    "classification": classification, "sourcePointer": pointer("component", trail[-1], slot),
                    "semanticPointer": pointer("semantic", semantic),
                    "resolved": {theme: {
                        "value": value["value"], "primitive": value["reference"],
                        "primitivePointer": pointer("primitive", value["reference"], "value"),
                    } for theme, value in effective[slot].items()},
                })
            rows[key] = {
                "style": style, "family": family, "state": state, "sourcePath": path,
                "sourcePointer": pointer("component", key), "originalBinding": components[key],
                "sourceClassification": components[key]["classification"], "aliasChain": list(trail[1:]),
                "expandedTarget": trail[-1], "expandedTargetPointer": pointer("component", trail[-1]),
                "hostProfile": profile, "outerHosts": model["hostProfiles"][profile],
                "componentSurface": slots["bg"]["ref"],
                "conditionalHostRules": (["messageSurfaceAndHintSurface"] if family == "input" else []) +
                                        (["sameOpaqueHostOnBothSides"] if "focus" in slots else []),
                "slots": info,
                "contrast": contrast_records(model, style, family, state, slots, raw, catalog, approved),
            }
            expanded[key] = slots

    composites = {}
    for name, rule in model["composites"].items():
        for family in rule["families"]:
            key = binding_name(family, name)
            if binding_name(family, rule["base"]) not in expanded:
                continue
            composed = compose(model, family, name, expanded)
            result = composed["slots"]
            if name == "error+focusVisible" and "input.errorFocusVisible" in expanded:
                native = expanded["input.errorFocusVisible"]
                check_preservation(name, expanded["input.error"], native, rule["protect"])
                require(native["focus"] == result["focus"], "FOCUS_SLOT", key)
            composites[key] = {
                "base": binding_name(family, rule["base"]), "overlay": binding_name(family, rule["overlay"]),
                "slots": result, "semantics": composed["semantics"],
                "cue": rule["cue"], "hostProfile": model["families"][family]["hostProfile"],
                "contrast": contrast_records(model, style, family, name, result, raw, catalog, approved),
            }
    return rows, composites, gaps


def snapshots(root, source_root, model, catalog, transition):
    inventory, matrix = {}, {}
    gaps = []
    baselines = read_raws({style: git_baseline(root, name) for style, name in STYLE_PATHS.items()})
    sources = read_raws(working_sources(source_root))
    require_sources(sources, baselines, transition)
    validate_catalog(catalog)
    validate_sources(sources, catalog, historical=False)
    for style, (name, raw) in sources.items():
        pairing_path = Path(name).with_name("COLOR_PAIRING.md")
        baseline_pairs = declared_pairings(git_baseline(root, pairing_path).decode("utf-8"))
        approved = declared_pairings((source_root / pairing_path).read_text(encoding="utf-8"))
        require(approved == approved_pairings(style, baseline_pairs, transition),
                "PAIRING_SCOPE", str(pairing_path))
        rows, composites, issues = analyze(style, name, raw, model, catalog, approved)
        gaps.extend(issues)
        counts = {"definitions": len(rows), "aliases": sum(bool(row["aliasChain"]) for row in rows.values()),
                  "expandedSlots": sum(len(row["slots"]) for row in rows.values())}
        counts["composites"] = len(composites)
        inventory[style] = {
            "counts": counts, "sourcePath": name, "componentPatterns": str(Path(name).with_name("COMPONENT_PATTERNS.md")),
            "colorPairing": str(Path(name).with_name("COLOR_PAIRING.md")),
            "bindings": rows, "composites": composites,
        }
        issues_by_binding = {issue["binding"]: issue for issue in issues}
        matrix[style] = {}
        for family, family_rule in model["families"].items():
            profile = family_rule["hostProfile"]
            states = {}
            for state in (*STATES, *COMPOSITES):
                key = binding_name(family, state)
                row = rows.get(key)
                issue = issues_by_binding.get(key)
                rule = family_rule["states"].get(state)
                combo = model["composites"].get(state, {})
                applicable = rule is not None or family in combo.get("families", ())
                conditional = family == "tooltip" and state == "default"
                if not applicable:
                    states[state] = {"sourceStatus": "UNSUPPORTED", "contractStatus": "UNSUPPORTED"}
                    continue
                source_status = "NATIVE_SUPPORTED" if row else "UNSUPPORTED"
                contract_status = "MIGRATION_REQUIRED" if issue or (family == "input" and
                                  state == "error+focusVisible" and "input.error" in issues_by_binding) else (
                                      "CONTRACT_PROPOSED" if combo else "NATIVE_SUPPORTED")
                effective = composites.get(key)
                base_rule = rule or family_rule["states"][combo["base"]]
                required = list(base_rule["required"]) + combo.get("importSlots", [])
                applicability = []
                if conditional:
                    applicability.append("completeTooltipCapabilityAndApprovedOpaqueHost")
                if family == "input":
                    applicability.append("externalHintOnApprovedSurfaceWhenApplicable")
                if family == "dataTable" and state != "default":
                    applicability.append("interactiveRowOrControl")
                if state == "disabled":
                    applicability.append("focusOnlyForFocusableAriaDisabledControl")
                states[state] = {
                    "sourceStatus": source_status, "contractStatus": contract_status,
                    "runtimeStatus": "RUNTIME_UNVERIFIED",
                    "required": required, "optional": list(base_rule["optional"]),
                    "conditional": list(base_rule["conditional"]),
                    "sourceSlots": [slot["slot"] for slot in row["slots"]] if row else [],
                    "composedSlots": list(effective["slots"]) if effective else [],
                    "nativeEquivalent": (rows["input.errorFocusVisible"]["sourcePointer"]
                                         if state == "error+focusVisible" and family == "input" and
                                         "input.errorFocusVisible" in rows else None),
                    "hostProfile": profile, "outerHosts": model["hostProfiles"][profile],
                    "trace": row["sourcePointer"] if row else None,
                    **({"applicability": applicability} if applicability else {}),
                    "migrationBindings": ([issue["binding"]] if issue else
                                          ["input.error", "input.errorFocusVisible"] if
                                          contract_status == "MIGRATION_REQUIRED" else []),
                }
            matrix[style][family] = {"sourcePath": name, "states": states}
    declared = list(expected_migrations()) if transition else []
    require(sorted(map(dump, gaps)) == sorted(map(dump, declared)), "MIGRATION_INVENTORY", "source gaps")
    totals = dict(sum((Counter(style["counts"]) for style in inventory.values()), Counter()))
    totals["resolvedThemeValues"] = totals["expandedSlots"] * len(THEMES)
    totals["contrastAssertions"] = sum(len(row["contrast"]) for style in inventory.values()
                                      for section in ("bindings", "composites") for row in style[section].values())
    header = {"baseline": CP06, "sourceMode": "CP06_TRANSITION" if transition else "CP07_MIGRATED",
              "themes": list(THEMES)}
    return (dict(header, counts=totals, migrations=declared, styles=inventory),
            dict(header, migrations=declared, styles=matrix))


def matrix_markdown(matrix):
    styles = matrix["styles"]
    lines = [
        "# 七風格相容性矩陣", "",
        "每格依序列來源、契約與執行時狀態。JSON 同時列出每格的必需／選用／條件槽、實際槽、指標及宿主。",
        "Tooltip 整組依能力啟用。Input 一般提示可在核准實底外置。靜態表格只在列或控制元件具操作時使用互動狀態。",
        "停用焦點只適用於仍可聚焦的自訂 aria-disabled 控件。矩陣的四種組合格只記靜態來源覆蓋。", "",
        "| 簡記 | 狀態 |", "|---|---|",
        "| N | NATIVE_SUPPORTED |", "| P | CONTRACT_PROPOSED |",
        "| M | MIGRATION_REQUIRED |", "| U | UNSUPPORTED |", "| R | RUNTIME_UNVERIFIED |", "",
    ]
    labels = {"NATIVE_SUPPORTED": "N", "CONTRACT_PROPOSED": "P", "MIGRATION_REQUIRED": "M",
              "UNSUPPORTED": "U", "RUNTIME_UNVERIFIED": "R"}
    for family in FAMILIES:
        lines += [f"## {family}", "", "| 狀態 | " + " | ".join(styles) + " |",
                  "|---|" + "---|" * len(styles)]
        for state in (*STATES, *COMPOSITES):
            entries = []
            for families in styles.values():
                entry = families[family]["states"][state]
                status = [entry[key] for key in ("sourceStatus", "contractStatus", "runtimeStatus") if key in entry]
                entries.append("/".join(labels[value] for value in status))
            if any(entry != "U/U" for entry in entries):
                lines.append(f"| `{state}` | " + " | ".join(entries) + " |")
        lines += ["", "其餘狀態為 U/U，完整狀態列及各槽的宿主見 JSON。", ""]
    lines += ["## 來源移轉格", "", "| 風格 | 來源綁定 | 缺口 | 槽 |", "|---|---|---|---|"]
    for issue in matrix["migrations"]:
        lines.append(f"| {issue['style']} | `{issue['binding']}` | {issue['gap']} | {', '.join(issue['slots'])} |")
    if not matrix["migrations"]:
        lines.append("| — | — | 無待處理來源移轉 | — |")
    lines += ["", "[逐格 JSON](COMPONENT_COMPATIBILITY.json) · [移轉計畫](MIGRATION_PLAN.md)", ""]
    return "\n".join(lines)


def inventory_markdown(inventory):
    lines = [
        f"# {inventory['sourceMode']} 元件綁定盤點", "",
        "逐筆從各風格 v2 JSON 重算。欄位 '語意＝明／暗' 對應展開後的槽。",
        "每節的 JSON 檔案加上表列指標可定位來源。原始定義分類均為 `PROPOSED`。",
        "每個槽標示 C（元件必需）、S（狀態或能力適用時必需）或 O（選用視覺）。",
        "機器版另記錄 primitive 指標、每槽契約分類、逐主題對比及複合結果。", "",
        "| 風格 | 定義 | 整組別名 | 展開槽 |", "|---|---:|---:|---:|",
    ]
    for style, data in inventory["styles"].items():
        counts = data["counts"]
        lines.append(f"| {style} | {counts['definitions']} | {counts['aliases']} | {counts['expandedSlots']} |")
    totals = inventory["counts"]
    lines += [f"| 合計 | {totals['definitions']} | {totals['aliases']} | {totals['expandedSlots']} |", ""]
    labels = {"REQUIRED_FOR_COMPONENT": "C", "REQUIRED_WHEN_STATE_ACTIVE": "S", "OPTIONAL_VISUAL": "O"}
    for style, data in inventory["styles"].items():
        lines += [f"## {style}", "", f"[來源 JSON](../../{data['sourcePath']}) · "
                  f"[狀態模式](../../{data['componentPatterns']}) · [配色](../../{data['colorPairing']})", "",
                  "| 家族與狀態 | 來源指標 | 別名展開 | 宿主規則 | 槽及明／暗值 |",
                  "|---|---|---|---|---|"]
        for row in data["bindings"].values():
            slots = "<br>".join(f"`{slot['slot']}` ({labels[slot['classification']]}) → `{slot['semantic']}`＝"
                                f"`{slot['resolved']['light']['value']}`／`{slot['resolved']['dark']['value']}`"
                                for slot in row["slots"])
            alias = " → ".join(row["aliasChain"]) or "直接"
            lines.append(f"| {row['family']}.{row['state']} | `{row['sourcePointer']}` | {alias} | "
                         f"`{row['hostProfile']}` | {slots} |")
        lines.append("")
    lines += ["[逐槽 JSON](COMPONENT_INVENTORY.json) · "
              "[宿主規格](../../design-system/shared-components/HOST_SURFACE_CONTRACT.md) · "
              "[槽位分類](../../design-system/shared-components/SLOT_TYPES.md)", ""]
    return "\n".join(lines)


def fixture_checks(path, root, schema, catalog):
    fixtures = load(path)
    tested = Counter()
    for case in fixtures:
        style = case.get("style", "S04")
        name = STYLE_PATHS[style]
        raw = parse_json(git_baseline(root, name), name)
        candidate = deepcopy(schema)
        try:
            for edit in case.get("edits", []):
                target = candidate["x-prism"] if edit["target"] == "model" else raw
                for key in edit["path"][:-1]:
                    target = target[key]
                key = edit["path"][-1]
                if "value" in edit:
                    target[key] = edit["value"]
                else:
                    del target[key]
            model = validate_model(candidate)
            rows, comps, gaps = analyze(style, name, raw, model, catalog,
                                        declared_pairings(git_baseline(root, Path(name).with_name("COLOR_PAIRING.md")).decode("utf-8")))
            if "composition" in case:
                component = comps[case["composition"]["binding"]]
                source = component["slots"]
                failed = {key: value for key, value in source.items() if key != case["composition"]["drop"]}
                family, combo = by_family(case["composition"]["binding"], model)
                require(family in model["composites"][combo]["families"], "FIXTURE_COMPOSITE", case["id"])
                check_preservation(combo, source, failed, model["composites"][combo]["protect"])
            if "check" in case:
                check = case["check"]
                require((len(rows), len(comps), len(gaps)) == tuple(check), "FIXTURE_ASSERTION", case["id"])
        except Invalid as exc:
            require(case.get("expect") == exc.code, "FIXTURE_WRONG_REASON", f"{case['id']}: {exc}")
            tested["negative"] += 1
        else:
            require("expect" not in case, "FIXTURE_DID_NOT_FAIL", case["id"])
            tested["positive"] += 1
        print(f"{case['id']}: {case.get('expect', 'PASS')}", file=sys.stderr)
    return tested


def final_regressions(root, schema, model):
    def rejects(label, code, operation):
        try:
            operation()
        except Invalid as exc:
            require(exc.code == code, "FIXTURE_WRONG_REASON", f"{label}: {exc}")
        else:
            raise Invalid("FIXTURE_DID_NOT_FAIL", label)
        print(f"{label}: {code}", file=sys.stderr)

    name = STYLE_PATHS["S01"]
    original = parse_json(git_baseline(root, name), name)
    baselines = {"S01": (name, original)}
    cp05 = subprocess.run(["git", "--no-replace-objects", "-C", str(root), "show",
                           f"prism-v0.5.0:{name}"], capture_output=True, check=True).stdout
    historical = {"S01": (name, parse_json(cp05, name))}
    rejects("cp05-in-cp06-transition", "CP06_SOURCE_DRIFT", lambda: require_sources(historical, baselines, True))
    rejects("cp05-in-final-contract", "CP06_SOURCE_DRIFT", lambda: require_sources(historical, baselines, False))
    for transition in (True, False):
        raw = deepcopy(original) if transition else migrated_source("S01", original)
        primitive = raw["semantic"]["color.text.primary"]["light"]["ref"]
        raw["primitive"][primitive]["value"] = "#192536"
        regenerated = parse_json(dump(raw), name)
        rejects(f"unauthorized-value-with-regenerated-record-{transition}", "CP06_SOURCE_DRIFT",
                lambda: require_sources({"S01": (name, regenerated)}, baselines, transition))
    for family in ("primaryButton", "link"):
        candidate = deepcopy(schema)
        candidate["x-prism"]["families"][family]["hostProfile"] = "group"
        rejects(f"host-profile-reassigned-{family}", "HOST_PROFILE", lambda: validate_model(candidate))
    candidate = deepcopy(schema)
    for family in ("input", "secondaryButton", "tab"):
        state = candidate["x-prism"]["families"][family]["states"]["hover"]
        state["optional"]["border"] = state["required"].pop("border")
        definition = candidate["$defs"][f"{family}.hover"]
        definition.get("oneOf", [definition])[0]["required"].remove("border")
    rejects("extra-missing-border-under-existing-gap", "REQUIRED_STATE_SLOTS", lambda: validate_model(candidate))
    for branch, field, value in ((1, "required", ["classification"]),
                                 (1, "additionalProperties", True), (0, "type", "array")):
        candidate = deepcopy(schema)
        candidate["$defs"]["input.hover"]["oneOf"][branch][field] = value
        rejects(f"schema-branch-{branch}-{field}", "SCHEMA_MODEL_DRIFT", lambda: validate_model(candidate))
    candidate = deepcopy(schema)
    candidate["required"].append("tooltip.default")
    rejects("schema-rejects-complete-optional-tooltip-omission", "SCHEMA_MODEL_DRIFT",
            lambda: validate_model(candidate))
    candidate = deepcopy(schema)
    candidate["x-prism"]["tooltip"]["persistence"] = "dismissOnBlurEvenWhenHovered"
    rejects("tooltip-incorrect-blur-dismissal", "TOOLTIP_BEHAVIOR", lambda: validate_model(candidate))

    focus = {"ref": "color.focus.indicator"}
    selected = {slot: {"ref": f"sentinel.selected.{slot}"} for slot in ("fg", "bg", "border", "marker")}
    error = {slot: {"ref": f"sentinel.error.{slot}"}
             for slot in ("fg", "bg", "border", "marker", "messageFg", "messageBg", "hint")}
    alternate = {slot: {"ref": f"sentinel.other.{slot}"} for slot in error}
    bindings = {"tab.selected": selected, "tab.focusVisible": {**alternate, "focus": focus},
                "tab.hover": alternate, "tab.active": alternate, "tab.disabled": alternate,
                "input.error": error, "input.focusVisible": {**alternate, "focus": focus},
                "input.hover": alternate, "input.active": alternate}
    for flags in ("focusVisible+selected", "selected+focusVisible", "hover+focusVisible+active+selected"):
        cues = (["nonColorPressCue"] if "active" in flags else []) + ["independentFocusRing"]
        require(compose(model, "tab", flags, bindings) ==
                {"slots": {**selected, "focus": focus}, "semantics": model["semantics"]["selected"], "cues": cues},
                "FIXTURE_ASSERTION", flags)
    for flags in ("error+hover", "active+error", "focusVisible+hover+error+active"):
        expected = {**error, **({"focus": focus} if "focusVisible" in flags else {})}
        require(compose(model, "input", flags, bindings) ==
                {"slots": expected, "semantics": model["semantics"]["error"],
                 "cues": ["independentFocusRing"] if "focusVisible" in flags else []},
                "FIXTURE_ASSERTION", flags)
    rejects("native-disabled-focus", "DISABLED_FOCUS", lambda: compose(model, "tab", "disabled+focusVisible", bindings))
    require(compose(model, "tab", "focusVisible+disabled+selected+active", bindings, focusable_disabled=True) ==
            {"slots": {**selected, "focus": focus},
             "semantics": {**model["semantics"]["selected"], **model["semantics"]["disabled"]},
             "cues": ["independentFocusRing"]},
            "FIXTURE_ASSERTION", "focusable aria-disabled")
    rejects("unsupported-combination", "UNSUPPORTED_STATE_COMBINATION",
            lambda: compose(model, "input", "error+selected", bindings))
    require(tooltip_visibility("update", dismissed=False, focused=False, pointer_inside=True,
                               touch_open=False) == (True, False), "FIXTURE_ASSERTION", "tooltip hover persistence")
    require(tooltip_visibility("update", dismissed=False, focused=False, pointer_inside=False,
                               touch_open=False) == (False, False), "FIXTURE_ASSERTION", "tooltip leaves both paths")
    require(tooltip_visibility("escape", dismissed=False, focused=True, pointer_inside=True,
                               touch_open=False) == (False, True), "FIXTURE_ASSERTION", "tooltip Escape")
    require(tooltip_visibility("update", dismissed=True, focused=True, pointer_inside=True,
                               touch_open=False) == (False, True), "FIXTURE_ASSERTION", "tooltip dismissal latch")
    require(tooltip_visibility("triggerPointerEnter", dismissed=True, focused=False, pointer_inside=True,
                               touch_open=False) == (True, False), "FIXTURE_ASSERTION", "tooltip retrigger")
    s06 = (root / Path(STYLE_PATHS["S06"]).with_name("DATA_VISUAL_LANGUAGE.md")).read_text(encoding="utf-8")
    chart = (root / SHARED / "COMPONENT_CONTRACT.md").read_text(encoding="utf-8")
    require("S06 的折線線型只用於資料狀態" in chart and
            all(example in s06 for example in ("A 全線使用圓點及直標 A", "B 全線使用方點及直標 B",
                                                "ACTUAL 均為實線", "ESTIMATED 均為短虛線", "PROJECTED 均為長虛線")),
            "FIXTURE_ASSERTION", "S06 series identity independent of data-status line patterns")
    print("最終回歸：14 項拒絕、13 項正向查核通過。", file=sys.stderr)


def check_contrast_coverage(inventory):
    """Check the required uses and candidate hosts independently of the record generator."""
    for style, data in inventory["styles"].items():
        for section in ("bindings", "composites"):
            for key, row in data[section].items():
                name, state = key.split(".")
                family = "link" if name == "textLink" else name
                slots = {entry["slot"]: entry["semantic"] for entry in row["slots"]} if section == "bindings" else {
                    slot: entry["ref"] for slot, entry in row["slots"].items()
                }
                actual = Counter((r["theme"], r["use"], r["fg"], r["bg"], r["min"]) for r in row["contrast"])
                expected = []
                if state != "disabled":
                    hosts = OUTER_HOSTS if family != "link" else (MESSAGE_HOST,)
                    bg = slots["bg"]
                    message_bg = slots.get("messageBg", MESSAGE_HOST)
                    expected.append(("text", slots["fg"], bg, 4.5))
                    if family == "primaryButton":
                        expected.extend(("fillAgainstOuterHost", bg, host, 3) for host in hosts)
                    if "border" in slots:
                        expected.append(("borderAgainstInnerSurface", slots["border"], bg, 3))
                        expected.extend(("borderAgainstOuterHost", slots["border"], host, 3) for host in hosts)
                    if "focus" in slots:
                        expected.extend(("focusAgainstBothSidesWithGap", slots["focus"], host, 3) for host in hosts)
                    if "marker" in slots:
                        expected.append(("meaningfulMarker", slots["marker"],
                                         message_bg if state.startswith("error") else bg, 3))
                    if "hint" in slots:
                        expected.append(("hint", slots["hint"], bg, 4.5))
                    if "messageFg" in slots:
                        expected.append(("errorMessage", slots["messageFg"], message_bg, 4.5))
                    if family == "input":
                        expected.append(("persistentExternalHint", HINT, MESSAGE_HOST, 4.5))
                require(actual == Counter((theme, *use) for theme in THEMES for use in expected),
                        "CONTRAST_COVERAGE", f"{style}:{key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent.parent
    parser.add_argument("--source-root", type=Path, default=root, help="七套風格來源與配色檔目錄")
    parser.add_argument("--cp06-transition", action="store_true", help="只接受 CP06 原始來源及 11 個既有移轉格")
    parser.add_argument("--check-snapshots", action="store_true", help="逐一核對四份衍生快照")
    parser.add_argument("--test", action="store_true", help="執行正向及逐理由負向 fixtures")
    parser.add_argument("--emit", choices=("inventory", "matrix", "inventory-markdown", "matrix-markdown"),
                        help="將重新生成的快照寫至 stdout")
    args = parser.parse_args()
    schema = load(root / SHARED / "COMPONENT_SCHEMA.json")
    model = validate_model(schema)
    catalog = load(root / "design-system/shared-tokens/SEMANTIC_ROLES.json")["roles"]
    require(not (args.cp06_transition and args.check_snapshots), "SNAPSHOT_SOURCE_MODE", "CP07")
    inventory, matrix = snapshots(root, args.source_root, model, catalog, args.cp06_transition)
    check_contrast_coverage(inventory)
    output = {
        "inventory": (RESEARCH / "COMPONENT_INVENTORY.json", dump(inventory)),
        "matrix": (SHARED / "COMPONENT_COMPATIBILITY.json", dump(matrix)),
        "inventory-markdown": (RESEARCH / "COMPONENT_AUDIT.md", inventory_markdown(inventory)),
        "matrix-markdown": (SHARED / "COMPONENT_COMPATIBILITY.md", matrix_markdown(matrix)),
    }
    if args.check_snapshots:
        for relative, expected in output.values():
            require((root / relative).read_text(encoding="utf-8") == expected, "SNAPSHOT_DRIFT", relative)
    if args.test:
        result = fixture_checks(root / "scripts/fixtures/shared_components_cases.json",
                                root, schema, catalog)
        print(f"正向 {result['positive']} 項、負向 {result['negative']} 項通過。", file=sys.stderr)
        final_regressions(root, schema, model)
    if args.emit:
        print(output[args.emit][1], end="")
    else:
        print(f"{inventory['sourceMode']} {inventory['counts']}，{len(inventory['migrations'])} 個來源移轉格。")


if __name__ == "__main__":
    try:
        main()
    except (Invalid, OSError, KeyError, TypeError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
