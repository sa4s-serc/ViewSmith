from graphviz import Digraph


def main():
    dot = Digraph(name="ESP_Alarm_Clock_Architecture", format="png")
    # Box-and-arrows style: hierarchical layout with clear layering
    dot.attr(rankdir="TB", bgcolor="white", fontname="Helvetica", splines="true")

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
        width="2.4",
        height="0.55",
    )

    # Entry point / orchestrator
    dot.node(
        "main.c",
        "main.c\nApplication Entry Point\n(app_main)",
        shape="component",
        style="filled,rounded",
        fillcolor="#d6eaf8",
        color="#1f77b4",
        fontname="Helvetica-Bold",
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
        "alarm.c\nAlarm Scheduling\n- clock ticking, alarm match, 5-min snooze\n- button/switch tasks",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "alarm_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("alarm_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9")

    dot.node(
        "alarm_queue",
        "alarm_queue\n+ button_queue\n+ binary semaphore\n(producer-consumer)",
        shape="cylinder",
        style="filled",
        fillcolor="#c8e6c9",
        color="#2e7d32",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.edge("alarm_mod", "alarm_queue", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("alarm_queue", "event_bus", style="dotted", color="#2e7d32", fontsize="9")

    # --- Display subsystem ---
    dot.node(
        "display_mod",
        "display.c\nTwo-Task System\n- control: event accumulation (100ms debounce)\n- render: e-paper image draw",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "display_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("display_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9")

    dot.node(
        "display_render",
        "display_render\n(122x250 virtual image)",
        shape="cylinder",
        style="filled",
        fillcolor="#c8e6c9",
        color="#2e7d32",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.edge("display_mod", "display_render", style="dotted", color="#2e7d32", fontsize="9")

    # --- Potentiometer subsystem ---
    dot.node(
        "pot_mod",
        "pot.c\nPotentiometer Reading\n- pot_reading task\n- pot_calibration (NVS persist)",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "pot_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("pot_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9")

    # --- Network subsystem ---
    dot.node(
        "network_mod",
        "network.c\nWi-Fi + NTP\n- JSON config load (config.json)\n- auto-reconnect\n- timezone",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "network_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("network_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9")

    # --- Sound subsystem ---
    dot.node(
        "sound_mod",
        "sound.c\nI2S DAC Ring Player\n- random 8-bit PCM from SD card\n- ALARM_EVENT_STARTED / ALARM_EVENT_STOPPED loop",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "sound_mod", style="dotted", color="#2e7d32", fontsize="9")
    dot.edge("sound_mod", "event_bus", style="dotted", dir="both", color="#2e7d32", fontsize="9")

    # --- Supporting modules ---
    dot.node(
        "epd_mod",
        "epd.c\nLow-level EPD Controller\n(bit-banged GPIO SPI)",
        shape="component",
        style="filled,rounded",
        fillcolor="#f3e5f5",
        color="#6a1b9a",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("display_render", "epd_mod", style="dotted", color="#6a1b9a", fontsize="8")

    dot.node(
        "images_mod",
        "images.c\nAuto-generated bitmaps\n(digits, bell, wifi icons)",
        shape="component",
        style="filled,rounded",
        fillcolor="#f3e5f5",
        color="#6a1b9a",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("display_render", "images_mod", style="dotted", color="#6a1b9a", fontsize="8")

    # Storage / persistence
    dot.node(
        "storage_mod",
        "storage.c / config.h\nFS utilities (FAT mount)\nPin mappings / paths",
        shape="component",
        style="filled,rounded",
        fillcolor="#e8f5e9",
        color="#2e7d32",
        fontname="Helvetica-Bold",
        fontsize="9",
    )
    dot.edge("main.c", "storage_mod", style="dotted", color="#2e7d32", fontsize="9")

    dot.node(
        "nvs",
        "NVS (non-volatile storage)\ncalibration persistence",
        shape="cylinder",
        style="filled",
        fillcolor="#d7ccc8",
        color="#6d4c41",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.edge("pot_mod", "nvs", style="dotted", color="#6d4c41", fontsize="8")

    # Hardware resources
    dot.node(
        "hw_pot",
        "2 x Potentiometers\n(hours, minutes)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.node(
        "hw_buttons",
        "Buttons\n(stop / snooze-hold / calibrate)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.node(
        "hw_display",
        "2.13\" E-Paper Display\n(122x250)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.node(
        "hw_sd",
        "SD Card\n(ringings/ + config.json)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.node(
        "hw_i2s",
        "I2S DAC\n(ring audio output)",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )
    dot.node(
        "hw_wifi",
        "Wi-Fi",
        shape="ellipse",
        style="filled",
        fillcolor="#ffe0b2",
        color="#e65100",
        fontname="Helvetica",
        fontsize="8",
    )

    # Hardware connections (solid = hardware I/O)
    dot.edge("hw_pot", "pot_mod", color="#e65100", fontsize="8")
    dot.edge("hw_buttons", "alarm_mod", color="#e65100", fontsize="8")
    dot.edge("hw_display", "display_render", color="#e65100", fontsize="8")
    dot.edge("hw_sd", "storage_mod", color="#e65100", fontsize="8")
    dot.edge("hw_sd", "sound_mod", color="#e65100", fontsize="8")
    dot.edge("hw_i2s", "sound_mod", color="#e65100", fontsize="8")
    dot.edge("hw_wifi", "network_mod", color="#e65100", fontsize="8")

    # Legend
    dot.node(
        "legend",
        "LEGEND\n"
        "  [component] = subsystem module\n"
        "  [cylinder] = queue / event bus / storage\n"
        "  [ellipse]   = hardware resource\n"
        "  dotted arrows = data / control flow / events (ESP-IDF esp_event)\n"
        "  solid arrows  = hardware I/O",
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
        fontsize="13",
    )

    dot.render("/tmp/esp_alarm_clock_architecture", cleanup=False)


if __name__ == "__main__":
    main()