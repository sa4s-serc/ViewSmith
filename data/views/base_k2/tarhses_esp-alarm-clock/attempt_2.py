

The error is a `NoneType` attribute error in graphviz's `quoting.py` at `identifier.partition(':')`. This happens when passing `Node` objects directly to `dot.edge()`. The cleanest fix is to always pass string node names to `edge()` calls.

```python
from graphviz import Digraph


def main():
    dot = Digraph(name="ESP_Alarm_Clock_Architecture", format="png")
    dot.attr(rankdir="TB", bgcolor="white", fontname="Helvetica")

    # Root container: ESP32 LilyGO T5 V2.3.1
    dot.node(
        "ESP32",
        "ESP32 LilyGO T5 V2.3.1\n(ESP-IDF v4.3.2 / FreeRTOS)",
        shape="box3d",
        style="rounded,filled",
        fillcolor="#e8f4f8",
        color="#1f77b4",
        fontname="Helvetica-Bold",
        fontsize="12",
        width="2.6",
        height="0.6",
    )
    dot.edge(
        "ESP32",
        "main.c",
        style="dashed",
        label="app_main() spawns tasks",
        color="#1f77b4",
        fontname="Helvetica",
        fontsize="9",
    )

    # Entry point / orchestrator
    dot.node(
        "main.c",
        "main.c\nApplication Entry Point\n(app_main)",
        shape="component",
        style="filled,rounded",
        fillcolor="#d6eaf8",
        color="#1f77b4",
        fontname="Helvetica",
        fontsize="10",
    )

    # Event bus layer
    dot.node(
        "event_bus",
        "ESP-IDF Event Bus\n(esp_event: POST / HANDLER_INSTANCE_REGISTER)",
        shape="cylinder",
        style="filled,rounded",
        fillcolor="#fcf8e3",
        color="#b7950b",
        fontname="Helvetica-Bold",
        fontsize="10",
    )

    # --- Alarm subsystem ---
    dot.node(
        "alarm_mod",
        "alarm.c\nAlarm Scheduling\n- alarm_match / snooze (5 min)\n- button/switch tasks",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "alarm_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("alarm_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9", label="events")

    dot.node(
        "alarm_queue",
        "alarm_queue\n+ button_queue\n+ binary semaphore\n(producer-consumer)",
        shape="cylinder",
        style="filled",
        fillcolor="#c8e6c9",
        color="#2e7d32",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.edge("alarm_mod", "alarm_queue", style="dotted", color="#2e7d32", fontsize="9", label="queues")
    dot.edge("alarm_queue", "event_bus", style="dotted", color="#2e7d32", fontsize="9", label="alarm_changed")

    # --- Display subsystem ---
    dot.node(
        "display_mod",
        "display.c\nTwo-Task System\n- control (event accumulation)\n- render (e-paper draw)",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "display_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("display_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9", label="events")
    dot.edge("display_mod", "alarm_mod", style="dotted", color="#2e7d32", fontsize="9", label="alarm_changed")
    dot.edge("display_mod", "pot_mod", style="dotted", color="#2e7d32", fontsize="9", label="pot_changed")
    dot.edge("display_mod", "network_mod", style="dotted", color="#2e7d32", fontsize="9", label="wifi_changed")

    dot.node(
        "display_render",
        "display_render\n(122x250 virtual image)",
        shape="cylinder",
        style="filled",
        fillcolor="#c8e6c9",
        color="#2e7d32",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.edge("display_mod", "display_render", style="dotted", color="#2e7d32", fontsize="9", label="render queue")

    # --- Potentiometer subsystem ---
    dot.node(
        "pot_mod",
        "pot.c\nPotentiometer Reading\n- pot_reading task\n- pot_calibration (NVS persist)",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "pot_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("pot_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9", label="pot_changed")
    dot.edge("pot_mod", "display_mod", style="dotted", color="#2e7d32", fontsize="9", label="pot_changed")

    # --- Network subsystem ---
    dot.node(
        "network_mod",
        "network.c\nWi-Fi + NTP\n- JSON config load (config.json)\n- auto-reconnect\n- timezone",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "network_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("network_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9", label="wifi_changed / time_sync")

    # --- Sound subsystem ---
    dot.node(
        "sound_mod",
        "sound.c\nI2S DAC Ring Player\n- random ringing 8-bit PCM\n- ALARM_EVENT_STARTED / STOPPED",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "sound_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("sound_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9", label="ALARM_EVENT_STARTED/STOPPED")
    dot.edge("event_bus", "sound_mod", style="dotted", color="#2e7d32", fontsize="9", label="events")

    # --- Storage subsystem ---
    dot.node(
        "storage_mod",
        "storage.c / config.h\nFS utilities (FAT mount)\nNVS-backed calibration\nPin mappings / paths",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("main.c", "storage_mod", style="dotted", color="#2e7d32", fontsize="9")

    # --- Supporting modules ---
    dot.node(
        "epd_mod",
        "epd.c\nLow-level EPD Controller\n(bit-banged GPIO SPI)",
        shape="component",
        style="filled,rounded",
        fillcolor="#f3e5f5",
        color="#6a1b9a",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("display_render", "epd_mod", style="dotted", color="#6a1b9a", fontsize="9", label="draw")

    dot.node(
        "images_mod",
        "images.c\nAuto-generated bitmaps\n(digits, bell, wifi icons)",
        shape="component",
        style="filled,rounded",
        fillcolor="#f3e5f5",
        color="#6a1b9a",
        fontname="Helvetica-Bold",
        fontsize="10",
    )
    dot.edge("display_render", "images_mod", style="dotted", color="#6a1b9a", fontsize="9", label="assets")

    # Hardware resources
    dot.node(
        "hw_pot",
        "2 x Potentiometers\n(hours, minutes)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.node(
        "hw_buttons",
        "Buttons\n(stop / snooze-hold / calibrate)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.node(
        "hw_display",
        "2.13\" E-Paper Display\n(122x250)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.node(
        "hw_sd",
        "SD Card\n(ringings/, config.json)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.node(
        "hw_i2s",
        "I2S DAC\n(ring audio output)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.node(
        "hw_wifi",
        "Wi-Fi",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="9",
    )

    # Hardware connections
    dot.edge("hw_pot", "pot_mod", style="dotted", color="#e65100", fontsize="9", label="ADC")
    dot.edge("hw_buttons", "alarm_mod", style="dotted", color="#e65100", fontsize="9", label="GPIO / ISR")
    dot.edge("hw_display", "display_render", style="dotted", color="#e65100", fontsize="9", label="control")
    dot.edge("hw_sd", "storage_mod", style="dotted", color="#e65100", fontsize="9", label="FAT mount")
    dot.edge("hw_sd", "sound_mod", style="dotted", color="#e65100", fontsize="9", label="random PCM")
    dot.edge("hw_i2s", "sound_mod", style="dotted", color="#e65100", fontsize="9", label="i2s_write_expand")
    dot.edge("hw_wifi", "network_mod", style="dotted", color="#e65100", fontsize="9", label="Wi-Fi")
    dot.edge("network_mod", "hw_wifi", style="dotted", color="#e65100", fontsize="9", label="")

    # NVS persistence
    dot.node(
        "nvs",
        "NVS (non-volatile storage)\ncalibration persistence",
        shape="cylinder",
        style="filled",
        fillcolor="#d7ccc8",
        color="#6d4c41",
        fontname="Helvetica",
        fontsize="9",
    )
    dot.edge("pot_mod", "nvs", style="dotted", color="#6d4c41", fontsize="9", label="store / load")
    dot.edge("nvs", "pot_mod", style="dotted", color="#6d4c41", fontsize="9", label="")

    # Legend
    dot.node(
        "legend",
        "LEGEND\n"
        "  [component] = subsystem module\n"
        "  [cylinder] = queue / event bus / storage\n"
        "  [ellipse] = hardware resource\n"
        "  arrows = data / control flow / events\n"
        "  dotted = event-driven (ESP-IDF esp_event)\n"
        "  solid = hardware I/O",
        shape="note",
        style="filled",
        fillcolor="#f5f5f5",
        color="#777777",
        fontname="Helvetica",
        fontsize="8",
    )

    dot.node(
        "title",
        "ESP Alarm Clock - Event-Driven RTOS Architecture\n"
        "Task-per-concern design; no shared mutable state between subsystems",
        shape="plaintext",
        fontname="Helvetica-Bold",
        fontsize="14",
    )

    dot.render("/tmp/esp_alarm_clock_architecture", cleanup=False)


if __name__ == "__main__":
    main()
```