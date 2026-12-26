"""eagle-scout's words and art for site/build.py."""

import re

from kit import bubble, c, g, p, r, read, section, svg, t, table, tag, tick

SLUG = "ry-ops/eagle-scout"
NAME = "eagle-scout"
TITLE = "eagle-scout: ask Claude what's vulnerable in your container images"
TAGLINE = "Container security, by asking."
SOURCES = ["README.md"]
README = read("README.md")
VERSION = ""

_GROUP = {}
for _g, _names in table(section(README, "The 14 tools"))[1:]:
    for _n in re.findall(r"`(\w+)`", _names):
        _GROUP[_n] = _g.replace("**", "")
_WRITES = {
    "scout_attestation",
    "scout_repo",
    "scout_vex",
    "scout_environment",
    "scout_cache",
    "scout_enroll",
    "scout_watch",
}
_FOUND = dict(
    re.findall(r'Name:\s+"(scout_\w+)",\s*Description:\s+"(.+?)",\n', read("internal/mcp/server.go"))
)
assert set(_FOUND) == set(_GROUP), "README's tool table and the server disagree"
TOOLS = [
    {"name": n, "group": gr, "kind": "write" if n in _WRITES else "read", "description": _FOUND[n]}
    for n, gr in _GROUP.items()
]
_READS = len(TOOLS) - len(_WRITES)
TOOLS_LEDE = "Each one runs a Docker Scout command and hands back the result. **Write** marks the ones that can also change something, such as your Scout settings or its local cache."

DESC = (
    f"Open-source MCP server for Docker Scout. Ask Claude to scan container images for known vulnerabilities, list what's "
    f"inside them, compare two versions or check policy: {len(TOOLS)} tools in one Docker image."
)
H1 = "Ask what's wrong <em>with your container.</em>"
LEDE = (
    "eagle-scout connects Claude, or any MCP client, to Docker Scout. Ask in plain language, and it runs the scan and "
    "returns structured results: vulnerabilities by severity, package lists, comparisons and policy checks."
)
FACTS = [
    (str(len(TOOLS)), "tools for Docker Scout"),
    (str(_READS), "that only look"),
    ("1", "docker run to start it"),
    ("2", "chip types: Intel and Arm"),
]
NAV_ASK, NAV_SAFETY = "Ask it", "Safety"
ASK_RUN, ASK_H = "What you can ask", "What can you ask it?"
ASK_INTRO = "Whatever you'd use Docker Scout for, without remembering the commands. The assistant reads the result and tells you what matters."
CHAT_LABEL = "Four questions and the tools that answer them"
CHAT = [
    (
        "Scan nginx:latest for critical CVEs.",
        ["scout_cves"],
        "Known vulnerabilities in the image, by severity.",
    ),
    (
        "Generate an SBOM for my-app:1.2.",
        ["scout_sbom"],
        "Every package inside, in SPDX or CycloneDX format.",
    ),
    (
        "Compare my-app:1.1 and my-app:1.2.",
        ["scout_compare"],
        "What got better and what got worse between two versions.",
    ),
    (
        "Which base image should I move to?",
        ["scout_recommendations"],
        "Suggested base image updates, and what they would fix.",
    ),
]
ASKS = []
PIPE_H = "What happens when you ask?"
PIPE_INTRO = "Docker Scout does the scanning. eagle-scout turns the question into the right command and the answer into something an assistant can work with."
PIPE = [
    ("You ask", "In plain language, in Claude Desktop or any MCP client.", False),
    ("eagle-scout picks up", "The assistant calls one of the tools with your image name and filters.", False),
    ("Docker Scout scans", "The Scout command runs against the image, here or in a registry.", True),
    ("You get answers", "Structured results the assistant can sort, explain and compare.", False),
]
CARDS_H = "What can it check?"
CARDS_INTRO = "The whole of an image's supply chain, from what's in it to whether it meets your rules."
CARDS = [
    ("Vulnerabilities", "A full list with `scout_cves`, or a short overview with `scout_quickview`."),
    ("What's inside", "A software bill of materials, in the SPDX or CycloneDX format other tools read."),
    ("What changed", "Put two images side by side before you ship the new one."),
    ("What to do next", "Base image updates that would clear problems you didn't cause."),
    ("Policy", "Check an image against your organization's Docker Scout policies."),
    (
        "Exceptions, on record",
        "VEX statements say why a vulnerability doesn't apply to you, so it stops coming back.",
    ),
]
GROUPS = section(README, "The 14 tools").split("</p>")[-1].strip()
GROUPS_RUN, GROUPS_H = "Tools", f"What are the {len(TOOLS)} tools?"
GROUPS_INTRO = "They cover the Docker Scout commands, in three groups."
SAFETY_H = "What does it have access to?"
SAFETY_INTRO = (
    "It runs on your machine, as a container you start. These are the things to know before you do."
)
SAFETY = [
    (
        "It uses your Docker",
        "The container talks to Docker through its socket, which is how it finds your local images.",
    ),
    (
        "It uses your login",
        "Registry features need a logged-in Docker account, and can do what that account can do.",
    ),
    (
        "Some tools change things",
        f"{_READS} tools only look. The other {len(_WRITES)} can also change Scout settings, add records to an image or clear Scout's cache.",
    ),
]
WARN = "**Access to the Docker socket is access to Docker itself.** Run the image only where you'd trust it with that, and keep your client's approval step on."
SETUP_H = "How do I set it up?"
SETUP_INTRO = "If you have Docker, you have nearly everything."
_QS = section(README, "Quick start")
_SH = re.findall(r"^```bash\n.*?^```$", _QS, re.M | re.S)
_PRE = re.search(r"^\*\*Prerequisites:\*\* (.+)$", _QS, re.M).group(1)
_THEN = re.search(r"^Then ask: .+$", README, re.M).group(0)
STEPS = [
    ("Check you have Docker Scout", [_PRE]),
    ("Try the image", [_SH[0]]),
    ("Connect Claude Desktop", [re.search(r"^```json\n.*?^```$", README, re.M | re.S).group(0)]),
    ("Ask something", [_THEN]),
    ("Or build it yourself", [_SH[1]]),
]
FAQ = [
    ("What does eagle-scout do?", section(README, "What it does").split("</p>")[-1].strip()),
    ("What do I need to run it?", _PRE),
    ("What can I ask first?", _THEN.removeprefix("Then ask: ")),
    (
        "Is there more than the server?",
        section(README, "## More" if "## ## More" in README else "More").split(" Part of the")[0].strip(),
    ),
]
ABOUT = (
    "A lot of software today ships in sealed boxes called containers. eagle-scout lets an AI assistant like Claude look "
    "inside one and tell you which parts have known security problems. The checking is done by Docker Scout, which "
    "Docker makes; I made the part that lets you just ask."
)
LEGAL = "Docker and Docker Scout are trademarks of Docker, Inc. This project is independent and not affiliated with them."
DOC_LINKS = [
    ("Changelog", "CHANGELOG.md"),
    ("Contributing", "CONTRIBUTING.md"),
    ("Security policy", "SECURITY.md"),
]
PROJECT_LINKS = [
    ("Releases", "https://github.com/ry-ops/eagle-scout/releases"),
    ("On Docker Hub", "https://hub.docker.com/r/ryops/eagle-scout"),
    ("Docker Desktop extension", "https://github.com/ry-ops/eagle-scout-extension"),
]
KEYWORDS = (
    "Docker Scout, container security, CVE, SBOM, VEX, MCP, Model Context Protocol, Claude, supply chain"
)
OS, REQUIRES, LANGUAGE, BASED_ON = "Linux, macOS, Windows", "Docker with the Scout CLI plugin", "Go", ""
LOST = "Scouted everywhere. <em>No such page.</em>"

ALT = (
    "You ask Claude to scan an image for critical vulnerabilities. A scan line passes over the image's layers and marks one "
    "package critical and one high; the others are clean. The answer names the layer and suggests a newer base image."
)
_LAYERS = [
    ("your app", "", "clean"),
    ("npm packages", "high", "1 high"),
    ("system libraries", "", "clean"),
    ("base image", "critical", "1 critical"),
]


def _layers(x, y, w, h, gap):
    out = ""
    for i, (name, sev, _) in enumerate(_LAYERS):
        yy = y + i * (h + gap)
        out += r(x, yy, w, h, "slab", 8) + t(x + 16, yy + h / 2 + 5, name, "", 15)
        mark = {
            "": g(f"s{i + 2}", tick(x + w - 24, yy + h / 2)),
            "high": g(
                f"s{i + 2}",
                r(x, yy, w, h, "slab2", 8),
                t(x + 16, yy + h / 2 + 5, name, "b", 15),
                tag(x + w - 72, yy + h / 2, "high"),
            ),
            "critical": g(
                f"s{i + 2}",
                r(x, yy, w, h, "bad", 8),
                t(x + 16, yy + h / 2 + 5, name, "b", 15),
                tag(x + w - 98, yy + h / 2, "critical", "slab2", ""),
            ),
        }[sev]
        out += mark
    return out


def hero_wide():
    b = t(36, 52, "YOU, TO CLAUDE", "mono dim", 12) + g(
        "s1", bubble(36, 76, 250, ["Scan my-app:1.2 for", "critical CVEs."])
    )
    b += p("M288 108h62", "wire") + tag(36, 176, "scout_cves")
    b += (
        r(352, 40, 296, 360, "card", 18)
        + t(374, 74, "my-app:1.2", "mono b", 15)
        + t(626, 74, "image", "mono dim", 12, "end")
        + p("M352 92h296", "hair")
    )
    b += _layers(372, 112, 256, 58, 10)
    b += p("M340 311h320", "aline") + c(340, 311, 5, "acc") + c(660, 311, 5, "acc")
    b += p("M664 311h28", "awire")
    b += g(
        "s6",
        r(694, 112, 230, 214, "card", 16),
        t(714, 144, "WHAT IT FOUND", "mono dim", 12),
        t(714, 178, "1 critical, 1 high", "b", 19),
        t(714, 206, "In the base image and", "dim", 14),
        t(714, 226, "npm packages.", "dim", 14),
        p("M714 246h190", "hair"),
    )
    b += g(
        "s7",
        tick(720, 270),
        t(736, 275, "A newer base image", "", 14),
        t(736, 295, "clears the critical one.", "", 14),
    )
    b += t(36, 382, "Example image and findings.", "dim", 13)
    return svg(960, 440, "wide", "eagle-scout scans a container image layer by layer", ALT, b)


def hero_narrow():
    b = g("s1", bubble(16, 16, 250, ["Scan my-app:1.2 for", "critical CVEs."])) + p("M170 82v26", "wire")
    b += (
        r(16, 110, 308, 260, "card", 18)
        + t(34, 140, "my-app:1.2", "mono b", 15)
        + p("M16 156h308", "hair")
        + _layers(30, 168, 280, 42, 7)
    )
    b += p("M8 311.5h324", "aline") + p("M170 372v22", "awire")
    b += g("s6", r(16, 396, 308, 122, "card", 16), t(34, 426, "1 critical, 1 high", "b", 18)) + g(
        "s7",
        tick(40, 454),
        t(56, 459, "A newer base image clears", "", 14),
        t(56, 479, "the critical one.", "", 14),
        t(34, 504, "Example image and findings.", "dim", 12),
    )
    return svg(340, 534, "narrow", "eagle-scout scans a container image layer by layer", ALT, b)
