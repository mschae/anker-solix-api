"""C300AC MQTT device control methods for AnkerSolixApi.

This module contains control methods specific to the Anker C300AC (A1722) portable power station.
These methods provide comprehensive device control via MQTT commands.
C300AC devices use MQTT-only communication for control operations.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from .mqtt_device import SolixMqttDevice

if TYPE_CHECKING:
    from .api import AnkerSolixApi

# Define supported Models for this class
MODELS = ["A1722"]
# Define supported and validated controls per Model
FEATURES = {
    "realtime_trigger": MODELS,
    "ac_output_control": MODELS,
    "dc_12v_output_control": MODELS,
    "display_control": MODELS,
    "backup_charge_control": MODELS,
    "temp_unit_control": MODELS,
    "display_mode_select": MODELS,
    "light_mode_select": MODELS,
    "dc_output_mode_select": MODELS,
    "ac_output_mode_select": MODELS,
    "device_timeout_minutes": MODELS,
    "max_load": MODELS,
    "ultrafast_charging": MODELS,
}

class SolixMqttDeviceC300AC(SolixMqttDevice):
    """Define the class to handle an Anker Solix MQTT device for controls."""

    def __init__(self, api_instance: AnkerSolixApi, device_sn: str) -> None:
        """Initialize."""
        self.models = MODELS
        self.features = FEATURES
        super().__init__(api_instance=api_instance, device_sn=device_sn)