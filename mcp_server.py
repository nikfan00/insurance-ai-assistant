
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Insurance Assistant")


@mcp.tool()
def check_claim_status(claim_id: str) -> str:
    """Check the status of an insurance claim."""
    claims = {
        "CLAIM-001": "Under review",
        "CLAIM-002": "Approved",
        "CLAIM-003": "Rejected"
    }

    status = claims.get(claim_id)

    if status is None:
        return f"Claim {claim_id} was not found."

    return f"Claim {claim_id} status: {status}"


if __name__ == "__main__":
    mcp.run()
