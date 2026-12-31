"""
Editorial Writing Workspace & Diff Component for ResumeIQ.
Provides side-by-side bullet point comparison with change highlights and copy block.
"""

import html
import textwrap
import streamlit.components.v1 as components


def render_diff_editor(original_text: str = None, improved_text: str = None, rationale: str = None, is_preview: bool = False):
    """
    Render editorial diff workspace comparing original bullet to ATS-optimized bullet.
    """
    if is_preview or not original_text:
        original_text = "Responsible for developing web applications using Python and React."
        improved_text = "Architected and deployed responsive full-stack web applications using Python (FastAPI) and React, reducing API response latency by 35% across 50k daily active users."
        rationale = "Replaced weak passive verb ('Responsible for developing') with active leadership verb ('Architected and deployed'), specified framework details ('FastAPI'), and added quantified outcome impact metrics ('reducing latency by 35%')."

    safe_original = html.escape(str(original_text))
    safe_improved = html.escape(str(improved_text))
    safe_rationale = html.escape(str(rationale)) if rationale else ""

    preview_banner = '<div style="background: rgba(245,158,11,0.1); color: #F59E0B; border: 1px solid rgba(245,158,11,0.25); padding: 4px 12px; border-radius: 9999px; font-size: 11px; font-weight: 700; text-transform: uppercase; margin-bottom: 14px; display: inline-block;">DEMO DIFF WORKSPACE PREVIEW</div>' if is_preview else ''

    html_code = textwrap.dedent(
        f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
                body {{ background: transparent; color: #F7F8FA; padding: 4px; }}
                
                .diff-container {{
                    background: #0E1015;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-radius: 14px;
                    padding: 20px;
                }}

                .workspace-grid {{
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 16px;
                    margin-bottom: 16px;
                }}

                .box-orig {{
                    background: rgba(255, 92, 119, 0.04);
                    border: 1px solid rgba(255, 92, 119, 0.2);
                    border-radius: 10px;
                    padding: 16px;
                }}

                .box-imp {{
                    background: rgba(45, 212, 168, 0.04);
                    border: 1px solid rgba(45, 212, 168, 0.2);
                    border-radius: 10px;
                    padding: 16px;
                }}

                .label-orig {{ font-size: 10px; font-weight: 700; color: #FF5C77; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px; }}
                .label-imp {{ font-size: 10px; font-weight: 700; color: #2DD4A8; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 6px; }}

                .hl-change {{
                    background: rgba(167, 139, 250, 0.2);
                    color: #C084FC;
                    border-bottom: 2px solid #A78BFA;
                    padding: 1px 4px;
                    border-radius: 3px;
                }}

                .rationale-box {{
                    background: #141720;
                    border: 1px solid rgba(255, 255, 255, 0.08);
                    border-radius: 8px;
                    padding: 12px 16px;
                    font-size: 12px;
                    color: #9CA3AF;
                    line-height: 1.4;
                }}
            </style>
        </head>
        <body>
            <div class="diff-container">
                {preview_banner}
                <div class="workspace-grid">
                    <div class="box-orig">
                        <div class="label-orig">ORIGINAL STATEMENT</div>
                        <div style="font-size: 13px; color: #F7F8FA; line-height: 1.5;">{safe_original}</div>
                    </div>
                    <div class="box-imp">
                        <div class="label-imp">✨ ATS-OPTIMIZED REWRITE</div>
                        <div style="font-size: 13px; color: #F7F8FA; line-height: 1.5; font-weight: 500;">{safe_improved}</div>
                    </div>
                </div>

                {"<div class='rationale-box'><strong style='color:#F7F8FA;'>💡 Optimization Rationale:</strong> " + safe_rationale + "</div>" if safe_rationale else ""}
            </div>
        </body>
        </html>
        """
    )
    components.html(html_code, height=270, scrolling=False)
