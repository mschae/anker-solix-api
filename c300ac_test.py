#!/usr/bin/env python3
"""Example: C1000X MQTT integration with monitoring and control."""

import asyncio
import logging

from aiohttp import ClientSession
from api.api import AnkerSolixApi  # pylint: disable=no-name-in-module
from api.mqtt_c300ac import SolixMqttDeviceC300AC  # pylint: disable=no-name-in-module
import common

_LOGGER: logging.Logger = logging.getLogger(__name__)
CONSOLE: logging.Logger = common.CONSOLE

CONSOLE.handlers[0].setLevel(logging.DEBUG)

async def main():
    """Main example demonstrating C1000X MQTT integration."""
    async with ClientSession() as websession:
        # Initialize API
        myapi = AnkerSolixApi(
            common.user(), common.password(), common.country(), websession, _LOGGER
        )

        # Update device information
        CONSOLE.info("Checking for C300AC devices...")
        await myapi.update_sites()
        await myapi.update_device_details()

        # Find C300AC device
        device_sn = None
        for sn, device in myapi.devices.items():
            if device.get("device_pn") == "A1722":
                device_sn = sn
                CONSOLE.info(f"Found C300AC device: {sn}")
                break

        if not device_sn:
            CONSOLE.info("No A1722 device found")
            return

        device = SolixMqttDeviceC300AC(api_instance=myapi, device_sn=device_sn)

        CONSOLE.info("Starting MQTT session for device %s", device_sn)

                # Start MQTT session for real-time data
        mqtt_session = await myapi.startMqttSession()

        while not mqtt_session.client.is_connected():
            CONSOLE.info("Client not yet connected, waiting...")
            await asyncio.sleep(1)

        if not mqtt_session:
            CONSOLE.info("Failed to start MQTT session")
            return

        CONSOLE.info("MQTT session started for device %s: %s", device_sn, mqtt_session.client.is_connected())
        CONSOLE.info("Enabling real-time data trigger for device %s", device_sn)

        # Enable real-time data trigger if needed
        if True: #device.realtime_trigger(timeout=300):
            CONSOLE.info("Real-time data trigger sent")
        else:
            CONSOLE.info("Could not trigger real-time data")
            return

        # Monitor MQTT data every second
        while True:
            await asyncio.sleep(1)
            mqtt_data = device.get_status()
            CONSOLE.info(f"MQTT Data: {mqtt_data.items()}")




if __name__ == "__main__":
    try:
        asyncio.run(main(), debug=False)
    except Exception as err:  # pylint: disable=broad-exception-caught  # noqa: BLE001
        CONSOLE.info(f"{type(err)}: {err}")