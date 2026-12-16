"""QA AI Toolkit: one page that links the AI tools for QA, in the order they are used."""

import streamlit as st

from flow import FLOW_SVG

TOOLS = [
    {
        "num": "01",
        "name": "AI Test Case Generator",
        "input": "BRD (PDF, Word, web page), photos or screenshots of it, or a meeting recording",
        "output": "Approved test cases in Excel, with a traceability matrix",
        "button": "Open the Test Case Generator",
        "url": "https://apptestcasegenerator.streamlit.app/",
    },
    {
        "num": "02",
        "name": "AI Automation Code Generator",
        "input": "The approved Excel and the live application",
        "output": "A Page Object Model project in Playwright (JavaScript) or Selenium (Java + TestNG)",
        "button": "Open the Automation Code Generator",
        "url": "https://appautomationcodegenerator.streamlit.app/",
    },
    {
        "num": "03",
        "name": "Playwright Test Fixer (MCP)",
        "input": "A failing Playwright test, inside IntelliJ",
        "output": "The cause and a one-line fix, applied after approval",
        "button": "Set it up from GitHub",
        "url": "https://github.com/samramkumarqa/QA_playwrightMCP",
    },
    {
        "num": "04",
        "name": "Suite Extender",
        "input": "An existing Playwright or Selenium project, and a change request or new test cases",
        "output": "New, updated and retired tests in the team's own style, after you review the diff",
        "button": "Open the Suite Extender",
        "url": "https://appsuiteextender.streamlit.app/",
    },
]

CSS = """
<style>
h1 {text-wrap: balance;}
.eyebrow {font-family: "JetBrains Mono", monospace; font-size: 0.8rem; letter-spacing: .18em;
          text-transform: uppercase; color: #0b6e70; margin-bottom: -0.5rem;}
.flow-wide {display: block; margin: .5rem 0 1.75rem;}
.flow-tall {display: none; margin: .5rem auto 1.75rem; max-width: 380px;}
@media (max-width: 720px) { .flow-wide {display: none;} .flow-tall {display: block;} }

.tools {display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px; align-items: stretch;}
@media (max-width: 1180px) { .tools {grid-template-columns: repeat(2, minmax(0, 1fr));} }
@media (max-width: 720px) { .tools {grid-template-columns: 1fr;} }
.tool {display: flex; flex-direction: column; background: #fffffe; border: 1px solid #d8ddd6;
       border-radius: 14px; overflow: hidden; min-width: 0;}
.tool-body {display: flex; flex-direction: column; gap: 12px; padding: 20px 22px 22px; flex: 1;}
.tool-num {font-family: "JetBrains Mono", monospace; color: #0b6e70; font-weight: 700; font-size: .9rem;}
.tool-name {font-size: 1.35rem; font-weight: 700; line-height: 1.25; color: #14213d; margin: 0;
            min-height: 2.5em; display: flex; align-items: flex-start;}
.io {display: grid; grid-template-columns: 3.2em 1fr; row-gap: 8px; font-size: .95rem; line-height: 1.45;
     color: #14213d; margin: 0;}
.io dt {font-family: "JetBrains Mono", monospace; font-size: .72rem; letter-spacing: .08em; color: #4a5668;
        padding-top: .2em;}
.io dd {margin: 0;}
a.tool-btn, a.tool-btn:visited {margin-top: auto; display: block; text-align: center; background: #0b6e70;
       color: #ffffff !important; text-decoration: none; font-weight: 600; padding: 11px 14px; border-radius: 8px;}
a.tool-btn:hover {background: #095a5c;}
a.tool-btn:focus-visible {outline: 3px solid #14213d; outline-offset: 2px;}
.tool:has(a.tool-btn:hover) {border-color: #0b6e70;}
</style>
"""


def card(t: dict) -> str:
    return (
        f'<div class="tool">'
        f'<div class="tool-body">'
        f'<span class="tool-num">{t["num"]}</span>'
        f'<div class="tool-name">{t["name"]}</div>'
        f'<dl class="io"><dt>IN</dt><dd>{t["input"]}</dd><dt>OUT</dt><dd>{t["output"]}</dd></dl>'
        f'<a class="tool-btn" href="{t["url"]}" target="_blank" rel="noopener">{t["button"]} →</a>'
        f"</div></div>"
    )


st.set_page_config(page_title="QA AI Toolkit", page_icon="🧰", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)

st.markdown('<p class="eyebrow">QA AI Toolkit</p>', unsafe_allow_html=True)
st.title("From a requirements document to a green automation suite", anchor=False)
st.markdown(
    "Four AI tools that cover the testing life cycle: writing test cases, scripting automation, fixing failing "
    "tests, and keeping the suite in step when the requirements change. The output of each one is the input of "
    "the next, and a QA engineer approves every step."
)
st.markdown(FLOW_SVG, unsafe_allow_html=True)
st.markdown('<div class="tools">' + "".join(card(t) for t in TOOLS) + "</div>", unsafe_allow_html=True)
