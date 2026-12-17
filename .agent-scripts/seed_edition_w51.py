# Purpose: Populate editions/2026-W51/data/edition.json with v2 magazine articles.
# Request: digest magazine v2 migration.

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "editions" / "2026-W51" / "data" / "edition.json"

def para(*text):
    return "".join(f"<p>{t}</p>" for t in text)

def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

articles = [
    {
        "id": "gpt-63",
        "slug": "gpt-63-astra",
        "title": "OpenAI’s GPT-6.3 Astra bets on polish, audio, and persistent work sessions",
        "deck": "A rapid follow-up to 6.2 adds multimodal audio input, faster API responses, and beta “persistent” reasoning up to 24 hours—while keeping flagship token pricing flat.",
        "category": "general",
        "topic": "Model releases",
        "tier": "featured",
        "published_date": "2026-12-11",
        "image": {"url": "https://cdn.openai.com/API/logo-og.png", "alt": "OpenAI", "credit": "OpenAI", "is_illustrative": False},
        "sources": [
            {"name": "CNBC", "url": "https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html", "type": "journalism"},
            {"name": "OpenAI (via launch roundup)", "url": "https://www.swarchitect.net/en/ai-launches-2026-12/", "type": "analysis"}
        ],
        "body": {
            "essentials": para(
                "OpenAI announced <strong>GPT-6.3 Astra</strong> on 11 December 2026 for ChatGPT, Codex, and the API (model id <code>gpt-6.3-astra</code>).",
                "The release arrives less than a month after GPT-6.2 Astra, which users criticized as brilliant but awkward to collaborate with.",
                "ChatGPT Plus, Pro, and Business tiers receive <strong>three times</strong> the prior usage allowance on 6.3 at no extra listed price."
            ),
            "context": para(
                "Frontier labs are iterating weekly on “daily driver” models while enterprises ask for predictable cost and safer deployment.",
                "6.2’s reception pushed OpenAI to emphasize clarity, intent following, and design/engineering polish rather than only peak benchmark scores."
            ),
            "technical": para(
                "OpenAI describes 6.3 as the first Astra variant that can perceive <strong>sound and motion</strong> directly in the API (audio in, text out alongside existing modalities).",
                "The API advertises a ~1.05M-token context window, five reasoning-effort levels, and roughly <strong>25% faster</strong> responses vs 6.2 in standard and fast modes.",
                "A beta <strong>persistent reasoning</strong> mode can stay on a single task for up to 24 hours in Codex and the Responses API; launch notes also mention a <code>gpt-6.3-astra-healthcare</code> configuration and video tooling."
            ) + ul(
                "List pricing reported unchanged vs 6.2: $8 / $1M input and $40 / $1M output (higher tiers for very long contexts).",
                "Safety evaluations are described as expanded; alignment scores broadly similar to 6.2 in OpenAI’s disclosure."
            ),
            "why_it_matters": para(
                "Persistent modes blur the line between chat and background agents—closer to the same week’s Claude Duet narrative.",
                "Healthcare-specific API configs signal that general models will be packaged with vertical guardrails, not only general chat.",
                "Flat pricing with higher included ChatGPT limits is a distribution play: get developers and teams to standardize on one stack."
            ),
            "critical_perspective": para(
                "Vendor alignment summaries are not independent safety audits; enterprise buyers should still run domain-specific evaluations.",
                "Persistent reasoning benchmarks (e.g., long open problems) may not transfer to production IT workflows with compliance constraints.",
                "Third-party benchmark snapshots (Artificial Analysis, GDPx) disagree on cost-per-task rankings—treat leaderboard deltas as noisy."
            )
        }
    },
    {
        "id": "claude-duet",
        "slug": "claude-duet-general-availability",
        "title": "Claude Duet exits preview as Anthropic’s proactive work agent",
        "deck": "A standalone agent monitors mail and calendar, drafts work in connected apps, and runs Opus 5.5 in a cloud browser—now without a waitlist in most markets.",
        "category": "general",
        "topic": "Agents",
        "tier": "major",
        "published_date": "2026-12-10",
        "image": {"url": "https://www.anthropic.com/images/icons/apple-touch-icon.png", "alt": "Anthropic", "credit": "Anthropic", "is_illustrative": False},
        "sources": [
            {"name": "Anthropic Changelog", "url": "https://claude.com/changelog/claude-duet-out-of-research-preview", "type": "announcement"},
            {"name": "Anthropic", "url": "https://claude.com/resources/articles/claude-duet-waitlist-lifted", "type": "announcement"}
        ],
        "body": {
            "essentials": para(
                "On 10 December 2026 Anthropic made <strong>Claude Duet</strong> generally available to Pro, Max, Ultra, and Team plans in more than 150 countries, removing the research waitlist.",
                "Duet is a proactive agent: it watches connected tools (email, calendar) and proposes or executes work without a prompt for every step.",
                "Team-wide enablement was scheduled for 17 December unless admins opt out earlier."
            ),
            "context": para(
                "Productivity agents graduated from demos to paid SKUs across the industry this quarter; Duet is Anthropic’s answer pitched as a “teammate,” not a chat box.",
                "Research preview feedback centered on notification fatigue and unfinished tasks—common failure modes for autonomous assistants."
            ),
            "technical": para(
                "Duet defaults to <strong>Claude Opus 5.5</strong> for long-horizon context and computer-use style tasks.",
                "Each user gets an isolated cloud computer/browser so jobs continue offline from the laptop.",
                "Users interact through one ongoing thread; standing rules (e.g., auto-post to a Slack channel) reduce approval prompts."
            ),
            "why_it_matters": para(
                "Knowledge work automation is shifting from copy/paste copilots to systems that maintain state across apps—raising integration and permissions questions.",
                "For regulated industries, always-on mail/calendar access will trigger data-processing reviews even if the UI feels consumer-grade."
            ),
            "critical_perspective": para(
                "Anthropic states Duet will not always ask before acting on scheduled tasks; misuse or mis-scoped rules could leak drafts or messages.",
                "EEA, UK, and Switzerland remain excluded at launch—regulatory alignment still gating rollout.",
                "Effectiveness claims from preview (fewer interruptions, more completed tasks) are not independent measurements."
            )
        }
    },
    {
        "id": "agent-race",
        "slug": "flagship-models-and-work-agents",
        "title": "GPT-6.3, Gemini agents, and Claude Duet converge on the same job: work partner",
        "deck": "Analysts frame December as a battle for the desktop—not just model scores—where approvals, integrations, and persistence matter as much as parameters.",
        "category": "general",
        "topic": "Industry",
        "tier": "major",
        "published_date": "2026-12-14",
        "image": {"url": "https://www.techtarget.com/favicon.ico", "alt": "", "credit": "TechTarget", "is_illustrative": False},
        "sources": [
            {"name": "TechTarget", "url": "https://www.techtarget.com/news/gpt-63-astra-gemini-agent-claude-duet-work-partner/877248/", "type": "journalism"}
        ],
        "body": {
            "essentials": para(
                "Coverage this week bundles OpenAI’s GPT-6.3 Astra launch with Anthropic’s Claude Duet GA and ongoing Google Gemini agent positioning.",
                "The storyline is less about a single winner on a leaderboard than which platform owns calendars, inboxes, and IDE sessions."
            ),
            "context": para(
                "After a year of copilots, buyers ask for measurable task completion and audit trails—not only drafting quality.",
                "Vendors respond with persistent reasoning APIs and standalone agent apps that keep running when the laptop sleeps."
            ),
            "technical": para(
                "Each stack combines a frontier model, tool connectors (mail, calendar, Slack, browsers), and policy layers for high-risk actions.",
                "Differentiation is shifting to orchestration latency, approval UX, and cross-app memory—not raw tokens/sec alone."
            ),
            "why_it_matters": para(
                "Procurement teams may soon standardize on agent platforms the way they standardized on suites—models become interchangeable components.",
                "Security teams must model non-human identities with OAuth to third-party SaaS at scale."
            ),
            "critical_perspective": para(
                "“Work partner” marketing outpaces published third-party task-completion studies; cite vendor demos cautiously.",
                "Multi-vendor sprawl (ChatGPT + Duet + Gemini) could recreate the fragmentation agents were meant to solve."
            )
        }
    },
    {
        "id": "healthcare-api",
        "slug": "gpt-63-astra-healthcare-configuration",
        "title": "OpenAI ships a healthcare-tuned Astra configuration alongside general 6.3",
        "deck": "Launch notes pair the general model with a named healthcare API config—signaling vertical packaging without a separate public paper this week.",
        "category": "general",
        "topic": "Infrastructure",
        "tier": "standard",
        "published_date": "2026-12-11",
        "image": None,
        "sources": [
            {"name": "SW Architect launch roundup", "url": "https://www.swarchitect.net/en/ai-launches-2026-12/", "type": "analysis"}
        ],
        "body": {
            "essentials": para(
                "API changelog summaries for 11 December mention <code>gpt-6.3-astra-healthcare</code> alongside the general 6.3 model.",
                "Details in public journalism this week focus on the core model; the healthcare config is noted but not deeply specified in secondary sources."
            ),
            "context": para(
                "Cloud providers increasingly sell regulated-industry bundles (logging, BAA, data residency) around the same weights.",
                "Clinicians remain skeptical of general chatbots without evaluation on local workflows—configs may embed policy prompts and tool restrictions."
            ),
            "technical": para(
                "Expect differences in system prompts, allowed tools, and logging—not necessarily distinct pre-training.",
                "Buyers should request model cards and eval summaries specific to the healthcare endpoint."
            ),
            "why_it_matters": para(
                "Hospitals exploring ambient documentation or triage assistants may trial a named endpoint rather than jailbreaking general chat.",
                "Pairs with this edition’s clinical guardrails research on judging multimodal outputs."
            ),
            "critical_perspective": para(
                "A configuration name is not FDA clearance or clinical validation.",
                "We did not locate a standalone OpenAI post dedicated solely to healthcare evals in this window—treat specifics as incomplete until primary docs are cited."
            ),
            "verification_notes": "Healthcare config details inferred from launch roundup; confirm against OpenAI primary changelog before citing metrics."
        }
    },
    {
        "id": "safety-63",
        "slug": "openai-expanded-safety-evals-gpt-63",
        "title": "OpenAI expands pre-release checks for GPT-6.3 amid industry security pressure",
        "deck": "The company reports broader safety evaluations before 6.3’s launch, with alignment scores similar to 6.2—while external researchers keep pushing for third-party probes.",
        "category": "general",
        "topic": "Policy & safety",
        "tier": "standard",
        "published_date": "2026-12-11",
        "image": None,
        "sources": [
            {"name": "CNBC", "url": "https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html", "type": "journalism"}
        ],
        "body": {
            "essentials": para(
                "OpenAI told reporters it ran expanded safety evaluations before shipping GPT-6.3 Astra.",
                "Reported alignment measurements were described as broadly in line with GPT-6.2 on internal suites."
            ),
            "context": para(
                "High-profile cybersecurity incidents and researcher warnings have intensified scrutiny of frontier model deployment cadence.",
                "Regulators and enterprise CISOs increasingly ask for evidence beyond vendor self-assessment."
            ),
            "technical": para(
                "Preparedness-style capability ratings (e.g., cyber, biology) were reported unchanged at critical/high tiers in independent launch analysis—not a downgrade, not a clearance.",
                "Persistent reasoning modes introduce new abuse surfaces (long-horizon tool chains) that static benchmarks may miss."
            ),
            "why_it_matters": para(
                "Faster release cycles plus agentic features compound risk if safety tooling only tracks chat toxicity scores.",
                "Buyers should map vendor evals to their own red-team scenarios (data exfiltration via agents, supply-chain plugins)."
            ),
            "critical_perspective": para(
                "Similar alignment scores do not prove robustness against adaptive attackers.",
                "Transparency reports rarely expose full eval suites or failure archives."
            )
        }
    },
    {
        "id": "persistent-reasoning",
        "slug": "persistent-reasoning-open-problems",
        "title": "Persistent reasoning modes target hours-long tasks—but costs and verification explode",
        "deck": "OpenAI and benchmark trackers highlight multi-hour math runs; independent cost-per-task figures show trades between depth and spend.",
        "category": "general",
        "topic": "Research & benchmarks",
        "tier": "standard",
        "published_date": "2026-12-12",
        "image": None,
        "sources": [
            {"name": "SW Architect", "url": "https://www.swarchitect.net/en/ai-launches-2026-12/", "type": "analysis"}
        ],
        "body": {
            "essentials": para(
                "GPT-6.3’s persistent reasoning beta aims to keep working a single problem for up to 24 hours.",
                "Launch materials cite high solve rates on open math research problem sets with multi-hour runtimes per item."
            ),
            "context": para(
                "Long-horizon reasoning is the API answer to agents that should not forget context every few minutes.",
                "Benchmark culture is splitting: headline solve rates vs operational cost per successful task."
            ),
            "technical": para(
                "Independent trackers report dramatically higher cost per task for persistent modes compared with standard chat—sometimes orders of magnitude on agentic GDP-style suites.",
                "SemiAnalysis-style agent benchmarks added persistent Codex runs mid-week with top-line percentages but triple-digit dollar costs per task in commentary."
            ),
            "why_it_matters": para(
                "Research labs may automate slow proofs; enterprises must budget agent compute as a recurring opex line.",
                "Reliability engineering (retries, checkpoints) becomes as important as model IQ."
            ),
            "critical_perspective": para(
                "Math research sets do not equal IT ticket resolution or clinical pathways.",
                "Public numbers mix vendor and third-party runs—compare only within the same harness."
            )
        }
    },
    {
        "id": "mapping-review",
        "slug": "healthcare-ai-systematic-reviews-mapping",
        "title": "Mapping review of 368 systematic reviews charts where clinical AI actually lands",
        "deck": "Peer-reviewed synthesis shows imaging-heavy domains, rising ethics reporting, and newer uses such as ambient documentation—through February 2026.",
        "category": "health",
        "topic": "Clinical practice",
        "tier": "major",
        "published_date": "2026-02-01",
        "image": {"url": "https://www.nature.com/static/images/favicons/nature/favicon-32x32.png", "alt": "", "credit": "Nature portfolio (illustrative)", "is_illustrative": True},
        "sources": [
            {"name": "Andersen et al. · Artificial Intelligence in Medicine", "url": "https://consensus.app/papers/details/w:c187c89e-c56c-459d-9db2-af0f2a3d3b0b/?utm_source=cursor", "type": "paper"}
        ],
        "body": {
            "essentials": para(
                "A 2026 mapping review screened systematic reviews through February 2026 and included <strong>368</strong> English-language syntheses on AI in healthcare practice.",
                "Publication volume climbed steadily, peaking in 2025.",
                "Authors report concentration in radiology, oncology, and critical care, with ethics discussed in roughly four out of five reviews."
            ),
            "context": para(
                "Practitioners drown in primary papers; mapping reviews reveal where evidence is redundant vs sparse.",
                "Regulators and hospital boards ask for “human-centered” or augmented-intelligence framing as chatbots enter wards."
            ),
            "technical": para(
                "Training data across reviews skews to imaging, EHR structured data, and labs (~68% combined).",
                "Wearables and ambient documentation appear as emerging data types after 2022.",
                "Application types remain diagnosis/prognosis/treatment heavy (>80%), with documentation assistance rising."
            ),
            "why_it_matters": para(
                "Investors funding another chest X-ray triage startup may be entering a saturated evidence lane.",
                "Compliance officers gain language linking privacy, bias, and explainability across specialties—useful for unified governance."
            ),
            "critical_perspective": para(
                "Mapping reviews inherit biases of their included reviews—not fresh prospective trials.",
                "Rapid LLM releases outpace systematic review cadence; this snapshot may undercount agentic tools from late 2026."
            )
        }
    },
    {
        "id": "pathology-mlops",
        "slug": "pathology-mlops-multimodal-trends",
        "title": "Pathology leaders outline MLOps and multimodal AI as the next operational layer",
        "deck": "A 2025 Modern Pathology review argues deployment—not architecture alone—determines whether AI survives contact with real labs.",
        "category": "health",
        "topic": "Medical imaging",
        "tier": "standard",
        "published_date": "2026-01-15",
        "image": None,
        "sources": [
            {"name": "Hanna et al. · Modern Pathology", "url": "https://consensus.app/papers/details/w:d2644274-b6c9-40f4-8fb9-d737ee64cea5/?utm_source=cursor", "type": "paper"}
        ],
        "body": {
            "essentials": para(
                "Review authors catalog how health systems move from pilot models to governed AI-ML toolchains in pathology and medicine.",
                "Emphasis includes MLOps for clinical settings, multimodal agents, and virtualized training environments."
            ),
            "context": para(
                "Digital pathology adoption created data liquidity; the bottleneck is validating models across scanners and sites.",
                "General-purpose VLMs tempt labs to skip domain-specific QA—this paper argues the opposite."
            ),
            "technical": para(
                "Discusses automated whole-slide image analysis, biomarker discovery pipelines, and integration with trial workflows.",
                "Highlights multiagent AI combining imaging, genomics, and structured EHR features."
            ),
            "why_it_matters": para(
                "Slides into the same week’s story about cloud agents: without MLOps, agents magnify error rates across instruments.",
                "Education/simulation modules may accelerate techs before live-patient deployment."
            ),
            "critical_perspective": para(
                "Narrative reviews prioritize trends; they are not randomized trials proving MLOps maturity scores predict outcomes.",
                "Multiagent hype may outrun interoperability standards in hospital IT."
            )
        }
    },
    {
        "id": "medic-ad",
        "slug": "medic-ad-clinical-vision-language",
        "title": "MEDIC-AD pushes medical VLMs toward clinically actionable outputs",
        "deck": "A 2026 arXiv preprint argues current medical vision–language models lack mechanisms that turn broad knowledge into lesion-aware, explainable decisions.",
        "category": "health",
        "topic": "Medical foundation models",
        "tier": "standard",
        "published_date": "2026-03-28",
        "image": {"url": "https://arxiv.org/static/browse/0.3.4/images/arxiv-logo-one-color-white.svg", "alt": "arXiv", "credit": "arXiv", "is_illustrative": False},
        "sources": [
            {"name": "Park et al. · arXiv:2603.27176", "url": "https://arxiv.org/abs/2603.27176", "type": "paper"}
        ],
        "body": {
            "essentials": para(
                "Authors propose <strong>MEDIC-AD</strong> to improve lesion detection, symptom tracking, and visual explainability in medical VLMs.",
                "Paper is a preprint on arXiv (cs.CV), not yet peer-reviewed at press time."
            ),
            "context": para(
                "General VLMs answer textbook questions well but omit spatial grounding radiologists require.",
                "Regulators evaluating CADe/CADx AI ask for traceable evidence maps—not chatty paragraphs."
            ),
            "technical": para(
                "The approach targets clinically actionable outputs rather than free-form captions alone.",
                "Readers should inspect the PDF for exact architectures, datasets, and metric tables—we summarize claims from the abstract-level availability in this digest window."
            ),
            "why_it_matters": para(
                "If medical VLMs converge on actionable structs (boxes, heatmaps, longitudinal tracks), they integrate easier with PACS and reporting systems.",
                "Connects to guardrail research on judging segmentations with language, not only Dice scores."
            ),
            "critical_perspective": para(
                "Abstract claims require full-paper scrutiny and external validation on multi-site imaging.",
                "Do not equate preprint metrics with regulatory-ready performance."
            )
        }
    },
    {
        "id": "medseg-r",
        "slug": "medseg-r-reasoning-segmentation",
        "title": "MedSeg-R uses multimodal LLMs for reasoning-driven medical segmentation",
        "deck": "Preprint explores segmentation triggered by complex clinical questions instead of manual prompts—bridging NLP and pixel labels.",
        "category": "health",
        "topic": "Vision-language models",
        "tier": "standard",
        "published_date": "2025-06-12",
        "image": None,
        "sources": [
            {"name": "Huang et al. · arXiv:2506.10465", "url": "https://arxiv.org/abs/2506.10465", "type": "paper"}
        ],
        "body": {
            "essentials": para(
                "<strong>MedSeg-R</strong> targets reasoning segmentation in medical imaging using multimodal LLMs, per arXiv cs.CV listing.",
                "Goal: move beyond operator-drawn prompts toward language that encodes clinical intent."
            ),
            "context": para(
                "Interactive segmentation tools still burden radiologists with clicks; language could encode findings and suspicions directly from reports.",
                "Rise of MLLMs revives decades-old aims of semantic image parsing—now with foundation-model backbones."
            ),
            "technical": para(
                "Expect a pipeline coupling visual encoders with LLM reasoning over clinical queries; see paper for architecture diagrams and benchmarks.",
                "Compare against classical nnU-Net / SAM-style pipelines on the datasets authors specify."
            ),
            "why_it_matters": para(
                "If language-conditioned segmentation is robust, it slots into reporting assistants and second-reader workflows.",
                "Failure modes include hallucinated structures—pairs with hallucination studies elsewhere this week."
            ),
            "critical_perspective": para(
                "Reasoning segmentation is early-stage; clinical deployment needs reader studies, not only public leaderboard IOU.",
                "Domain shift across modalities (CT vs pathology WSI) likely breaks naive transfer."
            )
        }
    },
    {
        "id": "hcr-guardrails",
        "slug": "hierarchical-clinical-reasoner-segmentation",
        "title": "Hierarchical Clinical Reasoner asks LLMs to judge segmentations clinicians would accept",
        "deck": "Work argues pixel-agreement metrics miss diagnostic utility—and prototypes language-mediated guardrails for medical image segmentation.",
        "category": "health",
        "topic": "Clinical decision support",
        "tier": "standard",
        "published_date": "2025-06-02",
        "image": None,
        "sources": [
            {"name": "Sheng et al. · arXiv:2506.01841", "url": "https://arxiv.org/abs/2506.01841", "type": "paper"}
        ],
        "body": {
            "essentials": para(
                "Authors introduce the <strong>Hierarchical Clinical Reasoner (HCR)</strong> framework to evaluate AI segmentations for clinical acceptability.",
                "Motivation: traditional overlap metrics can disagree with radiologist judgment on what matters for care."
            ),
            "context": para(
                "Regulatory submissions still lean on Dice scores; clinicians care about missed lesions and critical structures.",
                "LLMs are controversial judges—but may encode narrative criteria checklists if constrained."
            ),
            "technical": para(
                "HCR hierarchically scores outputs against clinically motivated criteria rather than a single thresholded IOU.",
                "Treat numerical results in the PDF as preliminary until independently reproduced."
            ),
            "why_it_matters": para(
                "Offers a pathway to align segmentation QA with downstream treatment planning, not leaderboard vanity.",
                "Relevant as vendors ship generic vision models into radiology workflows without site-specific tuning."
            ),
            "critical_perspective": para(
                "Using LLMs as judges risks new hallucination modes; human oversight remains mandatory.",
                "Hierarchy design embeds value judgments—teams must localize criteria per protocol."
            )
        }
    }
]

base = json.loads(OUT.read_text(encoding="utf-8"))
base["articles"] = articles
OUT.write_text(json.dumps(base, indent=2), encoding="utf-8")
print(f"Wrote {len(articles)} articles to {OUT}")