"""Coding Brain multi-agent workflow for Antigravity's `run_workflow` tool.

Orchestrates three staged phases:
1. Impact & Architecture analysis (read-only)
2. Parallel module implementation
3. Pre-landing review & verification
"""

from typing import Any


def main(args: dict[str, Any]) -> dict[str, Any]:
    """Run the Coding Brain staged pipeline over a task and target modules."""
    task = args.get("task", "").strip()
    modules = args.get("modules", [])
    if not task:
        raise ValueError("args['task'] is required")

    with phase("1. Impact & Architecture"):
        arch = agent(
            role="Brain Architect",
            prompt=(
                f"Analyze codebase impact, callers, and architecture for:\n{task}\n\n"
                f"Target modules: {modules or 'auto-detect'}.\n"
                "Return a concise file-level plan and blast radius."
            ),
            type_name="research",
        )

    with phase("2. Implementation"):
        if modules and len(modules) > 1:
            impl_results = parallel(
                [
                    lambda m=mod: agent(
                        role=f"Brain Implementer ({m})",
                        prompt=(
                            f"Implement module '{m}' for task:\n{task}\n\n"
                            f"Follow this architecture plan:\n{arch}\n\n"
                            "Run relevant tests and report exact results."
                        ),
                        type_name="self",
                    )
                    for mod in modules
                ]
            )
        else:
            impl_results = [
                agent(
                    role="Brain Implementer",
                    prompt=(
                        f"Implement task:\n{task}\n\n"
                        f"Follow this architecture plan:\n{arch}\n\n"
                        "Run relevant tests and report exact results."
                    ),
                    type_name="self",
                )
            ]

    with phase("3. Review & Verification"):
        review = agent(
            role="Brain Reviewer",
            prompt=(
                f"Review all changes made for:\n{task}\n\n"
                f"Implementation reports:\n{impl_results}\n\n"
                "Verify security, edge cases, and test results. Return APPROVED or CHANGES_REQUIRED."
            ),
            type_name="research",
        )

    return {
        "architecture": arch,
        "implementation": impl_results,
        "review": review,
    }
