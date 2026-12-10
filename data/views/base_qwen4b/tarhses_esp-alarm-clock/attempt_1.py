from diagrams import Cluster, Diagram
from diagrams.aws.iot import Freertos
from diagrams.programming.language import C
from diagrams.programming.framework import FreeRTOS
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Document

# Define the main diagram
with Diagram("ESP32 Alarm Clock Architecture", render=True, scale=1.2, show_labels=True):
    
    # Hardware Cluster
    hw_cluster = Cluster("Hardware Layer", "ESP32 T5 V2.3.1")
    
    # Components
    epd_display = "e-Paper Display"
    i2s_dac = "I2S DAC"
    sd_card = "SD Card"
    nvs_flash = "NVS Flash"
    adc_potentiometer = "Dual-Potentiometer (24-bit ADC)"
    toggle_switch = "Toggle Switch"
    button = "Button"
    wifi_module = "Wi-Fi Module"

    # Process Cluster
    proc_cluster = Cluster("Process Layer (FreeRTOS)", "main/ directory")
    
    main_task = "main_task (1Hz Tick)"
    button_task = "button_task (Input)"
    switch_task = "switch_task (Config)"
    network_task = "network_task (SNTP)"
    sound_task = "sound_task (Audio)"
    render_task = "render_task (UI)"
    pot_task = "potentiometers_task (ADC)"
    
    # Subsystem Clusters
    alarm_logic = Cluster("Subsystem: Alarm Logic", "main/alarm.c/h")
    display_ui = Cluster("Subsystem: UI & Display", "main/display.c/h")
    input_hw = Cluster("Subsystem: Input & Config", "main/pot.c/h")
    network_conn = Cluster("Subsystem: Network", "main/network.c/h")
    audio_play = Cluster("Subsystem: Audio", "main/sound.c/h")
    epd_driver = Cluster("Subsystem: EPD Driver", "main/epd.c/h")
    image_pack = Cluster("Subsystem: Image Packing", "main/image.c/h")
    build_script = Cluster("Build & Assets", "scripts/encode_images.py")
    
    # Nodes
    hw_cluster.add(epd_display)
    hw_cluster.add(i2s_dac)
    hw_cluster.add(sd_card)
    hw_cluster.add(nvs_flash)
    hw_cluster.add(adc_potentiometer)
    hw_cluster.add(toggle_switch)
    hw_cluster.add(button)
    hw_cluster.add(wifi_module)
    
    proc_cluster.add(main_task)
    proc_cluster.add(button_task)
    proc_cluster.add(switch_task)
    proc_cluster.add(network_task)
    proc_cluster.add(sound_task)
    proc_cluster.add(render_task)
    proc_cluster.add(pot_task)
    
    alarm_logic.add("Core Timer Logic")
    display_ui.add("Render Task")
    input_hw.add("ADC Normalization")
    network_conn.add("SNTP Sync")
    audio_play.add("Ringtone Playback")
    epd_driver.add("SPI Comm")
    image_pack.add("Bit-Packing")
    build_script.add("Image Encoder")
    
    # Connections - Hardware to Process
    InputOutput(adc_potentiometer, pot_task, label="Raw ADC")
    InputOutput(toggle_switch, switch_task, label="Toggle Event")
    InputOutput(button, button_task, label="Press Event")
    InputOutput(wifi_module, network_task, label="Wi-Fi Conn")
    InputOutput(i2s_dac, sound_task, label="Audio Stream")
    InputOutput(epd_display, render_task, label="Update Request")
    
    # Connections within Process Cluster (Task Isolation)
    StartEnd(midpoint=1, direction="right", text="main_task", label="1Hz Tick")
    StartEnd(midpoint=1, direction="left", text="pot_task", label="ADC Loop")
    StartEnd(midpoint=1, direction="right", text="network_task", label="SNTP Loop")
    StartEnd(midpoint=1, direction="left", text="sound_task", label="Audio Stream")
    StartEnd(midpoint=1, direction="right", text="render_task", label="UI Loop")
    StartEnd(midpoint=1, direction="left", text="button_task", label="Event Handler")
    StartEnd(midpoint=1, direction="right", text="switch_task", label="Config Handler")
    
    # Event-Driven Flow: Hardware -> Task -> Subsystem
    # Button/ADC -> main_task -> Alarm Logic
    Decision(adc_potentiometer, pot_task, label="Normalized")
    Decision(wifi_module, network_task, label="Status")
    
    # Alarm Logic -> Render
    InputOutput(alarm_logic, render_task, label="Alarm Event")
    InputOutput(alarm_logic, sound_task, label="Start Alarm")
    
    # Render -> EPD
    InputOutput(render_task, epd_driver, label="Buffer Update")
    
    # Audio
    InputOutput(sound_task, i2s_dac, label="PCM Data")
    
    # Storage
    InputOutput(sd_card, audio_play, label="Ringtone List")
    InputOutput(sd_card, network_conn, label="Config JSON")
    InputOutput(nvs_flash, input_hw, label="Calibration Data")
    
    # Build Process
    InputOutput(build_script, image_pack, label="Generate Arrays")
    InputOutput(image_pack, display_ui, label="Image Assets")
    
    # Event Queue Visualization (Abstract)
    C("ESP_EVENT_BASE", shape="cylinder", style="filled,color=gray")
    InputOutput(button_task, C("ESP_EVENT_BASE"), label="Post Event")
    InputOutput(network_task, C("ESP_EVENT_BASE"), label="Post Event")
    InputOutput(pot_task, C("ESP_EVENT_BASE"), label="Post Event")
    InputOutput(C("ESP_EVENT_BASE"), main_task, label="TICK/ALARM")
    InputOutput(C("ESP_EVENT_BASE"), render_task, label="DISPLAY")

with Diagram("Build Pipeline", render=True, scale=1.2, show_labels=True):
    # Show how images are prepared before inclusion
    InputOutput("PNG Files", build_script, label="Source Images")
    InputOutput(build_script, image_pack, label="C Arrays")
    InputOutput(image_pack, display_ui, label="Embedded Assets")