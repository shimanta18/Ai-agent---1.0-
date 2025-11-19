# Smart Enterprise Support Agent

## Problem
Enterprises are overwhelmed with repetitive queries. Manual responses slow down operations and degrade user experience.

## Solution
A multi-agent chat system that routes, answers, and fetches info automatically using LLMs and company info tools.

## Architecture
- Router Agent (acts as manager)
- HR, IT, CS Sub-agents (LLM-powered, with FAQ tools)
- In-memory session storage
- Logging/tracing
- Easily extensible for other departments

## Key Concepts Demonstrated
- Multi-agent routing & LLM-powered sub-agents
- Tool usage (FAQ search and company APIs)
- Session and memory management
- Observability with logging
- Deployment-ready sample for Google Agent Engine

## Setup
1. Clone repo.
2. Install dependencies: `pip install adk`
3. Run `python enterprise_agent.py`
4. (Optional) Deploy on Google Agent Engine — see deployment docs.

## Diagram

(User) -> [Input] -> [Router Agent]
                        |-> [HR/IT/CS Agent] -> [FAQ Tool | LLM | Session Memory]
                        |-> [Observability Log]

## Example Interaction

