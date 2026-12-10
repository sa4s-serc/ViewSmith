from diagrams import Diagram, Cluster
from diagrams.programming.language import C
from diagrams.programming.language import Python
from diagrams.onprem.storage import SDCard
from diagrams.onprem.storage import NVS
from diagrams.onprem.iac import CMake
from diagrams.onprem.network import WiFi
from diagrams.onprem.database import MySQL
from diagrams.generic.network import Ethernet
from diagrams.generic.hardware import Microcontroller
from diagrams.generic.hardware import Display
from diagrams.generic.hardware import AudioDAC
from diagrams.generic.hardware import Potentiometer
from diagrams.generic.hardware import Button
from diagrams.generic.hardware import Switch
from diagrams.generic.network import EventBus
from diagrams.generic.network import MessageQueue

with Diagram("ESP32 E-Paper Alarm Clock Architecture", show=False):
    with Cluster("Hardware Layer"):
        esp32 = Microcontroller("ESP32 (LilyGO T-Display)")
        epd = Display("E-Paper SPI Interface")
        dac = AudioDAC("I2S DAC + Amp")
        sd_card = SDCard("SD Card (FATFS)")
        nv = NVS("NVS Flash")
        pots = Cluster("Input Devices")
        pot1 = Potentiometer("Knob 1 (Hours)")
        pot2 = Potentiometer("Knob 2 (Minutes)")
        btn = Button("Push Button (Stop/Snooze)")
        sw = Switch("Global Toggle")

    with Cluster("Software Layer (FreeRTOS Tasks)"):
        main_task = C("main_task.c\n(alarm.c)")
        input_task_btn = C("button_task.c")
        input_task_pot = C("pot_reading_task.c")
        input_task_cal = C("pot_calibration_task.c")
        input_task_sw = C("switch_task.c")
        render_prod = C("control_task.c\n(Producer)")
        render_cons = C("render_task.c\n(Consumer)")
        audio_task = C("sound_task.c")
        net_task = C("network_task.c\n(Wi-Fi/NTP)")

    with Cluster("Core Logic & Drivers"):
        drv_epd = C("epd.c/h\n(Driver)")
        drv_audio = C("sound.c/h\n(Driver)")
        drv_sd = C("sdcard.c/h\n(Driver)")
        drv_net = C("wifi.c/h\n(Driver)")
        logic_core = C("alarm_logic.c\n(State Machine)")
        logic_input = C("input_handler.c\n(Event Routing)")

    esp32 >> Ethernet >> epd
    esp32 >> Ethernet >> dac
    esp32 >> sd_card
    esp32 >> nv
    esp32 >> WiFi
    
    pots >> esp32
    btn >> esp32
    sw >> esp32

    esp32 >> main_task
    esp32 >> main_task

    main_task >> input_task_btn
    main_task >> input_task_pot
    main_task >> input_task_cal
    main_task >> input_task_sw
    main_task >> render_prod
    main_task >> audio_task
    main_task >> net_task

    input_task_btn >> logic_input
    input_task_pot >> logic_input
    input_task_cal >> logic_input
    input_task_sw >> logic_input
    
    render_prod >> render_cons
    render_cons >> drv_epd
    render_cons >> epd

    audio_task >> drv_audio
    drv_audio >> dac
    audio_task >> drv_sd
    drv_sd >> sd_card

    net_task >> drv_net
    drv_net >> WiFi
    net_task >> esp32

    logic_core >> main_task
    logic_input >> main_task

    esp32 >> nv
    esp32 >> sd_card

    main_task >> CMake
    CMake >> esp32

    main_task -.-> "Event Bus (ESP_EVENT)" -.-> input_task_btn
    main_task -.-> "Event Bus (ESP_EVENT)" -.-> input_task_pot
    main_task -.-> "Event Bus (ESP_EVENT)" -.-> render_prod
    main_task -.-> "Event Bus (ESP_EVENT)" -.-> audio_task
    main_task -.-> "Event Bus (ESP_EVENT)" -.-> net_task
    input_task_btn -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    input_task_pot -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    input_task_cal -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    input_task_sw -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    render_cons -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    audio_task -.-> "Event Bus (ESP_EVENT)" -.-> main_task
    net_task -.-> "Event Bus (ESP_EVENT)" -.-> main_task

    # Styling
    esp32.rep_style("filled")
    esp32.fill_color("#ffdfba")
    esp32.stroke_color("#333333")
    esp32.stroke_width(4)
    
    main_task.rep_style("rounded")
    main_task.fill_color("#e1d5e7")
    
    input_task_btn.rep_style("rounded")
    input_task_btn.fill_color("#d5e8d4")
    input_task_pot.rep_style("rounded")
    input_task_pot.fill_color("#d5e8d4")
    input_task_cal.rep_style("rounded")
    input_task_cal.fill_color("#d5e8d4")
    input_task_sw.rep_style("rounded")
    input_task_sw.fill_color("#d5e8d4")
    render_prod.rep_style("rounded")
    render_prod.fill_color("#f8cecc")
    render_cons.rep_style("rounded")
    render_cons.fill_color("#f8cecc")
    audio_task.rep_style("rounded")
    audio_task.fill_color("#dae8fc")
    net_task.rep_style("rounded")
    net_task.fill_color("#dae8fc")
    
    drv_epd.rep_style("rounded")
    drv_epd.fill_color("#fff2cc")
    drv_audio.rep_style("rounded")
    drv_audio.fill_color("#fff2cc")
    drv_sd.rep_style("rounded")
    drv_sd.fill_color("#fff2cc")
    drv_net.rep_style("rounded")
    drv_net.fill_color("#fff2cc")
    logic_core.rep_style("rounded")
    logic_core.fill_color("#fff2cc")
    logic_input.rep_style("rounded")
    logic_input.fill_color("#fff2cc")
    
    sd_card.rep_style("rounded")
    sd_card.fill_color("#c7e9c0")
    nv.rep_style("rounded")
    nv.fill_color("#c7e9c0")
    
    epd.rep_style("rounded")
    epd.fill_color("#f8cecc")
    dac.rep_style("rounded")
    dac.fill_color("#f8cecc")
    pots.rep_style("rounded")
    pots.fill_color("#d5e8d4")
    btn.rep_style("rounded")
    btn.fill_color("#d5e8d4")
    sw.rep_style("rounded")
    sw.fill_color("#d5e8d4")
    
    WiFi.rep_style("rounded")
    WiFi.fill_color("#daa520")
    CMake.rep_style("rounded")
    CMake.fill_color("#999999")