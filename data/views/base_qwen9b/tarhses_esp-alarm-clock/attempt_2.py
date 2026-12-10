from diagrams import Diagram, Cluster
from diagrams.programming.language import C
from diagrams.onprem.storage import SDCard
from diagrams.onprem.storage import NVS
from diagrams.onprem.network import WiFi
from diagrams.generic.network import Ethernet
from diagrams.generic.hardware import Microcontroller
from diagrams.generic.hardware import Display
from diagrams.generic.hardware import AudioDAC
from diagrams.generic.hardware import Potentiometer
from diagrams.generic.hardware import Button
from diagrams.generic.hardware import Switch
from diagrams.onprem.iac import CMake

with Diagram("ESP32 E-Paper Alarm Clock Architecture", show=False, direction="TB", scale=0.8):
    # Hardware Layer
    with Cluster("Hardware Layer"):
        esp32 = Microcontroller("ESP32\n(LilyGO T-Display)")
        epd = Display("E-Paper\n(SPI Interface)")
        dac = AudioDAC("I2S DAC +\nAmp")
        sd_card = SDCard("SD Card\n(FATFS)")
        nv = NVS("NVS Flash")
        
        with Cluster("Input Devices"):
            pot1 = Potentiometer("Knob 1\n(Hours)")
            pot2 = Potentiometer("Knob 2\n(Minutes)")
            btn = Button("Push Button\n(Stop/Snooze)")
            sw = Switch("Global Toggle")
            inputs = [pot1, pot2, btn, sw]

    # Software Layer (FreeRTOS Tasks)
    with Cluster("FreeRTOS Tasks"):
        main_task = C("main_task.c\n(System Heartbeat)")
        input_task_btn = C("btn_task.c")
        input_task_pot = C("pot_task.c")
        input_task_cal = C("cal_task.c")
        input_task_sw = C("sw_task.c")
        render_prod = C("ctrl_task.c\n(Producer)")
        render_cons = C("render_task.c\n(Consumer)")
        audio_task = C("audio_task.c")
        net_task = C("net_task.c\n(WiFi/NTP)")
        tasks = [main_task, input_task_btn, input_task_pot, input_task_cal, 
                 input_task_sw, render_prod, render_cons, audio_task, net_task]

    # Core Logic & Drivers
    with Cluster("Logic & Drivers"):
        drv_epd = C("drv_epd.c")
        drv_audio = C("drv_audio.c")
        drv_sd = C("drv_sd.c")
        drv_net = C("drv_wifi.c")
        logic_core = C("alarm_logic.c\n(State Machine)")
        logic_input = C("event_router.c")
        drivers = [drv_epd, drv_audio, drv_sd, drv_net]
        logic = [logic_core, logic_input]

    # Build System
    cmake = CMake("CMake\n(ESP-IDF)")

    # Connections: Hardware
    esp32 >> Ethernet >> epd
    esp32 >> Ethernet >> dac
    esp32 >> sd_card
    esp32 >> nv
    esp32 >> WiFi
    
    for inp in inputs:
        inp >> esp32

    # Connections: Task to Task & Logic
    main_task >> input_task_btn
    main_task >> input_task_pot
    main_task >> input_task_cal
    main_task >> input_task_sw
    main_task >> render_prod
    main_task >> audio_task
    main_task >> net_task

    for inp in inputs:
        inp >> logic_input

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

    # Connections: Event Bus (ESP_EVENT)
    # Using a central node to represent the event system
    event_bus = C("ESP_EVENT\n(Event Bus)")
    
    # Tasks post events
    main_task -.-> event_bus
    input_task_btn -.-> event_bus
    input_task_pot -.-> event_bus
    input_task_cal -.-> event_bus
    input_task_sw -.-> event_bus
    render_cons -.-> event_bus
    audio_task -.-> event_bus
    net_task -.-> event_bus

    # Tasks consume events
    input_task_btn -.<- event_bus
    input_task_pot -.<- event_bus
    input_task_cal -.<- event_bus
    input_task_sw -.<- event_bus
    main_task -.<- event_bus

    # Styling
    esp32.rep_style("filled")
    esp32.fill_color("#ffdfba")
    esp32.stroke_color("#333333")
    esp32.stroke_width(4)
    
    for t in tasks:
        t.rep_style("rounded")
        t.fill_color("#e1d5e7")
    
    for d in drivers:
        d.rep_style("rounded")
        d.fill_color("#fff2cc")
    
    for l in logic:
        l.rep_style("rounded")
        l.fill_color("#fff2cc")
    
    for i in inputs:
        i.rep_style("rounded")
        i.fill_color("#d5e8d4")
    
    epd.rep_style("rounded")
    epd.fill_color("#f8cecc")
    
    dac.rep_style("rounded")
    dac.fill_color("#f8cecc")
    
    sd_card.rep_style("rounded")
    sd_card.fill_color("#c7e9c0")
    
    nv.rep_style("rounded")
    nv.fill_color("#c7e9c0")
    
    WiFi.rep_style("rounded")
    WiFi.fill_color("#daa520")
    
    cmake.rep_style("rounded")
    cmake.fill_color("#999999")