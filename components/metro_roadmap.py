"""
Interactive Career Metro Subway Line Component for ResumeIQ.
Renders visual subway map timeline with milestone stations and preview mode.
"""

import html
import textwrap
import streamlit.components.v1 as components


def render_metro_roadmap(stages: list[dict] = None, is_preview: bool = False):
    """
    Render Career Metro subway line visual timeline.
    """
    preview_banner = '<div style="background: rgba(245,158,11,0.1); color: #F59E0B; border: 1px solid rgba(245,158,11,0.25); padding: 4px 12px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; margin-bottom: 16px; display: inline-block;">DEMO ROADMAP PREVIEW</div>' if is_preview or not stages else ''

    if is_preview or not stages:
        stages = [
            {
                "stage": "Phase 1: Foundations",
                "title": "Core Microservices & SQL Optimization",
                "estimated_time": "3-4 Weeks",
                "why_it_matters": "Bridge baseline database and API architectural requirements.",
                "skills": ["PostgreSQL", "FastAPI", "Docker"],
                "project_idea": "Build an async REST microservice with Docker compose",
            },
            {
                "stage": "Phase 2: Specialization",
                "title": "Cloud Scale & Distributed Caching",
                "estimated_time": "4-6 Weeks",
                "why_it_matters": "Demonstrate system design competency for high throughput workloads.",
                "skills": ["Redis", "AWS S3", "CI/CD Pipelines"],
                "project_idea": "Deploy a cached API gateway on AWS ECS with Github Actions",
            },
        ]

    stops_html = ""
    colors = ["#FF5C77", "#F59E0B", "#A78BFA", "#2DD4A8"]

    for idx, stg in enumerate(stages, 1):
        c = colors[(idx - 1) % len(colors)]
        skills_chips = "".join([f'<span style="background:{c}18; color:{c}; border: 1px solid {c}35; padding: 2px 8px; border-radius: 4px; font-size: 11px; margin-right: 4px;">{html.escape(str(s))}</span>' for s in stg.get('skills', [])])
        safe_stage = html.escape(str(stg.get('stage', '')))
        safe_time = html.escape(str(stg.get('estimated_time', '')))
        safe_title = html.escape(str(stg.get('title', '')))
        safe_why = html.escape(str(stg.get('why_it_matters', '')))
        safe_proj = html.escape(str(stg.get('project_idea', '')))
        
        stops_html += f"""
        <div class="metro-stop">
            <div class="metro-node" style="border-color: {c};"></div>
            <div class="metro-card" style="border-left: 4px solid {c};">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px;">
                    <span style="font-size: 10px; font-weight: 700; color: {c}; text-transform: uppercase; letter-spacing: 0.05em;">● STOP {idx}: {safe_stage}</span>
                    <span style="background: #0E1015; border: 1px solid rgba(255,255,255,0.1); padding: 2px 8px; border-radius: 9999px; font-size: 10px; color: #9CA3AF;">⏱️ {safe_time}</span>
                </div>
                <div style="font-size: 14px; font-weight: 700; color: #F7F8FA; margin-bottom: 4px;">{safe_title}</div>
                <div style="font-size: 12px; color: #9CA3AF; margin-bottom: 8px;">{safe_why}</div>
                <div style="margin-bottom: 8px;">{skills_chips}</div>
                <div style="background: #0E1015; padding: 8px 12px; border-radius: 6px; font-size: 11px; color: #F7F8FA;">💡 <b>Milestone Project:</b> {safe_proj}</div>
            </div>
        </div>
        """

    html_code = textwrap.dedent(
        f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
                body {{ background: transparent; color: #F7F8FA; padding: 4px; }}
                
                .metro-container {{
                    position: relative;
                    padding-left: 28px;
                    margin: 8px 0;
                }}

                .metro-line {{
                    position: absolute;
                    left: 9px;
                    top: 10px;
                    bottom: 10px;
                    width: 3px;
                    background: linear-gradient(180deg, #4F80FF 0%, #A78BFA 50%, #2DD4A8 100%);
                    border-radius: 9999px;
                }}

                .metro-stop {{
                    position: relative;
                    margin-bottom: 18px;
                }}

                .metro-node {{
                    position: absolute;
                    left: -28px;
                    top: 4px;
                    width: 17px;
                    height: 17px;
                    border-radius: 50%;
                    background: #08090C;
                    border: 3px solid #4F80FF;
                    box-shadow: 0 0 10px rgba(79, 128, 255, 0.4);
                }}

                .metro-card {{
                    background: #141720;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-radius: 10px;
                    padding: 14px 18px;
                }}
            </style>
        </head>
        <body>
            <div style="background: #0E1015; border: 1px solid rgba(255,255,255,0.08); border-radius: 14px; padding: 20px;">
                {preview_banner}
                <div class="metro-container">
                    <div class="metro-line"></div>
                    
                    <div class="metro-stop">
                        <div class="metro-node" style="border-color: #4F80FF;"></div>
                        <div class="metro-card" style="border-left: 4px solid #4F80FF;">
                            <div style="font-size: 10px; font-weight: 700; color: #4F80FF; text-transform: uppercase;">● STOP 0: STARTING POINT</div>
                            <div style="font-size: 14px; font-weight: 700; color: #F7F8FA; margin-top: 2px;">Verified Candidate Baseline</div>
                            <div style="font-size: 12px; color: #9CA3AF;">Parsed skills and experience extracted from candidate resume.</div>
                        </div>
                    </div>

                    {stops_html}

                    <div class="metro-stop">
                        <div class="metro-node" style="border-color: #2DD4A8; box-shadow: 0 0 12px rgba(45, 212, 168, 0.5);"></div>
                        <div class="metro-card" style="border-left: 4px solid #2DD4A8; background: rgba(45, 212, 168, 0.04);">
                            <div style="font-size: 10px; font-weight: 700; color: #2DD4A8; text-transform: uppercase;">🎯 FINAL DESTINATION</div>
                            <div style="font-size: 14px; font-weight: 800; color: #F7F8FA; margin-top: 2px;">Target Role Mastery</div>
                            <div style="font-size: 12px; color: #9CA3AF;">Fully qualified for production engineering and technical interview rounds.</div>
                        </div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
    )
    calc_height = 180 + (len(stages) * 140)
    components.html(html_code, height=calc_height, scrolling=False)
