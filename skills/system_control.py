# skills/system_control.py

import psutil


def cpu_usage():

    return (
        f"CPU usage is "
        f"{psutil.cpu_percent()} percent"
    )


def ram_usage():

    ram = (
        psutil.virtual_memory()
        .percent
    )

    return (
        f"RAM usage is "
        f"{ram} percent"
    )


def battery_status():

    battery = psutil.sensors_battery()

    if battery:

        return (
            f"Battery is "
            f"{battery.percent} percent"
        )

    return "Battery info unavailable"