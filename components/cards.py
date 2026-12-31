"""
Reusable UI card components and Score Ring for ResumeIQ — Career Intelligence OS.
Uses st.html to guarantee zero raw HTML code block escaping.
"""

import html
import streamlit as st
from utils.helpers import get_score_color, get_score_badge, clean_html
from components.icons import get_icon_svg


def render_score_ring(score: float, title: str = "ATS Readiness Score"):
    """Render custom animated SVG Score Ring."""
    color = get_score_color(score)
    badge = get_score_badge(score)
    dash_offset = 283 - (283 * (score / 100.0))

    st.html(
        clean_html(
            f"""
            <div style="background: #0E1015; border: 1px solid rgba(255,255,255,0.08); border-radius: 16px; padding: 24px; text-align: center; margin-bottom: 24px;">
                <div style="font-size: 11px; color: #9CA3AF; text-transform: uppercase; font-weight: 700; letter-spacing: 0.06em; margin-bottom: 16px;">
                    {html.escape(str(title))}
                </div>
                <div style="position: relative; width: 140px; height: 140px; margin: 0 auto 16px auto;">
                    <svg width="140" height="140" viewBox="0 0 100 100">
                        <circle cx="50" cy="50" r="45" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="8"/>
                        <circle cx="50" cy="50" r="45" fill="none" stroke="{color}" stroke-width="8"
                                stroke-dasharray="283" stroke-dashoffset="{dash_offset}"
                                stroke-linecap="round" transform="rotate(-90 50 50)" style="transition: stroke-dashoffset 1s ease-out;"/>
                    </svg>
                    <div style="position: absolute; top: 0; left: 0; right: 0; bottom: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;">
                        <span style="font-family: 'JetBrains Mono', monospace; font-size: 34px; font-weight: 700; color: #F7F8FA; line-height: 1;">
                            {score:.0f}
                        </span>
                        <span style="font-size: 11px; color: #667085; font-weight: 600; margin-top: 2px;">/100</span>
                    </div>
                </div>
                <span style="background: {color}15; color: {color}; border: 1px solid {color}30; padding: 5px 14px; border-radius: 9999px; font-size: 12px; font-weight: 700;">
                    ● {badge}
                </span>
            </div>
            """
        )
    )


# Alias for backward compatibility
render_score_banner = render_score_ring


def render_metric_card(title: str, value: str, subtext: str = "", icon_name: str = "signal", color: str = "#4F80FF"):
    """Render Telemetry Metric Block."""
    icon_svg = get_icon_svg(icon_name, size=16, color=color)
    st.html(
        clean_html(
            f"""
            <div class="telemetry-block">
                <div class="telemetry-label">
                    <span>{icon_svg}</span> {html.escape(str(title))}
                </div>
                <div class="telemetry-value" style="color: {color};">
                    {html.escape(str(value))}
                </div>
                <div class="telemetry-sub">
                    {html.escape(str(subtext))}
                </div>
            </div>
            """
        )
    )


def render_action_priority_card(index: int, priority: str, text: str, reason: str = ""):
    """Render Numbered Top Opportunity card (01, 02, 03)."""
    colors = {
        "High": ("#FF5C77", "rgba(255,92,119,0.1)"),
        "Medium": ("#F59E0B", "rgba(245,158,11,0.1)"),
        "Low": ("#4F80FF", "rgba(79,128,255,0.1)"),
    }
    border_color, bg_color = colors.get(priority, ("#4F80FF", "rgba(79,128,255,0.1)"))
    index_str = f"{index:02d}"
    
    st.html(
        clean_html(
            f"""
            <div class="opportunity-item" style="border-left: 4px solid {border_color};">
                <div class="opportunity-idx">{index_str}</div>
                <div style="flex: 1;">
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px;">
                        <span style="font-size: 14px; font-weight: 600; color: #F7F8FA;">{html.escape(str(text))}</span>
                        <span style="background: {bg_color}; color: {border_color}; padding: 2px 8px; border-radius: 4px; font-size: 10px; font-weight: 700; text-transform: uppercase;">
                            {html.escape(str(priority))}
                        </span>
                    </div>
                    {"<p style='font-size: 12px; color: #9CA3AF; margin: 4px 0 0 0;'>" + html.escape(str(reason)) + "</p>" if reason else ""}
                </div>
            </div>
            """
        )
    )


def render_feature_card(title: str, desc: str, icon_name: str = "signal"):
    """Render feature capability card."""
    icon_svg = get_icon_svg(icon_name, size=18, color="#4F80FF")
    st.html(
        clean_html(
            f"""
            <div class="os-card">
                <div style="font-size: 15px; font-weight: 600; color: #F7F8FA; margin-bottom: 6px; display: flex; align-items: center; gap: 8px;">
                    {icon_svg} {title}
                </div>
                <div style="font-size: 13px; color: #9CA3AF; line-height: 1.4;">
                    {desc}
                </div>
            </div>
            """
        )
    )


def render_empty_state(title: str, desc: str, icon_name: str = "document"):
    """Render clean Career Intelligence OS empty state."""
    icon_svg = get_icon_svg(icon_name, size=32, color="#667085")
    st.html(
        clean_html(
            f"""
            <div style="background: #0E1015; border: 1px dashed rgba(255,255,255,0.12); border-radius: 14px; padding: 36px 20px; text-align: center; margin: 20px 0;">
                <div style="margin-bottom: 12px;">{icon_svg}</div>
                <div style="font-size: 16px; font-weight: 700; color: #F7F8FA; margin-bottom: 6px;">{title}</div>
                <div style="font-size: 13px; color: #9CA3AF; max-width: 440px; margin: 0 auto;">{desc}</div>
            </div>
            """
        )
    )
