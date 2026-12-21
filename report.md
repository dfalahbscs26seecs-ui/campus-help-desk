# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

## 1. Design and Rationale
I designed a lightweight, modular help desk solution using fictional data only:
- **Web Page (`index.html` + `style.css`):** A single-page layout with clear reporting steps and an external stylesheet so it loads fast, stays easy to maintain, and works in any browser without extra frameworks.
- **Database (`devices_clean.csv` + `helpdesk.db` + `queries.sql`):** SQLite was chosen because it is serverless, file-based, and fits small lab inventories cleanly.
- **Backup Estimator (`backup_estimator.py`):** A CLI tool using input validation loops and clear formulas (`1 GB = 1024 MB`, `time = (total MB × 8) ÷ speed`). A low-space warning (80%+ usage) was developed on a separate Git branch (`feature-low-space-warning`), reviewed via Pull Request, and merged into `main`.

## 2. Web Server Evidence (200 and 404 Requests)
Both requests were captured in Chrome DevTools → **Network** tab with **Disable cache** enabled while running `python -m http.server 8000`.

- **200 OK Request (`localhost` and `style.css`):**  
  [network_200.png]

- **404 Not Found Request (`missing.html`):**  
  [network_404.png]

**Why 404 does not mean the server is down:**  
A `404 Not Found` response proves that the server **is running and reachable** because it actively replied to the browser. It only means the requested file or path (`missing.html`) does not exist on the server. If the server were down, the browser would fail to connect completely (e.g., `ERR_CONNECTION_REFUSED`).

## 3. Data Cleaning Decisions and SQL Query Results

### Cleaning Decisions (`devices_raw.csv` → `devices_clean.csv`)
1. **Removed extra spaces:** Changed ` desktop ` in `D202` to `Desktop`.
2. **Standardized capitalization:** Converted `desktop` → `Desktop`, `active` → `Active`, `LAPTOP` → `Laptop`, and `printer` → `Printer` for consistent filtering and grouping.
3. **Handled duplicate ID and missing value:** `D203` appeared twice for `Lab A`. The first row was complete (`Repair`), while the second row was a duplicate missing its `status`. I kept the complete row and removed the incomplete duplicate.

### SQL Query Results (`queries.sql`)
1. **Devices needing repair:**
   - `D203` — Printer — Lab A
   - `D206` — Desktop — Bilal
2. **Device count by status:**
   - `Active`: 3
   - `Repair`: 2
   - `Spare`: 1
3. **Active Laptops and Desktops:**
   - `D201` — Laptop — Ali
   - `D202` — Desktop — Sara
   - `D204` — Laptop — Hina

## 4. Backup Estimator Test Cases

| Case | Input | Predicted Result | Actual Result |
|---|---|---|---|
| **Normal** | Files: `3` (`500`, `1024`, `524` MB), Storage: `5` GB, Speed: `64` Mbps | Total: `2048.00 MB` (`2.00 GB`), Available: `5120.00 MB`, Time: `256.00 s` (`4.27 min`), Status: `FITS`, Remaining: `3072.00 MB` (`3.00 GB`) | Total: `2048.00 MB (2.00 GB)`, Available: `5120.00 MB (5.00 GB)`, Time: `256.00 seconds (4.27 minutes)`, Status: `FITS. Remaining space: 3072.00 MB (3.00 GB)` |
| **Invalid** | Number of files: `0` | Rejects `0`, prints error message, and re-prompts | `Error: Value must be greater than zero. Try again.` then re-prompted for number of files |

## 5. Cloud and Virtual Machine Plan

| Workload | Where to Run / Store | Service Model | Reason |
|---|---|---|---|
| Working local copy of `helpdesk.db`, scripts, and web files | **Local Lab PC** | On-premises | Fast offline access and direct control during lab hours |
| Off-site backup copy of cleaned CSV/database records | **Cloud Storage** (e.g., Google Drive) | **SaaS** | Easy backup, version history, and controlled sharing (view-only tested, then revoked) |
| Source code, branches, PR review, and collaboration | **GitHub** | **SaaS** | Tracks changes safely with branches and Pull Requests |
| Testing Linux command-line tools safely | **Local Virtual Machine** (VirtualBox/VMware with Ubuntu) | Local VM (or **IaaS** if hosted in the cloud) | Isolated sandbox; mistakes will not break the host lab OS |

*(Optional example of **PaaS**: deploying the help desk web page on a managed hosting platform without managing the underlying OS or server patches.)*

**Sharing test:** Uploaded the fictional `devices_clean.csv` file to Google Drive, shared it with **Viewer (view-only)** permission, and then removed the access.

### Risk Table
| Risk | How to Reduce It |
|---|---|
| Accidental deletion or overwriting of lab records | Keep automated backups in cloud storage with version history and restrict editing permissions |
| Unauthorized access to shared files | Apply least privilege (view-only by default), remove temporary access promptly, and never store real passwords |
| Misconfigurations while learning Linux commands | Practice inside an isolated VM and take snapshots before risky changes |

## 6. Problem Faced, Solution, and Future Improvement
- **Problem:** When pushing to GitHub, `git add` failed because Notepad saved the ignore file as `gitignore.txt` instead of `.gitignore`. Also, in DB Browser for SQLite, the `Execute SQL` tab was hidden in a narrow window layout.
- **Solution:** I renamed `gitignore.txt` to `.gitignore` using `ren gitignore.txt .gitignore` before committing, and enabled the SQL panel via **View → Execute SQL**.
- **Future Improvement:** Add a web form backed by SQLite so students can submit problem reports directly from the browser instead of sending emails, and add automated unit tests for `backup_estimator.py`.
