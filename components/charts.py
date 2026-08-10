"""
Signature 2: Career DNA Radar & Plotly visual analytics for ResumeIQ.
"""

import plotly.graph_objects as go
from utils.helpers import get_score_color


def build_career_dna_radar(ats_results: dict, parsed_resume: dict):
    """
    Signature 2: Career DNA Radar Visualization.
    Summarizes candidate dimensions: Technical Skills, Experience Relevance, Projects,
    ATS Keywords, Communication, Role Alignment.
    """
    if not isinstance(ats_results, dict):
        ats_results = {}
    if not isinstance(parsed_resume, dict):
        parsed_resume = {}

    breakdown = ats_results.get("breakdown")
    if not isinstance(breakdown, dict):
        breakdown = {}

    b_analysis = parsed_resume.get("bullet_analysis")
    if not isinstance(b_analysis, dict):
        b_analysis = {}

    tech_score = float(breakdown.get("Skill Match", 75.0) or 0.0)
    exp_score = float(breakdown.get("Experience Relevance", 70.0) or 0.0)
    kw_score = float(breakdown.get("Keyword Coverage", 80.0) or 0.0)
    role_align = float(ats_results.get("overall_score", 78.0) or 0.0)
    
    # Derive project and communication scores from bullet metrics and sections
    q_ratio = float(b_analysis.get("quantified_ratio", 20.0) or 0.0)
    v_ratio = float(b_analysis.get("strong_verb_ratio", 40.0) or 0.0)
    proj_score = max(0.0, min(100.0, float(q_ratio * 2.0 + 40.0)))
    comm_score = max(0.0, min(100.0, float(v_ratio + 30.0)))

    dimensions = ["Technical Skills", "Experience Fit", "Project Quality", "ATS Keywords", "Communication", "Role Alignment"]
    values = [tech_score, exp_score, proj_score, kw_score, comm_score, role_align]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=dimensions + [dimensions[0]],
            fill="toself",
            name="Career DNA Profile",
            line=dict(color="#5B8CFF", width=2.5),
            fillcolor="rgba(91, 140, 255, 0.2)",
            marker=dict(size=6, color="#2DD4A8"),
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 100], color="#667085", gridcolor="rgba(255,255,255,0.08)", showticklabels=False),
            angularaxis=dict(color="#F7F8FA", gridcolor="rgba(255,255,255,0.08)", tickfont=dict(family="Manrope", size=12)),
            bgcolor="rgba(0,0,0,0)",
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False,
        font=dict(family="Inter", size=12, color="#F7F8FA"),
        height=310,
        margin=dict(l=35, r=35, t=25, b=25),
    )
    return fig


# Alias for backward compatibility
build_ats_gauge_chart = build_career_dna_radar


def build_score_breakdown_bar(breakdown: dict):
    """Build horizontal bar chart for individual ATS category scores."""
    categories = list(breakdown.keys())
    scores = list(breakdown.values())
    colors = [get_score_color(s) for s in scores]

    fig = go.Figure(
        go.Bar(
            x=scores,
            y=categories,
            orientation="h",
            marker=dict(color=colors, cornerradius=6),
            text=[f"{s:.0f}%" for s in scores],
            textposition="inside",
            insidetextfont=dict(color="#F7F8FA", family="Manrope", size=12),
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(range=[0, 100], showgrid=True, gridcolor="rgba(255,255,255,0.08)", zeroline=False, color="#9CA3AF"),
        yaxis=dict(autorange="reversed", showgrid=False, color="#F7F8FA"),
        font=dict(family="Inter", size=13, color="#F7F8FA"),
        height=260,
        margin=dict(l=10, r=20, t=10, b=20),
    )
    return fig


def build_skill_coverage_donut(matched: int, missing: int, additional: int):
    """Build donut chart showing breakdown of resume vs job skills."""
    labels = ["Matched Skills", "Missing Skills", "Additional Skills"]
    values = [matched, missing, additional]
    colors = ["#2DD4A8", "#FF647C", "#8B5CF6"]

    fig = go.Figure(
        go.Pie(
            labels=labels,
            values=values,
            hole=0.62,
            marker=dict(colors=colors, line=dict(color="#171A22", width=2)),
            textinfo="value",
            hoverinfo="label+value+percent",
        )
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5, font=dict(color="#9CA3AF", size=12)),
        font=dict(family="Inter", color="#F7F8FA"),
        height=240,
        margin=dict(l=10, r=10, t=10, b=40),
    )
    return fig
