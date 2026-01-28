from __future__ import annotations

from pathlib import Path

from sigmapack_builder.builder import build_pack


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    inp = root / "data" / "sample_tagged_rules.yaml"
    out = root / "dist"
    res = build_pack(
        input_path=str(inp),
        output_dir=str(out),
        pack_name="demo-pack",
        author="DemoAuthor",
    )
    print(f"Wrote {res.rules_written} rule(s) to {res.output_dir}")
    print(f"Index: {res.pack_index_path}")


if __name__ == "__main__":
    main()
