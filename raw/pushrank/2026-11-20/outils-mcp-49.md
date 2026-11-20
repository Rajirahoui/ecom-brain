Seulement **23 outils** chargés pour `pushrank-calinuage`, pas 49. ToolSearch ne liste aucun autre outil sous ce préfixe. Les ~26 manquants sont sans doute les outils d'écriture (generate_article, adopt_business_profile, claim_welcome_gift… que citent les instructions du serveur), filtrés côté client. Je ne peux donc pas recopier leurs descriptions. Voici les 23 visibles, mot pour mot.

**Point de contexte.** `pushrank-chateliers` ouvre le même compte que `pushrank-calinuage`, avec la même organisation et un seul projet, calinuage.com (`cmwnwv7r504a30eo2ko5mvgnu`). Aucun projet Chateliers n'est accessible. J'ai fait la série complète via calinuage. Côté chateliers, j'ai fait 6 lectures : whoami, list_projects, get_project_overview, get_cms_config, list_articles et get_onboarding_checklist. Les réponses sont identiques. Le projet ne contient qu'un seul article, donc get_article n'a été appelé qu'une fois. Les descriptions des 23 outils chateliers sont identiques à celles de calinuage.

---

### get_ai_visibility
Return the project's AI visibility: the tracked prompts and engines, the score and summary, the measurement periods (`collections`) and, per prompt, each AI engine's result (cited, brand mentioned, rank, excerpt). Prompts are paginated with `offset` and `limit`, measurement periods with `collectionsOffset` and `collectionsLimit`: while a `hasMore` is true, call again with the matching `nextOffset`. `prompt` and `provider` narrow the results. `includeCompetitors` adds the competitor comparison. The full answer text is never returned, and reading never triggers a measurement. Returns `aiVisibilityDisabled` when AI visibility is not available, and `collectionNotFound` for a period that is not this project's.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"collectionId":{"description":"Measurement period id from `collections.items`, any page; defaults to the latest one.","maxLength":64,"minLength":1,"type":"string"},"collectionsLimit":{"default":12,"maximum":25,"minimum":1,"type":"integer"},"collectionsOffset":{"default":0,"description":"Number of measurement periods to skip, newest first. Pass `collections.nextOffset` to read older ones.","maximum":10000,"minimum":0,"type":"integer"},"includeCompetitors":{"default":false,"type":"boolean"},"limit":{"default":15,"maximum":25,"minimum":1,"type":"integer"},"offset":{"default":0,"maximum":25,"minimum":0,"type":"integer"},"projectId":{"description":"PushRank project id.","type":"string"},"prompt":{"description":"Return only this tracked prompt, case-insensitive.","maxLength":500,"minLength":1,"type":"string"},"provider":{"description":"Return only the results of this AI engine.","enum":["perplexity","chat_gpt","gemini","google_aio","claude"],"type":"string"}},"required":["projectId"],"type":"object"}
```

### get_article
Return one PushRank article with full content, meta, quality reports, publication logs, linked keywords, SEO opportunities, content plan item, and agent runs.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"articleId":{"description":"PushRank article id.","type":"string"},"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId","articleId"],"type":"object"}
```

### get_article_generation_readiness
Check quota, brief completeness, project business context, cannibalization, and SERP warnings before requesting an article generation. `canDispatch` is false while `projectContext.canGenerate` is false. `projectContext.work` reports the context rebuild (idle, queued, running, failed); `projectContext.retry` is `available` when the rebuild failed and can be relaunched. This is read-only.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"articleType":{"description":"Article type. Omit it to use the project's saved writing preferences, or a type suited to the intent when none is saved.","enum":["comparative","definition","guide","listicle","promotional","statistics","how_to","review","template"],"type":"string"},"intent":{"enum":["informationnel","transactionnel","comparatif"],"type":"string"},"keyword":{"maxLength":200,"minLength":1,"type":"string"},"languageCode":{"description":"Article language. Omit it to use the project's saved writing preferences, or the project language when none is saved.","enum":["fr","en","it","es","nl","de"],"type":"string"},"niche":{"maxLength":200,"type":"string"},"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId","keyword","intent"],"type":"object"}
```

### get_article_performance
Return the article identity and its retained, cache-only GSC page performance. Never calls Google live.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"articleId":{"type":"string"},"projectId":{"type":"string"}},"required":["projectId","articleId"],"type":"object"}
```

### get_article_publication_readiness
Check article state, content, quality verdict, CMS connection, update capability, CMS provenance, and the language subfolder (`languageBlock`) before publication. This is read-only.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"articleId":{"type":"string"},"projectId":{"type":"string"}},"required":["projectId","articleId"],"type":"object"}
```

### get_business_profile
Return the project business profile: every fact with its status, provenance and decision, readiness, missing core fields, pending legacy facts, and whether the project still runs in legacy mode.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_cms_config
Return the CMS type, connection state, last test date, non-secret settings and which secrets are stored. Secret values are never returned.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_editorial_context
Return the structured brand, offer, audience, tone, benefits, and sourced proofs used for editorial work. Internal RAG documents are never exposed.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"type":"string"}},"required":["projectId"],"type":"object"}
```

### get_gsc_digest
Return the latest completed GSC digest plus the safe status of the latest stored attempt (absent, pending, skipped, failed, or completed). Does not generate a new digest.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"kind":{"default":"dashboard_digest","enum":["dashboard_digest","weekly_gsc","monthly_gsc"],"type":"string"},"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_gsc_snapshot
Read retained Google Search Console snapshots only (90-day retention); never calls GSC live. Omit period for the latest retained snapshot and its availablePeriods list; with an exact period, availablePeriods is omitted unless includePeriods is true. compareTo must have the same inclusive duration; its aggregate covers filtered rows before pagination, ctr = sum clicks / sum impressions, position is impression-weighted, delta = current minus compareTo, percent is null on a zero baseline, and a negative position delta is an improvement. date contains calendar-date totals only; future hourly 24h captures and retained legacy hourly snapshots are excluded by strict date-key validation. Date discovery validates at most 100 recent candidates before returning up to 50 periods. page_date returns sparse daily rows keyed by [pageUrl, date]. Results are paginated to 50 rows (offset up to 10000). pageUrl only filters cached keys and never performs URL Inspection. Set includeConstraints for the full machine-readable rule set.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"compareTo":{"additionalProperties":false,"description":"Exact retained comparison period with the same inclusive duration as period.","properties":{"endDate":{"description":"Inclusive end date of an exact cached period.","type":"string"},"startDate":{"description":"Inclusive start date of an exact cached period.","type":"string"}},"required":["startDate","endDate"],"type":"object"},"dimension":{"description":"date=[YYYY-MM-DD] calendar-date totals (future and legacy hourly timestamps excluded); page=[pageUrl], query=[query], and query_page=[query,pageUrl] period aggregates; page_date=[pageUrl,date] sparse daily top-page rows.","enum":["date","page","query","query_page","page_date"],"type":"string"},"includeConstraints":{"default":false,"description":"Return the machine-readable cache, pagination, and comparison rules.","type":"boolean"},"includePeriods":{"description":"Return availablePeriods. Defaults to true without period and false with an exact period.","type":"boolean"},"limit":{"default":20,"maximum":50,"minimum":1,"type":"integer"},"offset":{"default":0,"maximum":10000,"minimum":0,"type":"integer"},"pageUrl":{"description":"Exact cached page key filter for page, query_page, or page_date. This never inspects a URL.","maxLength":2048,"minLength":1,"type":"string"},"period":{"additionalProperties":false,"description":"Exact retained snapshot period. Omit to read the latest retained snapshot.","properties":{"endDate":{"description":"Inclusive end date of an exact cached period.","type":"string"},"startDate":{"description":"Inclusive start date of an exact cached period.","type":"string"}},"required":["startDate","endDate"],"type":"object"},"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId","dimension"],"type":"object"}
```

### get_keyword_metrics
Return already-stored keyword metrics for up to 20 terms attached to a PushRank project. Reports hit, stale, missing, or unavailable state; never calls a provider or triggers a refresh.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"locale":{"maxLength":12,"minLength":2,"type":"string"},"locationCode":{"default":2250,"exclusiveMinimum":0,"maximum":9007199254740991,"type":"integer"},"projectId":{"description":"PushRank project id.","type":"string"},"terms":{"items":{"maxLength":200,"minLength":1,"type":"string"},"maxItems":20,"minItems":1,"type":"array"}},"required":["projectId","terms"],"type":"object"}
```

### get_onboarding_checklist
Show the six onboarding steps of a project (site analysis, business information to confirm, Google Search Console, website connection, 30-day SEO strategy, first content), which ones are done, the next step, and the welcome backlink gift status. Clients that support MCP Apps render it as an interactive checklist where the user can connect the CMS and claim the gift. Read-only and requires no additional scope.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_page_reanalysis_readiness
Check project ownership, page existence, duplicate work, required credits, and current balance before reanalysis.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"pageUrl":{"format":"uri","maxLength":2048,"type":"string"},"projectId":{"type":"string"}},"required":["projectId","pageUrl"],"type":"object"}
```

### get_project_overview
Return a compact overview of one PushRank project: the site-analysis traffic estimate, Search Console clicks and impressions of the latest retained snapshot (two distinct sources), digest summary, and status counts. A null traffic value comes with its unavailableReason; it never means zero traffic.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_publishing_schedule
Return the article planning shown on the Topics page: whether it is on, its publishing days, its single publishing hour and timezone, and whether articles are published without review. Also returns `eligible`, the next planned article with its topic and timing, the estimate of articles until the article quota resets, and warnings (`cms_not_connected`, `quota_exhausted`). `unavailable` means the value could not be read; `null` means nothing is planned.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_seo_forecast
Return the SEO forecast of one PushRank project as the app shows it: the Pushrank estimate (forecast slider at its default position, never a user scenario), its monthly curve, today/M6/M12 horizons, 12-month cumulative total, Pushrank cost, break-even threshold, coverage month, consultant benchmark, assumptions with their provenance, and the reason when the forecast is unavailable. Amounts are integer cents. The level of detail follows the account, like the app: sections it hides are listed in withheld. Every figure is an assumption, not a guarantee. Read-only: it never records a forecast.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### get_workflow_status
Read the current generation or CMS-publication workflow state. Provide exactly one requestId or articleId.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"articleId":{"type":"string"},"projectId":{"type":"string"},"publicationJobId":{"format":"uuid","pattern":"^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$","type":"string"},"requestId":{"type":"string"}},"required":["projectId"],"type":"object"}
```

### list_articles
List PushRank articles with scores, quality state, publication metadata, and no full content.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"limit":{"default":10,"maximum":25,"minimum":1,"type":"integer"},"projectId":{"description":"PushRank project id.","type":"string"},"search":{"maxLength":200,"type":"string"},"status":{"default":"all","enum":["draft","scheduled","published","all"],"type":"string"}},"required":["projectId"],"type":"object"}
```

### list_content_plan
Return the current PushRank content plan and the state of each planned article for one project.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"projectId":{"description":"PushRank project id.","type":"string"}},"required":["projectId"],"type":"object"}
```

### list_keywords
List enriched PushRank keywords with metrics, status, priority, article coverage, and canonical informational, navigational, commercial, or transactional intent. Paginated: while `pagination.hasMore` is true, call again with `offset` set to `pagination.nextOffset` to read every keyword.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"intent":{"default":"all","enum":["informational","navigational","commercial","transactional","info","comparative","all"],"type":"string"},"limit":{"default":10,"maximum":25,"minimum":1,"type":"integer"},"offset":{"default":0,"description":"Number of keywords to skip. Pass `pagination.nextOffset` to read the next page.","maximum":10000,"minimum":0,"type":"integer"},"projectId":{"description":"PushRank project id.","type":"string"},"search":{"maxLength":200,"type":"string"},"source":{"default":"all","enum":["audit","gsc","manual","all"],"type":"string"},"status":{"default":"all","enum":["candidate","covered","ignored","all"],"type":"string"}},"required":["projectId"],"type":"object"}
```

### list_projects
List PushRank projects accessible to the authenticated user.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"limit":{"default":25,"maximum":50,"minimum":1,"type":"integer"}},"type":"object"}
```

### list_seo_opportunities
List already-computed SEO opportunities using the same lifecycle states and visible scope as the PushRank Actions screen. By default the tool returns every matching action in one complete result; set pagination=page only for a single technical page. countsByStatus counts only screen-visible actions, including site-wide findings without a page, which the screen lists under its "rest of the site" view rather than in the page table. hiddenFromScreen explains why the database can contain more rows: no usable page, an out-of-scope page, internal linking shown elsewhere, or a hidden/ineligible rule. Set status=all to include all statuses. Set fields=compact to list many actions within a client response limit.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{"fields":{"default":"full","description":"full returns every field (default). compact returns only id, type, severity, status, lifecycle.state, title, pageUrl, query, healthPenalty and effortMinutes per action; call again with fields=full and opportunityIds for the detail of an action.","enum":["full","compact"],"type":"string"},"opportunityIds":{"description":"Batch of 1 to 50 PushRank SEO opportunity ids of this project, the ids of fields=compact. Returns only those actions among the other filters, every page read.","items":{"type":"string"},"maxItems":50,"minItems":1,"type":"array"},"page":{"default":1,"description":"Used only when pagination=page.","maximum":9007199254740991,"minimum":1,"type":"integer"},"pageSize":{"default":10,"description":"Used only when pagination=page.","maximum":25,"minimum":1,"type":"integer"},"pageUrl":{"maxLength":2048,"type":"string"},"pagination":{"default":"all","description":"all returns every matching action (default); page returns only the requested page.","enum":["all","page"],"type":"string"},"priority":{"enum":["high","medium","low","all"],"type":"string"},"priorityMin":{"maximum":100,"minimum":0,"type":"integer"},"projectId":{"description":"PushRank project id.","type":"string"},"query":{"maxLength":200,"type":"string"},"severity":{"enum":["high","medium","low","all"],"type":"string"},"source":{"maxLength":64,"type":"string"},"status":{"default":"active","enum":["active","todo","all","in_progress","done","verified","still_present","ignored"],"type":"string"},"type":{"enum":["site_drop","trending_query","quick_win","low_ctr","page_near_top3_authority","cannibalization","decay","winner","indexation","sitemap","new_query","internal_linking","content_creation","ai_recommendation","all"],"type":"string"}},"required":["projectId"],"type":"object"}
```

### whoami
Return the authenticated user, accessible organisations, granted MCP scopes, credit balances, and relevant PushRank links. This tool is read-only and requires no additional scope.
```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","additionalProperties":false,"properties":{},"type":"object"}
```

---

### Appels en échec
Aucun. Les 46 appels (40 calinuage, 6 chateliers) ont tous répondu `ok` ou renvoyé des données. Quelques réponses vides ou nulles, qui ne sont pas des erreurs :
- `get_gsc_digest` en `weekly_gsc` et `monthly_gsc` : `{"status":"absent","report":null,"latestAttempt":null}`.
- `get_seo_forecast` : `"status":"unavailable"`, `"reason":"market_volumes_pending"`, `missingDeclarations: ["averageOrderValue"]`.
- `get_article_performance` : `"performance":null`, `"reason":"articleNotPublished"`.
- `get_keyword_metrics` « peluche hérisson » : `"state":"missing"`, `"reason":"not_cached"`.
- `list_keywords` avec `status=ignored`, `source=manual`, `intent=transactional` et `intent=comparative` : 0 résultat.
- `list_seo_opportunities` avec `type=internal_linking` : 0 résultat visible, alors que `hiddenFromScreen.internalLinking: 107`.
- Les filtres « à améliorer » et « à conquérir » n'existent pas dans les enums de `list_keywords`. J'ai lu les 114 mots-clés sur 5 pages.

À savoir :
- **Publication demain.** L'article hérisson est en `scheduled`, avec `scheduledPublishAt` au 2026-11-21 à 08:00 UTC sur le Shopify calinuage. `get_article_publication_readiness` répond `canPublish: true`, sans blocage. Son JSON-LD FAQPage contient 5 questions alors que la page n'en affiche qu'une. Parmi elles, une réponse sur les délais de livraison (« arrive rapidement ») et une sur le format (« format compact et leur légèreté ») ne s'appuient sur aucune donnée produit. À relire avant demain 08:00 UTC.
- **Droits du jeton.** Le jeton des deux connexions a les droits d'écriture (`mcp:articles:publish`, `mcp:articles:generate`, `mcp:integrations:write`…), même si aucun outil d'écriture n'est chargé dans cette session.