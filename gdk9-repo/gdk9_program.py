"""GDk9 Cognitive Kernel Program
================================

A fast, readable kernel for mapping symbols (letters, digits, function keys)
into numeric vectors and descriptions. Includes a small CLI for quick
inspection and a clean API for integration.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Dict, Iterable, List, Mapping, Optional, Tuple


@dataclass(frozen=True)
class SymbolVector:
    symbol: str
    value: float
    description: str
    is_upper: bool = False
    is_lower: bool = False
    is_digit: bool = False
    is_function: bool = False


class GDK9Error(ValueError):
    pass


class GDK9:
    """Generalized Direct Knowledge kernel."""

    _uppercase_vectors: Dict[str, Tuple[float, str]] = {
        "A": (1.000, "Confidence, independence, courage, leadership"),
        "B": (0.985, "Relationships, teamwork, cooperation"),
        "C": (0.971, "Creative self-expression, inspiration"),
        "D": (0.956, "Pragmatism, security, focus"),
        "E": (0.941, "Entertainment, imagination, curiosity"),
        "F": (0.927, "Family, nurture, compassion"),
        "G": (0.912, "Intuition, instinct, purpose"),
        "H": (0.897, "Business success, material accumulation"),
        "I": (0.882, "Tolerance, philanthropy, humanitarianism"),
        "J": (0.868, "Wholeness, self-determination, exploration"),
        "K": (0.853, "Charisma, spirituality, relationships"),
        "L": (0.838, "Inspiration, exploration, optimism"),
        "M": (0.824, "Focus, pragmatism, self-reliance"),
        "N": (0.809, "Adventure, curiosity, independence"),
        "O": (0.794, "Patience, responsibility, curiosity"),
        "P": (0.780, "Scientific knowledge, spiritual wisdom"),
        "Q": (0.765, "Efficiency, realism, introspection"),
        "R": (0.750, "Tolerance, efficiency, realism"),
        "S": (0.736, "Independence, self-reliance"),
        "T": (0.721, "Relationships, companionship, teamwork"),
        "U": (0.706, "Inspiration, optimism"),
        "V": (0.691, "Honesty, reliability, efficiency"),
        "W": (0.677, "Creative self-expression, imagination"),
        "X": (0.662, "Family, nurturing, security"),
        "Y": (0.647, "Wisdom, intuition, sensitivity"),
        "Z": (0.633, "Organization, peacemaking, efficiency"),
    }

    _lowercase_vectors: Dict[str, Tuple[float, str]] = {
        "a": (0.953, "Adaptive confidence—independence’s quiet evolution"),
        "b": (0.944, "Fluid relationships—cooperative intuition"),
        "c": (0.938, "Expressive inspiration—tolerant optimism"),
        "d": (0.933, "Pragmatic security—persevering focus"),
        "e": (0.929, "Imaginative freedom—curious entertainment"),
        "f": (0.927, "Nurturing harmony—compassion’s responsive flow"),
        "g": (0.924, "Instinctive purpose—introspective wisdom"),
        "h": (0.920, "Accumulating efficiency—organized business"),
        "i": (0.915, "Idealistic compassion—humanitarian tolerance"),
        "j": (0.909, "Exploratory wholeness—potential’s adaptation"),
        "k": (0.900, "Charismatic companionship—spiritual dynamism"),
        "l": (0.888, "Optimistic inspiration—expressive exploration"),
        "m": (0.874, "Self-reliant creativity—pragmatic industry"),
        "n": (0.856, "Independent adventure—curious pragmatism"),
        "o": (0.835, "Responsible curiosity—patient nurturing"),
        "p": (0.813, "Intuitive wisdom—spiritual independence"),
        "q": (0.788, "Introspective realism—efficient balance"),
        "r": (0.762, "Realistic compassion—tolerant self-determination"),
        "s": (0.736, "Self-reliant energy—independent starter"),
        "t": (0.709, "Companionate negotiation—teamwork’s adaptation"),
        "u": (0.683, "Optimistic creativity—inspirational independence"),
        "v": (0.658, "Reliable honesty—efficient builder"),
        "w": (0.636, "Witty imagination—diplomatic freedom"),
        "x": (0.615, "Secure idealism—nurturing companionship"),
        "y": (0.597, "Sensitive intuition—wise curiosity"),
        "z": (0.583, "Efficient peacemaking—organized realism"),
    }

    _digit_vectors: Dict[str, Tuple[float, str]] = {
        "0": (0.618, "Infinite potential, wholeness, the void’s embrace"),
        "1": (1.000, "Leadership, new beginnings, independence"),
        "2": (0.962, "Balance, duality, cooperation"),
        "3": (0.924, "Creativity, communication, joy"),
        "4": (0.885, "Stability, structure, discipline"),
        "5": (0.847, "Freedom, adventure, change"),
        "6": (0.809, "Harmony, nurturing, responsibility"),
        "7": (0.771, "Spirituality, introspection, wisdom"),
        "8": (0.733, "Power, abundance, karma"),
        "9": (0.694, "Completion, compassion, humanitarianism"),
    }

    _function_vectors: Dict[str, Tuple[float, str]] = {
        "F1": (0.971, "Help, guidance"),
        "F2": (0.943, "Rename/edit"),
        "F3": (0.914, "Search/find"),
        "F4": (0.886, "Close/repeat"),
        "F5": (0.857, "Refresh/reload"),
        "F6": (0.829, "Next pane/switch"),
        "F7": (0.800, "Spell check/thesaurus"),
        "F8": (0.771, "Extend selection"),
        "F9": (0.743, "Macro/execute"),
        "F10": (0.714, "Menu access"),
        "F11": (0.686, "Full screen"),
        "F12": (0.657, "Save/print"),
    }

    _all_vectors: Dict[str, SymbolVector] = {}
    for _symbol, (_value, _desc) in _uppercase_vectors.items():
        _all_vectors[_symbol] = SymbolVector(_symbol, _value, _desc, is_upper=True)
    for _symbol, (_value, _desc) in _lowercase_vectors.items():
        _all_vectors[_symbol] = SymbolVector(_symbol, _value, _desc, is_lower=True)
    for _symbol, (_value, _desc) in _digit_vectors.items():
        _all_vectors[_symbol] = SymbolVector(_symbol, _value, _desc, is_digit=True)
    for _symbol, (_value, _desc) in _function_vectors.items():
        _all_vectors[_symbol] = SymbolVector(_symbol, _value, _desc, is_function=True)

    def get(self, symbol: str) -> SymbolVector:
        if symbol not in self._all_vectors:
            raise GDK9Error(f"Unknown symbol '{symbol}'.")
        return self._all_vectors[symbol]

    def get_value(self, symbol: str) -> float:
        return self.get(symbol).value

    def describe(self, symbol: str) -> str:
        return self.get(symbol).description

    def word_vector(self, text: str) -> float:
        values = self.sequence_values(self._tokenize(text))
        if not values:
            return 0.0
        return sum(values) / len(values)

    def sequence_values(self, sequence: Iterable[str]) -> List[float]:
        values: List[float] = []
        for sym in sequence:
            vec = self._all_vectors.get(sym)
            if vec is not None:
                values.append(vec.value)
        return values

    def similarity(self, word1: str, word2: str) -> float:
        seq1 = [c for c in self._tokenize(word1) if c in self._all_vectors]
        seq2 = [c for c in self._tokenize(word2) if c in self._all_vectors]
        length = min(len(seq1), len(seq2))
        if length == 0:
            return 0.0
        diffs = [abs(self._all_vectors[seq1[i]].value - self._all_vectors[seq2[i]].value) for i in range(length)]
        mean_diff = sum(diffs) / length
        max_diff = 1.000 - 0.583
        return max(0.0, 1.0 - (mean_diff / max_diff))

    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into symbols, keeping function keys like F10."""
        tokens: List[str] = []
        i = 0
        while i < len(text):
            if text[i] == "F" and i + 1 < len(text) and text[i + 1].isdigit():
                j = i + 1
                while j < len(text) and text[j].isdigit():
                    j += 1
                fkey = text[i:j]
                tokens.append(fkey)
                i = j
                continue
            tokens.append(text[i])
            i += 1
        return tokens


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="GDk9 cognitive kernel")
    parser.add_argument("text", help="Input text for vectorization")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--similarity", nargs=1, metavar="TEXT", help="Compare with another text")
    parser.add_argument("--no-color", action="store_true", help="Disable color output")
    return parser


def _c(text: str, code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"\x1b[{code}m{text}\x1b[0m"


def _format_table(rows: List[Tuple[str, float, str]], color: bool) -> str:
    if not rows:
        return "(no recognized symbols)"
    col1 = max(len(r[0]) for r in rows)
    col2 = max(len(f"{r[1]:.3f}") for r in rows)
    header = f"{'SYMBOL'.ljust(col1)}  {'VALUE'.ljust(col2)}  DESCRIPTION"
    lines = [_c(header, "1;37", color)]
    for sym, val, desc in rows:
        sym_c = _c(sym.ljust(col1), "36", color)
        val_c = _c(f"{val:.3f}".ljust(col2), "33", color)
        lines.append(f"{sym_c}  {val_c}  {desc}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    args = _build_parser().parse_args(argv)
    kernel = GDK9()

    tokens = kernel._tokenize(args.text)
    rows = []
    for t in tokens:
        vec = kernel._all_vectors.get(t)
        if vec is not None:
            rows.append((t, vec.value, vec.description))
    unknown = [t for t in tokens if t not in kernel._all_vectors]

    values = [r[1] for r in rows]
    result = {
        "word_vector": kernel.word_vector(args.text),
        "tokens": len(tokens),
        "recognized": len(rows),
        "unknown": len(unknown),
        "min_value": min(values) if values else 0.0,
        "max_value": max(values) if values else 0.0,
        "avg_value": (sum(values) / len(values)) if values else 0.0,
    }

    if args.similarity:
        result["similarity"] = kernel.similarity(args.text, args.similarity[0])

    if args.json:
        print(json.dumps({"summary": result, "tokens": rows, "unrecognized": unknown}, indent=2))
    else:
        color = not args.no_color
        print(_c("GDK9 KERNEL SUMMARY", "1;36", color))
        print("")
        print(_c("Overview", "1;37", color))
        print(f"Word Vector: {result['word_vector']:.3f}")
        print(f"Tokens:      {result['tokens']}")
        print(f"Recognized:  {result['recognized']}")
        print(f"Unknown:     {result['unknown']}")
        print(f"Min Value:   {result['min_value']:.3f}")
        print(f"Max Value:   {result['max_value']:.3f}")
        print(f"Avg Value:   {result['avg_value']:.3f}")
        if "similarity" in result:
            print(f"Similarity:  {result['similarity']:.3f}")
        print("")
        print(_c("Token Details", "1;37", color))
        print(_format_table(rows, color=color))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
