# DT Assignment: Company Scraper & Probiotics Profiling

A lightweight **web scraper** that extracts structured company information from public websites, plus a **business analysis framework** for identifying probiotics companies at scale.

---

## 📋 Assignment Overview

This assignment demonstrates two core skills required at DT Fellowship:

1. **Task 1 - Scraper Execution:** Build a reliable tool that converts messy website data into clean, structured JSON
2. **Task 2 - Business Profiling:** Think like an analyst — classify companies into probiotics categories using a repeatable framework

This is **real work**: pharma companies need systems to identify suppliers/partners at scale. You're proving you can code it AND think about it strategically.

---

## 🎯 Task 1: Web Scraper

### Installation













### How to Run
















**Examples:**





### Output Format

Returns **JSON with 6 sections**:














### How It Works

1. **Input:** Takes a website URL
2. **Priority Pages:** Visits up to 10 key pages (/about, /products, /contact, /careers, etc.)
3. **Text Extraction:** Parses HTML, removes scripts/styles, extracts clean text
4. **Signal Detection:** Uses regex to find emails, phones; keyword matching for business type
5. **Output:** Structured JSON with 6 sections
6. **Logging:** Records all pages visited, errors, and limitations

### Key Features

✅ **Reliability** - Handles timeouts, 404s, connection errors gracefully  
✅ **No Hallucination** - Marks "Not found" instead of guessing  
✅ **Lightweight** - Max 10 pages per company, respects rate limits  
✅ **Respectful** - 1-second delays between requests (polite scraping)  
✅ **Same-domain only** - Won't follow external links  
✅ **Structured Output** - Clean JSON ready for decision-making  

### Limitations & Workarounds

| Limitation | Reason | Workaround |
|-----------|--------|-----------|
| JavaScript-heavy sites | Content loaded dynamically | Use Selenium for JS rendering |
| Login-required pages | Can't access private content | Skip or use authenticated sessions |
| Contact forms only | Emails not in HTML source | Check /robots.txt or run with Selenium |
| Rate limiting | Site blocks repeated requests | Use VPN or wait + retry |
| Phone regex noise | Picks up years/dates (e.g., "2025") | Manual validation for numbers |

### Demo Outputs

See `samples/` folder for two real-world examples:

#### Demo 1: Sanzyme Biologics
**URL:** https://www.sanzymebiologics.com  
**Output:** `samples/demo1_sanzyme.json`

**Results:**
- Pages crawled: 4
- Emails found: 2 (info@, careers@)
- Signals: Patents, R&D mentioned
- Social: LinkedIn, Facebook
- Target segments: Pharma, Food & Beverage, Agriculture
- **Classification: Probiotics-Focused ✓**

**Key Finding:** Clearly a probiotic strain manufacturer with 50+ years of expertise. Ready for pharma partnerships.

---

#### Demo 2: Unique Biotech
**URL:** https://www.uniquebiotech.com  
**Output:** `samples/demo2_uniquebiotech.json`

**Results:**
- Pages crawled: 7
- Emails found: 0 (behind contact form)
- Signals: Awards, GMP, ISO, Clinical Studies, R&D
- Social: Facebook, Twitter, Instagram
- Target segments: Healthcare, Pharma, Food, Agriculture, Animal Health
- **Classification: Probiotics-Focused ✓**

**Key Finding:** "Largest manufacturers of probiotics globally" with clinical validation, multi-segment presence, and strong B2B positioning. Higher contact priority.

---

### Code Quality

✓ **Clean Architecture** - Modular class-based design  
✓ **Error Handling** - Try-catch blocks for robustness  
✓ **Readable Naming** - Method names clearly describe function  
✓ **Logged Output** - Console feedback on scrape progress  
✓ **No Secrets** - No hardcoded credentials  

### File Structure












### Dependencies









---

## 📊 Task 2: Probiotics Profiling

**See `task2/PROFILING.md` for complete analysis.**

### Quick Summary

A **5-category framework** to evaluate if a company is "into probiotics":

1. **Product Presence** — Specific strains, CFU values, proprietary names (Score: +3)
2. **Scientific Depth** — Clinical studies, R&D teams, validation language (Score: +2)
3. **Regulatory Signals** — GMP, ISO, certifications, quality promises (Score: +2)
4. **Application Areas** — Food, Pharma, Supplement, Animal Health (Score: +4)
5. **Commercial Intent** — Probiotics as PRIMARY business focus (Score: +3)

**Total Score = 14 possible points**

### Classification Thresholds















### Real Example: Unique Biotech

| Category | Evidence | Score |
|----------|----------|-------|
| Product Presence | 5 named strains, ® marks | +3 |
| Scientific Depth | "Clinically proven", clinical studies | +2 |
| Regulatory | GMP + ISO certified | +2 |
| Applications | Food, Pharma, Supplement, Animal | +4 |
| Commercial Intent | 100% focus on probiotics | +3 |
| **TOTAL** | **Very High Credibility** | **14/14** |

**Classification: PROBIOTICS-FOCUSED ✓✓✓**

---

### Automation Workflow

**Manual Analysis:** 500 companies × 30 min each = 250 hours (6+ weeks)

**Automated:**
1. Run scraper on 500 URLs (parallel batch)
2. Extract signals and calculate scores
3. Apply classification logic
4. Output prioritized list in 2-3 hours

**Time Saved: 245 hours. That's the DT difference.**

---

## 🚀 How to Submit

### Folder Structure (What You Have)













