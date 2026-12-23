# Claim drift report, 2026-12-23

Article: https://ctaio.dev/en/labs/claude-code-pricing/

20 claims checked: 6 current, 1 superseded, 7 outdated, 5 not_found, 1 need a human. 0 extracted claims dropped by the quote gate.

Nothing here edits the article. An editor accepts or rejects each row.

## outdated

### The Claude Max 20x plan costs $200 per month and provides 20 times Pro's usage.

- Article says: `Max 20x $200/mo 20x Pro`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week* Fable included, up to half your weekly limit New $100 a month in API credits to build on the Claude Platform † New Early access to advanced Claude features Priority access at high traffic times Ultra For your longest tasks $200 Per month Try Claude Everything in Max, plus: No 5-hour limit ‡ 10x Pro usage every week*` ([source](https://claude.com/pricing))
- Why: The current $200 tier is Ultra with ten times Pro's weekly usage, while Max provides five times Pro usage.
- Suggested edit: Claude Ultra costs $200 per month and provides 10 times Pro's weekly usage.

### The Claude Team Standard plan costs $20 per seat per month.

- Article says: `Team (Standard) $20/seat/mo`
- Source says: `Team For teams of 2 to 150 Get Team plan Standard seat All Claude features, plus more usage than Pro* $20 Per seat / month if billed annually. $25 if billed monthly.` ([source](https://claude.com/pricing))
- Why: The $20 rate requires annual billing, and monthly billing costs $25 per seat.
- Suggested edit: Claude Team Standard costs $20 per seat per month billed annually or $25 billed monthly.

### The Claude Team Premium plan costs $100 per seat per month and gives 5x usage per seat.

- Article says: `Team (Premium) $100/seat/mo 5x usage per seat`
- Source says: `Team For teams of 2 to 150 Get Team plan Standard seat All Claude features, plus more usage than Pro* $20 Per seat / month if billed annually. $25 if billed monthly. Premium seat 5x more usage than standard seats* $100 Per seat / month if billed annually. $125 if billed monthly.` ([source](https://claude.com/pricing))
- Why: The $100 rate requires annual billing, and the usage multiplier is relative to Standard seats.
- Suggested edit: Claude Team Premium costs $100 per seat per month billed annually or $125 billed monthly and provides 5x the usage of a Standard seat.

### Claude Opus 4.6 API pricing is $5 per million input tokens and $25 per million output tokens, with a 200K token context window.

- Article says: `Opus 4.6 $5 $25 200K tokens`
- Source says: `| [Claude Opus 4.6](https://platform.claude.com/docs/en/models/opus-4-6/overview) | 1M tokens | 128K tokens | $5 / MTok | $25 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The Opus 4.6 prices remain accurate, but its context window is now 1M tokens.
- Suggested edit: Claude Opus 4.6 costs $5 per million input tokens and $25 per million output tokens, with a 1M-token context window.

### Claude Sonnet 4.6 API pricing is $3 per million input tokens and $15 per million output tokens, with a 200K token context window.

- Article says: `Sonnet 4.6 $3 $15 200K tokens`
- Source says: `| [Claude Sonnet 4.6](https://platform.claude.com/docs/en/models/sonnet-4-6/overview) | 1M tokens | 128K tokens | $3 / MTok | $15 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The Sonnet 4.6 prices remain accurate, but its context window is now 1M tokens.
- Suggested edit: Claude Sonnet 4.6 costs $3 per million input tokens and $15 per million output tokens, with a 1M-token context window.

### Enterprise is the only Claude tier that supports SSO/SAML single sign-on.

- Article says: `If your security team mandates single sign-on, Enterprise is the only tier that supports it.`
- Source says: `Security and administration Features Team Enterprise (self-serve) Enterprise (sales-assisted) Single sign-on (SSO) Yes Yes Yes` ([source](https://claude.com/pricing))
- Why: Team also supports single sign-on.
- Suggested edit: Claude Team and both self-serve and sales-assisted Enterprise plans support single sign-on.

### The Team Standard plan gives each developer Pro-equivalent access with centralized billing and admin controls.

- Article says: `The Team Standard plan ($20/seat/month) gives each developer Pro-equivalent access with centralized billing and admin controls.`
- Source says: `Team For teams of 2 to 150 Get Team plan Standard seat All Claude features, plus more usage than Pro* $20 Per seat / month if billed annually. $25 if billed monthly. Premium seat 5x more usage than standard seats* $100 Per seat / month if billed annually. $125 if billed monthly. Claude Code and Claude Duet § Claude Design, Slides, Docs, Sheets, Whiteboards, Motion, and Data Claude Science Microsoft 365, Claude Tag, and more Enterprise search across your organization Central billing and administration Single sign-on (SSO) Admin controls for remote and local connectors` ([source](https://claude.com/pricing))
- Why: Standard seats provide more usage than Pro, and the quoted $20 price requires annual billing.
- Suggested edit: Claude Team Standard provides more usage than Pro, centralized billing and admin controls for $20 per seat per month billed annually or $25 billed monthly.

## superseded

### Anthropic's prompt caching makes cached input tokens cost 90% less than uncached input tokens for API users.

- Article says: `Anthropic offers prompt caching for API users — cached input tokens cost 90% less than uncached.`
- Source says: `*<sup>1 Cache hits and refreshes on Claude Fable 5.2, Claude Mythos 5.2, Claude Fable 5.1, and Claude Mythos 5.1 are priced at 0.025x the base input price.</sup>* *<sup>2 Cache hits and refreshes on Claude Opus 5.6, Claude Opus 5.5, Claude Sonnet 5.6, and Claude Sonnet 5.5 are priced at 0.05x the base input price.</sup>* *<sup>All other models use the standard 0.1x multiplier.</sup>*` ([source](https://platform.claude.com/docs/en/about-claude/pricing.md))
- Why: The 90% discount still applies to Claude 4.6 and Haiku 4.5, while newer models offer larger discounts.
- Suggested edit: Prompt cache reads cost 90% less than standard input on most models, 95% less on Opus and Sonnet 5.5 and 5.6, and 97.5% less on Fable and Mythos 5.1 and 5.2.

## not_found

### Prompt caching activates automatically for repeated context, with no configuration needed.

- Article says: `The caching kicks in automatically for repeated context windows, so there's no configuration needed.`
- Why: The supplied documentation describes cache pricing and reuse without establishing whether repeated context activates caching automatically.

### Claude Enterprise includes SSO/SAML, SCIM, audit logs, SLAs, and custom contracts.

- Article says: `SSO/SAML, SCIM, audit logs, SLAs, custom contracts`
- Why: The sources confirm SSO, SCIM and audit logs but do not establish that SAML, SLAs and custom contracts are all included in Enterprise.

### The Pro plan's standard limits accommodate roughly 60K-100K tokens per day of interactive use before rate limiting becomes disruptive.

- Article says: `The Pro plan's standard usage limits accommodate roughly 60K-100K tokens per day of interactive use before rate limiting becomes disruptive.`
- Why: The supplied sources give no daily token estimate for Pro that verifies the 60K–100K range.

### Max 20x allows roughly 1.2M-2M tokens per day before rate limits.

- Article says: `Max 20x allows roughly 1.2M-2M tokens per day before rate limits.`
- Why: The current lineup no longer lists Max 20x, and the sources provide no daily token allowance for that plan.

### Max 5x allows roughly 300K-500K tokens per day.

- Article says: `Max 5x allows roughly 300K-500K tokens per day.`
- Why: The fivefold usage multiplier does not establish a daily allowance of 300K–500K tokens.

## current

### Claude's Free plan costs $0, has limited, rate-limited basic access, and includes no Claude Code agent features.

- Article says: `Free $0 Limited Basic access, rate-limited, no Claude Code agent features`
- Source says: `Free Try Claude $0 Free for everyone Try Claude Limited usage every 5 hours and every week * Chat on web, desktop, and mobile Search the web, create files, and run code Memory across conversations Connect your apps and tools Create Artifacts Claude Design, Slides, Docs, Sheets and Whiteboards Pro For everyday work $17 Per month with annual subscription discount ( $200 billed up front). $20 if billed monthly. Try Claude Everything in Free, plus: More usage than Free , every 5 hours and every week * Fable, paid with usage credits New Hand off and schedule tasks Claude Data Claude Code` ([source](https://claude.com/pricing))
- Why: Free remains $0 with usage limits, and Claude Code is an additional Pro feature.

### The Claude Pro plan costs $17 per month billed annually or $20 per month billed monthly.

- Article says: `Pro $17/mo (annual) · $20/mo (monthly)`
- Source says: `Pro For everyday work $17 Per month with annual subscription discount ( $200 billed up front). $20 if billed monthly.` ([source](https://claude.com/pricing))
- Why: Both advertised monthly rates match the article.

### The Claude Max 5x plan costs $100 per month and provides 5 times Pro's usage.

- Article says: `Max 5x $100/mo 5x Pro`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week*` ([source](https://claude.com/pricing))
- Why: Max still costs $100 monthly and provides five times Pro usage in both usage windows.

### Claude Haiku 4.5 API pricing is $1 per million input tokens and $5 per million output tokens, with a 200K token context window.

- Article says: `Haiku 4.5 $1 $5 200K tokens`
- Source says: `| [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) | 200K tokens | 64K tokens | $1 / MTok | $5 / MTok | * **MTok:** Million tokens. $5 / MTok is $5 for every million tokens.` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The model overview confirms both quoted token prices and the 200K-token context window for Haiku 4.5.

### Claude Code is included with any Claude subscription.

- Article says: `Claude Code is included with any Claude subscription.`
- Source says: `Is Claude Code included in my plan? Claude Code is included in all paid plans.` ([source](https://claude.com/pricing))
- Why: The claim holds when subscription means a paid plan, excluding Free.

### Max subscribers get priority access during high-demand periods.

- Article says: `Max subscribers also get priority access during high-demand periods`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week* Fable included, up to half your weekly limit New $100 a month in API credits to build on the Claude Platform † New Early access to advanced Claude features Priority access at high traffic times` ([source](https://claude.com/pricing))
- Why: Max explicitly includes priority access during high traffic.

## needs a human

- Claude Enterprise costs $20 per seat plus usage billed at API rates. (The evidence shows the $20 seat price requires annual billing and a 20-seat minimum, plus tax, all of which change what a reader pays and are missing from the claim marked current.)
