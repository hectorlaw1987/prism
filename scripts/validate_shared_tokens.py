#!/usr/bin/env python3
"""唯讀 Phase 3F.1 token 契約驗證及盤點。使用 Python 標準庫。"""

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
from decimal import Decimal
from itertools import combinations
import json
import math
from pathlib import Path
import re
import subprocess
import sys

THEMES = ("light", "dark")
STYLE_PATHS = {
    f"S{index:02}": f"design-system/styles/S{index:02}-{name}/DESIGN_TOKENS.json"
    for index, name in enumerate((
        "precision-tech", "modern-premium", "bold-fintech", "intelligent-editorial",
        "strategic-intelligence", "visual-intelligence", "cinematic-impact",
    ), 1)
}
CP05 = "e794e1bb4702c0ce5c0aa31787634cd6c9e7d389"
CLASSES = {"REQUIRED", "OPTIONAL", "STYLE_EXTENSION", "DEPRECATED_MIGRATION"}
VALUE_UNITS = {
    "COLOR": (), "LENGTH": ("ch", "ic", "px", "rem"), "DURATION": ("ms", "s"),
    "EASING": (), "FONT_FAMILY": (), "TYPOGRAPHY_OBJECT": ("px", "rem", "vw"),
    "NUMBER": (), "INTEGER": (), "PERCENTAGE": ("%",), "SHADOW": ("px", "rem"),
    "GRADIENT": ("%",),
}
MIGRATIONS = {
    "color.accent.onLight": "color.accent.primary",
    "color.background.light": "color.background.primary",
    "color.surface.light": "color.surface.primary",
    "color.text.onLight": "color.text.primary",
}
EXTENSIONS = {
    "typography.family.display": "S02",
    "layout.noteMax": "S04",
    "layout.matrixMin": "S05",
    "layout.plotMin": "S06",
    "color.chart.series.primary": "S06",
    "color.chart.series.secondary": "S06",
    "color.chart.highlight": "S06",
    "color.chart.uncertaintyEdge": "S06",
    "layout.sceneGap": "S07",
    "layout.sceneSafe": "S07",
    "color.scene.safe": "S07",
    "color.scene.text": "S07",
}
SCENE_COLORS = {"color.scene.safe", "color.scene.text"}
TOOLTIP_SLOTS = {
    "bg": "color.tooltip.surface", "fg": "color.tooltip.text", "border": "color.tooltip.border",
}
OUTER_HOSTS = ("color.background.primary", "color.surface.primary", "color.surface.elevated")
SLIDE = "typography.heading.slide"
CP05_SLIDE_VALUE = {"size": "2.75–4rem", "lineHeight": 1.2, "weight": 650}
SLOTS = {"fg", "bg", "border", "marker", "focus", "hint", "grid", "separator", "messageFg", "messageBg"}
REFERENCE_SYNTAX = {
    "semantic light/dark ref -> primitive; component slot ref -> semantic; componentRef -> identical component binding",
    "semantic theme ref -> primitive; component slot ref -> semantic; componentRef -> identical component binding",
}
ACTIVE_DURATIONS = ("motion.duration.entrance", "motion.duration.standard", "motion.duration.fast")
REDUCED = "motion.duration.reduced"
DECIMAL = r"(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)"
DIMENSION = re.compile(rf"({DECIMAL})([A-Za-z%]+)")
RGB = r"rgb\(([0-9]{1,3}) ([0-9]{1,3}) ([0-9]{1,3}) / ([0-9]{1,3})%\)"
UNQUOTED_FONT = r"-?[^\W\d][\w-]*(?: -?[^\W\d][\w-]*)*"
QUOTED_FONT = r"""(?:"[^"\\\x00-\x1f\x7f-\x9f]+"|'[^'\\\x00-\x1f\x7f-\x9f]+')"""
FONT = rf"(?:{QUOTED_FONT}|{UNQUOTED_FONT})"


class Invalid(ValueError):
    """可機械辨識的驗證失敗。"""

    def __init__(self, code, location):
        self.code = code
        super().__init__(f"{code}: {location}")


def require(condition, code, location):
    if not condition:
        raise Invalid(code, location)


def unique_keys(items):
    data = {}
    for key, value in items:
        require(key not in data, "DUPLICATE_JSON_KEY", key)
        data[key] = value
    return data


def reject_constant(value):
    raise Invalid("NON_FINITE_JSON", value)


def finite_float(value):
    result = float(value)
    require(math.isfinite(result), "NON_FINITE_JSON", value)
    return result


def parse_json(content, name):
    try:
        return json.loads(content, object_pairs_hook=unique_keys,
                          parse_constant=reject_constant, parse_float=finite_float)
    except json.JSONDecodeError as exc:
        raise Invalid("JSON_SYNTAX", f"{name}:{exc.lineno}:{exc.colno}") from exc


def load(path):
    return parse_json(path.read_bytes(), path.name)


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def fingerprint(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def fields(value, keys):
    return isinstance(value, dict) and value.keys() == set(keys)


def number(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def dimension(value, units, at):
    match = DIMENSION.fullmatch(value) if isinstance(value, str) else None
    require(match, "INVALID_DIMENSION", at)
    require(match[2] in units, "UNSUPPORTED_UNIT", f"{at}: {match[2]}")
    magnitude = float(match[1])
    require(math.isfinite(magnitude), "INVALID_DIMENSION", at)
    return Decimal(match[1]), match[2]


def rgb_channels(groups, at):
    require(all(0 <= int(n) <= 255 for n in groups[:3]) and 0 <= int(groups[3]) <= 100,
            "INVALID_COLOR_CHANNEL", at)


def validate_units(kind, units, at):
    require(isinstance(units, (list, tuple)) and all(isinstance(unit, str) for unit in units)
            and len(units) == len(set(units)) and set(units) <= set(VALUE_UNITS[kind])
            and bool(units) == bool(VALUE_UNITS[kind]), "UNSUPPORTED_TYPE_UNIT", at)


def typography_size(size, units, at):
    fixed_units = set(units) & {"px", "rem"}
    if isinstance(size, dict):
        require(fields(size, {"kind", "min", "max"}) and size["kind"] == "DESIGN_RANGE",
                "INVALID_DESIGN_RANGE", at)
        low, low_unit = dimension(size["min"], fixed_units, f"{at}.min")
        high, high_unit = dimension(size["max"], fixed_units, f"{at}.max")
        require(low_unit == high_unit and 0 < low <= high, "INVALID_DESIGN_RANGE_BOUNDS", at)
        return "DESIGN_RANGE"
    if isinstance(size, str) and size.startswith("clamp("):
        match = re.fullmatch(r"clamp\( *([^,()]+), *([^,()]+), *([^,()]+) *\)", size)
        require(match, "INVALID_CLAMP", at)
        low = dimension(match[1].strip(" "), fixed_units, f"{at}.min")
        fluid = dimension(match[2].strip(" "), set(units) & {"vw"}, f"{at}.preferred")
        high = dimension(match[3].strip(" "), fixed_units, f"{at}.max")
        require(low[1] == high[1] and 0 < low[0] <= high[0] and fluid[0] > 0,
                "INVALID_CLAMP_BOUNDS", at)
    else:
        require(dimension(size, fixed_units, at)[0] > 0, "INVALID_DIMENSION", at)
    return "RESOLVED_CSS_LENGTH"


def css_font_size(value, units, at):
    """回傳已具 CSS 尺寸形態的標題大小。設計輸入須先經呈現尺寸選擇。"""
    require(validate_value(value, "TYPOGRAPHY_OBJECT", units, at) == "RESOLVED_CSS_LENGTH",
            "PRESENTATION_SIZE_REQUIRED", at)
    return value["size"]


def validate_value(value, kind, units, at):
    require(kind in VALUE_UNITS, "UNKNOWN_VALUE_TYPE", at)
    validate_units(kind, units, at)
    if kind in {"LENGTH", "DURATION", "PERCENTAGE"}:
        magnitude, _ = dimension(value, units, at)
        if kind == "PERCENTAGE":
            require(magnitude <= 100, "INVALID_PERCENTAGE", at)
    elif kind == "COLOR":
        require(isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", value),
                "INVALID_COLOR", at)
    elif kind == "EASING":
        require(value in ("linear", "ease", "ease-in", "ease-out", "ease-in-out"),
                "INVALID_EASING", at)
    elif kind == "FONT_FAMILY":
        require(isinstance(value, str) and re.fullmatch(rf"{FONT}(?: *, *{FONT})*", value),
                "INVALID_FONT_FAMILY", at)
    elif kind == "INTEGER":
        require(type(value) is int and value > 0, "INVALID_INTEGER", at)
    elif kind == "NUMBER":
        require(number(value), "INVALID_NUMBER", at)
    elif kind == "TYPOGRAPHY_OBJECT":
        require(fields(value, {"size", "lineHeight", "weight"}), "INVALID_TYPOGRAPHY_OBJECT", at)
        form = typography_size(value["size"], units, f"{at}.size")
        require(number(value["lineHeight"]) and value["lineHeight"] > 0, "INVALID_LINE_HEIGHT", at)
        require(type(value["weight"]) is int and 1 <= value["weight"] <= 1000,
                "INVALID_FONT_WEIGHT", at)
        return form
    elif kind == "SHADOW":
        match = re.fullmatch(rf"(0|-?{DECIMAL}(?:px|rem)) (0|-?{DECIMAL}(?:px|rem)) "
                             rf"(0|{DECIMAL}(?:px|rem)) {RGB}", value) if isinstance(value, str) else None
        require(match, "INVALID_SHADOW", at)
        for term in match.groups()[:3]:
            if term != "0":
                dimension(term.lstrip("-"), units, at)
        rgb_channels(match.groups()[3:], at)
    elif kind == "GRADIENT":
        match = re.fullmatch(rf"radial-gradient\(ellipse, {RGB}, transparent ({DECIMAL})%\)", value) \
            if isinstance(value, str) else None
        require(match, "INVALID_GRADIENT", at)
        rgb_channels(match.groups()[:4], at)
        require(float(match[5]) <= 100 and "%" in units, "INVALID_GRADIENT_STOP", at)


def fallback_for(roles, role, context):
    """以契約指定的用途選擇同風格、同主題的備援 ID。"""
    selection = roles[role]["fallback"]
    if selection and context in selection["contexts"]:
        return selection["target"]
    return None


def validate_catalog(roles):
    required_fields = {"canonicalId", "classification", "meaning", "type", "units", "themes",
                       "applicability", "defaultBehavior", "missingBehavior", "fallback", "sources"}
    require(isinstance(roles, dict) and all(isinstance(role, dict) and required_fields <= role.keys()
                                             for role in roles.values()), "ROLE_SHAPE", "catalog")
    require({key for key, role in roles.items() if role["classification"] == "DEPRECATED_MIGRATION"}
            == MIGRATIONS.keys(), "INVALID_MIGRATION", "S01")
    require({key for key, role in roles.items() if role["classification"] == "STYLE_EXTENSION"}
            == EXTENSIONS.keys(), "EXTENSION_SCOPE", "catalog")
    require(all(key in roles and roles[key]["classification"] == "REQUIRED" and roles[key]["type"] == kind
                for key, kind in (("border.focus", "LENGTH"), (REDUCED, "DURATION"),
                                  ("color.chart.reference", "COLOR"))), "REQUIRED_INVARIANT_ROLE", "catalog")
    for key, role in sorted(roles.items()):
        kind = role["type"]
        cls = role["classification"]
        require(kind in VALUE_UNITS and cls in CLASSES, "ROLE_CLASSIFICATION", key)
        validate_units(kind, role["units"], key)
        require(isinstance(role["sources"], list) and all(
            fields(src, {"style", "path", "tokenId", "pointer"}) for src in role["sources"]
        ), "SOURCE_TRACE_MISMATCH", key)
        require(fields(role["applicability"], {"contexts", "presentationModes"})
                and isinstance(role["applicability"]["contexts"], str)
                and isinstance(role["applicability"]["presentationModes"], list), "ROLE_APPLICABILITY", key)
        missing = {"REQUIRED": "ERROR", "OPTIONAL": "OMIT_CAPABILITY",
                   "STYLE_EXTENSION": "OMIT_EXTENSION", "DEPRECATED_MIGRATION": "ERROR"}[cls]
        if key == "typography.family.interface":
            missing = "APPROVED_FALLBACK_OR_OMIT_CAPABILITY"
            require(role["fallback"] is not None, "INCOMPATIBLE_FALLBACK", key)
        require(role["missingBehavior"] == missing, "ROLE_OMISSION_POLICY", key)
        if key in SCENE_COLORS or key in TOOLTIP_SLOTS.values() or key in OUTER_HOSTS:
            require(kind == "COLOR", "CAPABILITY_VALUE_TYPE", key)
        if cls == "STYLE_EXTENSION":
            require(role.get("allowedStyles") == [EXTENSIONS[key]], "EXTENSION_SCOPE", key)
        else:
            require("allowedStyles" not in role, "EXTENSION_SCOPE", key)
        require(role["defaultBehavior"] ==
                ("REJECT_OUTSIDE_MIGRATION" if cls == "DEPRECATED_MIGRATION" else "USE_STYLE_LOCAL_VALUE"),
                "ROLE_DEFAULT_POLICY", key)
        if cls == "DEPRECATED_MIGRATION":
            target = roles.get(MIGRATIONS[key])
            require(role["canonicalId"] == MIGRATIONS[key] and target
                    and target["classification"] != "DEPRECATED_MIGRATION" and target["type"] == kind
                    and role["themes"] == ["light"] and role["fallback"] is None
                    and [ref["style"] for ref in role["sources"]] == ["S01"],
                    "INVALID_MIGRATION", key)
        else:
            require(role["canonicalId"] == key and role["themes"] == list(THEMES), "ROLE_ID", key)
        fallback = role["fallback"]
        if fallback is None:
            continue
        require(fields(fallback, {"target", "contexts", "approval"})
                and isinstance(fallback["target"], str), "INCOMPATIBLE_FALLBACK", key)
        target = roles.get(fallback["target"])
        require(cls == "OPTIONAL" and target and target["classification"] == "REQUIRED"
                and kind == target["type"] and role["units"] == target["units"]
                and role["themes"] == target["themes"], "INCOMPATIBLE_FALLBACK", key)
        require((key, fallback["target"], fallback["contexts"], fallback["approval"]) ==
                ("typography.family.interface", "typography.family.latin", ["LATIN_INTERFACE_LABEL"],
                 "APPROVED_STATIC_CONTRACT"), "INCOMPATIBLE_FALLBACK", key)


def source(style, path, layer, token):
    return {"style": style, "path": path, "tokenId": token, "pointer": f"/{layer}/{token}"}


def ref(value, target, layers, at):
    require(fields(value, {"ref"}) and isinstance(value["ref"], str), "REFERENCE_SHAPE", at)
    key = value["ref"]
    if key not in layers[target]:
        raise Invalid("WRONG_LAYER" if any(key in layers[layer] for layer in ("primitive", "semantic", "component") if layer != target)
                      else "MISSING_REFERENCE", f"{at} → {key}")
    return key


def resolve_component(key, layers, chain=()):
    require(key not in chain, "REFERENCE_CYCLE", " → ".join((*chain, key)))
    binding = layers["component"][key]
    if "componentRef" in binding:
        alias = binding["componentRef"]
        require(isinstance(alias, str), "REFERENCE_SHAPE", key)
        if alias not in layers["component"]:
            raise Invalid("WRONG_LAYER" if any(alias in layers[layer] for layer in ("primitive", "semantic"))
                          else "MISSING_REFERENCE", f"{key} → {alias}")
        return resolve_component(alias, layers, (*chain, key))
    return {slot: ref(value, "semantic", layers, f"{key}.{slot}")
            for slot, value in binding.items() if slot != "classification"}


def resolve_semantic(key, layers, roles, theme, at, *, historical=False):
    binding = layers["semantic"][key]
    role = roles[key]
    require(fields(binding, {"classification", *THEMES}), "THEME_COVERAGE", at)
    primitive = ref(binding[theme], "primitive", layers, at)
    entry = layers["primitive"][primitive]
    require(fields(entry, {"value", "classification"}), "PRIMITIVE_SHAPE", at)
    value = entry["value"]
    observed = role["type"]
    if historical and key == SLIDE and value == CP05_SLIDE_VALUE:
        observed = "TYPOGRAPHY_OBJECT_WITH_LEGACY_LENGTH_RANGE"
        form = "LEGACY_RANGE"
    else:
        form = validate_value(value, observed, role["units"], at)
    if key == "border.focus":
        require(dimension(value, role["units"], at)[0] > 0, "NON_POSITIVE_FOCUS_WIDTH", at)
    require(form != "DESIGN_RANGE" or key == SLIDE, "DESIGN_RANGE_SCOPE", at)
    result = {"type": observed, "reference": primitive, "value": value}
    if form:
        result["valueForm"] = form
    return result


def srgb_luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
              for value in channels]
    return sum(channel * weight for channel, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast_ratio(first, second):
    low, high = sorted((srgb_luminance(first), srgb_luminance(second)))
    return (high + 0.05) / (low + 0.05)


def check_capabilities(style, resolved, components):
    scene_roles = SCENE_COLORS & resolved.keys()
    require(not scene_roles or scene_roles == SCENE_COLORS, "INCOMPLETE_SCENE_COLORS", style)
    tooltip = components.get("tooltip.default")
    tooltip_roles = set(TOOLTIP_SLOTS.values())
    present_tooltip_roles = tooltip_roles & resolved.keys()
    require(not present_tooltip_roles or present_tooltip_roles == tooltip_roles,
            "INCOMPLETE_TOOLTIP_COLORS", style)
    if tooltip is not None:
        require(TOOLTIP_SLOTS.keys() <= tooltip.keys(), "TOOLTIP_REQUIRED_SLOTS", style)
        require(all(tooltip[slot] == semantic for slot, semantic in TOOLTIP_SLOTS.items()),
                "TOOLTIP_SLOT_ROLE", style)
        require(all(key in resolved for key in OUTER_HOSTS), "TOOLTIP_OUTER_HOST", style)
    for theme in THEMES:
        def color(role):
            return resolved[role][theme]["value"]

        if scene_roles:
            require(contrast_ratio(color("color.scene.text"), color("color.scene.safe")) >= 4.5,
                    "SCENE_CONTRAST", f"{style}:{theme}")
        if tooltip is not None:
            require(contrast_ratio(color(tooltip["fg"]), color(tooltip["bg"])) >= 4.5,
                    "TOOLTIP_TEXT_CONTRAST", f"{style}:{theme}")
            for host in (tooltip["bg"], *OUTER_HOSTS):
                require(contrast_ratio(color(tooltip["border"]), color(host)) >= 3,
                        "TOOLTIP_BORDER_CONTRAST", f"{style}:{theme}:{host}")


def motion_checks(style, path, resolved, primitives, roles, *, historical):
    gaps = set()
    receipt = []
    duration_ids = tuple(key for key in resolved if key != REDUCED and roles[key]["type"] == "DURATION")
    variants = {(key, theme): resolved[key][theme]["reference"]
                for key in duration_ids for theme in THEMES}
    for theme, target in resolved[REDUCED].items():
        reference = target["reference"]
        require(target["value"] == "0ms", "REDUCED_DURATION_VALUE", f"{style}:{theme}")
        coupled = tuple(sorted(variant for variant, peer in variants.items() if peer == reference))
        if coupled:
            require(historical, "REDUCED_DURATION_ALIAS", f"{style}:{theme} {coupled}")
            gaps.add((style, path, "REDUCED_DURATION_ALIAS", REDUCED, theme, reference,
                      fingerprint(target["value"]), coupled))
    for (key, edited_theme), changed in variants.items():
        values = {ref: primitive["value"] for ref, primitive in primitives.items()}
        values[changed] = "999ms"
        result = {theme: values[ref["reference"]] for theme, ref in resolved[REDUCED].items()}
        if not historical:
            require(all(value == "0ms" for value in result.values()), "REDUCED_MUTATION_INVARIANT",
                    f"{style}:{key}.{edited_theme}")
        receipt.append({"mutatedRole": key, "mutatedTheme": edited_theme, "mutatedPrimitive": changed,
                        "reducedResults": result})
    return gaps, receipt


def analyze_style(style, path, raw, roles, *, historical=False):
    require(fields(raw, {"style", "schema_version", "reference_syntax", "themes",
                         "primitive", "semantic", "component", "migrations"}), "SCHEMA_SHAPE", style)
    require(raw["style"] == style and type(raw["schema_version"]) is int and
            raw["schema_version"] == 2 and raw["reference_syntax"] in REFERENCE_SYNTAX,
            "SCHEMA_VERSION_OR_HEADER", style)
    require(raw["themes"] == list(THEMES), "THEME_COVERAGE", style)
    layers = {key: raw[key] for key in ("primitive", "semantic", "component")}
    require(all(isinstance(layer, dict) and layer for layer in layers.values()), "SCHEMA_SHAPE", style)
    for group, layer in layers.items():
        for key, entry in layer.items():
            require(re.fullmatch(r"[A-Za-z][\w.-]*", key) and isinstance(entry, dict)
                    and entry.get("classification") == "PROPOSED", "CLASSIFICATION_OR_ID", f"{style}:{key}")
            if group == "primitive":
                require(fields(entry, {"value", "classification"}), "PRIMITIVE_SHAPE", key)
            if group == "component":
                keys = set(entry) - {"classification"}
                require(keys == {"componentRef"} or (keys and keys <= SLOTS), "COMPONENT_SHAPE", key)

    resolved = {}
    consumers = defaultdict(list)
    uses = defaultdict(list)
    gaps = set()
    for key, role in sorted(roles.items()):
        if role["classification"] == "REQUIRED":
            require(key in layers["semantic"], "REQUIRED_ROLE_MISSING", f"{style}:{key}")
    for key in sorted(layers["semantic"]):
        role = roles.get(key)
        require(role and role["classification"] != "DEPRECATED_MIGRATION", "UNKNOWN_ROLE", f"{style}:{key}")
        require(key not in EXTENSIONS or EXTENSIONS[key] == style, "EXTENSION_SCOPE", f"{style}:{key}")
        resolved[key] = {}
        for theme in THEMES:
            result = resolve_semantic(key, layers, roles, theme, f"{style}:{key}.{theme}",
                                      historical=historical)
            resolved[key][theme] = result
            primitive = result["reference"]
            if result.get("valueForm") == "LEGACY_RANGE":
                gaps.add((style, path, "LEGACY_LENGTH_RANGE", key, theme, primitive,
                          fingerprint(result["value"]), ()))
            uses[primitive].append({"semanticId": key, "theme": theme, "expectedType": role["type"],
                                    "observedType": result["type"], "allowedUnits": role["units"]})

    require(uses.keys() == layers["primitive"].keys(), "UNUSED_PRIMITIVE", style)
    components = {}
    for key in sorted(layers["component"]):
        components[key] = slots = resolve_component(key, layers)
        for slot, semantic in sorted(slots.items()):
            require(roles[semantic]["type"] == "COLOR", "INCOMPATIBLE_SLOT_TYPE", f"{style}:{key}.{slot}")
            require(semantic not in SCENE_COLORS, "SCENE_COMPONENT_HOST", f"{style}:{key}.{slot}")
            if semantic in EXTENSIONS and semantic.startswith("color.chart."):
                require(key.startswith("chartContainer."), "CHART_EXTENSION_COMPONENT_SCOPE",
                        f"{style}:{key}.{slot}")
            consumers[semantic].append({"componentId": key, "slot": slot})
    check_capabilities(style, resolved, components)

    expected_migrations = approved_migrations(style)
    require(raw["migrations"] == expected_migrations, "INVALID_MIGRATION", style)
    for key, migration in expected_migrations.items():
        require(key not in layers["semantic"] and migration["target"] in resolved,
                "MIGRATION_COLLISION", f"{style}:{key}")

    motion_gaps, receipt = motion_checks(style, path, resolved, layers["primitive"], roles, historical=historical)
    gaps.update(motion_gaps)

    inventory = {}
    for layer, data in layers.items():
        inventory[layer] = {}
        for key, entry in sorted(data.items()):
            record = {"source": source(style, path, layer, key), "definition": entry}
            if layer == "primitive":
                record["semanticUses"] = sorted(uses[key], key=lambda v: (v["semanticId"], v["theme"]))
            if layer == "semantic":
                record.update(resolved=resolved[key], componentConsumers=consumers[key])
            if layer == "component":
                record["resolvedSlots"] = components[key]
            inventory[layer][key] = record
    inventory["migrations"] = {
        key: {"source": source(style, path, "migrations", key), "definition": value}
        for key, value in sorted(raw["migrations"].items())
    }
    inventory.update(sourcePath=path, schemaVersion=2, referenceSyntax=raw["reference_syntax"],
                     themes=list(THEMES), counts={layer: len(data) for layer, data in layers.items()},
                     reducedMotionMutations=receipt)
    return inventory, gaps


def group_uses(member):
    return {(item["semanticId"], item["expectedType"], item["observedType"])
            for item in member["semanticUses"]}


def repeated_values(styles):
    values = defaultdict(list)
    for inventory in styles.values():
        for record in inventory["primitive"].values():
            value = record["definition"]["value"]
            values[fingerprint(value)].append({"source": record["source"], "semanticUses": record["semanticUses"]})
    groups = []
    for value, members in sorted(values.items()):
        if len({m["source"]["style"] for m in members}) < 2:
            continue
        comparisons = defaultdict(int)
        for left, right in combinations(members, 2):
            if left["source"]["style"] == right["source"]["style"]:
                continue
            a, b = group_uses(left), group_uses(right)
            roles = {role for role, _, _ in a | b}
            types = {kind for _, kind, _ in a | b}
            if len(types) > 1 or (REDUCED in roles and roles.intersection(ACTIVE_DURATIONS)) or \
                    any(kind != observed for _, kind, observed in a | b):
                status = "INCOMPATIBLE"
            elif a == b:
                status = "SEMANTICALLY_EQUIVALENT"
            else:
                status = "INCIDENTALLY_EQUAL"
            comparisons[status] += 1
        groups.append({"value": json.loads(value), "relation": "VALUE_EQUAL", "members": members,
                       "crossStylePairCounts": dict(sorted(comparisons.items())),
                       "recommendation": "RETAIN_STYLE_LOCAL"})
    return groups


def approved_migrations(style):
    return {key: {"target": target, "theme": "light"} for key, target in MIGRATIONS.items()} if style == "S01" else {}


def expected_cp05_gaps():
    return {
        ("S01", STYLE_PATHS["S01"], "LEGACY_LENGTH_RANGE", SLIDE, theme, SLIDE, fingerprint(CP05_SLIDE_VALUE), ())
        for theme in THEMES
    } | {
        (style, STYLE_PATHS[style], "REDUCED_DURATION_ALIAS", REDUCED, theme, "motion.duration.entrance",
         fingerprint("0ms"), tuple(("motion.duration.entrance", coupled_theme) for coupled_theme in sorted(THEMES)))
        for style in ("S04", "S05", "S06") for theme in THEMES
    }


def gap_record(gap):
    style, path, code, role, theme, target, value, coupled = gap
    return {"baselineCommit": CP05, "sourcePath": path, "style": style, "code": code, "semanticId": role,
            "theme": theme, "primitiveId": target, "observedValue": json.loads(value),
            "coupledDurationSources": [{"semanticId": key, "theme": peer_theme} for key, peer_theme in coupled]}


def reconciliation(styles, gapset, roles, *, historical):
    counts = {layer: sum(t["counts"][layer] for t in styles.values())
              for layer in ("primitive", "semantic", "component")}
    id_sets = [set(t["semantic"]) for t in styles.values()]
    common = set.intersection(*id_sets)
    union = set.union(*id_sets)
    canonical = {key for key, role in roles.items() if role["classification"] != "DEPRECATED_MIGRATION"}
    require(canonical == union, "CANONICAL_INVENTORY_MISMATCH", str(sorted(canonical ^ union)))
    for key, role in roles.items():
        layer = "migrations" if role["classification"] == "DEPRECATED_MIGRATION" else "semantic"
        actual = [t[layer][key]["source"] for t in styles.values() if key in t[layer]]
        require(actual == role["sources"], "SOURCE_TRACE_MISMATCH", key)
    repeated = repeated_values(styles)
    pairs = Counter()
    for group in repeated:
        pairs.update(group["crossStylePairCounts"])
    result = {"schemaVersion": 2, "baseline": CP05, "sourceMode": "PINNED_CP05" if historical else "WORKING_TREE",
              "roleClassificationCounts": dict(sorted(Counter(role["classification"] for role in roles.values()).items())),
              "crossStylePairCounts": dict(sorted(pairs.items())),
              "componentAliasCount": sum("componentRef" in item["definition"] for data in styles.values()
                                         for item in data["component"].values()),
              "expandedComponentSlotCount": sum(len(item["resolvedSlots"]) for data in styles.values()
                                                 for item in data["component"].values()),
              "counts": {**counts, "total": sum(counts.values())}, "commonSemanticIds": sorted(common),
              "unionSemanticIds": sorted(union), "nonCommonSemanticIds": sorted(union - common),
              "repeatedPrimitiveValueCount": len(repeated), "repeatedPrimitiveValues": repeated,
              "knownCompatibilityGaps": [gap_record(g) for g in sorted(gapset)], "styles": styles}
    return result


def compatibility_matrix(inventory, roles):
    result = {}
    for key, role in sorted(roles.items()):
        row = {"classification": role["classification"], "type": role["type"], "fallback": role["fallback"],
               "presentationModes": role["applicability"]["presentationModes"], "styles": {}}
        if key in EXTENSIONS:
            row["allowedStyles"] = role["allowedStyles"]
        for style, data in inventory["styles"].items():
            record = data["semantic"].get(key)
            migration = data["migrations"].get(key)
            gaps = [x for x in inventory["knownCompatibilityGaps"] if x["style"] == style and x["semanticId"] == key]
            if record:
                themes = {theme: {"type": v["type"], "primitiveId": v["reference"], "value": v["value"],
                                  **({"valueForm": v["valueForm"]} if "valueForm" in v else {})}
                          for theme, v in record["resolved"].items()}
                range_pending = any(v.get("valueForm") == "DESIGN_RANGE" for v in themes.values())
                compatible = "INCOMPATIBLE" if gaps else "DESIGN_INPUT" if range_pending else "COMPATIBLE"
                status = {
                    "schema": "VALIDATED",
                    "references": "VALIDATED",
                    "valueType": "LEGACY_RANGE" if any(v.get("valueForm") == "LEGACY_RANGE" for v in themes.values())
                                 else "STATIC_LEXICAL_VALIDATED",
                    "semanticInvariants": "HISTORICAL_GAP" if gaps else "VALIDATED" if key in {REDUCED, "border.focus"}
                                          else "NOT_APPLICABLE",
                    "capabilityGroups": "VALIDATED" if key in SCENE_COLORS or key in TOOLTIP_SLOTS.values()
                                        else "NOT_APPLICABLE",
                    "extensionScope": "VALIDATED" if key in EXTENSIONS else "NOT_APPLICABLE",
                    "runtimeCss": "PRESENTATION_SIZE_REQUIRED" if range_pending else "RUNTIME_UNVERIFIED",
                    "runtimeRendering": "RUNTIME_UNVERIFIED",
                }
                consumed = record["componentConsumers"]
            elif migration:
                target = migration["definition"]
                themes = {target["theme"]: {"type": role["type"], "canonicalId": target["target"]}}
                compatible = "MIGRATION_ONLY"
                status = {"schema": "VALIDATED", "references": "VALIDATED", "valueType": "VIA_CANONICAL_ROLE",
                          "semanticInvariants": "MIGRATION_MAPPING_VALIDATED", "capabilityGroups": "NOT_APPLICABLE",
                          "extensionScope": "NOT_APPLICABLE", "runtimeCss": "RUNTIME_UNVERIFIED",
                          "runtimeRendering": "RUNTIME_UNVERIFIED"}
                consumed = []
            else:
                themes, consumed = {}, []
                compatible = "NOT_APPLICABLE"
                status = dict.fromkeys(("schema", "references", "valueType", "semanticInvariants",
                                        "capabilityGroups", "extensionScope"), "NOT_APPLICABLE")
                status.update(runtimeCss="RUNTIME_UNVERIFIED", runtimeRendering="RUNTIME_UNVERIFIED")
            row["styles"][style] = {
                "presence": "NATIVE" if record else "LEGACY_MIGRATION" if migration else "ABSENT",
                "themes": themes, "compatibility": compatible, "componentConsumers": consumed,
                "approvedFallback": role["fallback"] if not (record or migration) else None,
                "migrationNeeds": sorted({x["code"] for x in gaps}),
                "presentationDependency": "PHASE_3F_4" if compatible == "DESIGN_INPUT" else None,
                "validation": status,
            }
        result[key] = row
    return {"schemaVersion": 2, "sourceSchemaVersion": 2, "baseline": inventory["baseline"],
            "sourceMode": inventory["sourceMode"], "styleOrder": list(inventory["styles"]), "roles": result}


def matrix_markdown(matrix):
    styles = matrix["styleOrder"]
    lines = [
        "# 七風格語意相容矩陣", "",
        "由 [COMPATIBILITY_MATRIX.json](COMPATIBILITY_MATRIX.json) 同步產生。"
        "各原生格顯示明暗共用型別，或「明色／暗色」的型別。", "",
        "- 原生角色已核對 schema、參照及限定型別。JSON 各列另列正焦點寬度、減少動態、"
        "場景／tooltip 組別及風格擴充檢查的適用範圍。",
        "- S01 的 `DESIGN_RANGE` 已通過設計輸入驗證。Phase 3F.4 須決定實際 CSS 尺寸。",
        "- 各格保留 `RUNTIME_UNVERIFIED`。歷史移轉只作用於 S01 明色，選用缺值按核准備援或省略。", "",
        "| 語意 ID | 分類 | " + " | ".join(styles) + " | 移轉／備援／呈現依賴 |",
        "|" + "---|" * (len(styles) + 3),
    ]
    for key, row in matrix["roles"].items():
        cells, notes = [], []
        for style in styles:
            cell = row["styles"][style]
            themes = cell["themes"]
            if cell["presence"] == "NATIVE":
                labels = [v["type"] + (" · DESIGN_RANGE" if v.get("valueForm") == "DESIGN_RANGE" else "")
                          for v in themes.values()]
                cells.append(labels[0] if labels[0] == labels[1] else "／".join(labels))
                if cell["presentationDependency"]:
                    notes.append(f"{style} 字級選擇待 Phase 3F.4")
            elif cell["presence"] == "LEGACY_MIGRATION":
                target = themes["light"]
                cells.append(f"明色 {target['type']}／—（移轉）")
                notes.append(f"明色 → `{target['canonicalId']}`")
            else:
                cells.append("省略")
        if row["fallback"]:
            notes.append(f"限同風格的拉丁介面標籤 → `{row['fallback']['target']}`")
        lines.append("| " + " | ".join([f"`{key}`", row["classification"], *cells, "、".join(notes) or "—"]) + " |")
    return "\n".join(lines) + "\n"


def semantic_for_request(raw, roles, key, theme, context, *, migration=False):
    """先驗證請求的目錄、主題和值，再回傳可用語意 ID 或確定省略。"""
    validate_catalog(roles)
    require(theme in THEMES, "THEME_COVERAGE", theme)
    style = raw["style"]
    require(style in STYLE_PATHS, "STYLE_ID", style)
    role = roles.get(key)
    require(role is not None, "UNKNOWN_ROLE", key)
    if role["classification"] == "DEPRECATED_MIGRATION":
        entry = approved_migrations(style).get(key)
        require(migration and entry and entry["theme"] == theme and raw["migrations"].get(key) == entry,
                "INVALID_MIGRATION", key)
        require(key not in raw["semantic"], "MIGRATION_COLLISION", key)
        target = entry["target"]
    elif key in raw["semantic"]:
        target = key
    else:
        require(role["classification"] != "REQUIRED", "REQUIRED_ROLE_MISSING", key)
        target = fallback_for(roles, key, context)
    if target is None:
        return None
    require(target in raw["semantic"], "MISSING_REFERENCE", target)
    require(target not in EXTENSIONS or EXTENSIONS[target] == style, "EXTENSION_SCOPE", f"{style}:{target}")
    resolve_semantic(target, raw, roles, theme, f"{style}:{target}.{theme}")
    return target


def apply_fixture(documents, edit):
    target = documents[edit["document"]]
    *parents, leaf = edit["path"]
    for key in parents:
        target = target[key]
    if edit["operation"] == "remove":
        del target[leaf]
    else:
        target[leaf] = edit["value"]


def fixture_checks(fixtures, raws, roles, cp05_blobs):
    verified = []
    for fixture in fixtures:
        style = fixture["style"]
        path, original = raws[style]
        mode = fixture.get("mode", "style")
        raw = parse_json(cp05_blobs[style], path) if mode.startswith("cp05") else deepcopy(original)
        catalog = deepcopy(roles)
        documents = {"tokens": raw, "catalog": catalog}
        if mode != "json":
            for edit in fixture.get("edits", [fixture]):
                apply_fixture(documents, edit)
        try:
            if mode.startswith("cp05"):
                proposed = dict(cp05_blobs, **{style: dump(raw).encode("utf-8")})
                if mode == "cp05-forged-snapshot":
                    # 以同一變動來源重建盤點，確認來源驗證獨立於可寫入的快照。
                    rendered, _ = analyze_style(style, path, raw, catalog, historical=True)
                    require(rendered["semantic"]["motion.duration.fast"]["resolved"]["dark"]["reference"]
                            == "motion.duration.entrance", "FIXTURE_SETUP", fixture["name"])
                require_pinned_sources(proposed, cp05_blobs)
            elif mode == "request":
                semantic_for_request(raw, catalog, *fixture["request"])
            elif mode == "css":
                css_font_size(raw["primitive"][SLIDE]["value"], catalog[SLIDE]["units"], f"{style}:{SLIDE}")
            elif mode == "json":
                parse_json(fixture["text"], fixture["name"])
            else:
                validate_catalog(catalog)
                analyze_style(style, path, raw, catalog)
        except Invalid as exc:
            actual = exc.code
        else:
            actual = "ACCEPTED"
        require(fixture["expectedCode"] == actual, "FIXTURE_RESULT",
                f"{fixture['name']}: {actual}, expected {fixture['expectedCode']}")
        verified.append(fixture["name"])
    _, s01 = raws["S01"]
    _, s04 = raws["S04"]
    require(semantic_for_request(s01, roles, "typography.family.interface", "dark",
                                 "LATIN_INTERFACE_LABEL") == "typography.family.latin",
            "FALLBACK_FIXTURE", "Latin interface on S01")
    require(semantic_for_request(s01, roles, "typography.family.interface", "dark",
                                 "ZH_HANT_HK_INTERFACE_LABEL") is None,
            "FALLBACK_FIXTURE", "fallback restricted to approved context")
    require(semantic_for_request(s04, roles, "typography.family.interface", "light",
                                 "LATIN_INTERFACE_LABEL") == "typography.family.interface",
            "FALLBACK_FIXTURE", "native role before fallback")
    require(semantic_for_request(s01, roles, "color.background.light", "light", "HISTORICAL",
                                 migration=True) == "color.background.primary",
            "MIGRATION_FIXTURE", "S01 explicit light")
    for theme, migration in (("dark", True), ("light", False)):
        try:
            semantic_for_request(s01, roles, "color.background.light", theme, "HISTORICAL",
                                 migration=migration)
        except Invalid as exc:
            require(exc.code == "INVALID_MIGRATION", "MIGRATION_FIXTURE", "wrong failure")
        else:
            raise Invalid("MIGRATION_FIXTURE", "migration outside approved context")
    snapshots = {}
    for style, (path, raw) in raws.items():
        inventory, gaps = analyze_style(style, path, raw, roles)
        snapshots[style] = inventory
        require(not gaps, "MOTION_FIXTURE", style)
        cases = inventory["reducedMotionMutations"]
        require({(case["mutatedRole"], case["mutatedTheme"]) for case in cases}
                == {(role, theme) for role in ACTIVE_DURATIONS for theme in THEMES},
                "MOTION_FIXTURE", style)
        require(all(case["reducedResults"] == dict.fromkeys(THEMES, "0ms") for case in cases),
                "MOTION_FIXTURE", style)
    for style, optional_colors, component in (("S07", SCENE_COLORS, None),
                                              ("S07", set(TOOLTIP_SLOTS.values()), "tooltip.default"),
                                              ("S06", {"color.chart.series.secondary"}, None)):
        path, original = raws[style]
        without = deepcopy(original)
        if component:
            del without["component"][component]
        for key in optional_colors:
            del without["semantic"][key]
        used = {entry[theme]["ref"] for entry in without["semantic"].values() for theme in THEMES}
        without["primitive"] = {key: value for key, value in without["primitive"].items() if key in used}
        analyze_style(style, path, without, roles)
    s01_inventory = snapshots["S01"]
    for theme, entry in s01_inventory["semantic"][SLIDE]["resolved"].items():
        require(entry["valueForm"] == "DESIGN_RANGE" and entry["reference"] == SLIDE
                and entry["value"] == {"size": {"kind": "DESIGN_RANGE", "min": "2.75rem", "max": "4rem"},
                                       "lineHeight": 1.2, "weight": 650}, "RANGE_FIXTURE", theme)
    require(css_font_size({"size": "clamp(2rem, 4vw, 3rem)", "lineHeight": 1.2, "weight": 650},
                          roles[SLIDE]["units"], SLIDE) == "clamp(2rem, 4vw, 3rem)", "RANGE_FIXTURE", SLIDE)
    for stack in ('"A, B", system-ui, sans-serif', "'Noto Sans TC', PingFang TC, sans-serif"):
        validate_value(stack, "FONT_FAMILY", [], "font fixture")
    for theme in THEMES:
        require(s01_inventory["semantic"]["border.focus"]["resolved"][theme]["reference"]
                == "border.focus", "NAMESPACE_FIXTURE", "border.focus")
    return verified


def pinned_sources(package_root):
    blobs = {}
    for style, path in STYLE_PATHS.items():
        result = subprocess.run(
            ["git", "--no-replace-objects", "-C", str(package_root), "show", f"{CP05}:{path}"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        require(result.returncode == 0, "CP05_OBJECT_UNAVAILABLE", path)
        blobs[style] = result.stdout
    return blobs


def working_sources(source_root):
    paths = {path.relative_to(source_root).as_posix()
             for path in source_root.glob("design-system/styles/*/DESIGN_TOKENS.json")}
    require(paths == set(STYLE_PATHS.values()), "STYLE_COVERAGE", "S01–S07")
    return {style: (source_root / path).read_bytes() for style, path in STYLE_PATHS.items()}


def require_pinned_sources(candidate, baseline):
    require(candidate.keys() == baseline.keys(), "CP05_SOURCE_DRIFT", "S01–S07")
    for style, blob in baseline.items():
        require(candidate[style] == blob, "CP05_SOURCE_DRIFT", f"{CP05}:{STYLE_PATHS[style]}")


def read_raws(blobs):
    return {style: (path, parse_json(blobs[style], path)) for style, path in STYLE_PATHS.items()}


def validate_sources(raws, roles, historical):
    styles, gaps = {}, set()
    for style, (path, raw) in raws.items():
        styles[style], found = analyze_style(style, path, raw, roles, historical=historical)
        gaps.update(found)
    if historical:
        require(gaps == expected_cp05_gaps(), "CP05_GAP_DRIFT", "缺口身分、完整值及耦合來源必須相符")
    return reconciliation(styles, gaps, roles, historical=historical)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    package_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--source-root", type=Path, help="外部七套來源目錄；歷史模式逐位元組比對 CP05")
    parser.add_argument("--historical-cp05", action="store_true", help="直接讀取釘選 CP05 Git 物件")
    parser.add_argument("--accept-cp05-gaps", action="store_true", help="核對歷史來源後，只接受固定的八個缺口格")
    parser.add_argument("--check-snapshots", action="store_true", help="核對現行 inventory 與 JSON／Markdown 矩陣")
    parser.add_argument("--test", action="store_true", help="從現行嚴格來源及 Git 基線執行回歸案例")
    parser.add_argument("--emit", choices=("inventory", "matrix", "matrix-markdown"),
                        help="唯讀重算並輸出到 stdout")
    args = parser.parse_args()
    source_root = args.source_root.resolve() if args.source_root else package_root
    historical = args.historical_cp05 or args.accept_cp05_gaps
    shared = package_root / "design-system/shared-tokens"
    cp05_blobs = pinned_sources(package_root) if historical or args.test else None
    if args.historical_cp05 and args.source_root is None:
        blobs = cp05_blobs
    else:
        blobs = working_sources(source_root)
    if historical:
        require_pinned_sources(blobs, cp05_blobs)
        require(not args.check_snapshots and not args.test and args.emit != "matrix-markdown",
                "INCOMPATIBLE_MODE", "歷史來源與現行快照及測試分開驗證")
    catalog = load(shared / "SEMANTIC_ROLES.json")
    require(fields(catalog, {"contractVersion", "sourceSchemaVersion", "themes", "baseline", "roles"})
            and catalog["contractVersion"] == 1 and catalog["sourceSchemaVersion"] == 2 and
            catalog["themes"] == list(THEMES) and catalog["baseline"] == CP05,
            "CONTRACT_SCHEMA", "SEMANTIC_ROLES.json")
    roles = catalog["roles"]
    validate_catalog(roles)
    raws = read_raws(blobs)
    inventory = validate_sources(raws, roles, historical)
    matrix = compatibility_matrix(inventory, roles)
    if args.check_snapshots:
        require(inventory == load(package_root / "research/phase-3f/TOKEN_INVENTORY.json"),
                "INVENTORY_DRIFT", "TOKEN_INVENTORY.json")
        require(matrix == load(shared / "COMPATIBILITY_MATRIX.json"), "MATRIX_DRIFT", "COMPATIBILITY_MATRIX.json")
        require(matrix_markdown(matrix) == (shared / "COMPATIBILITY_MATRIX.md").read_text(encoding="utf-8"),
                "MATRIX_MARKDOWN_DRIFT", "COMPATIBILITY_MATRIX.md")
    if args.test:
        validate_sources(read_raws(cp05_blobs), roles, True)
        tested = fixture_checks(load(package_root / "scripts/fixtures/shared_tokens_negative.json"),
                                raws, roles, cp05_blobs)
        print(f"負向案例 {len(tested)} 項通過：" + "、".join(tested), file=sys.stderr)
        print("正向查核通過：設計範圍、現行複合值、同名跨層、拉丁備援、移轉、能力群組及 42／84 減少動態。", file=sys.stderr)
    for gap in inventory["knownCompatibilityGaps"]:
        print(dump(gap).rstrip(), file=sys.stderr)
    if args.emit == "matrix-markdown":
        print(matrix_markdown(matrix), end="")
    elif args.emit:
        print(dump(inventory if args.emit == "inventory" else matrix), end="")
    else:
        print(f"七風格：{inventory['counts']}；共用／聯集語意 "
              f"{len(inventory['commonSemanticIds'])}／{len(inventory['unionSemanticIds'])}；"
              f"跨風格重複值 {inventory['repeatedPrimitiveValueCount']}。")
    if args.accept_cp05_gaps:
        print(f"只接受 {CP05} 的八個歷史主題格。", file=sys.stderr)
        return 0
    return 1 if historical else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (Invalid, OSError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
