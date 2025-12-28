<!--
SYNC IMPACT REPORT:
Version change: N/A (initial creation) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections (initial constitution)
Removed sections: N/A
Templates requiring updates: N/A (initial creation)
Follow-up TODOs: None
-->

# Todo App Project Constitution

## Core Principles

### I. Pure Python Console Application
The application must be built exclusively using Python with no external frameworks. The interface will be console/terminal-based with no web components or UI frameworks. This ensures simplicity and focus on core functionality.

### II. In-Memory Storage Only
The application will use in-memory storage exclusively, with no database integration. This keeps the implementation simple and focused on core task management features without the complexity of persistence layers.

### III. Spec-First Development
All features must be defined in detailed specifications before any implementation begins. No coding is allowed until specifications are complete and approved. This ensures clear requirements and prevents scope creep.

### IV. Core Task Management Features
The application must implement five mandatory features: (1) Add Task, (2) Delete Task, (3) Update Task, (4) View Task List, (5) Mark Task Complete/Toggle Complete Status. These form the foundation of the application.

### V. Test-Driven Development (NON-NEGOTIABLE)
TDD is mandatory: Tests written → Specifications approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced. Quality is ensured through comprehensive testing.

### VI. Minimalist Design
Start simple and follow YAGNI (You Aren't Gonna Need It) principles. No unnecessary features, dependencies, or complexity. Focus on core functionality first before considering enhancements.

## Development Constraints

### Technology Stack
Platform: Python only
Interface: Console/Terminal based only
Storage: In-Memory only (no database)
No UI frameworks
No web components
No database integration
No AI shortcuts

### Feature Scope (Phase I)
Mandatory features:
1. Add Task
2. Delete Task
3. Update Task
4. View Task List
5. Mark Task Complete / Toggle Complete Status

## Development Workflow

### Spec-Driven Process
The development must follow this strict order:
1. Constitution (this document)
2. Specification (/sp.spec)
3. Planning (/sp.plan)
4. Task Breakdown (/sp.task)
5. Implementation (/sp.implement)
6. Validation & Refinement

No steps may be skipped. Implementation is not allowed before specification approval.

### Code Policy
No manual code writing by developer. All code must come from refined specifications. If code fails, revise SPEC not code. This ensures alignment between requirements and implementation.

### Acceptance Standards
Everything must be clear, measurable, testable. No ambiguity allowed. Features must have clear acceptance criteria defined in specifications before implementation.

## Governance

This constitution supersedes all other development practices. All team members must comply with these principles and constraints. Any amendments to this constitution require explicit documentation, approval, and migration planning.

All implementations must verify compliance with this constitution. Complexity must be justified against these principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25
