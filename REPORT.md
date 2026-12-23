# Claim drift report, 2026-12-23

Article: https://ctaio.dev/en/labs/claude-code-pricing/

19 claims checked: 7 current, 3 superseded, 6 outdated, 3 not_found, 0 need a human. 0 extracted claims dropped by the quote gate.

Nothing here edits the article. An editor accepts or rejects each row.

## outdated

### The Claude Max 20x plan costs $200 per month and provides twenty times Pro's usage.

- Article says: `Max 20x $200/mo 20x Pro`
- Source says: `Ultra For your longest tasks $200 Per month Try Claude Everything in Max, plus: No 5-hour limit ‡ 10x Pro usage every week*` ([source](https://claude.com/pricing))
- Why: The $200 plan is now Ultra with ten times Pro's weekly usage.
- Suggested edit: Claude Ultra costs $200 per month and provides 10x Pro's weekly usage, with no five-hour limit for verified accounts.

### Claude Opus 4.6, Sonnet 4.6 and Haiku 4.5 each have a 200K-token context window.

- Article says: `All three have a 200K context window.`
- Source says: `| [Claude Opus 4.6](https://platform.claude.com/docs/en/models/opus-4-6/overview) | 1M tokens | 128K tokens | $5 / MTok | $25 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: Opus 4.6 and Sonnet 4.6 support 1M tokens, while Haiku 4.5 retains its 200K context window.
- Suggested edit: Claude Opus 4.6 and Sonnet 4.6 each have a 1M-token context window, while Haiku 4.5 has a 200K-token context window.

### Anthropic's prompt caching makes cached input tokens cost 90% less than uncached input tokens for API users.

- Article says: `Anthropic offers prompt caching for API users — cached input tokens cost 90% less than uncached.`
- Source says: `| Cache read (hit) | 0.025x to 0.1x base input price | Same duration as the preceding write |` ([source](https://platform.claude.com/docs/en/about-claude/pricing.md))
- Why: Cache read discounts now range from 90% to 97.5% depending on the model.
- Suggested edit: Anthropic's API prompt cache reads cost 90% to 97.5% less than uncached input tokens, depending on the model, and cache writes incur separate charges.

### Claude Code is included with any Claude subscription.

- Article says: `Claude Code is included with any Claude subscription.`
- Source says: `Is Claude Code included in my plan? Claude Code is included in all paid plans.` ([source](https://claude.com/pricing))
- Why: The Free plan excludes Claude Code, so the claim needs a paid-plan qualification.
- Suggested edit: Claude Code is included with every paid Claude subscription.

### The Team Standard plan gives each developer Pro-equivalent access with centralized billing and admin controls.

- Article says: `The Team Standard plan ($20/seat/month) gives each developer Pro-equivalent access with centralized billing and admin controls.`
- Source says: `On Team plans, Standard seats give more than Pro and Premium seats give 5x more than Standard.` ([source](https://claude.com/pricing))
- Why: Standard seats now provide more usage than Pro while retaining centralized billing and administration.
- Suggested edit: Team Standard gives each developer more usage than Pro, with centralized billing and admin controls, for $20 per seat per month billed annually or $25 billed monthly.

### Enterprise is the only Claude tier that supports single sign-on.

- Article says: `If your security team mandates single sign-on, Enterprise is the only tier that supports it.`
- Source says: `Security and administration Features Team Enterprise (self-serve) Enterprise (sales-assisted) Single sign-on (SSO) Yes Yes Yes` ([source](https://claude.com/pricing))
- Why: Team also supports single sign-on.
- Suggested edit: Both Claude Team and Enterprise support single sign-on.

## superseded

### Claude Opus 4.6 API pricing is $5 per million input tokens and $25 per million output tokens.

- Article says: `Opus 4.6 $5 $25 200K tokens`
- Source says: `| Claude Opus 4.6 | $5 / MTok | $6.25 / MTok | $10 / MTok | $0.50 / MTok | $25 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/pricing.md))
- Why: The quoted rates remain correct for Opus 4.6, which Anthropic now lists as a legacy model.
- Suggested edit: Claude Opus 5.6 costs $4 per million input tokens and $20 per million output tokens.

### Claude Sonnet 4.6 API pricing is $3 per million input tokens and $15 per million output tokens.

- Article says: `Sonnet 4.6 $3 $15 200K tokens`
- Source says: `| Claude Sonnet 4.6 | $3 / MTok | $3.75 / MTok | $6 / MTok | $0.30 / MTok | $15 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/pricing.md))
- Why: The quoted rates remain correct for Sonnet 4.6, which Anthropic now lists as a legacy model.
- Suggested edit: Claude Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens.

### Claude Haiku 4.5 API pricing is $1 per million input tokens and $5 per million output tokens.

- Article says: `Haiku 4.5 $1 $5 200K tokens`
- Source says: `| Claude Haiku 4.5 | $1 / MTok | $1.25 / MTok | $2 / MTok | $0.10 / MTok | $5 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/pricing.md))
- Why: The quoted rates remain correct for legacy Haiku 4.5, while Haiku 5.5 uses prompt-length pricing.
- Suggested edit: Claude Haiku 5.5 costs $0.10 per million input tokens and $0.50 per million output tokens for prompts up to 100,000 tokens, rising to $0.50 and $2.50 respectively for longer prompts.

## not_found

### The Enterprise plan includes SSO/SAML, SCIM, audit logs, SLAs and custom contracts.

- Article says: `SSO/SAML, SCIM, audit logs, SLAs, custom contracts`
- Why: The sources confirm SSO, SCIM and audit logs but do not establish the full claim about SAML, SLAs and custom contracts.

### Prompt caching kicks in automatically for repeated context, with no configuration needed.

- Article says: `The caching kicks in automatically for repeated context windows, so there's no configuration needed.`
- Why: The supplied pricing documentation describes cache operations but does not establish whether caching requires configuration.

### Enterprise provides detailed usage logging showing who ran which queries, when, and with how many tokens.

- Article says: `Enterprise provides detailed usage logging — who ran what queries, when, and how many tokens.`
- Why: The sources confirm audit logs, usage analytics and a Compliance API but do not specify whether logs expose individual queries, timestamps and token counts together.

## current

### Anthropic's Free plan costs $0 and offers basic, rate-limited access without Claude Code agent features.

- Article says: `Free $0 Limited Basic access, rate-limited, no Claude Code agent features`
- Source says: `Free Try Claude $0 Free for everyone Try Claude Limited usage every 5 hours and every week` ([source](https://claude.com/pricing))
- Why: Free remains rate-limited and the feature comparison excludes Claude Code.

### The Claude Pro plan costs $17 per month billed annually or $20 per month billed monthly.

- Article says: `Pro $17/mo (annual) · $20/mo (monthly)`
- Source says: `Pro For everyday work $17 Per month with annual subscription discount ( $200 billed up front). $20 if billed monthly.` ([source](https://claude.com/pricing))
- Why: Both advertised Pro prices remain unchanged.

### The Claude Max 5x plan costs $100 per month and provides five times Pro's usage.

- Article says: `Max 5x $100/mo 5x Pro`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week*` ([source](https://claude.com/pricing))
- Why: Max still costs $100 monthly and provides five times Pro usage.

### The Team Standard plan costs $20 per seat per month.

- Article says: `Team (Standard) $20/seat/mo`
- Source says: `Standard seat All Claude features, plus more usage than Pro* $20 Per seat / month if billed annually. $25 if billed monthly.` ([source](https://claude.com/pricing))
- Why: The quoted price applies to annual billing, while monthly billing costs $25 per seat.

### The Team Premium plan costs $100 per seat per month and provides 5x usage per seat.

- Article says: `Team (Premium) $100/seat/mo 5x usage per seat`
- Source says: `Premium seat 5x more usage than standard seats* $100 Per seat / month if billed annually. $125 if billed monthly.` ([source](https://claude.com/pricing))
- Why: The $100 annual-billing rate remains valid and the usage multiplier is relative to Standard seats.

### The Enterprise plan costs $20 per seat plus usage billed at API rates.

- Article says: `Enterprise $20/seat + usage at API rates`
- Source says: `Seat price + usage at API rates US$20/seat/month + tax, billed annually, 20 seat minimum.` ([source](https://claude.com/pricing))
- Why: Enterprise retains the quoted pricing structure with annual billing and a 20-seat minimum.

### Max subscribers get priority access during high-demand periods.

- Article says: `Max subscribers also get priority access during high-demand periods`
- Source says: `Early access to advanced Claude features Priority access at high traffic times` ([source](https://claude.com/pricing))
- Why: Priority access during high traffic remains a Max benefit.

