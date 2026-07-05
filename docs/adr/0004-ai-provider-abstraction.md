# ADR 0004: AI Provider Abstraction via Factory Pattern

**Status**: Accepted

## Context

The platform relies on AI for question generation, answer evaluation, report writing, and resume parsing. Locking into a single provider creates vendor risk, single points of failure, and pricing inflexibility.

## Decision

Implement an **AI Provider Factory** that selects the active provider based on the `AI_PROVIDER` environment variable. All providers implement a common interface.

## Alternatives Considered

### Direct SDK usage
- Call OpenAI SDK directly everywhere
- Simplest approach but tightly couples business logic to one provider

### Single provider with conditional branches
- `if provider == "openai": ... elif provider == "gemini": ...`
- Works but violates Open/Closed principle; adding a provider modifies existing code

### Proxy/service layer
- A single AI service that wraps all providers internally
- Cleaner but still requires modifying the service to add providers

## Rationale

1. **Vendor independence**: Swap providers by changing one env var
2. **Extensibility**: New providers implement the interface, register in the factory — no other code changes
3. **Failover**: Fallback to another provider if primary is unavailable
4. **Testing**: Mock the provider interface in tests without real API calls
5. **Cost optimization**: Route different tasks to different providers based on cost/quality tradeoffs

## Consequences

- All providers must implement the same interface (may not expose all provider-specific features)
- Factory must be kept in sync with available providers
- Provider-specific prompt engineering requires abstraction-compatible prompt design
