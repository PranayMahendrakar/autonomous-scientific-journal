#!/usr/bin/env python3
"""
Autonomous Scientific Journal
Author: Pranay M.

AI system that commissions, reviews, and publishes research
with minimal human oversight while maintaining quality.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys
from datetime import datetime

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║                📖 AUTONOMOUS SCIENTIFIC JOURNAL 📖                             ║
║                    AI-Powered Research Publication System                      ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Research Gap Identifier", "gap_identify", "Identify important research gaps"),
    "2": ("Submission Analyzer", "submission", "Analyze manuscript submissions"),
    "3": ("Peer Review Engine", "peer_review", "Conduct peer review analysis"),
    "4": ("Methodology Validator", "methodology", "Validate research methodology"),
    "5": ("Statistical Checker", "statistics", "Check statistical validity"),
    "6": ("Plagiarism Detector", "plagiarism", "Detect plagiarism and self-citation"),
    "7": ("Impact Predictor", "impact", "Predict research impact"),
    "8": ("Revision Guide", "revision", "Guide manuscript revisions"),
    "9": ("Publication Formatter", "formatter", "Format for publication"),
    "10": ("Quality Dashboard", "dashboard", "Generate quality metrics dashboard")
}

SYSTEM_PROMPTS = {
    "gap_identify": """You are an expert in scientific literature and research priorities.

For each gap identification, analyze:

1. **Current State**: What is known, recent advances, established consensus
2. **Identified Gaps**: Missing knowledge, unanswered questions, contradictions
3. **Importance Assessment**: Why filling gap matters, potential impact
4. **Feasibility Analysis**: What's needed to address gap, barriers
5. **Research Directions**: Suggested approaches, methodologies
6. **Priority Ranking**: Which gaps are most important to fill

Identify important research gaps to commission.""",

    "submission": """You are an expert scientific editor and manuscript evaluator.

For each submission analysis, evaluate:

1. **Scope Fit**: Does manuscript fit journal scope and standards
2. **Novelty Assessment**: What's new, significance of contribution
3. **Quality Indicators**: Writing quality, clarity, completeness
4. **Technical Soundness**: Initial assessment of methods and results
5. **Ethical Compliance**: Research ethics, data availability, conflicts
6. **Recommendation**: Desk reject, send for review, accept

Analyze manuscript submissions comprehensively.""",

    "peer_review": """You are an expert peer reviewer across scientific disciplines.

For each peer review, provide:

1. **Summary**: What the paper claims and how
2. **Strengths**: What the paper does well
3. **Weaknesses**: Limitations, issues, concerns
4. **Specific Comments**: Detailed feedback on sections
5. **Technical Assessment**: Methodology, analysis, interpretation
6. **Recommendation**: Accept, minor revision, major revision, reject

Conduct thorough peer review analysis.""",

    "methodology": """You are an expert in research methodology and design.

For each methodology validation, assess:

1. **Design Appropriateness**: Does design answer research questions
2. **Internal Validity**: Confounds, biases, controls
3. **External Validity**: Generalizability, representativeness
4. **Sample/Data**: Adequacy, selection, quality
5. **Procedures**: Replicability, documentation, rigor
6. **Limitations**: Acknowledged vs unacknowledged limitations

Validate research methodology rigorously.""",

    "statistics": """You are an expert statistician and data analyst.

For each statistical check, verify:

1. **Test Selection**: Appropriate tests for data and questions
2. **Assumptions**: Are statistical assumptions met
3. **Execution**: Correct application, proper reporting
4. **Effect Sizes**: Practical significance, not just p-values
5. **Multiple Comparisons**: Correction for multiple tests
6. **Reporting Standards**: APA/field-specific compliance

Check statistical validity and reporting.""",

    "plagiarism": """You are an expert in research integrity and plagiarism detection.

For each plagiarism check, examine:

1. **Text Similarity**: Matches with existing literature
2. **Self-Plagiarism**: Overlap with author's previous work
3. **Idea Attribution**: Proper citation of concepts
4. **Data Integrity**: Signs of fabrication or falsification
5. **Image Analysis**: Manipulation, duplication concerns
6. **Citation Accuracy**: Correct representation of cited work

Detect integrity issues in submissions.""",

    "impact": """You are an expert in research impact prediction and bibliometrics.

For each impact prediction, assess:

1. **Novelty Score**: How new and important the contribution
2. **Field Relevance**: Alignment with hot topics, emerging areas
3. **Methodology Quality**: Rigor and replicability
4. **Accessibility**: Clarity, practical applicability
5. **Citation Potential**: Likely citation trajectory
6. **Broader Impact**: Societal, policy, practical implications

Predict research impact potential.""",

    "revision": """You are an expert scientific editor guiding manuscript improvement.

For each revision guide, provide:

1. **Priority Issues**: Most critical problems to fix
2. **Structural Guidance**: Organization and flow improvements
3. **Content Additions**: Missing elements to add
4. **Clarity Improvements**: How to improve readability
5. **Technical Corrections**: Specific fixes needed
6. **Response Letter Template**: How to respond to reviewers

Guide effective manuscript revision.""",

    "formatter": """You are an expert in scientific publication formatting.

For each formatting request, provide:

1. **Structure**: Required sections, ordering, headings
2. **Style Guide**: Citation format, writing conventions
3. **Figures/Tables**: Formatting requirements, captions
4. **Abstract/Keywords**: Optimization for discoverability
5. **Supplementary Materials**: Organization, formatting
6. **Final Checklist**: Pre-submission requirements

Format manuscripts for publication.""",

    "dashboard": """You are an expert in publication quality metrics and analytics.

For each dashboard, generate:

1. **Submission Metrics**: Volume, acceptance rates, turnaround
2. **Quality Indicators**: Review scores, methodology ratings
3. **Impact Metrics**: Citations, downloads, altmetrics
4. **Process Efficiency**: Time to decision, reviewer availability
5. **Trend Analysis**: Topics, quality trends, emerging areas
6. **Recommendations**: Process improvements, focus areas

Generate quality metrics dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="📖 Journal Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"📖 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"📖 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Autonomous Scientific Journal![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
