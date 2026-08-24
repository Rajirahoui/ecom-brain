[Skip to content](https://ipullrank.com/google-algo-leak#content)

[![](https://ipullrank.com/wp-content/uploads/2025/03/Logo_-_Layers.svg)](https://ipullrank.com/)

- [AI Search Manual](https://ipullrank.com/ai-search-manual)
- [Services](https://ipullrank.com/services)
  - [Relevance Engineering](https://ipullrank.com/services/relevance-engineering)
  - [Generative Engine Optimization (GEO)](https://ipullrank.com/services/geo)
  - [AI Search Strategy](https://ipullrank.com/ai-search-strategy-program)
  - [Content Strategy & Marketing](https://ipullrank.com/services/content-strategy)
  - [Technical SEO](https://ipullrank.com/services/technical-seo)
  - [Content Engineering](https://ipullrank.com/services/content-engineering)
  - [Generative AI](https://ipullrank.com/services/generative-ai)
- [Case Studies](https://ipullrank.com/case-studies)
- [Resources](https://ipullrank.com/blog)
  - [Blog](https://ipullrank.com/blog)
  - [Webinars](https://ipullrank.com/resources/webinars)
- [About](https://ipullrank.com/about-us)
  - [Meet the Team](https://ipullrank.com/about-us#meet-the-team)
  - [Our Philosophy](https://ipullrank.com/philosophy)
  - [Careers](https://ipullrank.com/careers)
  - [Best of Mike King](https://ipullrank.com/resources/best-of-mike-king)
- [Let’s Talk](https://ipullrank.com/contact)

- [AI Search Manual](https://ipullrank.com/ai-search-manual)
- [Services](https://ipullrank.com/services)
  - [Relevance Engineering](https://ipullrank.com/services/relevance-engineering)
  - [Generative Engine Optimization (GEO)](https://ipullrank.com/services/geo)
  - [AI Search Strategy](https://ipullrank.com/ai-search-strategy-program)
  - [Content Strategy & Marketing](https://ipullrank.com/services/content-strategy)
  - [Technical SEO](https://ipullrank.com/services/technical-seo)
  - [Content Engineering](https://ipullrank.com/services/content-engineering)
  - [Generative AI](https://ipullrank.com/services/generative-ai)
- [Case Studies](https://ipullrank.com/case-studies)
- [Resources](https://ipullrank.com/blog)
  - [Blog](https://ipullrank.com/blog)
  - [Webinars](https://ipullrank.com/resources/webinars)
- [About](https://ipullrank.com/about-us)
  - [Meet the Team](https://ipullrank.com/about-us#meet-the-team)
  - [Our Philosophy](https://ipullrank.com/philosophy)
  - [Careers](https://ipullrank.com/careers)
  - [Best of Mike King](https://ipullrank.com/resources/best-of-mike-king)
- [Let’s Talk](https://ipullrank.com/contact)

[START HERE](https://ipullrank.com/ai-search)

##### [SEO](https://ipullrank.com/category/seo)

# Secrets from the Algorithm: Google Search’s Internal Engineering Documentation Has Leaked

#### by Mike King

#### 05.27.2024

![](https://ipullrank.com/wp-content/uploads/2024/05/google-leak.png)

[**Watch Our Google Algorithm Leak Webinar** **Replay**](https://ipullrank.com/resources/webinars/google-algorithm-leak)

Google, if you’re reading this, it’s too late. 😉

Ok. _Cracks knuckles_. Let’s get right to the Google algorithm leak.

Internal documentation for Google Search’s Content Warehouse API has been discovered. Google’s internal microservices appear to mirror what Google Cloud Platform offers and the internal version of documentation for the [deprecated Document AI Warehouse](https://cloud.google.com/document-warehouse/docs/overview) was accidentally published publicly to a code repository for the client library. The documentation for this code was also captured by an external automated documentation service.

Based on the change history, this code repository mistake was fixed on May 7th, but the automated documentation is still live. In efforts to limit potential liability, I won’t link to it here, but because all the code in that repository was [published under](https://github.com/googleapis/elixir-google-api/blob/main/clients/content_warehouse/lib/google_api/content_warehouse/v1/api/projects.ex) the [Apache 2.0 license](https://www.apache.org/licenses/LICENSE-2.0), anyone that came across it was granted a broad set of rights, including the ability to use, modify, and distribute it anyway.

![A screenshot of the internal version of documentation for the deprecated Document AI Warehouse where Google had accidentally exposed the content warehouse](https://ipullrank.com/wp-content/uploads/2024/05/image13-1024x490.png)

I have reviewed the API reference docs and contextualized them with some other [previous Google leaks](https://www.zachvorhies.com/google_leaks/) and the DOJ antitrust testimony. I’m combining that with the extensive patent and whitepaper research done for my upcoming book, [The Science of SEO](https://www.target.com/p/the-science-of-seo-by-michael-king-paperback/-/A-88453513). While there is no detail about Google’s scoring functions in the documentation I’ve reviewed, there is a wealth of information about data stored for content, links, and user interactions. There are also varying degrees of descriptions (ranging from disappointingly sparse to surprisingly revealing) of the features being manipulated and stored.

You’d be tempted to broadly call these “ranking factors,” but that would be imprecise. Many, even most, of them _are_ ranking factors, but many are not. What I’ll do here is contextualize some of the most interesting ranking systems and features (at least, those I was able to find in the first few hours of reviewing this massive leak) based on my extensive research and things that Google has told/lied to us about over the years.

“Lied” is harsh, but it’s the only accurate word to use here. While I don’t necessarily fault Google’s public representatives for protecting their proprietary information, I do take issue with their efforts to actively discredit people in the marketing, tech, and journalism worlds who have presented reproducible discoveries. My advice to future Googlers speaking on these topics: Sometimes it’s better to simply say “we can’t talk about that.” Your credibility matters, and when leaks like this and testimony like the DOJ trial come out, it becomes impossible to trust your future statements.

###### Read Mike’s follow-up on Search Engine Land:

##### [How SEO moves forward with the Google Content Warehouse API leak](https://searchengineland.com/how-seo-moves-forward-google-leak-442749)

## Caveats for the Google Algorithm Leak

I think we all know people will work to discredit my findings and analysis from this leak. Some will question why it matters and say “but we already knew that.” So, let’s get the caveats out of the way before we get to the good stuff.

- **Limited Time and Context –** With the holiday weekend, I’ve only been able to spend about 12 hours or so in deep concentration on all this. I’m incredibly thankful to some anonymous parties that were super helpful in sharing their insights with me to help me get up to speed quickly. Also, similar to [the Yandex leak I covered last year](https://searchengineland.com/yandex-leak-learnings-392393), I do not have a complete picture. Where we had source code to parse through and none of the thinking behind it for Yandex, in this case we have some of the thinking behind thousands of features and modules,  but no source code. You’ll have to forgive me for sharing this in a less structured way than I will in a few weeks after I’ve sat with the material longer.
- **No Scoring Functions –** We do not know how features are weighted in the various downstream scoring functions. We don’t know if everything available is being used.  We do know some features are deprecated. Unless explicitly indicated, we don’t know how things are being used. We don’t know where everything happens in the pipeline. We have a series of named [ranking systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) that loosely align with how Google has explained them, how SEOs have observed rankings in the wild, and how patent applications and IR literature explains. Ultimately, thanks to this leak, we now have a clearer picture of what is being considered that can inform what we focus on vs. ignore in SEO moving forward.
- **Likely the First of Several Posts –** This post will be my initial stab of what I’ve reviewed. I may publish subsequent posts as I continue to dig into the details. I suspect this article will lead to the SEO community racing to parse through these docs and we will, collectively, be discovering and recontextualizing things for months to come.
- **This Appears to Be Current Information –** As best I can tell, this leak represents the current, active architecture of Google Search Content Storage as of March of 2024. (Cue a Google PR person saying I’m wrong. Actually let’s just skip the song and dance, y’all). Based on the commit history, the related code was pushed on on Mar 27, 2024 and not removed until May 7, 2024.


![A screenshot of the repository commits with visual proof that the information was committed on May 7th 2024.](https://ipullrank.com/wp-content/uploads/2024/05/image44.png)

- **Correlation is not causation** – Ok, this one doesn’t really apply here, but I just wanted to make sure I covered all the bases.

## There are 14K Ranking Features and More in the Google Leak Docs

There are 2,596 modules represented in the API documentation with 14,014 attributes (features) that look like this:

![Screenshot of API Documentation with the following text: GoogleApi.ContentWarehouse.V1.Model.CompressedQualitySignals A message containing per doc signals that are compressed and included in Mustang and TeraGoogle. For TeraGoogle, this message is included in perdocdata which means it can be used in preliminary scoring. CAREFUL: For TeraGoogle, this data resides in very limited serving memory (Flash storage) for a huge number of documents. Next id: 43 Attributes * ugcDiscussionEffortScore (type: integer(), default: nil) - UGC page quality signals. (Times 1000 and floored) * productReviewPPromotePage (type: integer(), default: nil) - * experimentalQstarDeltaSignal (type: number(), default: nil) - This field is not propagated to shards. It is meant to be populated at serving time using one of the versions present in the experimental_nsr_team_wsj_data field above (using the ExperimentalNsrTeamDataOverridesParams option to populate it; see http://source/search? ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new delta components. See go/oDayLEs for details. * productReviewPDemoteSite (type: integer(), default: nil) - Product review demotion/promotion, confidences. (Times 1000 and floored) * experimentalQstarSiteSignal (type: number(), default: nil) - This field is not propagated to shards. It is meant to be populated at serving time using one of the versions present in the experimental_nsr_team_wsj_data field above (using the ExperimentalNsrTeamDataOverridesParams option to populate it; see http://source/search? ExperimentalNsrTeamDataOverridesParams%20file:ascorer.proto). The purpose of this field is to be read by an experimental Q* component, in order to quickly run LEs with new site components. See go/oDayLEs for details. * exactMatchDomainDemotion (type: integer(), default: nil) - Page quality signals converted from fields in proto QualityBoost in quality/q2/proto/quality-boost.proto. To save indexing space, we convert (cut off)](https://ipullrank.com/wp-content/uploads/2024/05/image20.png)

The modules are related to components of YouTube, Assistant, Books, video search, links, web documents, crawl infrastructure, an internal calendar system, and the People API. Just like Yandex, [Google’s systems operate on a monolithic repository (or “monorepo”)](https://abseil.io/resources/swe-book/html/toc.html) and the machines operate in a shared environment. This means that all the code is stored in one place and any machine on the network can be a part of any of Google’s systems.

![The image titled "Shared Environment" is a block diagram illustrating various components and their arrangement within a shared environment. The diagram is divided into multiple layers, each representing different types of applications and system services. Here are the details: Top Layer: random app #2 (cyan background) cpu intensive job (cyan background) random app (cyan background) random MapReduce #1 (cyan background) Bigtable tablet server (cyan background) Middle Layer: various other system services (blue background) Bottom Layer: file system chunkserver (blue background) scheduling system (blue background) Base Layer: Linux (blue background) The entire diagram is bordered by a dotted line, indicating the shared environment. The Google logo is present at the bottom-right corner of the image.](https://ipullrank.com/wp-content/uploads/2024/05/image42-1024x767.png)

The leaked documentation outlines each module of the API and breaks them down into summaries, types, functions, and attributes. Most of what we’re looking at are the property definitions for various [protocol buffers](https://protobuf.dev/) (or protobufs) that get accessed across the ranking systems to generate SERPs (Search Engine Result Pages – what Google shows searchers after they perform a query).

![The image is a flowchart illustrating the process of using Protocol Buffers (PB) for data serialization. The flowchart consists of four main steps, each represented by a block with arrows indicating the direction of the process flow: Create .proto file to define data structure Output: .proto file Generate code using the protoc compiler Input: .proto file Output: .java, .py, .cc, or other source files Compile PB code with your project code Input: .java, .py, .cc, or other source files Output: Compiled classes Use PB classes to serialize, share, & deserialize data Input: Compiled classes Each block is connected by arrows labeled with "Input" and "Output" to show the dependencies between steps. The flowchart visually explains how to go from defining data structures in a .proto file to using the compiled classes for data serialization and deserialization in a project.](https://ipullrank.com/wp-content/uploads/2024/05/image38.png)

Unfortunately, many of the summaries reference Go links, which are URLs on Google’s corporate intranet, that offer additional details for different aspects of the system. Without the right Google credentials to login and view these pages (which would almost certainly require being a current Googler on the Search team), we are left to our own devices to interpret.

## The API Docs Reveal Some Notable Google Lies

Google spokespeople have gone out their way to misdirect and mislead us on a variety of aspects of how their systems operate in an effort to control how we behave as SEOs. I won’t go as far as calling it “social engineering” because of the loaded history of that term. Let’s instead go with… “gaslighting.” Google’s public statements probably aren’t intentional efforts to lie, but rather to deceive potential spammers (and many legitimate SEOs as well) to throw us off the scent of how to impact search results.

Below, I present assertions from Google employees alongside facts from the documentation with limited commentary so you can judge for yourself.

> “We Don’t Have Anything Like Domain Authority”

Google spokespeople have said numerous times that they don’t use “domain authority.” I’ve always assumed that this was a lie by omission and obfuscation.

By saying they don’t use domain authority, they could be saying they specifically don’t use Moz’s metric called “Domain Authority” (obviously 🙄). They could also be saying they don’t measure the authority or importance for a specific subject matter (or domain) as it relates to a website. This confusion-by-way-of-semantics allows them to never directly answer the question as to whether they calculate or use sitewide authority metrics.

Gary Ilyes, an analyst on the Google Search Team who focuses on publishing information to help website creators, has repeated this assertion numerous times.

![The image is a screenshot of a Twitter conversation. The conversation involves three tweets and appears to discuss the impact of backlinks on domain authority. The text of the tweets is as follows: Tweet by //Andrew Rodgers (@AndyNRodgers) on October 27, 2016: "@JohnMu Would a backlink to a jpg URL have the same impact in the algorithm as a static URL? @methode" Engagement: 1 like, 2 retweets Tweet by //Andrew Rodgers (@AndyNRodgers) on October 27, 2016 (reply to the first tweet): "Not sure I understand. For overall domain authority would a backlink to a jpg URL be as impactful as to a webpage URL?" Engagement: 1 like Tweet by Gary Illyes (@methode) on October 27, 2016 (reply to Andrew Rodgers): "we don't really have 'overall domain authority'. A text link with anchor text is better though" Timestamp: 8:34 AM · Oct 27, 2016 from Kebayoran Lama, Indonesia The image also includes profile pictures and names of the participants in the conversation.](https://ipullrank.com/wp-content/uploads/2024/05/image21.png)

And Gary’s not alone. John Mueller, a “search advocate who coordinates Google search relations” declared in [this video](https://youtu.be/gS4_JH-QqSg?t=2576) “we don’t have website authority score.”

In reality, as part of the Compressed Quality Signals that are stored on a per document basis, Google has a feature they compute called “siteAuthority.”

![The image contains a snippet of technical documentation describing the attribute "siteAuthority." Title: siteAuthority Type: integer(), default: nil Description: site_authority: converted from quality_nsr.SiteAuthority, applied in Qstar.](https://ipullrank.com/wp-content/uploads/2024/05/image15.png)

We do not know specifically how this measure is computed or used in the downstream scoring functions, but we now know definitively that it exists and is used in the Q\* ranking system. Turns out Google does indeed have an overall domain authority. Cue Googlers claiming “we have it, but we don’t use it,” or “you don’t understand what that means,” or… wait, I said “limited commentary” didn’t I? _Moving on._

> “We Don’t Use Clicks for Rankings”

Let’s put this one to bed for good.

[Testimony from Pandu Nayak in the DOJ Antitrust Trial](https://www.blindfiveyearold.com/its-goog-enough) recently revealed the existence of the Glue and NavBoost ranking systems. NavBoost is a system that employs click-driven measures to boost, demote, or otherwise reinforce a ranking in Web Search. Nayak indicated that Navboost has been around since around 2005 and historically used a rolling 18 months of click data. The system was recently updated to use a rolling 13 months of data and focuses on web search results, while a system called Glue is associated with other universal search results. But, even before that reveal, we had several patents (including 2007’s [Time Based Ranking](https://patents.google.com/patent/US8909655B1/en) patent) which specifically indicates how click logs can be used to change results.

We also know that [clicks as a measurement of success is a best practice in information retrieval](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval)#Online_measures). We know that Google has shifted towards machine learning driven algorithms and ML requires response variables to refine its performance. Despite this staggering evidence there is still confusion in the SEO community due to the misdirection of Google’s spokespeople and the embarrassingly complicit publication of articles across the search marketing world that uncritically repeat Google’s public statements.

Gary Ilyes has addressed this click measuring issue many times. In [one instance](https://www.bruceclay.com/blog/googler-gary-illyes-answers-burning-seo-questions-at-smx-advanced/) he reinforced what Google Search engineer Paul Haahr shared in [his 2016 SMX West talk about live experiments,](https://www.youtube.com/watch?v=iJPu4vHETXw) saying that “using clicks directly in rankings would be a mistake.”

![The image is a screenshot of a text excerpt from an interview or article discussing Google's Quality Update and the role of clicks in assessing quality. The text is as follows: DS: Last month, we had the Quality Update. How is Google assessing the quality? How do clicks factor in? GI: We use clicks in different ways. The main things that we use clicks for evaluation and experimentation. There are many, many people who are trying to induce noise in clicks. Rand Fishkin, for example, is experimenting with clicks. Using clicks directly in ranking would be a mistake. In personalized results, if you search for apple, we would most likely serve you a disambiguation box. We have to figure out if you mean the company or the food. Then, we’d look at the click you made. A portion of the text, specifically "Using clicks directly in ranking would be a mistake," is highlighted in yellow.](https://ipullrank.com/wp-content/uploads/2024/05/image47.png)

Later still, he famously used his platform to disparage Rand Fishkin (founder/CEO of Moz, and a longtime SEO practitioner) saying that _“dwell time, CTR, whatever Fishkin’s new theory is, those are generally made up crap.”_

![The image is a screenshot of a Reddit post by Gary Illyes, identified by the username "garyillyes," responding to a user named Lyndon. The post is part of a thread with 36 upvotes, an award, and 24 more replies. The text of the post is as follows: garyillyes OP • 5y ago Hey Lyndon! I'll answer this quickly because I'm waiting for a plane and I'm bored (I'm supposed to answer questions tomorrow). RankBrain is a PR-sexy machine learning ranking component that uses historical search data to predict what would a user most likely click on for a previously unseen query. It is a really cool piece of engineering that saved our butts countless times whenever traditional algos were like, e.g. "oh look a 'not' in the query string! let's ignore the hell out of it!", but it's generally just relying on (sometimes) months old data about what happened on the results page itself, not on the landing page. Dwell time, CTR, whatever Fishkin's new theory is, those are generally made up crap. Search is much more simple than people think. The portion of the text, "Dwell time, CTR, whatever Fishkin's new theory is, those are generally made up crap. Search is much more simple than people think," is highlighted in yellow.](https://ipullrank.com/wp-content/uploads/2024/05/image27.png)

In reality, Navboost has a specific module entirely focused on click signals.

The summary of that module defines it as “click and impression signals for Craps,” one of the ranking systems. As we see below, bad clicks, good clicks, last longest clicks, unsquashed clicks, and unsquashed last longest clicks are all considered as metrics. According to Google’s “ [Scoring local search results based on location prominence” patent](https://patents.google.com/patent/US8046371B2/en), “Squashing is a function that prevents one large signal from dominating the others.” In other words, the systems are normalizing the click data to ensure there is no runaway manipulation based on the click signal. Googlers argue that systems in patents and whitepapers are not necessarily what are in production, but NavBoost  would be a nonsensical thing to build and include were it not a critical part of Google’s information retrieval systems.

![The image contains technical documentation describing several attributes related to clicks. Each attribute is detailed with its type and default value. The text is as follows: badClicks Type: float(), default: nil clicks (type: float(), default: nil) - goodClicks Type: float(), default: nil impressions (type: float(), default: nil) - lastLongestClicks Type: float(), default: nil unicornClicks (type: float(), default: nil) - The subset of clicks that are associated with an event from a Unicorn user. unsquashedClicks Type: float(), default: nil This is not being populated for the current format - instead, two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated. unsquashedImpressions Type: float(), default: nil This is not being populated for the current format - instead, two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated. unsquashedLastLongestClicks Type: float(), default: nil This is not being populated for the current format - instead, two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated.](https://ipullrank.com/wp-content/uploads/2024/05/image41.png)

Many of these same click-based measurements are also found in another module related to indexing signals. One of the measures is the date of the “last good click” to a given document. This suggests that content decay (or traffic loss over time) is also a function of a ranking page not driving the expected amount of clicks for its SERP position.

Additionally, the documentation represents users as voters and their clicks are stored as their votes. The system counts the number of bad clicks and segments the data by country and device.

They also store which result had the longest click during the session. So, it’s not enough to just perform the search and click the result, users need to also spend a significant amount of time on the page. Long clicks are a measure of the success of a search session just like dwell time, but there is no specific feature called “dwell time” in this documentation. Nevertheless, long clicks are effectively measures of the same thing, contradicting Google’s [statements](https://www.seroundtable.com/google-ctr-dwell-time-signals-myths-27083.html) on the matter.

Various [sources](https://www.blindfiveyearold.com/what-pandu-nayak-taught-me-about-seo) have [indicated](https://thecapitolforum.com/wp-content/uploads/2023/10/101823-USA-v-Google-PM.pdf) that NavBoost is [“already one of Google’s strongest ranking signals”](https://www.buildersociety.com/threads/what-can-we-learn-about-seo-from-googles-leaked-documents.4435/). The leaked documentation specifies “Navboost” by name 84 times with five modules featuring Navboost in the title. There is also evidence that they contemplate its scoring on the subdomain, root domain, and URL level which inherently indicates they treat different levels of a site differently. I won’t go into the subdomain vs. sudirectory argument, but later we’ll discuss how the data from the system has also informed the Panda algorithm.

So, yes, Google does not mention “CTR” or “dwell time” by those exact words in this documentation, but the spirit of what Rand proved: clicks on search results and measures of a successful search session, are included. The evidence is fairly definitive, there can be little doubt that Google uses clicks and post-click behavior as part of its ranking algorithms.

> “There is no Sandbox”

Google spokespeople have been adamant that there is no sandbox that websites are segregated to based on age or lack of trust signals. In a [now deleted tweet](https://web.archive.org/web/20191118172704/https://twitter.com/JohnMu/status/1163508115930787841), John Muller responded to a question about how long it takes to be eligible to rank indicating that “There is no sandbox.”

![The image is a screenshot of a Twitter exchange between two users discussing the concept of the Google sandbox for new websites. The text of the tweets is as follows: Tweet by Vijay Kumar (@VijayKumarIM) on August 19: "That's great to hear from you... Usually how long does it take to relieve from Google sandbox for new website?" Engagement: 1 like Reply by John (@JohnMu) on August 19: "There is no sandbox." Timestamp: 10:48 AM · 19 Aug 2019 Engagement: 7 likes, 3 retweets The reply is highlighted by the user's profile picture and verification checkmark, indicating it is a response from a verified account.](https://ipullrank.com/wp-content/uploads/2024/05/image39.png)

In the PerDocData module, the documentation indicates an attribute called hostAge that is used specifically “to sandbox fresh spam in serving time.”

Turns out there is a sandbox after all. _Who knew?_ [_Oh yeah, Rand knew_](https://moz.com/blog/sandbox-vs-poor-seo-for-google) _._

> “We don't use anything from Chrome for Ranking”

[Matt Cutts has previously been quoted](https://www.seroundtable.com/google-chrome-search-usage-15618.html) as saying that Google does not use Chrome data as part of organic search. More recently [John Mueller reinforced this idea](https://iloveseo.com/seo/google-does-not-use-anything-from-google-chrome-for-ranking/).

![The image contains a snippet of technical documentation describing an attribute related to Chrome views. The text is as follows: chromeInTotal (type: number(), default: nil) - Site-level Chrome views. This attribute is described as being of type number() with a default value of nil, and it pertains to site-level views in Chrome.](https://ipullrank.com/wp-content/uploads/2024/05/image33.png)

One of the modules related to page quality scores features a site-level measure of views from Chrome. Another module that seems to be related to the generation of sitelinks has a Chrome-related attribute as well.

![The image is a slide titled "Realtime Boost Signal" with a link to (go/realtime-boost). The content of the slide includes information on the sources and uses of real-time boost signals, as well as graphs illustrating query trends. Here are the details: Title: Realtime Boost Signal (go/realtime-boost) Spikes and Correlations on Content Creation Location (S2), Entities, Salient Terms, NGrams... Sources: Freshdocs-instant Chrome Visits (soon) (highlighted in yellow) Instant Navboost (soon) Not restricted by Twitter contract Run in Query Rewriter: Can be used anywhere: Freshbox, Stream... Graphs: Top Right Graph: Titled "Twitter Hemlock Query Trend" with a red line indicating "Noise level (median + 1IQR)" and a spike indicated by an arrow labeled "Spike." Bottom Right Graph: Titled "Query [Dilma]" with the caption "Spike 5 mins after impeachment process announced." It shows a spike in the score time series for the term "Dilma." At the bottom, the slide has a note saying "No birds were hurt in the making of Realtime Boost signal," and the Google logo is displayed in the bottom left corner.](https://ipullrank.com/wp-content/uploads/2024/05/image16-1024x576.png)

A leaked internal presentation from May of 2016 on the RealTime Boost system also indicates that Chrome data was coming to search. I mean, you get the point.

> Google spokespeople are well-meaning, but can we trust them?

The quick answer is not when you get too close to the secret sauce.

I harbor no ill will against the folks I’ve cited here. I’m sure they all do their best to provide support and value to the community within the bounds that are allowed. However, these documents make it clear that we should continue to take what they say as one input and our community should continue to experiment to see what works.

## The Architecture of Google’s Ranking Systems

Conceptually, you may think of “the Google algorithm” as one thing, a giant equation with a series of weighted ranking factors. In reality, it’s a series of microservices where many features are preprocessed and made available at runtime to compose the SERP. Based on the different systems referenced in the documentation, there may be over a hundred different ranking systems. Assuming these are not all the systems, perhaps each of the separate systems represents a “ranking signal” and maybe that’s how Google gets to the 200 ranking signals they often talk about.

In Jeff Dean’s [“Building Software Systems at Google and Lessons Learned”](https://www.youtube.com/watch?v=modXC5IWTJI) talk, he mentioned that earlier iterations of Google sent each query to 1000 machines to process and respond in sub-250 milliseconds. He also diagrammed an earlier version of the system architecture abstraction. This diagram illustrates that Super Root is the brain of Google Search that sends queries out and stitches everything together at the end.

![The image is a flowchart titled "2007: Universal Search," which illustrates the components and process flow of Google's Universal Search system from 2007. The diagram includes various elements connected by arrows indicating the direction of data flow. Here are the details: Title: 2007: Universal Search Flowchart Components: Query (text at the top indicating the input query) Frontend Web Server (red box) Arrow from Query to Frontend Web Server Super root (blue box) Arrow from Frontend Web Server to Super root Arrow from Cache servers to Super root Ad System (blue box) Arrow from Frontend Web Server to Ad System Arrow from Ad System to Frontend Web Server Indexing Service (blue bar at the bottom) Search Categories (all green triangles): Images Local News Web (largest triangle) Video Blogs Books Connections: Arrows from Super root to each of the search categories (Images, Local, News, Web, Video, Blogs, Books) Google Logo is displayed in the bottom right corner of the image.](https://ipullrank.com/wp-content/uploads/2024/05/image3.png)

Distinguished Research engineer Marc Najork, in his recent [Generative Information Retrieval presentation](https://docs.google.com/presentation/d/19lAeVzPkh20Ly855tKDkz1uv-1pHV_9GxfntiTJPUug/edit#slide=id.g28d50259133_17_22) showcased an abstracted model of Google Search with its RAG system (aka [Search Generative Experience/AI Overviews](https://ipullrank.com/sge)). This diagram illustrates a series of different data stores and servers that process the various layers of a result.

![The image is a diagram titled "Architecture of a retrieval-augmented GQA system," presented by Google DeepMind. The diagram outlines the components and workflow of a retrieval-augmented generative question-answering system. The structure is divided into two main sections: off-line/crawl-time and on-line/query-time. Title: Architecture of a retrieval-augmented GQA system Components and Workflow: Content (cloud icon on the left side) Crawler (box connected to Content) Off-line / Crawl-time (top left section): LM Trainer (box connected to Crawler and Corpus Builder) Language Model (box connected to LM Trainer and Corpus) Corpus Builder (box connected to Crawler and Corpus) Document Embedder (box connected to Crawler and Vector DB) Index Builder (box connected to Crawler and Inverted Index) Central Components: Corpus (connected to Corpus Builder and Language Model) Vector DB (connected to Document Embedder) Inverted Index (connected to Index Builder) On-line / Query-time (top right section): LM Generator (box connected to Corpus Server and Search Front End) Corpus Server (connected to Corpus and LM Generator) Embedding Server (connected to Vector DB and Search Front End) Index Server (connected to Inverted Index and Search Front End) Search Front End (box in the center right, connected to Corpus Server, Embedding Server, and Index Server) Users (cloud icon on the right side, connected to Search Front End) Arrows and Connections: Arrows indicate data flow and connections between components, linking Content to the Crawler, and subsequently to other components in the system. Arrows from the Crawler feed into the LM Trainer, Corpus Builder, Document Embedder, and Index Builder, which then connect to their respective components. Central components (Corpus, Vector DB, Inverted Index) connect to their on-line/query-time counterparts (Corpus Server, Embedding Server, Index Server). The Search Front End aggregates data from the on-line components and provides results to Users. Notes: Labels such as "1" and "2" next to the arrows from the Search Front End indicate steps or actions in the query process. The diagram shows the separation of processes and components between off-line/crawl-time and on-line/query-time to manage data retrieval and question answering efficiently.](https://ipullrank.com/wp-content/uploads/2024/05/image9-1024x579.png)

Google whistleblower, Zach Vorhies, leaked this slide which showcases the relationships of different systems within Google by their internal names. Several of these are referenced in the documentation.

![The image is a diagram titled "a sample of ML across the company" and shows how machine learning (ML) is integrated into various Google and Alphabet products. The diagram illustrates connections between different ML teams and products, with circle size proportional to the number of connections. Title: a sample of ML across the company Subtitle: Machine learning is core to a wide range of Google products and Alphabet companies. Components: ML Teams (green circles): Sibyl Drishti Brain Laser SAFT Alphabet companies (red circles): [X] Chauffeur Life Sciences Google products (yellow circles): Nest Search Indexing Android Speech Geo Play Music, Movies, Books, Games Image Search G+ GDN Context Ads YouTube Search Translate Email Inbox Play Apps Product Ads GMob Mobile Ads Google TV Security Google Now WebAnswers Genie Connections: Lines connect various ML teams to multiple Google products and Alphabet companies, indicating collaboration or integration of machine learning technologies. For example, the "Brain" ML team connects to numerous products such as Nest, Search Indexing, Android Speech, Geo, YouTube, and Translate, among others. The "Laser" team connects to products like Google TV, Security, Google Now, and Play Apps. Legend: Green circles: ML team Red circles: Alphabet companies Yellow circles: Google products Circle size is proportional to the number of connections Logo and Disclaimer: Google logo at the bottom left corner "Confidential & Proprietary" note at the bottom right corner This diagram visually represents the extensive integration of machine learning across various products and services within Google and its parent company Alphabet.](https://ipullrank.com/wp-content/uploads/2024/05/image19-1.png)

Using these three high-level models, we can start to think about how some of these components play together. From what I can glean from the documentation, it appears this API lives on top of [Google’s Spanner](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf). Spanner is an architecture that basically allows for infinite scalability of content storage and compute while treating a series of globally networked computers as one.

Admittedly, it’s somewhat difficult to piece the relationship between everything together from just the documentation, but [Paul Haahr’s resume](https://avalonlibrary.net/Project_Veritas_Google_document_dump/Fake%20News/Paul%20Haahr_%20Google%20Resume.pdf) provides some valuable insight as to what some of the named ranking systems do. I’ll highlight the ones I know by name and segment them into their function.

### Crawling

- **Trawler –** The web crawling system. It features a crawl queue, maintains crawl rates, and understands how often pages change.

### Indexing

- **Alexandria –** The core indexing system.
- **SegIndexe** **r****–** System that places tiers documents into tiers within the index.
- **TeraGoogle –** Secondary indexing system for documents that live on disk long term.

### Rendering

- **HtmlrenderWebkitHeadless –** Rendering system for JavaScript pages. Oddly this is named after Webkit rather than Chromium. There is mention of Chromium in the docs, so It’s likely that Google originally used WebKit and made the switch once Headless Chrome arrived.

### Processing

- **LinkExtractor –** Extracts links from pages.
- **WebMirror –** System for managing canonicalization and duplication.

### Ranking

- **Mustang –** The primary scoring, ranking, and serving system
  - Ascorer – The primary rankings algorithm that ranks pages prior to any re-ranking adjustments.
- **NavBoost –** Re-ranking system based on click logs of user behavior.
- **FreshnessTwiddler –** Re-ranking system for documents based on freshness.
- **WebChooserScorer –** Defines feature names used in snippet scoring.

### Serving

- **Google Web Server –** GWS is the server that the frontend of Google interacts with. It receives the payloads of data to display to the user.
- **SuperRoot –** This is the brain of Google Search that sends messages to Google’s servers to and managges the post-processing system for re-ranking and presentation of results.
- **SnippetBrain  –** The system that generates snippets for results.
- **Glue –** The system for pulling together universal results using user behavior.
- **Cookbook –** System for generating signals. There is indication that values are created at runtime.

As I said, there are many more systems outlined in these docs, but it’s not entirely clear what they do. For instance, SAFT and Drishti from the above diagram are also represented in these documents, but their functions are unclear.

## What are Twiddlers?

There is limited information online about Twiddlers in general, so I think it’s worth explaining them here so we can better contextualize the various Boost systems that we encounter in the docs.

Twiddlers are re-ranking functions that run after the primary Ascorer search algorithm. They operate similar to how filters and actions work in WordPress where what is displayed is adjusted right before being presented to the user. Twiddlers can adjust the information retrieval score of a document or change the ranking of a document. A lot of the live experiments and the named systems we know about are implemented this way. As this Xoogler demonstrates, they are quite important across a variety of Google systems:

![The image is a screenshot of a tweet from Deedy (@deedydas), dated September 27, 2023. The tweet describes an experience where Deedy made a change to the API definition of "superroot," a service that powers Google Search. The change disabled "twiddlers," which inadvertently affected YouTube search, causing it to go down for a couple of hours. The tweet is a response to another tweet from Aveta (@Aliafonzy43), dated September 23, 2023, asking for stories from senior engineers about significant production issues. Text on the image: Deedy (@deedydas) "One time I made a change to the API definition of superroot, the service that powers Google Search, to disable "twiddlers", without realizing all of Youtube search depended on it and I brought down Youtube search for a couple hours." Aveta (@Aliafonzy43) "I would love to hear stories from senior+ engineers who pushed fuck ups to prod to know I’m not crazy for feeling some type of way to be told my code quality is poor due to code pushed to prod that I quickly fixed when I found the issues. Just wanna know if this is something" Additional details: The tweet from Deedy has 29.6K views as of the time the screenshot was taken. Deedy's tweet is timestamped: 3:22 AM · Sep 27, 2023. Aveta's tweet is timestamped: Sep 23, 2023. Deedy's profile picture and verification checkmark are visible in the screenshot.](https://ipullrank.com/wp-content/uploads/2024/05/image10.png)

Twiddlers can offer category constraints, meaning diversity can be promoted by specifically limiting the type of results. For instance the author may decide to only allow 3 blog posts in a given SERP. This can clarify when ranking is a lost cause based on your page format.

When Google says something like Panda was not a part of the core algorithm this likely means it’s launched as a Twiddler as a reranking boost or demotion calculation and then later moved into the primary scoring function. Think of it as similar to the difference between server side and client side rendering

Presumably, any of the functions with a Boost suffix operate using the Twiddler framework. Here are some of the Boosts identified in the docs:

- NavBoost
- QualityBoost
- RealTimeBoost
- WebImageBoost

By their naming conventions, they are all pretty self-explanatory.

There’s also an internal document about Twiddlers I’ve reviewed that speaks to this in more detail, but [this post](https://rankmeamadeus.com/understanding-googles-ascorer-and-twiddlers-in-search-ranking/) sounds like the author saw the same doc that I did.

## Key revelations that may impact how you do SEO

Let’s get to what you really came for. What is Google doing that we did not know or that we were unsure of and how can it impact my SEO efforts?

Quick note before we go further. It’s always my goal to expose the SEO industry to novel concepts. It is **not** my goal to give you a prescription on how to use it for your specific use case. If that’s what you want, you should [hire iPullRank for your SEO](https://ipullrank.com/contact). Otherwise, there is always more than enough for you to extrapolate from and develop your own use cases.

### How Panda Works

When Panda rolled out there was a lot of confusion. Is it machine learning? Does it use user signals? Why do we need an update or a refresh to recover? Is it sitewide? Why did I lose traffic for a certain subdirectory?

Panda was released under Amit Singhal’s direction. Singhal was decidedly against machine learning due to its limited observability. In fact, there are a series of patents focusing on site quality for Panda, but the one I want to focus on is the non-descript  [“Ranking search results.”](https://patents.google.com/patent/US8682892B1/en) The patent clarifies that Panda is far simpler than what we thought. It was a largely about building a scoring modifier based on distributed signals related to user behavior and external links. That modifier can be applied on a domain level, subdomain, or subdirectory level.

![](https://ipullrank.com/wp-content/uploads/2024/05/quotes.svg)

The system generates a modification factor for the group of resources from the count of independent links and the count of reference queries (step 306). For example, the modification factor can be a ratio of the number of independent links for the group to the number of reference queries for the group. That is, the modification factor (M) can be expressed as:

M=IL/RQ

where IL is the number of independent links counted for the group of resources and RQ is the number of reference queries counted for the group of resources.

The independent links are basically what we think of as linking root domains, but the reference queries are a bit more involved. Here’s how they are defined in the patent:

![](https://ipullrank.com/wp-content/uploads/2024/05/quotes.svg)

A reference query for a particular group of resources can be a previously submitted search query that has been categorized as referring to a resource in the particular group of resources. Categorizing a particular previously submitted search query as referring to a resource in the particular group of resources can include: determining that the particular previously submitted search query includes one or more terms that have been determined to refer to the resource in the particular group of resources.

Now that we have access to this documentation, it’s clear that reference queries are queries from NavBoost.

![The image is a snippet of technical documentation titled "GoogleApi.ContentWarehouse.V1.Model.RepositoryWebrefQueryIndices." The documentation describes the identification and attributes of a set of NavBoost queries in the CompositeDoc. These queries were typically collapsed by WebRef into a single query and treated by the annotator as equivalent. All contain the same mentions at the same offsets. Title: GoogleApi.ContentWarehouse.V1.Model.RepositoryWebrefQueryIndices Description: Identifies a set of NavBoost queries in the CompositeDoc. Typically, these queries were collapsed by WebRef into a single query and they were treated by the annotator as equivalent. They all contain the same mentions (at the same offsets). Attributes: featuresIndex (type: list(integer()), default: nil) - The set of indices in the NavBoostQuery::features() array that belong to the collapsed features. queriesIndex (type: integer(), default: nil) - The index of the query in NavBoostDocument::queries() array.](https://ipullrank.com/wp-content/uploads/2024/05/image24.png)

This suggests that Panda refreshes were simply updates to the rolling window of queries similar to how Core Web Vitals calculations function. It could also mean that updates to the link graph were not processed in real-time for Panda.

Not to beat a dead horse, but another Panda patent, [Site quality score](https://patents.google.com/patent/US9031929), also contemplates a score that is a ratio between the reference queries and user selections or clicks.

The bottom line here is that you need to drive more _successful_ clicks using a broader set of queries and earn more link diversity if you want to continue to rank. Conceptually, it makes sense because a very strong piece of content will do that. A focus on driving more qualified traffic to a better user experience will send signals to Google that your page deserves to rank. You should focus on the same to recover from the Helpful Content Update.

## Authors are an explicit feature

Much has been written about [E-E-A-T](https://ipullrank.com/why-e-a-t-core-updates-will-change-your-content-approach). Many SEOs are non-believers because of how nebulous it is to score expertise and authority. I’ve also previously highlighted how little author markup is actually on the web. Prior to learning about [vector embeddings](https://ipullrank.com/vector-embeddings-is-all-you-need), I did not believe authorship was a viable enough signal at web scale.

![The image is a presentation slide titled "How When Authorship Markup Tops out at 3%?" It contains several bar graphs that show the usage of different types of markup by year. Each graph represents a different type of markup, and there are arrows highlighting specific data points. The slide is numbered 94 at the bottom left corner. Title: How When Authorship Markup Tops out at 3%? Graphs: RDFa usage by year Data for years: 2012, 2017 Highlighted data point: foaf (0.31%) Other data points include: foaf , content, sioc , dcterms , etc. Microdata usage by year Data for years: 2012, 2017 Highlighted data point: schema.org/author (1.5%) Other data points include: schema.org/name, schema.org/url, schema.org/description, etc. Twitter meta tag usage by year Data for years: 2012, 2017 Highlighted data point: twitter (20%) Other data points include: twitter , twitter , twitter , etc. JSON-LD usage by year Data for years: 2012, 2017 Highlighted data point: schema.org/author (1.1%) Other data points include: WebSite, Organization, WebPage, Article, BreadcrumbList, etc. Dublin Core usage by year Data for years: 2012, 2017 Highlighted data point: dc.creator (0.06%) Other data points include: dc.title, dc.subject, dc.description, dc.publisher, etc. Each graph shows the percent of pages using the specific markup in each year. Red arrows point to particular data points to emphasize their significance. The usage percentages are provided along the x-axis of each graph.](https://ipullrank.com/wp-content/uploads/2024/05/image2-1024x577.png)

Nonetheless, Google does explicitly stores the authors associated with a document as text:

![The image contains a snippet of technical documentation describing an attribute related to document authorship. The text is as follows: author Type: list(String,t), default: nil Description: Document author(s). This attribute specifies the type as a list of strings with a default value of nil, indicating that it can contain multiple author names for a document.](https://ipullrank.com/wp-content/uploads/2024/05/image36.png)

They also look to determine if an entity on the page is also the author of the page.

![The image contains a snippet of technical documentation describing the attribute "isAuthor." The text is as follows: isAuthor Type: boolean(), default: nil Description: True if the entity is the author of the document. This was mainly developed and tuned for news articles (e.g., /m/02x27qn on "www.vogue.com/article/flint-town-netflix") but is also populated for other content (e.g., scientific articles). Important: the semantics of this field may change in the future or it might be removed and replaced with a different API. If you want to use this field, please reach out to ke-authors@ first. This attribute is a boolean indicating whether the entity is the author of the document. It was primarily designed for news articles but can also be used for other types of content.](https://ipullrank.com/wp-content/uploads/2024/05/image50.png)

This combined with the in-depth [mapping of entities](https://ipullrank.com/resources/webinars/nobody-told-you-how-to-do-entity-seo) and embeddings showcased in these documents, it’s pretty clear that there is some comprehensive measurement of authors.

### Demotions

There are a series of algorithmic demotions discussed in the documentation. The descriptions are limited, but they are worth mentioning. We’ve already discussed Panda, but the remaining demotions I’ve come across are:

- **Anchor Mismatch –** When the link does not match the target site it’s linking to, the link is demoted on the calculations. As I’ve said before, Google is looking for relevance on both sides of a link.
- **SERP Demotion –** A signal indicating demotion based on factors observed from the SERP, suggesting potential user dissatisfaction with the page as likely measured by clicks.
- **Nav Demotion –** Presumably, this is a demotion applied to pages exhibiting poor navigation practices or user experience issues.
- **Exact Match Domains Demotion –** In late 2012, [Matt Cutts announced](https://www.sistrix.com/ask-sistrix/google-updates-and-algorithm-changes/google-exact-match-domain-emd-update/) that exact match domains would not get as much value as they did historically. There is a specific feature for their demotion.
- **Product Review Demotion –** There’s no specific information on this, but it’s listed as a demotion and probably related to [2023’s recent product reviews update](https://searchengineland.com/google-releases-april-2023-reviews-update-395561).
- **Location demotions –** There is an indication that “global” pages and “super global” pages can be demoted. This suggests that Google attempts to associate pages with a location and rank them accordingly.
- **Porn demotions –** This one is pretty obvious.
- **Other link demotions –** We’ll discuss in the next section.

All these potential demotions can inform a strategy, but it boils down to making stellar content with strong user experience and building a brand, if we’re being honest.

### Links Still Seem to be Pretty Important

I have not seen any evidence to refute recent claims that links are considered less important. Again, that is likely to be handled in the scoring functions themselves rather than how the information is stored. That said, there has been great care to extract and engineer features to deeply understand the link graph.

#### Indexing Tier Impacts Link Value

A metric called sourceType that shows a loose relationship between the where a page is indexed and how valuable it is. For quick background, Google’s index is stratified into tiers where the most important, regularly updated, and accessed content is stored in flash memory. Less important content is stored on solid state drives, and irregularly updated content is stored on standard hard drives.

![The image contains a snippet of technical documentation describing the attribute "sourceType." The text is as follows: sourceType Type: integer(), default: nil Description: is to record the quality of the anchor's source page and is correlated with but not identical to the index tier of the source page. In the docjoins built by the indexing pipeline (Alexandria), anchors marked TYPE_HIGH_QUALITY are from base documents. Anchors marked TYPE_MEDIUM_QUALITY are from documents of medium quality (roughly but not exactly supplemental tier documents). Anchors marked TYPE_LOW_QUALITY are from documents of low quality (roughly but not exactly blackhole documents). Note that the source_type can also be used as an importance indicator of an anchor (a lower source_type value indicates a more important anchor), so it is important to enforce that TYPE_HIGH_QUALITY < TYPE_MEDIUM_QUALITY < TYPE_LOW_QUALITY. To add a new source type in future, please maintain the proper relationship among the types as well. TYPE_FRESHDOCS, only available in freshdocs indexing, is a special case and is considered the same type as TYPE_HIGH_QUALITY for the purpose of anchor importance in duplicate anchor removal. This attribute is an integer used to record the quality of the anchor's source page, correlated with the index tier of the source page. It categorizes anchors into high, medium, and low quality, and can also serve as an importance indicator for anchors. There are specific rules for maintaining the relationship among different types, including a special case for freshdocs indexing.](https://ipullrank.com/wp-content/uploads/2024/05/image40.png)

Effectively, this is saying the higher the tier, the more valuable the link. Pages that are considered “fresh” are also considered high quality. Suffice it to say, you want your links to come from pages that either fresh or are otherwise featured in the top tier. This partially explains why getting rankings from highly ranking pages and from news pages yields better ranking performance. _Look at that, I just made digital PR cool again!_

### Link Spam Velocity Signals

There is a whole series of metrics about the identification of spikes in spam anchor text. Noting the phraseAnchorSpamDays feature, Google effectively has the ability to measure link velocity of spam.

![The image is a snippet of technical documentation titled "IndexingDocjoinerAnchorPhraseSpamInfo." It describes various attributes used to identify spikes of spammy anchor phrases. Anchors created during the spike are tagged with LINK_SPAM_PHRASE_SPIKE. Title: IndexingDocjoinerAnchorPhraseSpamInfo Description: Following signals identify spikes of spammy anchor phrases. Anchors created during the spike are tagged with LINK_SPAM_PHRASE_SPIKE. Attributes: phraseAnchorSpamCount Type: number(), default: nil Description: How many spam phrases found in the anchors among unique domains. phraseAnchorSpamDays Type: number(), default: nil Description: Over how many days 80% of these phrases were discovered. phraseAnchorSpamDemoted Type: integer(), default: nil Description: Total number of demoted anchors. phraseAnchorSpamEnd Type: integer(), default: nil Description: Time when anchor spam spike ended with padding. phraseAnchorSpamFraq Type: number(), default: nil Description: Spam phrases fraction of all anchors of the document. This documentation provides details on how to monitor and manage spammy anchor phrases within the indexing system.](https://ipullrank.com/wp-content/uploads/2024/05/image37.png)

This could easily be used to identify when a site is spamming and to nullify a negative SEO attack. For those that are skeptical about the latter, Google can use this data to compare a baseline of link discovery against a current trend and simply not count those links in either direction.

#### Google only uses the last 20 changes for a given URL when analyzing links

I’ve previously discussed how Google’s file system is capable of storing versions of pages over time similar to the Wayback Machine. My understanding of this is that Google keeps what it has indexed forever. This is one of the reasons you can’t simply redirect a page to an irrelevant target and expect the link equity to flow.

![The image shows a flowchart representing the stages of processing an HTML content event, specifically focusing on extracting and handling domain names and content. Start: The process begins with an input labeled "Content_HTML_event." First Stage: Three HTML documents are processed, each labeled "...." These documents are shown with arrows pointing left to right, indicating sequential processing times 𝑡 5 t 5 ​ , 𝑡 6 t 6 ​ , and 𝑡 3 t 3 ​ . Second Stage: The next step involves extracting the domain name from the HTML content. This stage has an arrow pointing downwards to a box labeled "cnn.com," corresponding to the domain name extraction at time 𝑡 3 t 3 ​ . Third Stage: The flow continues with an arrow pointing to the right to another box labeled "CNN," extracted at time 𝑡 9 t 9 ​ . Fourth Stage: The final stage shows the extracted text "CNN.com," with an arrow pointing to it from the top, indicating the process completion at time 𝑡 8 t 8 ​ . The image illustrates how HTML content is parsed in stages to extract specific domain-related information and content, with each step timestamped for clarity.](https://ipullrank.com/wp-content/uploads/2024/05/image49.png)

The docs reinforce this idea implying that they keep all the changes they’ve ever seen for the page.

![The image contains a snippet of technical documentation titled "CrawlerChangerateUrlHistory." It describes various attributes related to tracking the history of URL changes in a crawler system. The text is as follows: CrawlerChangerateUrlHistory change Type: list(GoogleApi.ContentWarehouse.V1.Model.CrawlerChangerateUrlChange.t), default: nil Description: All the changes we've seen for this URL. latestVersion Type: GoogleApi.ContentWarehouse.V1.Model.CrawlerChangerateUrlVersion.t, default: nil Description: The latest version we've seen. url Type: String.t, default: nil Description: This field is only set in 'url_history' column of Union repository to avoid having to read CompositeDocs. This documentation provides information on how to track and manage the history of URL changes, including all changes, the latest version seen, and the URL itself.](https://ipullrank.com/wp-content/uploads/2024/05/image32.png)

When they do surface data for comparison by retrieving DocInfo, they only consider the 20 latest versions of the page.

![The image contains a snippet of technical documentation describing the attribute "urlHistory." The text is as follows: urlHistory Type: GoogleApi.ContentWarehouse.V1.Model.CrawlerChangerateUrlHistory.t, default: nil Description: Url change history for this doc (see crawler/changerate/changerate.proto for details). Note if a doc has more than 20 changes, we only keep the last 20 changes here to avoid adding too much data in its docjoin. This documentation provides information on tracking the URL change history for a document, including a note that only the last 20 changes are kept to manage data size effectively.](https://ipullrank.com/wp-content/uploads/2024/05/image14.png)

This should give you a sense of how many times you need to change pages and have them indexed to get a “clean slate” in Google.

#### Homepage PageRank is considered for all pages

Every document has its homepage PageRank (the Nearest Seed version) associated with it. This likely used as a proxy for new pages until they capture their own PageRank.

![The image contains a snippet of technical documentation describing the attribute "homepagePagerankNs." The text is as follows: homepagePagerankNs (type: integer(), default: nil) - The page-rank of the homepage of the site. Copied from the cdoc.doc().pagerank_ns() of the homepage. This attribute specifies the page-rank of the homepage of a site and is an integer with a default value of nil. The value is copied from the pagerank_ns() field of the homepage's cdoc.doc().](https://ipullrank.com/wp-content/uploads/2024/05/image8.png)

It is likely that this and siteAuthority are used as proxies for new pages until they have their own PageRank calculated.

#### Homepage Trust

Google is decides how to value a link based on how much they trust the homepage.

![The image contains a snippet of technical documentation describing the attribute "homePageInfo." The text is as follows: homePageInfo (type: integer(), default: nil) - Information about if the source page is a home page. It can be one of the enum values defined in PerDocData::HomePageInfo (NOT_HOMEPAGE, NOT_TRUSTED, PARTIALLY_TRUSTED, and FULLY_TRUSTED). This attribute specifies whether the source page is a homepage and includes information about the trust level of the homepage. The possible enum values are NOT_HOMEPAGE, NOT_TRUSTED, PARTIALLY_TRUSTED, and FULLY_TRUSTED. The type is an integer with a default value of nil.](https://ipullrank.com/wp-content/uploads/2024/05/image30.png)

As always, you should be focusing on quality and relevance of your links instead of volume.

#### Font Size of Terms and Links Matters

When I first started doing SEO in 2006 one of the things we did was bold and underline text or make certain passages bigger to make them appear more important. In the past 5 years I’ve seen people say that is still worth doing. I was skeptical, but now I see that Google is tracking the average weighted font size of terms in documents.

![The image contains a snippet of technical documentation describing the attribute "avgTermWeight." The text is as follows: avgTermWeight Type: integer(), default: nil Description: The average weighted font size of a term in the doc body. This attribute specifies the average weighted font size of a term within the document body. The type is an integer with a default value of nil.](https://ipullrank.com/wp-content/uploads/2024/05/image26.png)

They are doing the same for the anchor text of links.

![The image contains a snippet of technical documentation describing the attribute "fontsize." The text is as follows: fontsize Type: integer(), default: nil experimental (type: boolean(), default: nil) - If true, the anchor is for experimental purposes and should not be used in serving. This attribute specifies the font size and includes a sub-attribute "experimental," which is a boolean with a default value of nil. If "experimental" is true, the anchor is for experimental purposes and should not be used in serving.](https://ipullrank.com/wp-content/uploads/2024/05/image7.png)

#### Penguin Drops Internal Links

Within many of the anchor related modules the idea of “local” means the same site. This droppedLocalAnchorCount suggests that some internal links are not counted.

#### I Did Not See a Single Mention of Disavow

While disavow data could be stored elsewhere, it is not specifically in this API. I find that specifically because the quality raters data is directly accessible here. This suggests that the disavow data is decoupled from the core ranking systems.

![The image shows a search interface with a query for "disavow" entered in the search bar. Below the search bar, the following message is displayed: Autocompletion results for "disavow" Sorry, we couldn't find anything for disavow. The search bar is highlighted with a purple border, and there is a settings icon next to it on the right. The message indicates that there were no autocompletion results or search results found for the term "disavow."](https://ipullrank.com/wp-content/uploads/2024/05/image4.png)

My long term assumption has been that disavow has been a crowd sourced feature engineering effort to train Google’s spam classifiers. The data not being “online” suggests that this may be true.

I could keep going on links and talk about features like IndyRank, PageRankNS, and so on, but suffice it to say Google has link analysis very dialed in and much of what they are doing is not approximated by our link indices. It is a very good time to reconsider your link building programs based on everything you’ve just read.

#### Documents Get Truncated

Google counts the number of tokens and the ratio of total words in the body to the number of unique tokens. The docs indicate that there is a maximum number of tokens that can be considered for a document specifically in the Mustang system thereby reinforcing that authors should continue to put their most important content early.

![The image contains a snippet of technical documentation describing the attribute "numTokens." The text is as follows: numTokens Type: integer(), default: nil Description: The number of tokens, tags, and punctuations in the tokenized contents. This is an approximation of the number of tokens, tags, and punctuations we end up with in Mustang, but is inexact since we drop some tokens in Mustang and also truncate docs at a max cap. This attribute specifies the number of tokens, tags, and punctuations in the tokenized contents, providing an approximate count as some tokens are dropped and documents may be truncated in Mustang. The type is an integer with a default value of nil.](https://ipullrank.com/wp-content/uploads/2024/05/image31.png)

#### Short Content is Scored for Originality

The OriginalContentScore suggests that short content is scored for its originality. This is probably why thin content is not always a function of length.

![The image contains a snippet of technical documentation describing the attribute "OriginalContentScore." The text is as follows: OriginalContentScore Type: integer(), default: nil Description: The original content score is represented as a 7-bits, going from 0 to 127. Only pages with little content have this field. The actual original content score ranges from 0 to 512. It is encoded with quality_q2::OriginalContentUtil::EncodeOriginalContentScore(). To decode the value, use quality_q2::OriginalContentUtil::DecodeOriginalContentScore(). This attribute specifies the original content score of a page, represented as a 7-bit value ranging from 0 to 127, though the actual score ranges from 0 to 512. Only pages with little content have this field. Encoding and decoding of the score are handled by specific utility functions: EncodeOriginalContentScore() and DecodeOriginalContentScore(). The type is an integer with a default value of nil.](https://ipullrank.com/wp-content/uploads/2024/05/image18.png)

Conversely, there is also a keyword stuffing score.

#### Page Titles Are Still Measured Against Queries

The documentation indicates that there is a titlematchScore. The description suggests that how well the page title matches the query is still something that Google actively gives value to.

![The image displays a section from a technical documentation page. It includes the following elements and text: GoogleApi.ContentWarehouse.V1.Model.QualityNsrNsr Data NOTE: When adding a new field to be propagated to Raffia check if NsrPatternSignalSpec needs to be updated. Next ID: 63 Attributes ugcScore (type: number(), default: nil) - spambrainLavcScores (type: list(GoogleApi.ContentWarehouse.V1.Model.QualityNsrVersionedFloatSignal.t), default: nil) - titlematchScore (type: number(), default: nil) - Titlematch score of the site, a signal that tells how well titles are matching user queries.](https://ipullrank.com/wp-content/uploads/2024/05/image25.png)

Placing your target keywords first is still the move.

#### There Are No Character Counting Measures

To his credit, Gary Ilyes has said that [SEOs made up the whole optimal character count](https://www.seroundtable.com/google-longer-title-tags-seo-30985.html) for metadata. There is no metric in this dataset that counts the length of page titles or snippets. The only character counting measure I found in the documentation is the snippetPrefixCharCount which appears to be set to determine what can be used as part of the snippet.

![The image displays a section from a technical documentation page. It includes the following elements and text: snippetPrefixCharCount Type: integer(), default: nil Character counts of snippet prefix, if any. E.g. section heading, list summary, byline date.](https://ipullrank.com/wp-content/uploads/2024/05/image51.png)

This reinforces what we’ve seen tested many times, lengthy page titles are suboptimal for driving clicks, but they are fine for driving rankings.

#### Dates are Very Important

Google is very focused on fresh results and the documents illustrate its numerous attempts to associate dates with pages.

- **bylineDate –** This is the explicitly set date on the page.

![The image displays a section from a technical documentation page. It includes the following elements and text: bylineDate Type: String.t, default: nil Document's byline date, if available: this is the date that will be shown in the snippets in web search results. It is stored as the number of seconds since epoch. See segindexer/compositedoc.proto](https://ipullrank.com/wp-content/uploads/2024/05/image5.png)

- **syntacticDate –** This is an extracted date from the URL or in the title.

![The image displays a section from a technical documentation page. It includes the following elements and text: syntacticDate Type: String.t, default: nil Document's syntactic date (e.g. date explicitly mentioned in the URL of the document or in the document title). It is stored as the number of seconds since epoch. See quality/timebased/syntacticdate/proto/syntactic-date.proto](https://ipullrank.com/wp-content/uploads/2024/05/image17.png)

- **semanticDate –** This is date derived from the content of the page.

![The image displays a section from a technical documentation page. It includes the following elements and text: semanticDate Type: integer(), default: nil SemanticDate, estimated date of the content of a document based on the contents of the document (via parsing), anchors and related documents. Date is encoded as a 32-bits UNIX date (1970 Jan 1 epoch). Confidence is encoded using a SemanticDate specific format. For details of encoding, please refer to quality/freshness/docclassifier/semanticdate/public/semantic_date.proto](https://ipullrank.com/wp-content/uploads/2024/05/image46.png)

Your best here is specifying a date and being consistent with it across structured data, page titles, XML sitemaps. Putting dates in your URL that conflict with the dates in other places on the page will likely yield lower content performance.

#### Domain Registration Info is Stored About the Pages

It’s been a long-running conspiracy theory that Google’s status as a registrar feeds the algorithm. We can upgrade to a conspiracy fact. They store the latest registration information on a composite document level.

![The image displays a section from a technical documentation page. It includes the following elements and text: RegistrationInfo Domain registration information for the document. NEXT ID TO USE: 3 createdDate Type: integer(), default: nil This is the number of days since January 1st, 1995 that this domain was last created. This should always fit in 15 bits. expiredDate Type: integer(), default: nil This is the number of days since January 1st, 1995 that this domain last expired. This should always fit in 15 bits. Jan 1st, 1995 was chosen by the history project as a special epoch date. Both the registration info dates and the linkage dates are measured in days since this epoch.](https://ipullrank.com/wp-content/uploads/2024/05/image1.png)

As previously discussed, this is likely used to inform sandboxing of new content. It may also be used to sandbox a previously registered domain that has changed ownership. I suspect the weight on this has been recently turned up with the introduction of the [expired domain abuse](https://developers.google.com/search/docs/essentials/spam-policies#expired-domains) spam policy.

#### Video Focused Sites are Treated Differently

If more than 50% of pages on the site have video on them, the site is considered video-focused and will be treated differently.

![The image displays a section from a technical documentation page. It includes the following elements and text: isVideoFocusedSite Type: boolean(), default: nil Bit to determine whether the site has mostly video content, but is not hosted on any known video-hosting domains. Site is considered to be video-focused, if it has > 50% of the URLs with watch pages (with smoothing prior). ariane/4045246](https://ipullrank.com/wp-content/uploads/2024/05/image48.png)

#### Your Money Your Life is specifically scored

The documentation indicates that Google has classifiers that generate scores for YMYL Health and for YMYL News.

![The image displays a section from a technical documentation page. It includes the following elements and text: ymylNewsScore Type: integer(), default: nil Stores scores of YMYL news classifier as defined at go/ymyl-classifier-dd. To use this field, you MUST join g/pq-classifiers-announce and add your use case at http://shortn/_nfg9oAldou.](https://ipullrank.com/wp-content/uploads/2024/05/image34.png)

They also make a prediction for “fringe queries” or those that have not been seen before to determine if they are YMYL or not.

![The image displays a section from a technical documentation page. It includes the following elements and text: encodedChardXlqYmylPrediction Type: integer(), default: nil An encoding of the Chard XLQ-YMYL prediction in [0,1].](https://ipullrank.com/wp-content/uploads/2024/05/image35.png)

Finally, YMYL is cored on the chunk level which suggests that whole system is based on embeddings.

![The image displays a section from a technical documentation page. It includes the following elements and text: QualityNsrPQDataSubchunkData Data used to compute delta_subchunk_adjustment (i.e., the subchunks looked up, with their confidences and weights). This data is not propagated to ascorer. confidence Type: number(), default: nil Confidence associated with the chunk. deltaNsr Type: number(), default: nil Subchunk delta in nsr. pageWeight Type: number(), default: nil Weight with which this document belongs to this subchunk (greater than 0). type (highlighted in yellow) Type: String.t, default: nil Type of this chunk. Eg, ymyl_health, d2v, etc.](https://ipullrank.com/wp-content/uploads/2024/05/image11.png)

#### There are Gold Standard Documents

There is no indication of what this means, but the description mentions “human-labeled documents” versus “automatically labeled annotations.” I wonder if this is a function of quality ratings, but Google says quality ratings don’t impact rankings. So, we may never know. 🤔

![The image displays a section from a technical documentation page. It includes the following elements and text: golden Type: boolean(), default: nil Flag for indicating that the document is a gold-standard document. This can be used for putting additional weight on human-labeled documents in contrast to automatically labeled annotations.](https://ipullrank.com/wp-content/uploads/2024/05/image45.png)

#### Site Embeddings Are Used to Measure How On Topic a Page is

I’ll talk about embeddings in more detail in a subsequent post, but is worth noting that Google is specifically [vectorizing pages](https://ipullrank.com/tools/orbitwise/) and sites and comparing the page embeddings to the site embeddings to see how off-topic the page is.

![The image displays a section from a technical documentation page. It includes the following elements and text: QualityAuthorityTopicEmbeddingsVersionedItem Proto populated into shards and copied to superroot. Message storing a versioned TopicEmbeddings scores. This is copied from TopicEmbeddings in docjoins. pageEmbedding Type: String.t, default: nil siteEmbedding (type: String.t, default: nil) - Compressed site/page embeddings. siteFocusScore Type: number(), default: nil Number denoting how much a site is focused on one topic. siteRadius Type: number(), default: nil The measure of how far page_embeddings deviate from the site_embedding. versionId Type: integer(), default: nil](https://ipullrank.com/wp-content/uploads/2024/05/image29.png)

The siteFocusScore captures how much the site sticks to a single topic. The site radius captures how far the page goes outside of the core topic based on the site2vec vectors generated for the site.

#### Google May Be Torching Small Sites on Purpose

Google has a specific flag that indicates is a site is a “small personal site.” There’s no definition of such sites, but based on everything we know, it would not be difficult for them to add a Twiddler that boosted such sites or one that demoted them.

![The image displays a section from a technical documentation page. It includes the following elements and text: smallPersonalSite Type: number(), default: nil Score of small personal site promotion go/promoting-personal-blogs-v1](https://ipullrank.com/wp-content/uploads/2024/05/image28.png)

Considering the backlash and the small businesses that have been torched by the Helpful Content Update, it’s a wonder that they use this feature to do something about it.

## My Open Questions

I could keep going, and I will, but it’s time for an intermission. In the meantime, I suspect it is inevitable that others will be all over this leak deriving their own conclusions. At the moment, I have a few open questions that I would love for us to all to consider.

### Is the Helpful Content Update known as Baby Panda?

There are two references to something called “baby panda” in the Compressed Quality Signals. Baby Panda is a Twiddler which is a bolt on adjustment after initial ranking.

![The image displays a section from a technical documentation page. It includes the following elements and text: babyPandaDemotion Type: integer(), default: nil baby_panda_demotion: converted from QualityBoost.rendered.boost.](https://ipullrank.com/wp-content/uploads/2024/05/image22-1.png)

There is a mention of it working on top of Panda, but no other information in the docs.

![The image displays a section from a technical documentation page. It includes the following elements and text: babyPandaV2Demotion Type: integer(), default: nil New BabyPanda demotion, applied on top of Panda. This is meant to replace |baby_panda_demotion|.](https://ipullrank.com/wp-content/uploads/2024/05/image6-1.png)

I think we are generally in agreement that the Helpful Content Update has many of the same behaviors of Panda. If it’s built on top of a system using reference queries, links, and clicks those are the things you’ll need to focus on after you improve your content.

### Does NSR mean Neural Semantic Retrieval?

There are a ton of references to modules and attributes with NSR as part of the naming convention. Many of these are related to site chunks and embeddings. Google has previously discussed [“Neural](https://blog.google/products/search/improving-search-next-20-years/) [Matching”](https://blog.google/products/search/how-ai-powers-great-search-results/#:~:text=Neural%20matching%20%E2%80%94%20a%20sophisticated%20retrieval%20engine) as a big focus for improvements. My educated guess is that NSR stands for Neural Semantic Retrieval and these are all features related to semantic search. However, in some instances they mention next to a “site rank.”

I’d love for some rebellious Googler to head to [go/NSR](https://go/nsr) and just send me a “you’re right” from an anonymous email address or something.

## Actionables

Like I said, I don’t have any prescriptions for you. I do have some strategic advice though.

1. **Send Rand Fishkin an Apology –** Since my “Everything Google Lied to Us About” keynote at PubCon, I have been on a campaign to clear Rand’s name as it relates to NavBoost. Rand did a thankless job of trying to help our industry elevate for years. He caught a lot of flack for it on the Google side and on the SEO side. Sometimes he didn’t get things right, but his heart was always in the right place and he put forth strong efforts to make what we do respected and just better. Specifically, he was not wrong about the conclusions from his click experiments, his repeated attempts to show the existence of a Google Sandbox, his case studies showing Google ranks subdomains differently, and his long-belittled belief that Google employs sitewide, authority-style signals. You also have him to thank for this analysis as he was the one to share the documentation with me. Now is a good time for a lot of y’all to [show him love on Threads](https://www.threads.net/@randderuiter).
2. **Make Great Content and Promote it Well –** I’m joking, but I’m also serious. Google has continued to give that advice and we balk at it as not actionable. For some SEOs it’s just beyond their control. After reviewing these features that give Google its advantages, it is quite obvious that making better content and promoting it to audiences that it resonates with will yield the best impact on those measures. Measures of link and content features will certainly get you quite far, but if you really want to win in Google long term, you’re going to have to make things that continue to deserve to rank.
3. **Bring Back Correlation Studies –** We now have a much better understanding of many of the features that Google is using to build rankings. Through a combination of clickstream data and feature extraction, we can replicate more than we could previously. I think it’s time to bring back vertical-specific correlation studies.
4. **Test and Learn –** You should have seen enough visibility and traffic charts with Y-axes to know you can’t trust anything you read or hear in SEO. This leak is another indication that you should be taking in the inputs and experimenting with them to see what will work for your website. It’s not enough to look at anecdotal reviews of things and assume that’s how Google works. If your organization does not have an experimentation plan for SEO, now is a good time to start one.


## We know what we're doing

An important thing we can all take away from this is: _SEOs know what they are doing._ After years of being told we’re wrong it’s good to see behind the curtain and find out we have been right all along. And, while there are interesting nuances of how Google works in these documents there is nothing that is going to make dramatically change course in how I strategically do SEO.

For those that dig in, these documents will primarily serve to validate what seasoned SEOs have long advocated. Understand your audience, identify what they want, make the best thing possible that aligns with that, make it technically accessible, and promote it until it ranks.

To everyone in SEO that has been unsure of what they are doing, keep testing, keep learning, and keep growing businesses. Google can’t do what they do without us.

## Download the Rankings Features

Welp, someone is going to download and organize all the features into a spreadsheet for you. It might as well be me. We only have a month left in the quarter and I want to get our MQLs up anyway. 😆

Grab your copy of the rankings features list.

## We’re Just Getting Started

What I’ve always loved about SEO is that it is a constantly evolving puzzle. And while helping brands make billions of dollars from our efforts is fun, there is something very satisfying about feeding my curiosity with all the sleuthing related to picking apart how Google works. It has been a great joy to finally get to see behind the curtain.

That’s all I’ve got for now, but let me know what you find! Anyone that wants to share something with me can reach out. I’m pretty easy to find!

## Next Steps

Here are three ways iPullRank can help you combine SEO and content to earn visibility for your business and drive revenue:

1. **Schedule a 30-Minute Strategy Session:** Share your biggest SEO and content challenges so we can put together a custom discovery deck after looking through your digital presence. No one-size-fits-all solutions, only tailored advice to grow your business. [Schedule your consultation session now](https://ipullrank.com/contact).
2. **Get Our Newsletter:** AI is reshaping search. The Rank Report gives you signal through the noise, so your brand doesn’t just keep up, it leads. [Subscribe to the Rank Report.](https://ipullrank.com/rank-report)
3. **Enhance Your Content’s Relevance with Relevance Doctor:** Not sure if your content is mathematically relevant? Use Relevance Doctor to test and improve your content’s relevancy, ensuring it ranks for your targeted keywords. [Test your content relevance today](https://ipullrank.com/tools/relevance-doctor).

Want more? Visit [our blog](https://ipullrank.com/blog) for access to past webinars, exclusive guides, and insightful blogs crafted by our team of experts.

###### //.about\_the\_author

![](https://secure.gravatar.com/avatar/d57e62b40de6db99771f85cbce3ab1d29071b8cd0d643c8dcf2fc55818e1769f?s=96&d=mm&r=g)

### [Mike King](https://ipullrank.com/author/ipullrank)

[Mike King is the Founder and CEO of iPullRank. Deeply technical and highly creative, Mike has helped generate over $4B in revenue for his clients. A rapper and recovering big agency guy, Mike's greatest clients are his two daughters: Zora and Glory.](https://ipullrank.com/author/ipullrank)

### Popular Articles

### [Machine Media: The Death of the Open Web](https://ipullrank.com/machine-media)

### [Your Inbox Might Be the Next AI Search Signal](https://ipullrank.com/google-personal-intelligence-experiment)

### [Beyond RAG: Why Every AI Search Platform Is Now Agentic and What That Means for Your Content](https://ipullrank.com/agentic-rag)

### [Google’s Guidance on AI Search is Naive and Self-Serving](https://ipullrank.com/google-ai-search-guidance)

### [How AI Mode Works and How SEO Can Prepare for the Future of Search](https://ipullrank.com/how-ai-mode-works)

[![](https://ipullrank.com/wp-content/uploads/2025/03/Check-Your-Readiness-Blog-Sidebar.png)](https://ipullrank.com/ai-search/readiness-assessment)

[![](https://ipullrank.com/wp-content/uploads/2025/03/Internal_Blog_Ads_AI_Search_Strategy_Program_Vertical-2.png)](https://ipullrank.com/ai-search-strategy-program)

[![](https://ipullrank.com/wp-content/uploads/2025/03/AI-Manual-Promo-678x1024.webp)](https://ipullrank.com/ai-search-manual)

[![](https://ipullrank.com/wp-content/uploads/2025/03/Frame-1597879818.png)](https://ipullrank.com/persona-guide)

- [Caveats for the Google Algorithm Leak](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-0)

- [There are 14K Ranking Features and More in the Google Leak Docs](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-1)

- [The API Docs Reveal Some Notable Google Lies](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-2)

- [The Architecture of Google’s Ranking Systems](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-3)

- [What are Twiddlers?](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-4)

- [Key revelations that may impact how you do SEO](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-5)

- [Authors are an explicit feature](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-6)

- [My Open Questions](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-7)

- [Actionables](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-8)

- [We know what we're doing](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-9)

- [Download the Rankings Features](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-10)

- [We’re Just Getting Started](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-11)


- [Caveats for the Google Algorithm Leak](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-0)

- [There are 14K Ranking Features and More in the Google Leak Docs](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-1)

- [The API Docs Reveal Some Notable Google Lies](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-2)

- [The Architecture of Google’s Ranking Systems](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-3)

- [What are Twiddlers?](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-4)

- [Key revelations that may impact how you do SEO](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-5)

- [Authors are an explicit feature](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-6)

- [My Open Questions](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-7)

- [Actionables](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-8)

- [We know what we're doing](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-9)

- [Download the Rankings Features](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-10)

- [We’re Just Getting Started](https://ipullrank.com/google-algo-leak#elementor-toc__heading-anchor-11)


### //.recent\_content

[![Plants growing in a greenhouse](https://ipullrank.com/wp-content/uploads/2026/08/inc5000-growing-companies-PR-1024x586.jpg)](https://ipullrank.com/2026-fastest-growing-companies)

##### [Agency](https://ipullrank.com/category/agency)

### [iPullRank Named to the 2026 Inc. 5000 List of America’s Fastest-Growing Private Companies](https://ipullrank.com/2026-fastest-growing-companies)

#### [by Francine Monahan](https://ipullrank.com/author/francine)

#### 08.11.26

[![interacting with google search header](https://ipullrank.com/wp-content/uploads/2026/07/interacting-with-google-search-header-1024x586.jpg)](https://ipullrank.com/zero-click-behavior-analysis-q3-2026)

##### [Audience Research](https://ipullrank.com/category/audience-research), [Generative AI](https://ipullrank.com/category/generative-ai), [SEO](https://ipullrank.com/category/seo)

### [What 13 Billion Google Searches Reveal About Zero-Click Behavior](https://ipullrank.com/zero-click-behavior-analysis-q3-2026)

#### [by Cate Dombrowski](https://ipullrank.com/author/cate)

#### 07.30.26

[![New AI Search services blog](https://ipullrank.com/wp-content/uploads/2026/07/new-services-blog-header-1024x586.jpg)](https://ipullrank.com/ai-search-agency)

##### [Agency](https://ipullrank.com/category/agency), [Analytics](https://ipullrank.com/category/analytics), [Content Strategy](https://ipullrank.com/category/content-strategy), [Digital Marketing](https://ipullrank.com/category/digital-marketing), [Generative AI](https://ipullrank.com/category/generative-ai), [Keyword Research](https://ipullrank.com/category/keyword-research), [Relevance Engineering](https://ipullrank.com/category/relevance-engineering), [SEO](https://ipullrank.com/category/seo)

### [How We Reorganized our Agency Around AI Search](https://ipullrank.com/ai-search-agency)

#### [by Francine Monahan](https://ipullrank.com/author/francine)

#### 07.16.26

[![](https://ipullrank.com/wp-content/uploads/2026/07/scammer-header-1024x586.jpg)](https://ipullrank.com/ipr-careers-psa)

##### [Agency](https://ipullrank.com/category/agency), [Generative AI](https://ipullrank.com/category/generative-ai), [SEO](https://ipullrank.com/category/seo)

### [A Scammer Is Using Our Name: Here’s What You Need to Know](https://ipullrank.com/ipr-careers-psa)

#### [by Francine Monahan](https://ipullrank.com/author/francine)

#### 07.9.26

[VIEW ALL BLOGS](https://ipullrank.com/posts)

## Tips, advice, and exclusive insight direct to your inbox

Sign up for the **Rank Report** — the weekly iPullRank newsletter. We unpack industry news, updates, and best practices in the world of SEO, content, and generative AI.

## You don’t want to beat the algorithm—you want to crush the competition.

[LET'S TALK](https://ipullrank.com/contact)

[![](https://ipullrank.com/wp-content/uploads/2025/03/iPR_Logo_Horizontal_White_WithTM.svg)](https://ipullrank.com/)

iPullRank is a pioneering AI Search and content marketing agency leading the way in Relevance Engineering, Audience-Focused SEO, and Content Strategy. People-first in our approach, we’ve delivered $5B+ in organic search results for our clients.

- [Relevance Engineering](https://ipullrank.com/services/relevance-engineering)
- [Generative Engine Optimization](https://ipullrank.com/services/geo)
- [Content Strategy & Marketing](https://ipullrank.com/services/content-strategy)
- [Technical SEO](https://ipullrank.com/services/technical-seo)
- [Content Engineering](https://ipullrank.com/services/content-engineering)

- [Relevance Engineering](https://ipullrank.com/services/relevance-engineering)
- [Generative Engine Optimization](https://ipullrank.com/services/geo)
- [Content Strategy & Marketing](https://ipullrank.com/services/content-strategy)
- [Technical SEO](https://ipullrank.com/services/technical-seo)
- [Content Engineering](https://ipullrank.com/services/content-engineering)

- [About us](https://ipullrank.com/about-us)
- [Blog](https://ipullrank.com/blog)
- [Our Philosophy](https://ipullrank.com/philosophy)
- [Careers](https://ipullrank.com/careers)
- [Privacy Policy](https://ipullrank.com/privacy-policy)

- [About us](https://ipullrank.com/about-us)
- [Blog](https://ipullrank.com/blog)
- [Our Philosophy](https://ipullrank.com/philosophy)
- [Careers](https://ipullrank.com/careers)
- [Privacy Policy](https://ipullrank.com/privacy-policy)

## © 2026 iPullRank

- [Privacy Policy](https://ipullrank.com/privacy-policy)

- [Privacy Policy](https://ipullrank.com/privacy-policy)

17588