"""Access levels: what the server may do with the account.

Levels are cumulative. The default, payments, keeps every tool available.

The level decides which tools are registered and which writes the client
refuses. Investec grants a token every permission enabled on the API key,
whatever scope is requested, so the scopes below do not narrow what the token
can do: for read-only access at the bank, use an API key with only read
permissions enabled.
"""
import os
from enum import IntEnum


class AccessLevel(IntEnum):
    READ = 0       # accounts, balances, transactions, profiles, documents
    TRANSFERS = 1  # + transfers between your own accounts
    PAYMENTS = 2   # + saved beneficiaries: list them and pay them


_READ_SCOPES = "accounts balances transactions documents.statements documents.taxcertificates"

SCOPES = {
    AccessLevel.READ: _READ_SCOPES,
    AccessLevel.TRANSFERS: _READ_SCOPES + " transfers",
    AccessLevel.PAYMENTS: _READ_SCOPES + " transfers beneficiarypayments",
}


def tool_at(mcp, access_level: AccessLevel, level: AccessLevel):
    """Register a tool with mcp only if access_level reaches level."""
    return mcp.tool() if access_level >= level else (lambda fn: fn)


def access_level_from_env() -> AccessLevel:
    """Read INVESTEC_ACCESS_LEVEL, failing on unknown values."""
    raw = os.getenv("INVESTEC_ACCESS_LEVEL", "payments")
    try:
        return AccessLevel[raw.strip().upper()]
    except KeyError:
        raise ValueError(
            f"INVESTEC_ACCESS_LEVEL must be read, transfers or payments, not {raw!r}"
        ) from None
