# LUMORA AI progress

- [x] Local PostgreSQL, Qdrant and Redis running in separate Compose volumes; PostgreSQL authenticated health check.
- [x] Local Ollama with Qwen 2.5 0.5B; actual streamed general-chat inference tested.
- [x] Initial local account registration, login, signed short-lived session, scoped persistent conversation history, and isolation test.
- [ ] Production authentication: rate limits, token rotation, session revocation, account status, role authorization, migrations, and security audit.
- [ ] Document ingestion, knowledge-base access control, embeddings, Qdrant indexing, retrieval, citations and evaluation.
- [ ] OpenAI provider, analytics, administration, multilingual UI, accessibility, advanced multimodal features and full deployment documentation.
- [ ] Automated frontend and browser end-to-end tests and full production readiness.

Local development only. Redis and Qdrant are localhost-bound without authentication. The small model can make errors and does not provide grounded answers. Do not expose this service publicly.

## Verified locally

- Frontend production build completed successfully.
- Automated integration test passed for registration, invalid login, logout, two-user conversation isolation, actual Ollama streaming, and persisted messages. Test accounts are removed after the test.
- Browser verification covered registration, streamed local-model response, reopening history after reload, and the theme toggle. A disposable browser account was removed afterwards.
- A 397 MB Qwen 2.5 0.5B model is installed for local development. It is not a validated knowledge model and can hallucinate.

## Security and functionality limits

Only USER accounts exist. There is no role-based authorization, refresh token rotation, revocation, brute-force rate limiting, CSRF audit, password recovery, or production security review. JWTs are currently four-hour HttpOnly SameSite cookies, and schema initialization currently uses CREATE TABLE rather than migrations. Conversation history is scoped by user. Qdrant and Redis have no authentication and must stay localhost-only. Stopping generation does not save a partial assistant response. The application is not production-ready.

## Model and document milestone

- [x] Downloaded Qwen 2.5 7B (4.7 GB model file). Ollama reported 4.8 GB loaded and 100% GPU on the 16 GB Apple M2 Pro.
- [x] Three simple arithmetic prompts returned 42: English 4.50 s cold, Korean 0.53 s warm, Uzbek 0.29 s warm. This is a smoke test, not a quality benchmark; language quality, memory pressure over time and realistic tasks remain unassessed.
- [x] Installed-model selector for allowlisted Ollama models. The existing 0.5B model remains selectable.
- [x] Added isolated PDF, DOCX, TXT, Markdown, CSV and XLSX extraction primitives, including basic signature and size checks. Two extraction tests passed; PDF extraction was not independently tested. These primitives are not yet exposed as uploads or connected to retrieval.
- [ ] Qwen 3B fallback is not installed or tested; no sustained memory-pressure test has been run.
- [ ] RAG, provider integration, document permissions and the other unchecked milestones remain incomplete.

Three tests passed after this milestone: two document extraction tests and the existing live-model chat/isolation test. The frontend production build passed, and the model selector was checked in the browser. No retrieval or citation accuracy has been measured.

## Workspace redesign

- [x] Redesigned light and dark chat workspace, collapsible sidebar, searchable date-grouped history, prompt suggestions, compact profile menu and model/provider indicator.
- [x] Added user-scoped persistent chat rename and pin actions. Existing chat streaming and authentication remain in use. Four automated tests passed, including cross-user rename/pin isolation and actual local chat inference.
- [x] Added Markdown tables, math rendering, syntax highlighting and response copy.
- [ ] Document upload, knowledge-base navigation, web search, image and voice input, response regeneration, feedback and citations are unavailable and clearly disabled. RAG, multilingual UI and multimodal integrations remain outstanding.
- Browser checks covered the redesigned workspace, suggestion prefill, sidebar collapse, model status and dark theme. A comprehensive mobile layout or all-feature browser test has not been completed.

## Private document search milestone

- [x] Private knowledge base creation, authenticated document upload, status list, extracted-text preview, semantic search, and vector-aware deletion are implemented in the local development prototype.
- [x] Local BGE-M3 multilingual embeddings are indexed in Qdrant collection `jaydari_bge_m3_v1` (1024 dimensions). Indexed points carry user, knowledge-base, and document identifiers; queries filter by user and knowledge base and recheck authorization and READY state in PostgreSQL.
- [x] A disposable test account uploaded a TXT file, indexed it, found it with English and Korean queries, verified a second user could not access or delete it, and confirmed deletion prevented subsequent retrieval. Five tests passed including chat, document, and isolation checks.
- [x] Frontend production build passed; browser navigation to the knowledge page was checked. The complete upload-and-search workflow was tested through the API, not through the browser.
- [ ] Grounded generation, citations, hybrid search, reranking, full multilingual evaluation, KB deletion, persistent background workers, robust restart recovery, upload hardening, workspace permissions and remaining requested features are not complete.
- Processing uses FastAPI in-process background tasks. A server shutdown can leave a document in PROCESSING; delete and re-upload it when needed. It is not a durable queue. Concurrent multi-process startup and production usage are not supported.
- Qdrant Python client 1.20.0 reports a compatibility warning with server 1.13.6. The operations in the integration test passed, but the version mismatch requires resolution before production use.
- PostgreSQL stores original uploaded file bytes and extracted text. Local Redis and Qdrant remain unauthenticated; the system is for localhost development and must not be exposed to an untrusted network.

## Lumora AI rebrand

- [x] Updated the visible product identity, metadata, icon, documentation, and model system identity to LUMORA AI. Existing database, Qdrant, Docker, cookie, and configuration identifiers remain unchanged for compatibility.
- [x] Production frontend build and five existing integration tests passed. Browser checks covered saved chat history and the new branding in both themes.
- [x] Added Markdown export of the currently open conversation; a browser download was verified.
- [ ] Remaining RAG, advanced integrations, durable document processing, and production security controls listed above remain incomplete.

## Grounded-chat prototype milestone

- [x] Chat accepts an optional user-owned knowledge base. BGE-M3 and Qdrant retrieve up to four chunks with owner/base filters; PostgreSQL rechecks ownership and document READY status before context is sent to the local model.
- [x] Retrieved source names, page/section metadata and excerpts are streamed to the UI and stored with assistant messages. The UI labels them as retrieved excerpts, not verified evidence for every claim. Deleting a document removes its saved source references, but prior generated chat text is retained and may quote the document.
- [x] With no indexed excerpts, the application returns an explicit no-evidence response. Retrieved documents are designated untrusted in the prompt; this is not a complete prompt-injection defense.
- [x] Six automated tests passed, including real Ollama streaming, two-user isolation, English/Korean retrieval, empty knowledge base, source persistence and document/vector deletion. The production frontend build passed; browser verification covered the knowledge-base selector, not the entire grounded conversation workflow.
- [ ] Source-to-claim citation correctness, open-source actions, hybrid retrieval, reranking, relevance thresholds, durable jobs, multilingual/unanswerable evaluation, production authentication/security and most advanced requested features remain incomplete. Retrieved excerpts may be irrelevant and the model can still hallucinate despite instructions.
- The Qdrant client/server compatibility warning remains unresolved. This prototype is localhost-only.

## Knowledge analysis interface

- [x] Knowledge Base separates Semantic Search from Ask AI. Search shortens excerpts, expands long passages, highlights literal query matches and labels similarity as relevance rather than confidence.
- [x] Qwen 2.5 7B can answer a question or run document-specific summary, explanation, extraction and database-structure prompts against up to four authorized retrieved chunks. The original file endpoint enforces ownership; PDF page references point to the original file.
- [x] File cards show type, size, processing state and page counts for PDFs processed after this update. Existing PDFs without stored page counts retain an unknown count.
- [x] Browser testing used an independent fictional PDF: upload, processing, page-one search result, an actual Qwen response and the document summary action worked. Seven automated tests passed, including PDF analysis and cross-user original-file access denial.
- [ ] Sources are verified as retrieved from the user's indexed document, not independently verified as supporting every generated claim. The model may hallucinate, and a summary based on four retrieved chunks is not a whole-document review. English was tested in the browser; Korean and Uzbek generated answers were not verified in this milestone.
- Background processing is still in-process and the Qdrant client/server compatibility warning remains. Production security and durable processing remain incomplete.

## Full-document analysis prototype

- [x] The Summarize document action maps all indexed text chunks in groups and recursively reduces intermediate summaries. It supports at most 100 chunks and refuses longer inputs rather than silently omitting text; scanned pages without extractable text remain unsupported. No claim is made that model summaries preserve every fact.
- [x] Targeted questions retain semantic retrieval. For both paths numeric source references are range-checked and grouped ranges are normalized; the UI links references to source excerpts and page numbers. This checks identifier provenance, not factual entailment or citation correctness.
- [x] Added authenticated embedded PDF preview, copy and Markdown export controls, compact expandable source cards, and schema-analysis instructions requesting structured tables and only documented relationships.
- [x] Browser testing uploaded a fictional PDF, generated a summary and followed a citation to its extracted page-one text. A six-page PDF integration test confirmed six indexed pages reached the map-and-reduce path. The frontend build passed.
- [ ] The local Qwen 2.5 7B model correctly summarized a simple PDF in English and Korean, but produced materially inaccurate Uzbek output during the same test. Multilingual quality is not established. Citation entailment, scanned PDF OCR, long-document scale, copy/export browser interaction, and all advanced integrations remain unverified or incomplete. The Qdrant client/server warning persists.
