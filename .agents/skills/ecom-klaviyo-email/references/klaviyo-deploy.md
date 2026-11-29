# Klaviyo: reading performance + deploying the draft

Two jobs in this skill touch Klaviyo: **reading** account performance (Phase 4, read-only) and **writing** the draft
campaign (Phase 9). **Use only the Klaviyo connector already configured in the session.** No API key, no REST calls.
Phase 9 writes (image uploads, template, placeholder segment, draft campaign) happen only after the user's explicit go-ahead.

Detect a connector by looking for tools whose names contain `klaviyo` (e.g. `get_campaigns`, `get_campaign_report`,
`create_email_template`, `create_campaign`, `get_lists`, `upload_image_from_url`). If absent, stop at local files.

Never call anything that sends or schedules a campaign.

---

## Phase 4 — reading performance (read-only)

Goal: benchmarks to beat + what's working. Pull, don't modify.

**Via connector:** `get_campaigns` (recent, email channel) → for the top/recent ones, `get_campaign_report` for open
rate, click rate, and conversion/revenue per recipient. `get_lists` and `get_segments` for audience names + sizes.
`query_metric_aggregates` / `get_metrics` can give placed-order and revenue metrics if reports don't.

Summarize: average open/click/revenue-per-recipient, top performers and their shared traits (subject style, send
day/time, offers), and the best send window. Save to `brand/klaviyo-benchmarks.json` (see `caching.md`).

---

## Phase 9 — creating the draft

### Via connector (only path)

1. **Host images.** `upload_image_from_url` for each generated/local image → hosted URLs. Put them in the image blocks
   before assembling the definition.
2. **DnD template.** `create_dnd_email_template` with `name` + the assembled `definition` (universal header + body
   sections + universal footer — see `klaviyo-dnd.md`). Capture the template id. (`render_email_template` can sanity-
   check the render.) **Do not** use `create_email_template`/CODE here — a CODE template can't use universal blocks,
   which is the whole reason for this approach.
3. **Placeholder audience.** Find or create one reusable segment named `⚠️ PLACEHOLDER — REPLACE BEFORE SENDING`
   scoped to a harmless test profile (the owner's own email). Reuse it across runs — don't create a new one each time.
4. **Draft campaign.** `create_campaign` with: a name, email channel, the placeholder segment as the audience, the
   **two subject lines as an A/B test**, the preheader, and the default sender. Klaviyo creates campaigns in **draft**
   by default — do not call any send/schedule tool. If the connector can't configure A/B subjects, use the stronger
   single subject and tell the user to add the variant in Klaviyo.
5. **Attach the template** to the campaign message (`assign_template_to_campaign_message`).
6. **Verify + return** (`get_campaign`) — confirm draft status and return the id/link.

---

## Why a placeholder audience (and why it's safe)

The user defines who the email goes to — that's their call, and a wrong audience is costly. So the skill never targets a
real list. It attaches a single, loudly-named placeholder segment scoped to a test profile, so the draft is complete and
previewable but a careless "send" reaches no real customers. The real audience gets set by the user — the two audience
prompts shipped in Phase 10 give them a ready-made starting point for Klaviyo's segment builder.
