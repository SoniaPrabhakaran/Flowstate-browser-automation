

# FLOWSTATE — Browser Automation Showcase



**Turning business enquiries into organised, prioritised leads through browser automation.**



FLOWSTATE is a Python-based browser automation project that collects information from business enquiry pages, extracts relevant lead details, applies predefined prioritisation rules, and prepares follow-up email drafts for human review.



The project demonstrates how browser automation can reduce repetitive business development operations.



## Features



\- **Browser automation:** Connects to a Chrome browser using the Chrome DevTools Protocol (CDP).

\- **Information extraction:** Collects company, contact, email, service, budget, requirement, and timeline details.

\- **Lead prioritisation:** Applies transparent business rules to classify enquiries as HIGH or STANDARD priority.

\- **Follow-up drafting:** Prepares personalised email drafts based on extracted enquiry information.

\- **CSV reporting:** Generates a structured lead register.

\- **HTML dashboard:** Creates a visual summary of processed enquiries.



## How It Works



1\. Opens locally hosted business enquiry pages.

2\. Extracts relevant information from each page.

3\. Evaluates the budget and expected timeline.

4\. Assigns a lead priority.

5\. Generates follow-up email drafts.

6\. Exports the results into CSV, TXT, and HTML formats.



### Prioritisation Rules



The current demonstration uses predefined rules:



\- HIGH priority: Budget is at least 50,000 OR timeline is 30 days or less.

\- STANDARD priority: Neither condition is met.



These are configurable demonstration rules, not AI-generated decisions.



## Technology Stack



\- Python 3.13+

\- Browser Use

\- Chrome / Chromium

\- Chrome DevTools Protocol (CDP)

\- CSV

\- HTML and CSS

\- uv for dependency management



## Project Structure



```text

browser-ops-agent/

├── demo\_pages/

├── lead\_outputs/

├── src/

│   └── browser\_ops\_agent/

├── lead\_agent.py

├── test\_connection.py

├── pyproject.toml

├── uv.lock

├── .gitignore

└── README.md

```



## Getting Started



### Prerequisites



\- Python 3.13 or later

\- uv package manager

\- Google Chrome or compatible Chromium browser



### 1. Clone the repository



```bash

git clone https://github.com/YOUR\_USERNAME/YOUR\_REPOSITORY.git

cd YOUR\_REPOSITORY

```



### 2. Install dependencies



```bash

uv sync

```



### 3. Start Chrome with remote debugging



In PowerShell, launch Chrome with a dedicated demo profile:



```powershell

Start-Process chrome -ArgumentList @(

&#x20;   '--remote-debugging-port=9223',

&#x20;   "--user-data-dir=$env:TEMP\\flowstate-chrome"

)

```



The application connects to Chrome through port 9223.



### 4. Start the local demo server



Open another terminal in the project directory:



```bash

python -m http.server 8765 --directory demo\_pages

```



The demo enquiry pages will be available locally on port 8765.



### 5. Run FLOWSTATE



Open another terminal in the project directory:



```bash

uv run python lead\_agent.py

```



The agent processes the demonstration enquiries and generates the output files.



## Generated Outputs



The `lead\_outputs/` directory contains:



| File | Purpose |

|---|---|

| `lead\_register.csv` | Structured lead information and priorities |

| `follow\_up\_drafts.txt` | Prepared follow-up messages |

| `lead\_dashboard.html` | Visual lead operations dashboard |

| `showcase.html` | Additional demonstration dashboard |



Open the HTML dashboard in a browser to review the results.



## Important Notes



\- All included enquiry records are fictional demonstration data.

\- Lead prioritisation is based on predefined Python rules.

\- Follow-up messages are drafts only.

\- No emails are automatically sent.

\- The project does not connect to a real CRM or modify external business systems.

\- Chrome must be running with the required remote debugging port.



## Future Improvements



\- Configurable lead scoring rules.

\- CRM integration.

\- More robust structured data extraction.

\- Human approval workflows.

\- Automated scheduling of follow-ups.

\- Enhanced dashboard analytics.



## License



MIT License.




