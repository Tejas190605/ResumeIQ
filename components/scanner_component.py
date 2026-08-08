"""
Resume Intelligence Scanner Custom HTML Component for ResumeIQ.
Renders raw HTML/CSS animation inside an isolated iframe container with zero markdown syntax escaping.
"""

import textwrap
import streamlit.components.v1 as components


def render_scanner_component(height: int = 290):
    """
    Render Resume Intelligence Scanner displaying paper-like document,
    laser scanning beam, floating nodes, and telemetry signal indicators.
    """
    html_code = textwrap.dedent(
        """
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
                body { background: transparent; color: #F7F8FA; overflow: hidden; padding: 2px; }
                
                .scanner-container {
                    position: relative;
                    background: #0E1015;
                    border: 1px solid rgba(79, 128, 255, 0.25);
                    border-radius: 16px;
                    padding: 24px;
                    overflow: hidden;
                    box-shadow: 0 0 30px rgba(79, 128, 255, 0.08);
                }

                .scanner-laser {
                    position: absolute;
                    top: 0;
                    left: 0;
                    right: 0;
                    height: 3px;
                    background: linear-gradient(90deg, transparent, #4F80FF, #A78BFA, transparent);
                    box-shadow: 0 0 15px #4F80FF;
                    animation: scanMove 2.4s ease-in-out infinite alternate;
                }

                .paper-doc {
                    background: #1F222A;
                    border: 1px solid rgba(255, 255, 255, 0.12);
                    border-radius: 10px;
                    padding: 16px 20px;
                    width: 210px;
                    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
                }

                .floating-badge {
                    position: absolute;
                    background: #141720;
                    border: 1px solid rgba(255, 255, 255, 0.15);
                    border-radius: 9999px;
                    padding: 6px 14px;
                    font-size: 11px;
                    font-weight: 700;
                    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.4);
                    animation: floatNode 3s ease-in-out infinite alternate;
                }

                .badge-1 { top: 18%; right: 6%; color: #2DD4A8; border-color: rgba(45, 212, 168, 0.3); animation-delay: 0s; }
                .badge-2 { bottom: 22%; left: 4%; color: #4F80FF; border-color: rgba(79, 128, 255, 0.3); animation-delay: 0.8s; }
                .badge-3 { top: 58%; right: 10%; color: #A78BFA; border-color: rgba(167, 139, 250, 0.3); animation-delay: 1.5s; }

                .doc-line {
                    height: 4px;
                    background: rgba(255, 255, 255, 0.15);
                    border-radius: 2px;
                    margin-bottom: 8px;
                }

                @keyframes scanMove {
                    0% { top: 0%; }
                    100% { top: 95%; }
                }

                @keyframes floatNode {
                    0% { transform: translateY(0px); }
                    100% { transform: translateY(-6px); }
                }
            </style>
        </head>
        <body>
            <div class="scanner-container">
                <div class="scanner-laser"></div>
                
                <div class="floating-badge badge-1">Python ✓</div>
                <div class="floating-badge badge-2">FastAPI ✓</div>
                <div class="floating-badge badge-3">ATS Readiness 87%</div>

                <div style="display: flex; align-items: center; gap: 20px;">
                    <div class="paper-doc">
                        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px;">
                            <span style="font-size: 10px; color: #4F80FF; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em;">RESUME DOCUMENT</span>
                            <span style="font-size: 10px; color: #2DD4A8; font-weight: 700;">87% MATCH</span>
                        </div>
                        <div style="font-size: 13px; font-weight: 700; color: #F7F8FA; margin-bottom: 10px;">Alex Morgan.pdf</div>
                        <div class="doc-line" style="width: 85%;"></div>
                        <div class="doc-line" style="width: 65%;"></div>
                        <div class="doc-line" style="width: 95%;"></div>
                        <div class="doc-line" style="width: 45%;"></div>
                    </div>

                    <div style="flex: 1; border-left: 1px dashed rgba(255,255,255,0.12); padding-left: 20px;">
                        <div style="font-size: 11px; color: #4F80FF; text-transform: uppercase; font-weight: 700; letter-spacing: 0.05em; margin-bottom: 4px;">
                            ● ACTIVE TELEMETRY SCAN
                        </div>
                        <div style="font-size: 14px; font-weight: 700; color: #F7F8FA; margin-bottom: 4px;">
                            spaCy NLP & Embeddings
                        </div>
                        <div style="font-size: 12px; color: #9CA3AF; line-height: 1.4;">
                            Comparing extracted skills & experience against target job requirements in real-time.
                        </div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
    ).strip()
    components.html(html_code, height=height, scrolling=False)
