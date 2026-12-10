from diagrams import Container, Entity, Diagram, Cloud, Box, SubGraph, Label
from diagrams.programming import framework, language
from diagrams import PrimaryColor

# Create the main diagram
with Diagram("ZWT (Zero-change Windows Toolkit) Architecture", show_legend=True):

    # --- 1. Common Layer (Abstract Layer) ---
    common_layer = Container(
        "Common Layer (src-common)",
        "Platform Agnostic Logic",
        fillcolor="lightblue",
        style="filled",
        tooltip="Contains abstract interfaces, core data structures, and high-level UI definitions"
    )

    # Core Components in Common Layer
    zwt_component = Entity("ZwtComponent", "Abstract Base", shape="box")
    zwt_container = Entity("ZwtPanel", "Container", shape="box")
    zwt_layout = Entity("ZwtLayout", "Layout Strategy", shape="box")
    zwt_graphics = Entity("ZwtGraphics", "Graphics Abstraction", shape="box")
    zwt_color = Entity("ZwtColor", "Color Model", shape="box")
    zwt_font = Entity("ZwtFont", "Font Model", shape="box")
    zwt_image_proxy = Entity("ZwtImage", "Image Proxy", shape="box")
    zwt_keyboard = Entity("ZwtKeyboard", "Input Abstraction", shape="box")
    zwt_context = Entity("ZwtContext", "Global Context", shape="box", folder="Singletons")
    
    # Specific Widgets
    zwt_button = Entity("ZwtButton", "Button Widget", shape="box")
    zwt_label = Entity("ZwtLabel", "Label Widget", shape="box")
    zwt_textfield = Entity("ZwtTextField", "TextField Widget", shape="box")
    zwt_messagearea = Entity("ZwtMessageArea", "MessageArea Widget", shape="box")

    # Place components inside Common Layer
    common_layer << [
        zwt_component, zwt_container, zwt_layout, zwt_graphics,
        zwt_color, zwt_font, zwt_image_proxy, zwt_keyboard, zwt_context,
        zwt_button, zwt_label, zwt_textfield, zwt_messagearea
    ]

    # Relationships within Common Layer
    zwt_component >> zwt_container : "contains"
    zwt_container >> zwt_layout : "uses"
    zwt_graphics >> zwt_color : "uses"
    zwt_graphics >> zwt_font : "uses"
    zwt_image_proxy >> zwt_component : "extends"
    zwt_keyboard >> zwt_context : "managed_by"
    zwt_context >> zwt_keyboard : "provides"
    
    # Widget composition
    zwt_container >> zwt_button : "hosts"
    zwt_container >> zwt_label : "hosts"
    zwt_container >> zwt_textfield : "hosts"
    zwt_container >> zwt_messagearea : "hosts"

    # --- 2. Platform Layer (Implementation Layer) ---
    platform_layer = Container(
        "Platform Layer (Adapters)",
        "Native Implementation",
        fillcolor="lightgreen",
        style="filled",
        tooltip="Implements common logic using native APIs"
    )

    # Platform Specific Modules
    platform_se = Box(
        "Java SE (src-se)",
        "JFrame / Canvas",
        direction="LR",
        fillcolor="#ADD8E6"
    )
    platform_me = Box(
        "Java ME (src-me)",
        "Lcdui Canvas",
        direction="LR",
        fillcolor="#ADD8E6"
    )
    platform_android = Box(
        "Android (src-android)",
        "Canvas / Views",
        direction="LR",
        fillcolor="#ADD8E6"
    )

    # Native API Classes
    awt_graphics = Entity("AWT Graphics", "Native Backend SE", shape="box")
    me_canvas = Entity("Lcdui Canvas", "Native Backend ME", shape="box")
    android_canvas = Entity("Android Canvas", "Native Backend Android", shape="box")

    # Place Native APIs inside Platform Boxes
    platform_se << awt_graphics
    platform_me << me_canvas
    platform_android << android_canvas

    # --- 3. Connectors & Special Patterns ---
    # Adapter Pattern Connections
    zwt_graphics >> awt_graphics : "Adapts To"
    zwt_graphics >> me_canvas : "Adapts To"
    zwt_graphics >> android_canvas : "Adapts To"

    # Off-Screen Rendering Logic (Java ME Specific)
    me_buffer = Entity("Off-Screen Buffer", "Image Object", shape="database", tooltip="Draws to buffer first, then updates canvas")
    me_canvas << me_buffer : "Updates Screen From"

    # Layout Strategy Pattern
    zwt_panel = Entity("ZwtPanel", "Concrete Container", shape="box")
    border_layout = Entity("BorderLayout", "Strategy", shape="box")
    grid_layout = Entity("GridLayout", "Strategy", shape="box")
    flow_layout = Entity("FlowLayout", "Strategy", shape="box")

    platform_layer << [zwt_panel, border_layout, grid_layout, flow_layout]
    
    zwt_panel >> border_layout : "Uses Strategy"
    zwt_panel >> grid_layout : "Uses Strategy"
    zwt_panel >> flow_layout : "Uses Strategy"

    # Event Handling Flow
    event_loop = Entity("Event Loop", "Explicit Repaint", shape="process")
    zwt_context >> event_loop : "Triggers"
    event_loop >> zwt_panel : "Dispatches"
    zwt_panel >> zwt_component : "Routes To"

    # --- 4. Styling and Legend ---
    common_layer.style("fillcolor=lightblue,stroke=blue,stroke_width=2")
    platform_layer.style("fillcolor=lightgreen,stroke=green,stroke_width=2")
    zwt_graphics.style("fillcolor=white,stroke=black")
    platform_se.style("fillcolor=#ADD8E6")
    platform_me.style("fillcolor=#ADD8E6")
    platform_android.style("fillcolor=#ADD8E6")

    # Labels for clarity
    Label("Dual-Layer Model", loc=1, width=300)
    Label("Adapter Pattern", loc=3, width=300)
    Label("Strategy Pattern (Layouts)", loc=4, width=300)
    Label("Singleton Pattern", loc=2, width=200)
    Label("Off-Screen Buffering (ME)", loc=5, width=200)