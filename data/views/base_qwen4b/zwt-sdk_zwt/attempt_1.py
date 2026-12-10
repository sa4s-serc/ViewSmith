from diagrams import CL, Cloud
from diagrams.aws import A4B
from diagrams.aws.security import ACM, IAM
from diagrams.aws.compute import EC2
from diagrams.aws.network import ALB
from diagrams.programming import flowchart
from diagrams.programming.framework import Java
from diagrams.programming.language import Java as JavaLang
from diagrams.programming.framework import Android
from diagrams.programming.framework import ME

# Define the three main layers based on the architecture summary
common_core = A4B("ZWT-Common-Core", color="lightgray")
src_se = A4B("Java_SE", color="blue")
src_android = A4B("Android", color="orange")
src_me = A4B("Java_ME", color="green")
entry_points = A4B("Application_Entry_Points", color="purple")

# Platform specific implementations
zwt_se = A4B("ZwtSE", color="blue")
zwt_android = A4B("ZwtAndroid", color="orange")
zwt_me = A4B("ZwtME", color="green")

# Core abstract components (Common Core)
zwt_component = Java("ZwtComponent", variant="interface")
zwt_container = Java("ZwtContainer", variant="abstract")
zwt_layout = Java("ZwtLayout", variant="interface")
zwt_graphics = Java("ZwtGraphics", variant="class")
zwt_image = Java("ZwtImage", variant="class")
zwt_color = Java("ZwtColor", variant="class")
zwt_font = Java("ZwtFont", variant="class")

# Layer 2: Platform Implementations
platform_implementation = Java("Native_API_Wrapper", variant="class")
platform_implementation2 = Java("Native_API_Wrapper", variant="class")
platform_implementation3 = Java("Native_API_Wrapper", variant="class")

# Entry Points
zwt_frame = Java("ZwtFrame", variant="class")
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

# Layer 2: Java SE Implementation
src_se.add_node(platform_implementation)
src_se.add_node(zwt_se)

# Layer 2: Android Implementation
src_android.add_node(platform_implementation2)
src_android.add_node(zwt_android)

# Layer 2: Java ME Implementation
src_me.add_node(platform_implementation3)
src_me.add_node(zwt_me)

# Entry Points
entry_points.add_node(zwt_frame)
entry_points.add_node(hello_main)

# Relationships: Common Core to Layer 2
common_core.to(src_se, label="Implements", style="dashed")
common_core.to(src_android, label="Implements", style="dashed")
common_core.to(src_me, label="Implements", style="dashed")

# Relationships: Platform Implementation to Entry Points
src_se.to(entry_points, label="Wraps", style="solid")
src_android.to(entry_points, label="Wraps", style="solid")
src_me.to(entry_points, label="Wraps", style="solid")

# Relationships: Design Patterns
common_core.to(strategy_pattern, label="Strategy")
common_core.to(observer_pattern, label="Observer")
common_core.to(facade_pattern, label="Facade")
common_core.to(factory_pattern, label="Factory")
common_core.to(singleton_pattern, label="Singleton")

# Cloud Diagram for Infrastructure (if applicable, though mostly internal here)
# For this architecture, we focus on the layered software components.

CL("ZWT Toolkit Architecture View", show_labels=True).show(
    src_se, src_android, src_me, common_core, entry_points,
    strategy_pattern, observer_pattern, facade_pattern, factory_pattern, singleton_pattern,
    label="Layer 1: Common Core | Layer 2: Platform Implementations | Layer 3: Entry Points"
)