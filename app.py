#!/usr/bin/env python3
import argparse
from dataclasses import dataclass
from typing import List, Dict


@dataclass
class Module:
    name: str
    purpose: str
    inputs: List[str]
    outputs: List[str]


@dataclass
class Blueprint:
    key: str
    title: str
    overview: str
    modules: List[Module]


def make_blueprints() -> Dict[str, Blueprint]:
    return {
        "aztec": Blueprint(
            key="aztec",
            title="Aztec-Inspired zk Execution Blueprint",
            overview=(
                "A high-level architecture breakdown for a zk-powered privacy execution layer, "
                "inspired by Aztec-style rollups. Focused on encrypted state, proof generation, "
                "and hybrid public-private execution."
            ),
            modules=[
                Module(
                    name="Encrypted State Manager",
                    purpose="Stores encrypted state commitments and manages private notes.",
                    inputs=["private notes", "viewing keys"],
                    outputs=["commitments", "nullifiers"],
                ),
                Module(
                    name="Prover Engine",
                    purpose="Generates zero-knowledge proofs for state transitions.",
                    inputs=["circuits", "witness data"],
                    outputs=["zk proofs"],
                ),
                Module(
                    name="Public Bridge",
                    purpose="Synchronizes L1 and L2 via root updates and verification contracts.",
                    inputs=["L1 block headers", "state roots"],
                    outputs=["L2 proofs", "verified roots"],
                ),
            ],
        ),
        "zama": Blueprint(
            key="zama",
            title="Zama-Inspired FHE Compute Blueprint",
            overview=(
                "A conceptual architecture for FHE-based encrypted compute and analytics, "
                "inspired by Zama’s tooling and cryptographic primitives."
            ),
            modules=[
                Module(
                    name="Encrypted Data Lake",
                    purpose="Stores ciphertext data for analytics without exposing plaintext.",
                    inputs=["ciphertext records"],
                    outputs=["ciphertext queries"],
                ),
                Module(
                    name="FHE Compute Node",
                    purpose="Runs computations directly on encrypted data.",
                    inputs=["ciphertext queries", "FHE keys"],
                    outputs=["ciphertext results"],
                ),
                Module(
                    name="Result Sanitizer",
                    purpose="Applies limits or thresholds before partial decryption.",
                    inputs=["ciphertext results"],
                    outputs=["bounded decrypted outputs"],
                ),
            ],
        ),
        "soundness": Blueprint(
            key="soundness",
            title="Soundness-Focused Protocol Blueprint",
            overview=(
                "A blueprint for protocol engineering with a strong emphasis on correctness, "
                "formal reasoning, and verifiable soundness guarantees."
            ),
            modules=[
                Module(
                    name="Formal Specification Core",
                    purpose="Defines protocol state, transitions, and invariants.",
                    inputs=["formal language", "invariants"],
                    outputs=["executable specification"],
                ),
                Module(
                    name="Proof Framework",
                    purpose="Hosts security proofs and guarantees soundness properties.",
                    inputs=["proof obligations", "assumptions"],
                    outputs=["machine-checked proofs"],
                ),
                Module(
                    name="Conformance Checker",
                    purpose="Validates that implementation matches the formal spec.",
                    inputs=["spec", "implementation"],
                    outputs=["conformance reports"],
                ),
            ],
        ),
    }


def format_blueprint(bp: Blueprint, verbose: bool) -> str:
    lines = []
    lines.append(f"Blueprint: {bp.title}")
    lines.append("")
    lines.append("Overview:")
    lines.append(f"  {bp.overview}")
    lines.append("")
    lines.append("Modules:")
    lines.append("")

    for i, mod in enumerate(bp.modules, start=1):
        if verbose:
            lines.append(f"{i}. {mod.name}")
            lines.append(f"   Purpose: {mod.purpose}")
            lines.append(f"   Inputs: {', '.join(mod.inputs)}")
            lines.append(f"   Outputs: {', '.join(mod.outputs)}")
            lines.append("")
        else:
            lines.append(f"{i}. {mod.name} — {mod.purpose}")

    return "\n".join(lines).rstrip() + "\n"


def list_blueprints(blueprints: Dict[str, Blueprint]) -> str:
    lines = []
    lines.append("Available architecture blueprints:")
    for key, bp in blueprints.items():
        lines.append(f"- {key}: {bp.title}")
    lines.append("")
    lines.append("Use --blueprint with one of the keys above to print details.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        prog="web3_arch_blueprints",
        description=(
            "Generate architecture blueprints for Web3 privacy and soundness systems, "
            "inspired by Aztec, Zama, and protocol soundness research."
        ),
    )
    parser.add_argument(
        "--blueprint",
        type=str,
        help="Blueprint key (aztec, zama, soundness).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show full module details including inputs and outputs.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available blueprint keys.",
    )

    args = parser.parse_args()
    blueprints = make_blueprints()

    if args.list:
        print(list_blueprints(blueprints))
        return

    if not args.blueprint:
        print("web3_arch_blueprints — architecture exploration tool")
        print("")
        print(list_blueprints(blueprints))
        print("Examples:")
        print("  python app.py --blueprint aztec")
        print("  python app.py --blueprint zama --verbose")
        return

    key = args.blueprint.lower()
    if key not in blueprints:
        print("Unknown blueprint key.")
        print("")
        print(list_blueprints(blueprints))
        return

    print(format_blueprint(blueprints[key], args.verbose))


if __name__ == "__main__":
    main()
