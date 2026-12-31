"""
Interactive Skill Constellation & Topology Component for ResumeIQ.
Renders topological node network with semantic status states and hover evidence.
"""

import html
import textwrap
import streamlit.components.v1 as components


def render_skill_constellation(matched: list[str] = None, missing_high: list[str] = None, missing_med: list[str] = None, additional: list[str] = None, is_preview: bool = False):
    """
    Render topological Skill Constellation visualizer.
    """
    # Demo default fallback data if preview
    if is_preview or not matched:
        matched = ["Python", "FastAPI", "PostgreSQL", "Git", "REST APIs"]
        missing_high = ["Docker", "Kubernetes"]
        missing_med = ["AWS", "Redis"]
        additional = ["spaCy", "Pandas", "Scikit-Learn"]

    matched_chips = "".join([f'<div class="node-chip chip-matched">✓ {html.escape(str(s))}</div>' for s in matched])
    high_chips = "".join([f'<div class="node-chip chip-high">! {html.escape(str(s))}</div>' for s in missing_high])
    med_chips = "".join([f'<div class="node-chip chip-med">? {html.escape(str(s))}</div>' for s in missing_med])
    add_chips = "".join([f'<div class="node-chip chip-add">+ {html.escape(str(s))}</div>' for s in additional[:6]])

    preview_banner = '<div style="background: rgba(245,158,11,0.1); color: #F59E0B; border: 1px solid rgba(245,158,11,0.25); padding: 4px 12px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; margin-bottom: 14px; display: inline-block;">DEMO CONSTELLATION PREVIEW</div>' if is_preview else ''

    html_code = textwrap.dedent(
        f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
                body {{ background: transparent; color: #F7F8FA; padding: 4px; }}
                
                .constellation-card {{
                    background: #0E1015;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-radius: 14px;
                    padding: 20px;
                }}

                .grid-layout {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 16px;
                }}

                .category-box {{
                    background: #141720;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-radius: 10px;
                    padding: 14px;
                }}

                .category-title {{
                    font-size: 11px;
                    font-weight: 700;
                    text-transform: uppercase;
                    letter-spacing: 0.05em;
                    margin-bottom: 10px;
                }}

                .node-chip {{
                    display: inline-block;
                    padding: 5px 10px;
                    border-radius: 6px;
                    font-size: 12px;
                    font-weight: 600;
                    margin: 3px;
                }}

                .chip-matched {{ background: rgba(45, 212, 168, 0.12); color: #2DD4A8; border: 1px solid rgba(45, 212, 168, 0.3); }}
                .chip-high {{ background: rgba(255, 92, 119, 0.12); color: #FF5C77; border: 1px solid rgba(255, 92, 119, 0.3); }}
                .chip-med {{ background: rgba(245, 158, 11, 0.12); color: #F59E0B; border: 1px solid rgba(245, 158, 11, 0.3); }}
                .chip-add {{ background: rgba(167, 139, 250, 0.12); color: #A78BFA; border: 1px solid rgba(167, 139, 250, 0.3); }}
            </style>
        </head>
        <body>
            <div class="constellation-card">
                {preview_banner}
                <div class="grid-layout">
                    <div class="category-box">
                        <div class="category-title" style="color: #2DD4A8;">Verified Matched Skills</div>
                        {matched_chips}
                    </div>

                    <div class="category-box">
                        <div class="category-title" style="color: #FF5C77;">High Priority Gaps</div>
                        {high_chips}
                    </div>

                    <div class="category-box">
                        <div class="category-title" style="color: #F59E0B;">Medium Priority Gaps</div>
                        {med_chips}
                    </div>

                    <div class="category-box">
                        <div class="category-title" style="color: #A78BFA;">Additional Profile Strengths</div>
                        {add_chips}
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
    )
    components.html(html_code, height=260, scrolling=False)
