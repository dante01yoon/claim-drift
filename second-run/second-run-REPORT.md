# Claim drift report, 2026-12-23

Article: https://ctaio.dev/en/labs/claude-code-pricing/

17 claims checked: 6 current, 0 superseded, 4 outdated, 4 not_found, 3 need a human. 0 extracted claims dropped by the quote gate.

Nothing here edits the article. An editor accepts or rejects each row.

## outdated

### The Claude Max 20x plan costs $200 per month and provides 20 times the usage of Pro.

- Article says: `Max 20x $200/mo 20x Pro`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week* Fable included, up to half your weekly limit New $100 a month in API credits to build on the Claude Platform † New Early access to advanced Claude features Priority access at high traffic times Ultra For your longest tasks $200 Per month Try Claude Everything in Max, plus: No 5-hour limit ‡ 10x Pro usage every week*` ([source](https://claude.com/pricing))
- Why: The current $200 tier is Ultra with 10x weekly Pro usage, while Max offers 5x usage.
- Suggested edit: Claude Ultra costs $200 per month and provides 10 times the weekly usage of Pro.

### Enterprise is the only Claude tier that supports single sign-on.

- Article says: `If your security team mandates single sign-on, Enterprise is the only tier that supports it.`
- Source says: `Security and administration Features Team Enterprise (self-serve) Enterprise (sales-assisted) Single sign-on (SSO) Yes Yes Yes` ([source](https://claude.com/pricing))
- Why: The comparison explicitly confirms SSO for Team and both Enterprise options.
- Suggested edit: Claude Team and Enterprise both support single sign-on (SSO).

### Opus 4.6 API pricing is $5 per million input tokens and $25 per million output tokens, with a 200K-token context window.

- Article says: `Opus 4.6 $5 $25 200K tokens`
- Source says: `| [Claude Opus 4.6](https://platform.claude.com/docs/en/models/opus-4-6/overview) | 1M tokens | 128K tokens | $5 / MTok | $25 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The quoted Opus 4.6 prices remain correct, but its context window is now 1M tokens.
- Suggested edit: Opus 4.6 costs $5 per million input tokens and $25 per million output tokens, with a 1M-token context window.

### Sonnet 4.6 API pricing is $3 per million input tokens and $15 per million output tokens, with a 200K-token context window.

- Article says: `Sonnet 4.6 $3 $15 200K tokens`
- Source says: `| [Claude Sonnet 4.6](https://platform.claude.com/docs/en/models/sonnet-4-6/overview) | 1M tokens | 128K tokens | $3 / MTok | $15 / MTok |` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The quoted Sonnet 4.6 prices remain correct, but its context window is now 1M tokens.
- Suggested edit: Sonnet 4.6 costs $3 per million input tokens and $15 per million output tokens, with a 1M-token context window.

## not_found

### The Team Standard plan costs $20 per seat per month and includes a shared workspace, admin controls and priority support.

- Article says: `Team (Standard) $20/seat/mo Shared workspace, admin controls, priority support`
- Why: The $20 rate applies to annual billing and admin controls are documented, but the supplied sources do not establish the complete shared-workspace and priority-support claim.

### The Team Premium plan costs $100 per seat per month and includes 5x usage per seat, advanced admin and usage analytics.

- Article says: `Team (Premium) $100/seat/mo 5x usage per seat, advanced admin, usage analytics`
- Why: The sources confirm the $100 annual-billing rate, 5x Standard usage and Team analytics, but do not establish what advanced administration Premium includes.

### The Enterprise plan includes SSO/SAML, SCIM, audit logs, SLAs and custom contracts.

- Article says: `SSO/SAML, SCIM, audit logs, SLAs, custom contracts`
- Why: The sources establish SSO, SCIM and audit logs but do not establish the complete claim about SAML, SLAs and custom contracts for the Enterprise subscription.

### Prompt caching on the API activates automatically for repeated context, with no configuration needed.

- Article says: `The caching kicks in automatically for repeated context windows, so there's no configuration needed.`
- Why: The supplied pricing documentation describes cache reuse and links to setup instructions without specifying whether repeated context alone activates caching.

## current

### Anthropic's Free plan costs $0 and offers limited, rate-limited basic access without Claude Code agent features.

- Article says: `Free $0 Limited Basic access, rate-limited, no Claude Code agent features`
- Source says: `Free Try Claude $0 Free for everyone Try Claude Limited usage every 5 hours and every week * Chat on web, desktop, and mobile Search the web, create files, and run code Memory across conversations Connect your apps and tools Create Artifacts Claude Design, Slides, Docs, Sheets and Whiteboards Pro For everyday work $17 Per month with annual subscription discount ( $200 billed up front). $20 if billed monthly. Try Claude Everything in Free, plus: More usage than Free , every 5 hours and every week * Fable, paid with usage credits New Hand off and schedule tasks Claude Data Claude Code` ([source](https://claude.com/pricing))
- Why: Free remains $0 with usage limits, and Claude Code is listed as an additional Pro feature.

### Claude Pro costs $17 per month billed annually or $20 per month billed monthly.

- Article says: `Pro $17/mo (annual) · $20/mo (monthly)`
- Source says: `Pro For everyday work $17 Per month with annual subscription discount ( $200 billed up front). $20 if billed monthly.` ([source](https://claude.com/pricing))
- Why: Both advertised monthly rates remain accurate.

### The Claude Max 5x plan costs $100 per month and provides 5 times the usage of Pro.

- Article says: `Max 5x $100/mo 5x Pro`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week*` ([source](https://claude.com/pricing))
- Why: Max retains its $100 monthly price and fivefold Pro usage allowance.

### Claude Max subscribers get priority access during high-demand periods.

- Article says: `Max subscribers also get priority access during high-demand periods`
- Source says: `Max For all-day work $100 Per month Try Claude Everything in Pro, plus: 5x Pro usage every 5 hours and every week* Fable included, up to half your weekly limit New $100 a month in API credits to build on the Claude Platform † New Early access to advanced Claude features Priority access at high traffic times` ([source](https://claude.com/pricing))
- Why: Anthropic explicitly includes priority access during high traffic for Max subscribers.

### Haiku 4.5 API pricing is $1 per million input tokens and $5 per million output tokens, with a 200K-token context window.

- Article says: `Haiku 4.5 $1 $5 200K tokens`
- Source says: `| [Claude Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) | 200K tokens | 64K tokens | $1 / MTok | $5 / MTok | * **MTok:** Million tokens. $5 / MTok is $5 for every million tokens.` ([source](https://platform.claude.com/docs/en/about-claude/models/overview.md))
- Why: The model overview confirms both token prices and the 200K-token context window for Haiku 4.5 itself.

### Claude Code is included with any Claude subscription.

- Article says: `Claude Code is included with any Claude subscription.`
- Source says: `Is Claude Code included in my plan? Claude Code is included in all paid plans. It shares the same usage limits as the rest of your plan, so your work in the terminal and your chats draw from one pool.` ([source](https://claude.com/pricing))
- Why: Anthropic explicitly confirms that every paid subscription includes Claude Code, and the Free plan does not contradict that statement.

## needs a human

- The Claude Pro plan includes full model access, Claude Code and standard rate limits. (The evidence only shows that Fable, a model the April 2026 article does not name, needs usage credits and nothing shows Pro has lost access to the named models, Claude Code or standard limits, so the verdict should be superseded rather than outdated.)
- The Enterprise plan costs $20 per seat plus usage billed at API rates. (The evidence shows a 20-seat minimum and annual billing (plus tax) that the claim omits and that materially change what a buyer must commit to and pay, so it is not current as written.)
- With Anthropic's API prompt caching, cached input tokens cost 90% less than uncached input tokens. (The evidence says all models other than the newer ones listed use the standard 0.1x multiplier, so the 90% discount still holds for the 4.6 and Haiku 4.5 models the article covers and the verdict should be superseded, not outdated.)
