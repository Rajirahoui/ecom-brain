---
name: customer-lifetime-value
description: "Calculate and track the net profit value each customer generates, then automate retention strategies for your highest-value segments using platform tools"
category: customer-crm
risk: safe
source: curated
date_added: "2026-03-12"
tags: [clv, ltv, customer-lifetime-value, retention, prediction, churn, rfm, machine-learning]
triggers: ["customer lifetime value", "CLV calculation", "LTV", "predict CLV", "customer retention strategy", "clv model", "churn prediction"]
tools: [claude-code, cursor, gemini-cli, copilot, codex-cli, kiro, opencode]
platforms: [shopify, woocommerce, bigcommerce, custom]
difficulty: advanced
---

> Règles maison : tes règles de marque (REGLES-CREAS.md, PRODUIT.md, allégations douces, aucune allégation santé si le produit n'est pas médical) priment sur cette skill. Aucune action qui dépense ou touche un client sans le feu vert de l'utilisateur : brouillon seulement.
> Note du pack : Shopify uniquement : sections WooCommerce/BigCommerce/headless et exemples de code développeur (appels API, clés) retirés. Choix d'app ou réglage = recommandation écrite pour l'utilisateur.

# Customer Lifetime Value

## Overview

Customer Lifetime Value (CLV) tells you the total net revenue expected from a customer over their relationship with your store, enabling smarter decisions on acquisition spend, retention investment, and customer tier management. Most platforms calculate historical CLV (total spent to date) natively. For predictive CLV and churn risk scoring, use a dedicated analytics app (Klaviyo, Metorik, Triple Whale) or build a custom model for stores with 10k+ customers.

## When to Use This Skill

- When setting CAC targets for acquisition channels based on expected return
- When building a VIP tier program that needs a quantitative threshold
- When predicting which customers are likely to churn and triggering win-back automation
- When calculating the ROI of retention programs (loyalty points, VIP benefits)
- When segmenting customers by predicted future value rather than historical spend alone

## Core Instructions

### Step 1: Determine platform and choose the right CLV tool

| Platform | Historical CLV | Predictive CLV |
|----------|---------------|----------------|
| **Shopify** | Built-in: Admin → Analytics → Customers (shows lifetime spend) | Triple Whale, Lifetimely, or Klaviyo for predictive scoring |

---

### Step 2: Access and track historical CLV

Historical CLV is the sum of all revenue from a customer. Platforms show this natively.

#### Shopify

1. Go to **Admin → Analytics → Reports → Customers over time** — shows total customers, orders, and revenue by cohort
2. Go to **Admin → Customers → [Customer]** — each customer profile shows total spent, order count, and last order date
3. For bulk export: go to **Customers → Export** — the CSV includes `Total Spent` and `Number of Orders` per customer

**More advanced CLV reporting:**
- Install **Lifetimely** from the App Store — provides cohort-based LTV curves, payback period by acquisition channel, and predicted future spend
- Install **Triple Whale** — includes CLV by acquisition source, cohort analysis, and attribution modeling

---

### Step 4: Automate retention based on CLV and churn risk

Once segments are defined, create automated flows for each tier.

**Win-back flow for high-value at-risk customers:**

Klaviyo (all platforms):
1. Go to **Flows → Create Flow → Win-Back**
2. Set trigger: customer enters the "At Risk - High Value" segment
3. Configure the sequence:
   - Day 0: personalized email — "We miss you" with product recommendations based on purchase history
   - Day 7: email with a small incentive (free shipping or 10% off)
   - Day 14: final email from the "founder" or customer success team
4. Stop the flow if the customer makes a purchase (add a flow filter: "Ordered zero times since starting this flow")

**VIP tier recognition:**
1. Create a VIP segment (CLV > $500 or 5+ orders)
2. When a customer enters the segment, send a personalized "You're now a VIP" email with exclusive benefits
3. On Shopify: tag the customer with `vip` automatically using **Shopify Flow** (Plus) or a tagging app; use the tag to show VIP-specific content on the storefront

---

## Best Practices

- **Use Klaviyo's predictive CLV for Shopify/WooCommerce** before building anything custom — their model is well-calibrated and works out of the box
- **Refresh CLV scores weekly at minimum** — customer behavior changes; stale scores lead to mistargeted retention campaigns
- **Separate predicted CLV from historical spend** in your segments — they answer different questions: historical shows past value, predicted shows where to invest
- **Set CAC ceilings per acquisition channel based on CLV** — if average CLV from Google Ads customers is $80 at 50% margin, your maximum sustainable CAC is $40
- **Calibrate churn probability against actual outcomes** — compare predictions from 6 months ago to who actually churned; adjust thresholds if the model is over- or under-predicting

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| CLV model inflated by a few very large orders | Use median order value rather than mean AOV for parametric models; single outlier orders skew the mean significantly |
| Win-back emails trigger for customers who took a vacation | Set a minimum "days since last purchase" threshold of 60+ days before triggering win-back; short gaps are normal, not churn signals |
| CLV calculation includes cancelled orders | Always filter `status NOT IN ('cancelled', 'refunded')` — cancelled orders overstate revenue |
| Predicted CLV lower than historical for loyal customers | In BG/NBD, verify that the tenure variable (T) is measured from first purchase, not account creation date |

## Related Skills

- @customer-segmentation
- @referral-program
- @personalization-engine
