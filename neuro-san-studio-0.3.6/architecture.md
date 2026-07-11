# MainfrAI Modernizer Architecture

MainfrAI Modernizer is a multi-agent modernization network built on top of Cognizant AI Lab's neuro-san-studio framework. It combines a front-man agent, two Python coded tools, and six specialist agents to deliver a structured, traceable mainframe-to-Azure modernization analysis.

## Architecture Overview

- Front-man agent: `mainfrai_modernizer`
  - Acts as the entry point for COBOL/JCL inputs.
  - Calls `cobol_metrics` first to extract objective source metrics.
  - Calls `knowledge_base` second to retrieve grounded TCO and compliance facts.
  - Delegates work to six specialist agents in strict order and assembles the final response.

- Coded tools:
  - `cobol_metrics`: extracts measurable COBOL characteristics such as total lines, GOTO count, PERFORM count, COMP-3 fields, CALL count, and whether `EXEC SQL` is present.
  - `knowledge_base`: returns traceable synthetic benchmark facts for annual mainframe cost, Azure RI cost, savings, breakeven, multi-year TCO, and explicit SOX/PCI-DSS/GDPR/HIPAA citations.

- Specialist agents:
  1. `business_explainer`
  2. `azure_architect`
  3. `roadmap_planner`
  4. `python_converter`
  5. `tooling_deployer`
  6. `risk_compliance_officer`

## Delegation Flow

1. User submits COBOL or JCL source to `mainfrai_modernizer`.
2. The front-man calls `cobol_metrics` to ground the analysis in factual source counts.
3. The front-man calls `knowledge_base` to ground all cost and compliance references.
4. The front-man invokes specialist agents in order. Each specialist produces one section of the final modernization analysis.
5. `mainfrai_modernizer` assembles all six sections into a single labeled response and enforces the standard closing menu.

## Neuro-san Features Used

- `registries/` HOCON network configuration for agent and coded tool registration.
- `llm_config` per-network Anthropic model declaration.
- Python `CodedTool` implementation for deterministic tool execution.
- `max_steps` and `max_execution_seconds` controls to manage agent runtime.
- Manifest registration so the network is discoverable by the neuro-san runtime.
