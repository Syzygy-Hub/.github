#!/usr/bin/env python3
"""Generate the Syzygy colour token files from colors.json and check text contrast.

Usage: generate.py check | generate.py {ios|android|rn|flutter} OUTPUT_FILE [ANDROID_PACKAGE]
Do not edit the generated files; change colors.json and run this again.
"""
import json, pathlib, sys

DATA = json.loads((pathlib.Path(__file__).parent / "colors.json").read_text())
THEMES = ("light", "dark", "highContrast")
SURFACES = ("background", "surface", "surfaceSecondary")


def luminance(value):
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def pairs(theme):
    text = 7.0 if theme == "highContrast" else 4.5
    for name in ("primary", "error", "destructive", "success", "warning"):
        yield "on" + name[0].upper() + name[1:], name, text
        yield name, name + ("Muted"), 3.0
    for surface in SURFACES + ("surfaceTertiary",):
        yield "textPrimary", surface, text
        yield "onSurface", surface, text
    for surface in SURFACES:
        for name in ("textSecondary", "link", "primary", "error", "success", "warning"):
            yield name, surface, 4.5
        yield "textTertiary", surface, 3.0
        yield "focus", surface, 3.0
    yield "textInverse", "textPrimary", text


def check():
    failed = 0
    for theme in THEMES:
        for fg, bg, minimum in pairs(theme):
            value = ratio(DATA[theme][fg], DATA[theme][bg])
            if value < minimum:
                failed += 1
                print(f"{theme}: {fg} on {bg} is {value:.2f}, needs {minimum}")
    print("contrast ok" if not failed else f"{failed} failing pairs")
    return failed


def emit(platform, package):
    head = "// Generated from Syzygy-Hub/.github engineering/tooling/tokens/colors.json. Do not edit."
    out = [head]
    alpha = DATA["overlayAlpha"]
    if platform == "ios":
        out += ["", "enum SyzygyColorTokens {"]
        for t in THEMES:
            out.append(f"    enum {t[0].upper() + t[1:]} {{")
            out += [f"        static let {k}: UInt32 = 0x{v}" for k, v in DATA[t].items()]
            out += [f"        static let overlayAlpha: Double = {alpha[t]}", "    }"]
        out.append("}")
    elif platform == "android":
        out += [f"package {package}", "", "internal object SyzygyColorTokens {"]
        for t in THEMES:
            out.append(f"    object {t[0].upper() + t[1:]} {{")
            out += [f"        const val {k}: Long = 0xFF{v}" for k, v in DATA[t].items()]
            out += [f"        const val overlayAlpha: Float = {alpha[t]}f", "    }"]
        out.append("}")
    elif platform == "rn":
        out += ["", "export const colorTokens = {"]
        for t in THEMES:
            out.append(f"  {t}: {{")
            out += [f"    {k}: '#{v}'," for k, v in DATA[t].items()]
            out += [f"    overlayAlpha: {alpha[t]},", "  },"]
        out.append("} as const;")
    elif platform == "flutter":
        for t in THEMES:
            out += ["", f"abstract final class SyzygyColorTokens{t[0].upper() + t[1:]} {{"]
            out += [f"  static const int {k} = 0xFF{v};" for k, v in DATA[t].items()]
            out += [f"  static const double overlayAlpha = {alpha[t]};", "}"]
    else:
        sys.exit("unknown platform")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.exit(1 if check() else 0)
    platform, target = sys.argv[1], sys.argv[2]
    pathlib.Path(target).write_text(emit(platform, sys.argv[3] if len(sys.argv) > 3 else ""))
