"""Isolated MACORAG RL-v2 MAPPO implementation.

The package owns its data adapter, prompt contract, unified retriever, vLLM
rollout client, MAPPO learner, checkpointing, configuration and launch script.
"""

from .mappo import (
    assign_shared_trajectory_advantages,
    clipped_value_loss,
    compute_gae,
    mappo_actor_loss,
)
from .mappo_types import AgentRole, Episode, MAPPOTransition, RLSample

__all__ = [
    "AgentRole",
    "Episode",
    "MAPPOTransition",
    "RLSample",
    "clipped_value_loss",
    "compute_gae",
    "assign_shared_trajectory_advantages",
    "mappo_actor_loss",
]
