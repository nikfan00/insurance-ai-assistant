
from mcp.server.fastmcp import FastMCP
from database import get_connection, init_db

mcp = FastMCP("Insurance Assistant")

init_db()


@mcp.tool()
def check_claim_status(claim_id: str) -> str:
    """Check the status of an insurance claim."""

    with get_connection() as conn:
        claim = conn.execute(
            "SELECT status FROM claims WHERE claim_id = ?",
            (claim_id,)
        ).fetchone()

    if claim is None:
        return f"Claim {claim_id} was not found."

    return f"Claim {claim_id} status: {claim[0]}"


@mcp.tool()
def get_claim_details(claim_id: str) -> str:
    """Get details about an insurance claim."""

    with get_connection() as conn:
        claim = conn.execute(
            """
            SELECT customer, category, damage, status
            FROM claims
            WHERE claim_id = ?
            """,
            (claim_id,)
        ).fetchone()

    if claim is None:
        return f"Claim {claim_id} was not found."

    return (
        f"Customer: {claim[0]}, "
        f"Category: {claim[1]}, "
        f"Damage: {claim[2]}, "
        f"Status: {claim[3]}"
    )


@mcp.tool()
def create_claim(
    customer: str,
    category: str,
    damage: str
) -> str:
    """Create a new insurance claim."""

    with get_connection() as conn:

        last_claim = conn.execute(
            "SELECT MAX(id) FROM claims"
        ).fetchone()[0]

        next_number = (last_claim or 0) + 1
        claim_id = f"CLAIM-{next_number:03d}"

        conn.execute(
            """
            INSERT INTO claims
            (claim_id, customer, category, damage)
            VALUES (?, ?, ?, ?)
            """,
            (claim_id, customer, category, damage)
        )

    return f"Claim {claim_id} created successfully."

@mcp.tool()
def update_claim_status(claim_id: str, new_status: str) -> str:
    """Update the status of an insurance claim."""

    allowed_statuses = ["Under review", "Approved", "Rejected"]

    if new_status not in allowed_statuses:
        return "Invalid status. Use: Under review, Approved, or Rejected."

    with get_connection() as conn:
        result = conn.execute(
            """
            UPDATE claims
            SET status = ?
            WHERE claim_id = ?
            """,
            (new_status, claim_id)
        )

        if result.rowcount == 0:
            return f"Claim {claim_id} was not found."

    return f"Claim {claim_id} status updated to {new_status}."

if __name__ == "__main__":
    mcp.run()
