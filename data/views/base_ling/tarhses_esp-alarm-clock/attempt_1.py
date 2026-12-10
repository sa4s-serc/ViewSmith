from graphviz import Digraph

# Create the diagram
dot = Digraph(comment='ESP Alarm Clock Architecture', format='png')
dot.attr(rankdir='TB', size='12,18', dpi='150')
dot.attr('node', fontname='Arial', fontsize='10')
dot.attr('edge', fontname='Arial', fontsize='9')

# Define node styles
dot.attr('node', shape='box', style='filled', fillcolor='#E8F0FE', color='#1A73E8', penwidth='1.5')
dot.node('main', 'ESP Alarm Clock\n[Main Application]', fillcolor='#D2E3FC', fontsize='11')
dot.node('display', 'Display Subsystem\n[IL033 e-Paper + SPI]', fillcolor='#E8F5E9', fontsize='10')
dot.node('time', 'Timekeeping\n[SNTP + WiFi]', fillcolor='#E8F5E9', fontsize='10')
dot.node('wifi', 'WiFi Connectivity\n[Auto-Reconnect + NTP]', fillcolor='#E8F5E9', fontsize='10')
dot.node('alarm', 'Alarm System\n[Potentiometer + Button]', fillcolor='#FFF3E0', fontsize='10')
dot.node('audio', 'Audio Playback\n[MP3 + I2S]', fillcolor='#F3E5F5', fontsize='10')
dot.node('pot', 'Potentiometer\n[ADC + NVS]', fillcolor='#E8F5E9', fontsize='10')
dot.node('sd', 'SD Card Storage\n[JSON + PCM]', fillcolor='#E8F5E9', fontsize='10')
dot.node('logic', 'FreeRTOS Logic\n[Task Isolation + Queues]', fillcolor='#E3F2FD', fontsize='10')
dot.node('main_c', 'main.c\n[Application Entry]', fillcolor='#BBDEFB', fontsize='10')
dot.node('cmake', 'CMakeLists\n[Build System]', fillcolor='#BBDEFB', fontsize='10')
dot.node('alarm_c', 'alarm.c/h\n[Core Control]', fillcolor='#BBDEFB', fontsize='10')
dot.node('display_c', 'display.c/h\n[Render Task]', fillcolor='#BBDEFB', fontsize='10')
dot.node('epd_c', 'epd.c/h\n[SPI Driver]', fillcolor='#BBDEFB', fontsize='10')
dot.node('image_c', 'image.c/h\n[Image Abstraction]', fillcolor='#BBDEFB', fontsize='10')
dot.node('images_c', 'images.c/h\n[External Assets]', fillcolor='#BBDEFB', fontsize='10')
dot.node('network_c', 'network.c/h\n[WiFi + SNTP]', fillcolor='#BBDEFB', fontsize='10')
dot.node('pot_c', 'pot.c/h\n[ADC + NVS]', fillcolor='#BBDEFB', fontsize='10')
dot.node('sound_c', 'sound.c/h\n[I2S Audio]', fillcolor='#BBDEFB', fontsize='10')
dot.node('storage_c', 'storage.c/h\n[NVS + SD]', fillcolor='#BBDEFB', fontsize='10')
dot.node('scripts', 'scripts/encode_images.py\n[Image Generation]', fillcolor='#F3E5F5', fontsize='10')

# Define edge styles
dot.attr('edge', color='#333333', penwidth='1')

# Main application connections
dot.edge('main_c', 'logic', 'Initializes')
dot.edge('logic', 'display', 'Event Queue')
dot.edge('logic', 'time', 'Event Queue')
dot.edge('logic', 'wifi', 'Event Queue')
dot.edge('logic', 'alarm', 'Event Queue')
dot.edge('logic', 'audio', 'Event Queue')
dot.edge('logic', 'pot', 'Event Queue')
dot.edge('logic', 'sd', 'Event Queue')

# Display subsystem
dot.edge('display_c', 'epd_c', 'Handles')
dot.edge('display_c', 'image_c', 'Reads')
dot.edge('display_c', 'logic', 'Events')

# Timekeeping
dot.edge('time', 'network_c', 'Synchronizes')

# WiFi
dot.edge('wifi', 'network_c', 'Connects')
dot.edge('network_c', 'time', 'Time Data')

# Alarm
dot.edge('alarm', 'logic', 'Events')
dot.edge('alarm', 'pot', 'Buttons')
dot.edge('alarm', 'audio', 'Triggers')

# Audio
dot.edge('audio', 'sound_c', 'Plays')
dot.edge('sound_c', 'sd', 'Loads')

# Potentiometer
dot.edge('pot', 'storage_c', 'Calibrates')

# SD Card
dot.edge('sd', 'storage_c', 'Stores')
dot.edge('sd', 'audio', 'Loads Audio')

# CMake
dot.edge('cmake', 'main_c', 'Discover')

# Image generation
dot.edge('scripts', 'image_c', 'Generates')
dot.edge('image_c', 'epd_c', 'Provides')

# Render flow
dot.edge('display_c', 'alarm_c', 'Events')

# Edge labels
dot.edge('display_c', 'epd_c', 'SPI', style='dashed', color='#666666')
dot.edge('audio', 'sound_c', 'I2S', style='dashed', color='#666666')

# Render the diagram
dot.render('esp_alarm_clock_architecture', view=True, cleanup=True)
print("Diagram generated: esp_alarm_clock_architecture.png")