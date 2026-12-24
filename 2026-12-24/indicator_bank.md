# Indicator bank v0.1: 26 indicators, 2 per seat

## The bank

| ID | Indicator | Source | Question template | Next reading | Checked |
|---|---|---|---|---|---|
| **1a** | Annual global temperature | Copernicus | Will year Y be warmer than Y−1? | Jan 14, 2027 | ✅ |
| **1b** | Monthly temperature anomaly | Copernicus | Will month M exceed X°C above pre-industrial? | Monthly | ✅ |
| **2a** | Tropical primary forest loss | Global Forest Watch | Higher than last year? | Spring | ✅ |
| **2b** | Amazon deforestation | INPE PRODES | Above X km²? | Nov-Dec | ✅ |
| **3a** | Food Price Index | FAO | Higher than last month? | Jan 8, Feb 4 | ✅ |
| **3b** | Famine classification | IPC | New Phase 5 famine by date D? | Rolling | ✅  |
| **4a** | Doomsday Clock | Bulletin | Closer than X seconds? | Late Jan, confirm | ✅ |
| **4b** | Warheads in military stockpiles | SIPRI | Higher than last year? | ~June | ✅ |
| **5a** | Active state-based conflicts | UCDP | More than last year? | ~June | ✅ |
| **5b** | World military spending | SIPRI | Real growth above X%? | ~April | ✅ |
| **6a** | Terrorism deaths | Global Terrorism Index | Higher than last year? | ~February or March | ✅ |
| **6b** | Single attack with ≥100 deaths | ACLED | At least one by date D? | Rolling | ✅ |
| **7a** | AI task time horizon | METR | Any model above X hours by D? | Irregular | ✅ |
| **7b** | AI scheming incidents | Centre for Long-Term Resilience | Count above X in the next report? | Irregular | ✅ |
| **8a** | Annual AI incidents | AI Incident Database | Above X for year Y? | Annual | ✅ |
| **8b** | Monthly AI incidents | OECD monitor | Above X in month M? | Daily | ✅ |
| **9a** | Exploited vulnerabilities added | CISA KEV | Above X by D? | Rolling | ✅ |
| **9b** | Cyber outage, ≥1M people for ≥24h | National authority attribution | At least one by D? | Rolling | ✅ |
| **10a** | Outbreak attributed to a lab | WHO Outbreak News | At least one by D? | Rolling | ✅ |
| **10b** | Bioweapons treaty transparency reports | UNODA | More states than last year? | Annual | ✅ |
| **11a** | US human H5 cases | CDC | Total above X by D? | Rolling | ✅ |
| **11b** | Global health emergency declared | WHO | New declaration by D? | Rolling | ✅ |
| **12a** | US bank failures | FDIC | At least X in year Y? | Rolling | ✅ |
| **12b** | Euro-area systemic stress (CISS) | ECB | Above X on date D? | Frequent | ✅ |
| **13a** | Countries declining vs. improving | Freedom House | Decliners outnumber improvers? | ~Late February or March | ✅ |
| **13b** | Countries autocratizing | V-Dem | More than last year? | ~March | ✅ |

## Starting values from today's search
- **1b:** November 2026 was the first month on record above 2°C.
- **9a:** Cisco counts 366 additions through mid-December. CISA's underlying directive was revoked in June, so check whether the inclusion criteria changed before comparing years.
- **11a:** WHO reported 75 human cases as of Nov 4. Confirm the period and subtype covered.
- **12a:** One tracker lists 7 failures in 2026, the latest on Nov 27. Confirm with the FDIC.

## Weak spots 
- **7a, 7b:** irregular publication creates annulment risk.
- **6b, 9b, 10a:** attribution can be slow or disputed. Name the deciding source on each card.
- **10b:** measures transparency, not danger.