# LangChain:

## Langgraph over Langchain:
    - Chaining works in chain format, if we want to jump to other step in process at any point it is not possible in Langchain environment.
    - Chaining is best for Linear flow.

### Core Architectural Differences

| Feature | LangChain | LangGraph |
| :--- | :--- | :--- |
| **Workflow Structure** | Linear sequences (Directed Acyclic Graphs) where data flows step-by-step from input to output. | Cyclic graphs made of nodes and conditional edges that support loops, branching, and parallel execution. |
| **State Management** | Implicit state handling focused mainly on passing basic chat history or context along a chain. | Explicit, centralized state persistence with built-in checkpointing to pause, resume, or rewind workflows. |
| **Control & Determinism** | Higher-level abstraction designed for fast assembly and standard execution patterns. | Fine-grained control over every transition, allowing you to mix deterministic code with agentic decisions. |
| **Human-in-the-Loop** | Limited native support for interrupting and resuming mid-workflow. | Native support for human approval gates, state editing, and error recovery. |
| **Learning Curve** | Lower barrier to entry with straightforward pipe syntax for rapid prototyping. | Steeper learning curve requiring explicit state schemas and graph topology design. |

### When to Choose Each Framework

* **Choose LangChain for straightforward pipelines:** It excels at standard Retrieval-Augmented Generation (RAG), document summarization, data extraction, and single-turn chatbots. Its extensive library of over 600 integrations makes connecting to vector databases, document loaders, and LLM providers very fast.
* **Choose LangGraph for complex agentic systems:** It is the better option when an application needs to evaluate its own outputs, retry failed tool calls, route tasks dynamically across multiple specialized agents, or wait for human approval before taking an action.
* **Use both together in production:** Developers commonly use LangGraph to orchestrate the overall application state and decision loops while using LangChain components inside individual nodes to handle prompts, parsers, and model calls.


## Terminologies:
    - Node: Functions (Python)
    - Conditional Node: a node from where any condition is emerging -> these can decide the next node.
    - Edges: Connection b/w nodes is edges.

## Core Graph Primitives

* **State:** A shared data structure (typically defined using a Python `TypedDict` or a `Pydantic` `BaseModel`) that represents the current snapshot of your application. Every node receives the current state as input and returns updates to it, while **reducer functions** dictate whether new data overwrites existing keys or appends to them (such as adding new chat messages to a list).
* **Nodes:** Standard Python functions or runnables that perform the actual work in your workflow. Each node takes the current state, executes logic—such as calling an LLM, querying a database, or running a tool—and returns a dictionary containing only the state fields it wants to update.
* **Edges:** Control flow and routing rules that connect nodes together. **Normal edges** always transition from one specific node to the next, while **conditional edges** use a routing function to inspect the current state and dynamically decide which node to visit next (or whether to finish execution via the special `END` node).

## Orchestration and Execution Layers

* **StateGraph:** The main builder class used to assemble your nodes, edges, and state schema into a cohesive blueprint. Once you define the structure, calling `.compile()` validates the graph topology and transforms it into an executable runnable object.
* **Checkpointers (Persistence):** A mechanism that saves a snapshot of the graph's state at every single step of execution into a database or memory store. This enables multi-turn conversational memory, fault tolerance, **time-travel debugging** (rewinding to an earlier state), and **human-in-the-loop** workflows where execution pauses for manual approval before resuming.
* **Subgraphs:** Independent, compiled graphs that are embedded as single nodes inside a larger parent graph. Subgraphs are especially useful for building **multi-agent architectures**, allowing each specialized agent to maintain its own internal logic and private state while communicating selectively with the main workflow.


# Key Concepts for Multi-Agent Systems

**Multi-agent systems** in AI are built around **specialized agents, orchestration patterns, shared memory, and communication protocols** that allow multiple distinct LLMs to collaborate on complex tasks. Instead of relying on a single prompt to handle everything, you divide responsibilities across focused workers that coordinate to reach a shared goal.

## Core Architectural Concepts

* **Agent Specialization (Role & Tool Scoping):** Each agent is given a narrow role, a tailored system prompt, and access only to the specific tools it needs. Keeping each agent focused reduces hallucinations and prevents tool confusion when handling large workflows.
* **Orchestration Topologies:** Defines how control flows between agents. Common patterns include **Supervisor** (a central manager delegates tasks to workers and synthesizes results), **Network/Swarm** (agents hand off control directly to peers based on their expertise), and **Hierarchical** (teams of sub-agents report to mid-level supervisors).
* **Handoffs and Routing:** The mechanisms agents use to transfer control and context to another agent. In frameworks like LangGraph, this is handled dynamically using conditional edges or specialized routing primitives (such as `Command`) that specify both the next agent to run and the updated state payload.
* **Shared vs. Private State (Memory):** Determines what information is global and what stays local. A **shared scratchpad** lets all agents see the overall conversation history and intermediate outputs, while **private state** (often isolated inside subgraphs) hides an individual agent's noisy internal tool calls from the rest of the team.
* **Communication Protocols:** Governs how agents pass structured data back and forth. Agents can append messages to a shared transcript, update specific typed fields in a global state object, or communicate across network boundaries using standards like the **Model Context Protocol (MCP)** or **Agent-to-Agent (A2A)** protocols.
* **Human-in-the-Loop (HITL) & Guardrails:** Prevents multi-agent loops from spiraling or executing unintended actions. Systems use explicit interrupt checkpoints for human approval before high-stakes tool calls, alongside max-iteration limits and output validators to keep execution safe and bounded.






###########

State:
    - Storage ko ham ek state me store karke rakhte hai
    - we need pydantic library to maintain this state.






LLM temperature is a hyperparameter that controls the randomness and creativity of a model's output by modifying the probability distribution of predicted tokens. ⁠ It is applied during the sampling phase of text generation, effectively acting as a dial to balance predictability against novelty.

- Low Temperature (0.0–0.3): Makes the output highly deterministic and focused by favoring the most probable next words. This is ideal for fact-based QA, code generation, or tasks requiring strict consistency, though it may lead to repetitive outputs. ⁠

- Medium Temperature (0.5–0.8): Provides a balance between coherence and variety, serving as a common default for general conversational applications and summarization.

- High Temperature (0.9–1.5+): Flattens the probability distribution, increasing the likelihood of selecting less common words. This enhances creativity and diversity, making it suitable for brainstorming or creative writing, but risks incoherence or hallucinations if set too high. ⁠