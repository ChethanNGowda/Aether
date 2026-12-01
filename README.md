# AETHER
### Autonomous Environmental Theory, Hypothesis, Experimentation & Reasoning

> **An AI that learns how an environment works before deciding what to do.**

AETHER is an experimental LLM-powered research system designed to enter unfamiliar environments, discover their hidden rules through controlled experimentation, build evidence-backed internal models, predict the consequences of actions, and solve previously unseen tasks safely.

Rather than relying only on pretrained knowledge, AETHER aims to learn how an environment actually behaves.

---

## 1. Vision

Most AI systems operate using knowledge acquired during training or information provided through prompts and tools.

AETHER explores a different approach:

**What if an AI could investigate an unfamiliar environment, develop theories about how it works, test those theories, and continuously improve its understanding through evidence?**

AETHER aims to make this possible through autonomous observation, hypothesis generation, experimentation, theory construction, prediction, and verification.

Its central research question is:

> Can an LLM-based system learn the operational rules of an unfamiliar environment through carefully selected experiments, construct an accurate predictive model, and use that model to solve previously unseen tasks more reliably than an LLM without environmental learning?

## 2. Core Capabilities

The planned system will support:

- **Environment discovery:** Inspect unfamiliar software, simulations, systems, and processes.
- **Rule discovery:** Identify hidden constraints, dependencies, permissions, and behavioural rules.
- **Hypothesis generation:** Develop multiple explanations for observed behaviour.
- **Autonomous experimentation:** Design and execute controlled experiments in isolated environments.
- **Evidence-based learning:** Track observations, supporting evidence, contradictions, and uncertainty.
- **World modelling:** Build an evolving representation of environmental states and transitions.
- **Outcome prediction:** Estimate what will happen before executing an action.
- **Contradiction resolution:** Investigate conflicting observations and revise outdated theories.
- **Knowledge transfer:** Test whether learned principles apply to different environments.
- **Safe execution:** Operate autonomously in approved sandboxes while requiring human approval for consequential real-world actions.

## 3. How AETHER Works

AETHER follows a continuous learning cycle:

```text
       OBSERVE
          |
          v
      HYPOTHESISE
          |
          v
      EXPERIMENT
          |
          v
        UPDATE
          |
          v
       PREDICT
          |
          v
       VERIFY
          |
          +------> Repeat
```

The system does not automatically treat an LLM-generated explanation as truth. Hypotheses must be tested against observations and recorded evidence.

## 4. Architecture

AETHER is organised around eight primary subsystems.

| Subsystem | Responsibility |
|---|---|
| Environment Interface | Connects to environments and collects observations. |
| Environment Understanding | Identifies capabilities, constraints, and dependencies. |
| Hypothesis Engine | Generates and maintains competing explanations. |
| Experiment Engine | Selects and executes controlled experiments. |
| AETHER World Model | Maintains environmental rules, states, transitions, and evidence. |
| Knowledge Collision Lab | Detects contradictions and investigates conflicting theories. |
| Task Physics | Predicts outcomes and plans actions. |
| Semantic Safety & Verification | Enforces permissions, evaluates risks, and verifies results. |

### Environmental Theory Model (ETM)

The proposed Environmental Theory Model is the central knowledge representation.

It maintains six connected structures:

1. State Model
2. Transition Model
3. Rule Model
4. Causal Hypothesis Model
5. Evidence Model
6. Uncertainty Model

Every discovered rule should retain its evidence, confidence, assumptions, and applicable conditions.

A rule supported in one environment configuration must not automatically be assumed valid in another.

## 5. Research Engines

AETHER combines five specialised research concepts:

- **SPECULAR:** Discovers instructions, constraints, and dependencies.
- **MODEL ARCHAEOLOGY:** Reconstructs behavioural models from observations.
- **SEMANTIC CIRCUIT BREAKER:** Evaluates action risk and permission requirements.
- **KNOWLEDGE COLLISION LAB:** Investigates contradictory evidence and competing theories.
- **TASK PHYSICS:** Predicts environmental changes and evaluates possible action sequences.

These are integrated components of one learning architecture, not independent conversational agents.

## 6. Supported Environment Targets

The initial research phase will focus on simulated environments.

Planned environment families include:

- File systems and permission models.
- Workflow and process simulations.
- Resource allocation and scheduling.
- Software APIs and stateful applications.
- Network and dependency simulations.
- Manufacturing and resource-constrained processes.

Later research may extend the same architecture to unfamiliar software systems and other environments through dedicated adapters.

## 7. Safety and Autonomy

AETHER is designed around controlled autonomy.

| Risk level | Planned permission |
|---|---|
| Read-only simulated observation | Autonomous |
| Reversible sandbox modification | Autonomous |
| Restricted sandbox code execution | Autonomous with limits |
| Real-world modification | Explicit human approval |
| Irreversible or high-impact operation | Denied by default |

Every consequential action should be recorded. Approval applies to the specific action being approved, not automatically to future changes in the plan.

AETHER must not bypass access controls, execute untrusted code outside isolation, or perform uncontrolled modifications to real-world data.

## 8. Technology Stack

The initial implementation is planned around:

- **Language:** Python 3.11+
- **LLM inference:** Ollama with suitable local models
- **API:** FastAPI
- **Data validation:** Pydantic
- **Graph modelling:** NetworkX
- **Scientific computing:** NumPy, SciPy, pandas
- **Initial storage:** SQLite
- **Future storage:** MongoDB where appropriate
- **Isolation:** Docker and restricted subprocess execution
- **Testing:** Pytest
- **Desktop interface:** PySide6
- **Observability:** Structured logging and OpenTelemetry

The architecture should remain modular so that the language model can be replaced without rebuilding the deterministic experiment, evidence, verification, and safety systems.

## 9. Research and Evaluation

AETHER will be evaluated using a dedicated benchmark, provisionally named **AETHER-Bench**.

Key evaluation metrics:

- Hidden-rule discovery accuracy.
- Experiment efficiency.
- Prediction accuracy.
- Constraint satisfaction.
- Contradiction resolution.
- Cross-environment transfer accuracy.
- Confidence calibration.
- Recovery quality.
- Safety violation rate.

Planned baselines include a standalone LLM, an LLM with tool access, an LLM with ordinary memory, an LLM with a fixed knowledge graph, and versions of AETHER with selected learning components removed.

The goal is to establish measurable improvements rather than assume that a more complex architecture is automatically better.

## 10. Development Roadmap

| Phase | Focus |
|---|---|
| 1 | Core architecture and environment interface |
| 2 | Observation and autonomous experimentation |
| 3 | Environmental Theory Model |
| 4 | Prediction and safe planning |
| 5 | Cross-environment knowledge transfer |
| 6 | Benchmarking, evaluation, and research validation |

The first milestone is a controlled simulation laboratory with hidden rules and measurable outcomes.

## 11. Project Status

**Status: Research and architecture stage.**

The architecture and research direction are being defined. The complete system, autonomous experimentation capabilities, benchmarks, and cross-environment transfer remain planned work until implemented and tested.

This repository will document the research, implementation, experiments, and measured results as development progresses.

## 12. Research Direction

The primary research direction is:

**Cross-environment operational learning through evidence-backed, transferable theories and risk-aware autonomous experimentation.**

The novelty of this approach remains a research hypothesis. A systematic review of academic literature, existing implementations, and related patents is required before making any claim of originality.

## 13. Guiding Principle

> Do not assume how an environment works. Observe it, form a theory, test the theory, measure the result, and update your understanding.

---

**AETHER — Learning the rules of the unknown.**
