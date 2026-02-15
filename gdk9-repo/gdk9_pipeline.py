"""
GDk9 Pipeline
=============

A modular symbolic processing pipeline that converts symbolic inputs into
structured objects, builds relations, allocates an energy metric, and returns
summaries. This module emphasizes readability, resilience, and performance.

Design goals
------------
- Scalability: Each stage implements a `process` method and can be swapped.
- Privacy: No raw input is logged; only aggregated metrics are recorded.
- Maintainability: Clear types, small classes, and single responsibility.
"""

from __future__ import annotations

import argparse
import json
import logging
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Mapping, MutableMapping, Optional, Protocol, Tuple

# Configure module-level logging. Avoid logging raw input to protect privacy.
logger = logging.getLogger("gdk9.pipeline")
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)
logger.setLevel(logging.INFO)


class Stage(Protocol):
    def process(self, data: Any, context: MutableMapping[str, Any]) -> Any:
        ...


class StageError(RuntimeError):
    """Raised when a pipeline stage fails."""

    def __init__(self, stage: str, message: str) -> None:
        super().__init__(f"{stage}: {message}")
        self.stage = stage
        self.message = message


@dataclass(frozen=True)
class PipelineConfig:
    allow_punctuation: bool = True
    allow_whitespace: bool = False
    normalize_case: Optional[str] = None  # "upper" | "lower" | None


class GDk9Pipeline:
    """A modular pipeline for processing symbolic sequences."""

    def __init__(self, stages: Optional[Mapping[str, Stage]] = None) -> None:
        self.stages: Dict[str, Stage] = dict(
            stages
            if stages is not None
            else {
                "parser": SymbolParser(),
                "mapper": SymbolMapper(),
                "relation_engine": RelationEngine(),
                "allocator": EnergyAllocator(),
                "output": OutputModule(),
            }
        )

    def run(
        self,
        data: Iterable[str],
        context: Optional[MutableMapping[str, Any]] = None,
    ) -> Any:
        if context is None:
            context = {}
        result: Any = data
        for name, stage in self.stages.items():
            try:
                result = stage.process(result, context)
            except Exception as exc:  # pragma: no cover - best-effort resilience
                logger.error("Stage failed: %s", name)
                raise StageError(name, str(exc)) from exc
        return result


class SymbolParser:
    """Filter and normalize raw input into a list of symbols."""

    def process(self, data: Iterable[str], context: MutableMapping[str, Any]) -> List[str]:
        config: PipelineConfig = context.get("config", PipelineConfig())
        symbols: List[str] = []
        for char in data:
            if not config.allow_whitespace and char.isspace():
                continue
            if not config.allow_punctuation and not char.isalnum() and not char.isspace():
                continue
            if config.normalize_case == "upper":
                char = char.upper()
            elif config.normalize_case == "lower":
                char = char.lower()
            if char:
                symbols.append(char)
        _bump_metric(context, "parsed_count", len(symbols))
        return symbols


class SymbolMapper:
    """Map symbols to a semantic suite and binary representation."""

    def process(self, data: Iterable[str], context: MutableMapping[str, Any]) -> List[Dict[str, Any]]:
        mapped: List[Dict[str, Any]] = []
        suites = SYMBOL_SUITES
        for sym in data:
            entry = suites.get(sym)
            if entry:
                suite, binary = entry["suite"], entry["binary"]
            else:
                suite, binary = "unknown", None
            mapped.append({"symbol": sym, "suite": suite, "binary": binary})
        _bump_metric(context, "mapped_count", len(mapped))
        return mapped


class RelationEngine:
    """Construct relations between consecutive symbols."""

    def process(self, data: List[Dict[str, Any]], context: MutableMapping[str, Any]) -> Dict[str, Any]:
        relations: List[str] = []
        if data:
            prev = data[0]["symbol"]
            for item in data[1:]:
                curr = item["symbol"]
                relations.append(f"{prev}->{curr}")
                prev = curr
        _bump_metric(context, "relation_count", len(relations))
        return {"symbols": data, "relations": relations}


class EnergyAllocator:
    """Allocate an energy metric based on number of symbols."""

    def process(self, data: Dict[str, Any], context: MutableMapping[str, Any]) -> Dict[str, Any]:
        symbols = data.get("symbols", [])
        total_energy = len(symbols)
        data["energy"] = total_energy
        _bump_metric(context, "energy_sum", total_energy)
        return data


class OutputModule:
    """Format the final output."""

    def process(self, data: Dict[str, Any], context: MutableMapping[str, Any]) -> Dict[str, Any]:
        symbols = data.get("symbols", [])
        relations = data.get("relations", [])
        energy = data.get("energy", 0)
        suite_counts: Dict[str, int] = {}
        symbol_counts: Dict[str, int] = {}
        unknown_count = 0
        for item in symbols:
            sym = item.get("symbol")
            suite = item.get("suite", "unknown")
            if sym is not None:
                symbol_counts[sym] = symbol_counts.get(sym, 0) + 1
            suite_counts[suite] = suite_counts.get(suite, 0) + 1
            if suite == "unknown":
                unknown_count += 1
        return {
            "symbol_count": len(symbols),
            "relation_count": len(relations),
            "energy": energy,
            "relations": relations,
            "symbols": symbols,
            "suite_counts": suite_counts,
            "symbol_counts": symbol_counts,
            "unknown_count": unknown_count,
        }


# ---------------------------------------------------------------------------
# Symbol Suite Definitions
# ---------------------------------------------------------------------------

def _generate_suite_table() -> Dict[str, Dict[str, Any]]:
    table: Dict[str, Dict[str, Any]] = {}
    for sym in (chr(i) for i in range(48, 58)):  # digits 0-9
        table[sym] = {"suite": f"suite_{sym}", "binary": format(ord(sym), "08b")}
    for sym in (chr(i) for i in range(65, 91)):  # uppercase A-Z
        table[sym] = {"suite": f"suite_{sym}", "binary": format(ord(sym), "08b")}
    for sym in (chr(i) for i in range(97, 123)):  # lowercase a-z
        table[sym] = {"suite": f"suite_{sym}", "binary": format(ord(sym), "08b")}
    return table


SYMBOL_SUITES: Dict[str, Dict[str, Any]] = _generate_suite_table()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _bump_metric(context: MutableMapping[str, Any], key: str, inc: int) -> None:
    context[key] = int(context.get(key, 0)) + inc


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the GDk9 symbolic pipeline")
    parser.add_argument("input", help="Input string to process")
    parser.add_argument("--no-punctuation", action="store_true", help="Remove punctuation")
    parser.add_argument("--allow-whitespace", action="store_true", help="Keep whitespace")
    parser.add_argument(
        "--normalize",
        choices=["upper", "lower"],
        default=None,
        help="Normalize case before processing",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--no-color", action="store_true", help="Disable color output")
    return parser


def _use_color(no_color: bool) -> bool:
    try:
        return not no_color
    except Exception:
        return True


def _c(text: str, code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"\x1b[{code}m{text}\x1b[0m"


def _format_counts(items: Dict[str, int], color: bool, max_items: int = 10) -> List[str]:
    if not items:
        return ["(none)"]
    pairs = sorted(items.items(), key=lambda x: (-x[1], x[0]))
    pairs = pairs[:max_items]
    key_width = max(len(str(k)) for k, _ in pairs)
    lines = []
    for key, value in pairs:
        k = _c(str(key).ljust(key_width), "36", color)
        v = _c(str(value), "33", color)
        lines.append(f"{k}  {v}")
    return lines


def _format_summary(result: Dict[str, Any], context: Dict[str, Any], color: bool) -> str:
    title = _c("GDK9 PIPELINE SUMMARY", "1;36", color)
    symbols = result.get("symbol_count", 0)
    relations = result.get("relation_count", 0)
    energy = result.get("energy", 0)
    mapped = int(context.get("mapped_count", 0))
    parsed = int(context.get("parsed_count", 0))
    suite_counts: Dict[str, int] = result.get("suite_counts", {})
    symbol_counts: Dict[str, int] = result.get("symbol_counts", {})
    unknown_count = result.get("unknown_count", 0)
    relation_preview = result.get("relations", [])[:12]

    lines = [
        title,
        "",
        _c("Overview", "1;37", color),
        f"Symbols:      {symbols}",
        f"Relations:    {relations}",
        f"Energy:       {energy}",
        f"Unknown:      {unknown_count}",
        "",
        _c("Pipeline Metrics", "1;37", color),
        f"Parsed:       {parsed}",
        f"Mapped:       {mapped}",
        "",
        _c("Suite Counts", "1;37", color),
    ]
    lines.extend(_format_counts(suite_counts, color=color))
    lines.append("")
    lines.append(_c("Top Symbols", "1;37", color))
    lines.extend(_format_counts(symbol_counts, color=color))
    lines.append("")
    lines.append(_c("Relation Preview", "1;37", color))
    if relation_preview:
        lines.extend(relation_preview)
    else:
        lines.append("(none)")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    context: Dict[str, Any] = {
        "config": PipelineConfig(
            allow_punctuation=not args.no_punctuation,
            allow_whitespace=args.allow_whitespace,
            normalize_case=args.normalize,
        )
    }

    pipeline = GDk9Pipeline()
    result = pipeline.run(args.input, context=context)

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(_format_summary(result, context, color=not args.no_color))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
