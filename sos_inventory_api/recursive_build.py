"""Recursive build utilities for SOS Inventory.

Provides functions to walk a Bill of Materials tree and execute the resulting
build transactions bottom-up (leaves before parents).
"""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from .exceptions import SOSInventoryError

if TYPE_CHECKING:
    from .client import SOSInventoryClient


def collect_builds_for_item(
    client: SOSInventoryClient, item_id: int, quantity: float
) -> list[dict]:
    """Walk the BOM tree recursively and collect all assemblies to build, bottom-up.

    Returns a list sorted deepest-first (correct build order: sub-assemblies before
    parents). Shared sub-assemblies have their quantities accumulated so each assembly
    is built exactly once with the total required quantity.

    Args:
        client: An authenticated SOSInventoryClient.
        item_id: The ID of the top-level item to build.
        quantity: How many of the top-level item to build.

    Returns:
        List of dicts, each with keys:
            ``item``      — ``{"id": int, ...}`` reference
            ``quantity``  — total quantity to build (float)
            ``bom_lines`` — list of BOM line dicts from the API
            ``depth``     — maximum depth at which this assembly appears
        Sorted by depth descending (deepest first).
    """
    accumulator: dict[int, dict] = {}

    def _collect(iid: int, qty: float, depth: int, path: frozenset) -> None:
        if iid in path:
            return  # true cycle — an item is its own ancestor
        try:
            bom_data = client.item.get_bom(iid)
        except SOSInventoryError:
            return
        inner = bom_data.get("data", {})
        if not isinstance(inner, dict):
            return
        item_ref = inner.get("item", {"id": iid})
        lines = inner.get("lines", [])
        if not lines:
            return  # leaf item — no BOM, nothing to build
        if iid in accumulator:
            accumulator[iid]["quantity"] += qty
            accumulator[iid]["depth"] = max(accumulator[iid]["depth"], depth)
        else:
            accumulator[iid] = {
                "item": item_ref,
                "quantity": qty,
                "bom_lines": lines,
                "depth": depth,
            }
        new_path = path | frozenset([iid])
        for line in lines:
            comp = line.get("componentItem")
            if comp and line.get("typeOfItem") in ("Assembly", "Kit"):
                _collect(
                    comp["id"],
                    (line.get("quantity") or 1) * qty,
                    depth + 1,
                    new_path,
                )

    _collect(item_id, quantity, 0, frozenset())
    return sorted(accumulator.values(), key=lambda x: x["depth"], reverse=True)


def execute_builds(
    client: SOSInventoryClient,
    builds: list[dict],
    build_date: str | None = None,
) -> tuple[list[dict], str | None]:
    """Create build transactions bottom-up. Rolls back all on failure.

    Args:
        client: An authenticated SOSInventoryClient.
        builds: List returned by :func:`collect_builds_for_item` (deepest first).
        build_date: Optional date string in ``YYYY-MM-DD`` format. Defaults to now.
            Time is forced to 12:00:00 to avoid UTC/Central timezone day-boundary issues.

    Returns:
        A tuple of ``(executed, error)`` where:
            ``executed`` — list of build dicts augmented with ``build_id`` and
                           ``build_number`` keys for successfully created transactions.
            ``error``    — ``None`` on full success, or an error string describing the
                           failure and how many prior builds were rolled back.
    """
    if build_date:
        date_str = f"{build_date}T12:00:00"
    else:
        date_str = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    created_ids: list[int] = []
    executed: list[dict] = []

    for build in builds:
        iid = build["item"]["id"]
        qty = build["quantity"]
        payload = {
            "number": "auto",
            "date": date_str,
            "outputs": [{"lineNumber": 1, "item": {"id": iid}, "quantity": qty}],
            "inputs": [
                {
                    "lineNumber": i + 1,
                    "item": {"id": line["componentItem"]["id"]},
                    "quantity": (line.get("quantity") or 1) * qty,
                }
                for i, line in enumerate(build["bom_lines"])
                if line.get("componentItem")
            ],
        }
        try:
            result = client.build.create(payload)
        except SOSInventoryError as exc:
            for bid in reversed(created_ids):
                try:
                    client.build.delete(bid)
                except SOSInventoryError:
                    pass
            return (
                executed,
                f"Build failed for '{build['item'].get('name')}': {exc}. "
                f"{len(created_ids)} prior build(s) rolled back.",
            )

        data = result.get("data", result) if isinstance(result, dict) else {}
        build_id = data.get("id") if isinstance(data, dict) else None
        build_number = data.get("number", "N/A") if isinstance(data, dict) else "N/A"
        if build_id:
            created_ids.append(build_id)
        executed.append({**build, "build_id": build_id, "build_number": build_number})

    return executed, None
