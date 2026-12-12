"""Trustabl scanning capability for Pydantic AI."""

from pydantic_ai_trustabl._capability import Trustabl
from pydantic_ai_trustabl._toolset import (
    TrustablFinding,
    TrustablInventory,
    TrustablScan,
    TrustablToolset,
    summarize_scan,
)

__all__ = [
    'Trustabl',
    'TrustablFinding',
    'TrustablInventory',
    'TrustablScan',
    'TrustablToolset',
    'summarize_scan',
]

ENGINE_VERSION = 'latest'
"""Default scanner release: the newest one, resolved at run time. Pass `engine_version` to pin."""
