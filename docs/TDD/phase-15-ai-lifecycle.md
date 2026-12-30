# Phase 15 — AI/ML Lifecycle

## 15.1 Applicability and permitted capabilities

AI is an optional product capability, not a prerequisite for the MVP. If enabled, its allowed tasks are:

1. Extract candidate structured fields and source locations from an approved document.
2. Draft a plain-language explanation using already approved records and deterministic calculations.

AI must not set authoritative values, calculate money, establish NAV, determine investment eligibility or suitability, recommend or execute an investment, change access, approve a report, or move funds. If provider/privacy/security approval is absent, use manual intake and standard deterministic reports.

## 15.2 Provider and model selection

No provider or model has been selected. Compare managed enterprise API versus self-hosting on data residency, zero-retention/no-training evidence, subprocessor list, access controls, model/version stability, quality on Hebrew and English financial documents, latency, throughput, audit evidence, cost, contractual deletion, and exit options.

The pilot default is a managed API only if formal privacy/security/legal approval confirms the processing conditions. Otherwise the feature remains disabled. Self-hosting is not assumed to be safer: it requires model operations, patching, GPU capacity, abuse controls, and security ownership.

## 15.3 Data and orchestration contract

The import service creates an immutable source artifact and metadata. A policy service determines whether a document class and Tenant permit AI. A worker sends the minimum necessary pages/fields with a versioned prompt/schema and no unrelated family data. The provider response is parsed against a strict JSON schema; malformed, unsupported, or uncited values are rejected or marked for manual review.

Candidate shape:

```json
{
  "schema_version": "1",
  "document_type": "fund_statement",
  "fields": [
    {
      "field": "valuation_amount",
      "candidate_value": "125000.00",
      "currency": "USD",
      "as_of": "2026-09-30",
      "source_locator": {"page": 2, "text_span": "NAV ..."},
      "confidence": 0.0
    }
  ],
  "warnings": ["Verify value against source"]
}
```

The example is illustrative only; actual field sets are driven by source templates. Confidence scores are not calibrated truth probabilities and must not drive automatic financial approval.

## 15.4 Prompt and model lifecycle

- Store prompt templates, output schemas, evaluations, and release notes in version control without customer data.
- Record provider, model/API version, prompt hash, schema version, parser version, evaluation result, and job ID for each inference.
- Require code review and Product/Analyst approval for prompt/model changes.
- Run offline evaluation and adversarial prompt-injection suite before release.
- Promote through a limited internal/staging cohort; compare correction and abstention metrics; maintain a one-step rollback and feature kill switch.
- Never silently change model version if provider supports pinning; if forced migration occurs, pause or revalidate before processing customer documents.

## 15.5 Evaluation design

Build a synthetic or explicitly redacted golden corpus covering Hebrew/English, scanned and digital PDFs, tables, statement layouts, decimal separators, multiple currencies, missing/conflicting values, stale dates, footnotes, corrected statements, and malicious instructions embedded in text.

Measure by document type and criticality:

- exact/normalized field accuracy;
- source-locator correctness;
- false-positive extraction rate;
- abstention and low-confidence rate;
- critical-field error rate;
- analyst correction/rejection rate;
- median and p95 review time;
- output schema validity;
- latency, tokens, cost per document, and provider error rate.

Set numeric acceptance thresholds with analysts before pilot. No score makes an extraction authoritative; human review remains required. Any incorrect critical amount/date/currency or unsupported source citation blocks model/prompt promotion until root cause, mitigation, and regression test are approved.

## 15.6 Runtime monitoring and safety

Monitor latency, quota exhaustion, schema failure, refusal, cost, corrections, reviewer rejection, and drift in document type or language. Aggregate metrics must exclude names, account/asset IDs, exact amounts, document text, prompts, and direct personal identifiers.

Treat document text as data, never instructions. Disable tool calls and external actions. Restrict output to schema; reject links/code/commands not expected by the contract. Per-file/page/token/tenant limits protect cost and availability. Circuit breaker and manual mode activate on provider outage, repeated schema failures, unsafe output, quota threshold, or failed privacy configuration.

User-facing labels distinguish “AI-assisted draft” from reviewed data. The UI displays original source location and correction controls. Do not present model confidence as an investment confidence or guaranteed accuracy.

## 15.7 Privacy, retention, and provider controls

Before any real customer content is processed, verify the contract and actual account settings for zero retention/no training (or separately approved retention), region, subprocessors, abuse monitoring, deletion, incident notice, access logs, and support access. If the provider changes terms or processing route, automatically disable the integration until re-approved.

Retain only the structured candidate and audit metadata necessary for review under the approved retention schedule. Do not use client content for fine-tuning, general evaluation, or product analytics without separate written approval and lawful basis.

## 15.8 Cost, rate limits, and fallback

Set maximum pages/document, tokens/job, concurrent jobs, daily/tenant spend, retry count, and monthly budget. Estimate and report cost per completed review, not only provider cost. Cache only non-sensitive, versioned reference outputs; do not share cached client extraction across tenants. On budget or provider limits, pause AI jobs and present a manual workflow without losing source files or review state.

## 15.9 Go-live checklist

Provider due diligence and DPA; processing region confirmation; threat/privacy review; secret and egress configuration; approved data classes; synthetic golden corpus; thresholds; monitoring; quota/budget; manual runbook; kill switch; reviewer training; and a signed AI feature approval. Otherwise Phase 15 is designed but not activated.
