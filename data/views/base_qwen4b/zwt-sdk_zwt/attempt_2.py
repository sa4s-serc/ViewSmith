from diagrams import Cloud
from diagrams.aws import A4B
from diagrams.programming import flowchart
from diagrams.programming.framework import Java
from diagrams.programming.language import Java as JavaLang
from diagrams.programming.framework import Android
from diagrams.programming.framework import ME
from diagrams.programming.language import Kotlin as KotlinLang
from diagrams.programming.language import Dart as DartLang
from diagrams.programming.language import C as CLang
from diagrams.programming.language import CSharp as CSharpLang
from diagrams.programming.language import Cpp as CppLang

# Define the three main layers based on the architecture summary
common_core = A4B("ZWT-Common-Core", color="lightgray")
src_se = A4B("Java_SE_Layer", color="blue")
src_android = A4B("Android_Layer", color="orange")
src_me = A4B("Java_ME_Layer", color="green")
entry_points = A4B("Application_Entry_Points", color="purple")

# Platform specific implementations
zwt_se_impl = Java("ZwtSEImpl", color="blue")
zwt_android_impl = Java("ZwtAndroidImpl", color="orange")
zwt_me_impl = Java("ZwtMEImpl", color="green")

# Core abstract components (Common Core)
zwt_component = Java("ZwtComponent", variant="interface")
zwt_container = Java("ZwtContainer", variant="abstract")
zwt_layout = Java("ZwtLayout", variant="interface")
zwt_graphics = Java("ZwtGraphics", variant="class")
zwt_image = Java("ZwtImage", variant="class")
zwt_color = Java("ZwtColor", variant="class")
zwt_font = Java("ZwtFont", variant="class")
zwt_keyboard = CSharp("ZwtKeyboard", variant="singleton")
zwt_dimension = Java("ZwtDimension", variant="singleton")
nokia_qwerty = CSharp("NokiaQwertyKeyboard", variant="singleton")

# Layer 2: Platform Implementations
platform_se_api = Java("JavaAWT_API", color="blue")
platform_android_api = Java("AndroidAPI", color="orange")
platform_me_api = Java("LCDAUI_API", color="green")

# Entry Points
zwt_frame_se = Java("ZwtFrame", variant="class")
hello_main = Android("HelloMainActivity", variant="class")

# Event Handling
event_handling = Java("Event_Manager", variant="class")

# Design Patterns - Singleton
singleton_pattern = flowchart("Singleton", shape="rectangle", style="dashed")

# Design Patterns - Strategy
strategy_pattern = flowchart("Strategy", shape="diamond")

# Design Patterns - Observer
observer_pattern = flowchart("Observer", shape="double")

# Design Patterns - Facade
facade_pattern = flowchart("Facade", shape="rectangle")

# Design Patterns - Factory
factory_pattern = flowchart("Factory", shape="diamond")

# Layer 1: Common Core
common_core.add_node(zwt_component)
common_core.add_node(zwt_container)
common_core.add_node(zwt_layout)
common_core.add_node(zwt_graphics)
common_core.add_node(zwt_image)
common_core.add_node(zwt_color)
common_core.add_node(zwt_font)
common_core.add_node(zwt_keyboard)
common_core.add_node(zwt_dimension)
common_core.add_node(nokia_qwerty)

# Layer 2: Java SE Implementation
src_se.add_node(platform_se_api)
src_se.add_node(zwt_se_impl)

# Layer 2: Android Implementation
src_android.add_node(platform_android_api)
src_android.add_node(zwt_android_impl)

# Layer 2: Java ME Implementation
src_me.add_node(platform_me_api)
src_me.add_node(zwt_me_impl)

# Relationships: Common Core to Layer 2 (Implements/Abstracts)
common_core.to(src_se, label="Abstracts", style="dashed")
common_core.to(src_android, label="Abstracts", style="dashed")
common_core.to(src_me, label="Abstracts", style="dashed")

# Relationships: Platform Implementation to Entry Points (Wraps/Adapts)
src_se.to(entry_points, label="Adapts to", style="solid")
src_android.to(entry_points, label="Adapts to", style="solid")
src_me.to(entry_points, label="Adapts to", style="solid")

# Relationships: Design Patterns within Common Core
common_core.to(strategy_pattern, label="Uses")
common_core.to(observer_pattern, label="Uses")
common_core.to(facade_pattern, label="Uses")
common_core.to(factory_pattern, label="Uses")
common_core.to(singleton_pattern, label="Uses")

# Relationships: Factory/Strategy connecting Common Core to Platform Implementations
common_core.to(zwt_se_impl, label="Strategy")
common_core.to(zwt_android_impl, label="Strategy")
common_core.to(zwt_me_impl, label="Strategy")

# Relationships: Singleton/Observer connecting Common Core to Platform Implementations
common_core.to(zwt_se_impl, label="Singleton", style="dotted")
common_core.to(zwt_android_impl, label="Singleton", style="dotted")
common_core.to(zwt_me_impl, label="Singleton", style="dotted")

# Relationships: Layout/Component connecting Common Core to Platform Implementations
common_core.to(zwt_se_impl, label="Layout", style="dotted")
common_core.to(zwt_android_impl, label="Layout", style="dotted")
common_core.to(zwt_me_impl, label="Layout", style="dotted")

# Relationships: Facade connecting Common Core to Platform Implementations
common_core.to(zwt_se_impl, label="Facade")
common_core.to(zwt_android_impl, label="Facade")
common_core.to(zwt_me_impl, label="Facade")

# Cloud Diagram for Infrastructure (if applicable, though mostly internal here)
# For this architecture, we focus on the layered software components.

CL("ZWT Toolkit Architecture View", show_labels=True).show(
    src_se, src_android, src_me, common_core, entry_points,
    strategy_pattern, observer_pattern, facade_pattern, factory_pattern, singleton_pattern,
    zwt_component, zwt_container, zwt_layout, zwt_graphics, zwt_image, zwt_color, zwt_font, zwt_keyboard, zwt_dimension, nokia_qwerty,
    platform_se_api, platform_android_api, platform_me_api, zwt_se_impl, zwt_android_impl, zwt_me_impl,
    zwt_frame_se, hello_main, event_handling,
    label="Layer 1: Common Core | Layer 2: Platform Implementations | Layer 3: Entry Points"
)