\# Vaigai Parcel Service (VPS)



\## Project Overview



Vaigai Parcel Service is a Python-based parcel management and billing application developed for the JRBA Section 2 Software Programmer Assessment.



The application manages parcel bookings, validates customer data, calculates delivery charges, tracks parcel status, finds shortest delivery routes and generates JSON reports.



\## Developer Details



\- Name: Chavi Kant R

\- Register Number: 711123244010

\- College Code: 2762

\- GitHub Username: chavikant

\- Programming Language: Python 3.12



\## Key Features



\- Binary search, merge sort and duplicate detection.

\- Shortest route calculation using Dijkstra's algorithm.

\- Standard, Express and Fragile parcel services.

\- Parcel validation and status tracking.

\- CSV booking processing and rejected row reporting.

\- JSON report generation.

\- Monthly billing, discounts and GST calculation.

\- Automated testing using pytest and GitHub Actions.



\## Installation



Clone the repository:



`git clone https://github.com/chavikant/jrba-programmer-711123244010.git`



Navigate to the project directory:



`cd jrba-programmer-711123244010`



Install the required dependencies:



`pip install -r requirements.txt`



\## Command-Line Usage



| Command | What it does | Exit codes |

|---|---|---|

| `python vps.py summary data/bookings.csv` | Displays valid bookings, rejected rows, total charges and service counts. | 0: Success, 1: Error |

| `python vps.py export data/bookings.csv out/report.json` | Exports valid bookings and rejected rows into a JSON report. | 0: Success, 1: Error |

| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest delivery route between two towns. Supports an optional --roads argument. | 0: Route found or unavailable, 1: Error |



\## Expected Summary Output



\- Valid bookings: 11

\- Rejected rows: 7

\- Total charge: Rs 2085

\- By service: express=4, fragile=3, standard=4



\## Project Files



| File | Description |

|---|---|

| algorithms.py | Searching, sorting and graph algorithms |

| models.py | Parcel classes and Hub management |

| vps.py | CSV processing and command-line interface |

| billing.py | Monthly billing calculations |

| bench.py | Search performance benchmarking |

| data/bookings.csv | Parcel booking dataset |

| data/roads.csv | Road network dataset |

| tests/test\_vps.py | Automated test cases |

| COMPLEXITY.md | Algorithm complexity analysis |

| BUGS.md | Billing bug documentation |

| requirements.txt | Python dependencies |

| .github/workflows/tests.yml | GitHub Actions workflow |



\## Testing



Run the automated tests using:



`python -m pytest -v`



Local testing result:



\- Total tests: 20

\- Passed: 20

\- Failed: 0



GitHub Actions has been configured. Remote execution is currently blocked by a GitHub account billing restriction.



\## AI Assistance



ChatGPT was used to assist with algorithm implementation, debugging, test case development and understanding Python concepts. AI-assisted code was reviewed and tested locally. Details of AI usage are recorded separately in the AI Log.



\## Conclusion



This project demonstrates practical Python programming, object-oriented programming, data structures, file handling, debugging, automated testing and version control using Git and GitHub.



