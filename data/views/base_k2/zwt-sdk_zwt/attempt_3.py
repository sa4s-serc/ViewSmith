#!/usr/bin/env python3
"""ZWT SDK architectural view diagram generated with the `diagrams` library.

Visualizes the three-layer shared-API / platform-implementation architecture of
the ZWT SDK (it.unipr.netsec.zwt) across Java ME, Java SE and Android.
"""

from diagrams import Diagram, Cluster
from diagrams.generic.os import Android
from diagrams.onprem.network import Internet
from diagrams.generic.blank import Blank
from diagrams.custom import Custom


class ZwtNode(Custom):
    """Box-and-arrows node used to represent ZWT SDK elements."""

    def __init__(self, label, icon_path=None):
        if icon_path is None:
            icon_path = "node.png"
        super().__init__(label, icon_path=icon_path)


with Diagram("ZWT SDK - Cross-Platform GUI Framework",
             filename="zwt-sdk-architecture",
             direction="TB",
             outformat="png"):

    # ------------------------------------------------------------------
    # Shared portable core (src-common)
    # ------------------------------------------------------------------
    with Cluster("Shared Portable API (src-common)"):
        api = ZwtNode("it.unipr.netsec.zwt\n\n"
                      "ZwtComponent /\nZwtPanel /\nZwtLayout /\n"
                      "ZwtButton /\nZwtLabel /\nZwtTextField /\n"
                      "ZwtImage /\nZwtColor /\nZwtGraphics /\n"
                      "ZwtDrawing /\nZwtKeyboard /\nZwtMenu")
        api.style.color = "#1f77b4"
        api.style.fontColor = "#1f1f1f"

    # ------------------------------------------------------------------
    # Platform implementations
    # ------------------------------------------------------------------
    with Cluster("Java ME / MIDP backend (src-me)"):
        me = ZwtNode("ZwtFrame\n(LCdui Canvas)\n\n"
                     "ZwtMEGraphics (LCdui Canvas)\n"
                     "ZwtMEImage / ZwtMEFont\n\n"
                     "MIDlet integration\n"
                     "screen buffering\n"
                     "FRAMES registry")
        me.style.color = "#2ca02c"
        me.style.fontColor = "#1f1f1f"

    with Cluster("Java SE / Swing backend (src-se)"):
        se = ZwtNode("ZwtFrame\n(Swing JFrame)\n\n"
                     "ZwtSEGraphics (AWT Graphics)\n"
                     "ZwtSEImage (BufferedImage)\n\n"
                     "HelloMain example\n"
                     "double buffering")
        se.style.color = "#ff7f0e"
        se.style.fontColor = "#1f1f1f"

    with Cluster("Android backend (src-android)"):
        android = ZwtNode("ZwtFrame\n(ImageView surface)\n\n"
                          "Android Canvas\n"
                          "MotionEvent / KeyEvent\n"
                          "soft keyboard show/hide\n"
                          "HelloMainActivity")
        android.style.color = "#d62728"
        android.style.fontColor = "#1f1f1f"

    # ------------------------------------------------------------------
    # Example application
    # ------------------------------------------------------------------
    rpncalc = ZwtNode("RPNCalculator\n\n"
                      "(calc example:\n"
                      "display stack, keyboard,\n"
                      "menu bar)")
    rpncalc.style.color = "#9467bd"
    rpncalc.style.fontColor = "#1f1f1f"

    # ------------------------------------------------------------------
    # Interactions
    # ------------------------------------------------------------------
    api >> me
    api >> se
    api >> android

    # App uses shared API; each backend registers with platform
    rpncalc >> api
    me << Internet
    se << Internet
    android << Android << api

    # ------------------------------------------------------------------
    # Legend
    # ------------------------------------------------------------------
    legend = ZwtNode("Legend\n\n"
                     "Blue   = shared portable API\n"
                     "Green  = Java ME backend\n"
                     "Orange = Java SE backend\n"
                     "Red    = Android backend\n"
                     "Purple = example app\n"
                     "Internet = external network")
    legend.style.color = "#7f7f7f"
    legend.style.fontColor = "#333333"
    legend.style.fontSize = "11"

    # Place legend off to the side
    blank = Blank()
    blank >> legend