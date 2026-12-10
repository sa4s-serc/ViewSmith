#!/usr/bin/env python3
"""ZWT SDK architectural view diagram generated with the `diagrams` library.

The diagram visualizes the three-layer shared-API / platform-implementation
architecture of the ZWT SDK (it.unipr.netsec.zwt) across Java ME, Java SE and
Android.
"""

from diagrams import Diagram, Cluster
from diagrams.generic.os import Android
from diagrams.onprem.network import Internet
from diagrams.custom import Custom


class ZwtNode(Custom):
    """Box-and-arrows node used to represent ZWT SDK elements."""


with Diagram("ZWT SDK - Cross-Platform GUI Framework", filename="zwt-sdk-architecture", direction="TB"):  # noqa: E501
    # ------------------------------------------------------------------
    # Shared portable core (src-common)
    # ------------------------------------------------------------------
    with Cluster("Shared Portable API (src-common)"):
        api = ZwtNode("it.unipr.netsec.zwt\nZwtComponent /\nZwtPanel /\nZwtLayout /\nZwtButton /\nZwtLabel /\nZwtTextField /\nZwtImage /\nZwtColor /\nZwtGraphics /\nZwtDrawing /\nZwtKeyboard /\nZwtMenu")  # noqa: E501
        api.style.color = "#1f77b4"

    # ------------------------------------------------------------------
    # Platform implementations
    # ------------------------------------------------------------------
    with Cluster("Java ME / MIDP backend (src-me)"):
        me = ZwtNode("ZwtFrame (LCdui Canvas)\nZwtMEGraphics\nZwtMEImage\nZwtMEFont\nMIDlet integration")  # noqa: E501
        me.style.color = "#2ca02c"

    with Cluster("Java SE / Swing backend (src-se)"):
        se = ZwtNode("ZwtFrame (Swing JFrame)\nZwtSEGraphics (AWT Graphics)\nZwtSEImage (BufferedImage)\nHelloMain example")  # noqa: E501
        se.style.color = "#ff7f0e"

    with Cluster("Android backend (src-android)"):
        android = ZwtNode("ZwtFrame (ImageView surface)\nAndroid Canvas\nMotionEvent / KeyEvent\nsoft keyboard\nHelloMainActivity")  # noqa: E501
        android.style.color = "#d62728"

    # ------------------------------------------------------------------
    # Example application
    # ------------------------------------------------------------------
    rpncalc = ZwtNode("RPNCalculator\n(calc example:\ndisplay, keyboard, menu bar)")  # noqa: E501
    rpncalc.style.color = "#9467bd"

    # ------------------------------------------------------------------
    # Interactions
    # ------------------------------------------------------------------
    api >> me
    api >> se
    api >> android
    rpncalc >> api
    me << Internet
    se << Internet
    android << Android << api

    # ------------------------------------------------------------------
    # Legend
    # ------------------------------------------------------------------
    legend = ZwtNode("Legend\n\nBlue = shared API\nGreen = Java ME backend\nOrange = Java SE backend\nRed = Android backend\nPurple = example app\nInternet = external network")  # noqa: E501
    legend.style.color = "#7f7f7f"
    legend.style.fontColor = "#333333"
    legend.style.fontSize = "11"