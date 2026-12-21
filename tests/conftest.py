"""Shared test fixtures for switchflow_controller."""

from __future__ import annotations

import habluetooth.util as habluetooth_util
import pytest


if not hasattr(habluetooth_util, "recover_adapter"):
	def _recover_adapter(*_args, **_kwargs):
		raise RuntimeError("Unexpected call to the removed recover_adapter API")

	habluetooth_util.recover_adapter = _recover_adapter


@pytest.fixture
def auto_enable_custom_integrations() -> bool:
	"""Enable loading integrations from the local custom_components directory."""
	return True