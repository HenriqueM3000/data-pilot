# Data Pilot

A sales dashboard in Python that you can also talk to: you ask a question in Portuguese, and an AI agent answers with metrics calculated by the code.

The project follows one rule: **Python does the math, the AI only explains it**. The model chooses which function to call, receives the result and writes the answer.

> **Language note:** the app interface, the dataset (column names and values) and the chat answers are in Portuguese. This README gives the English meaning where it helps.

![Dashboard with all categories, interface in Portuguese](prints/painel.png)

## What it does

The app has two menus:

- **Painel** (dashboard): total revenue, orders, average ticket and revenue per month, with a category filter.
- **Chat:** questions about the sales data, in Portuguese. The chat always uses the full dataset, so its numbers correspond to the dashboard with the category set to "Todas" (all).

Dashboard filtered by the "Eletrônicos" (electronics) category:

![Dashboard filtered by electronics, interface in Portuguese](prints/painel-filtro.png)

A real chat, in Portuguese. The user asks for the average revenue per customer, and the answer, R$ 6,951.24, matches the value calculated by the code:

![Chat answering a question about average revenue per customer, in Portuguese](prints/chat.png)

## Data

The data comes from a store's sales spreadsheet used in the bootcamp lessons. The file `data/sales.csv` has 500 orders from 2025. Its columns are in Portuguese:

| Column | Meaning |
| --- | --- |
| `pedido_id` | Order ID |
| `data` | Order date |
| `produto` | Product |
| `categoria` | Category |
| `cliente_id` | Customer ID |
| `cidade` | City |
| `canal` | Sales channel |
| `quantidade` | Quantity |
| `preco_unitario` | Unit price in Brazilian reais (R$) |
| `status` | `concluido` (completed) or `cancelado` (cancelled) |

The `pre_data.py` script converts the dates, changes the status to lowercase, creates the revenue column (named `recipe` in the code, quantity × unit price) and removes duplicates. It saves the result to `data/sales_prepared.csv`, with `;` as the separator and a comma as the decimal mark.

## How to run

You need Python 3 and an [OpenRouter](https://openrouter.ai/keys) key.

1. Clone the repository and enter the folder:

   ```bash
   git clone https://github.com/HenriqueM3000/data-pilot.git
   cd data-pilot
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv

   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1

   # Linux or macOS
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and replace `your_key_here` with your key:

   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env

   # Linux or macOS
   cp .env.example .env
   ```

   | Variable | Purpose |
   | --- | --- |
   | `OPENROUTER_API_KEY` | Your OpenRouter key. The app does not open without it. |
   | `OPENROUTER_MODEL` | Model used in the chat. The default is `openrouter/free`. |

5. Run the app:

   ```bash
   streamlit run app.py
   ```

The prepared file is already in the repository. To generate it again from the original spreadsheet, run `python pre_data.py`.

The free model has a usage limit and sometimes fails. If you change the model, check on OpenRouter that it supports tool calling.

## Tools the model can call

| Tool | What it calculates | Value for the full dataset |
| --- | --- | --- |
| `total_recipe` | Total revenue from completed orders | R$ 653,416.96 |
| `total_orders` | Number of completed orders | 295 |
| `average_ticket` | Total revenue ÷ completed orders | R$ 2,214.97 |
| `unique_customers` | Distinct customers with a completed order | 94 |
| `cancellation_rate` | Cancelled orders ÷ all orders | 41% |
| `average_revenue_per_customer` | Total revenue ÷ unique customers | R$ 6,951.24 |

The tool descriptions sent to the model are written in Portuguese, like the questions it receives.

## My improvement

I added a new metric: **average revenue per customer** (`average_revenue_per_customer`). The average ticket shows how much each order is worth; this metric shows how much each customer spent in total. The calculation is in `metrics.py`, and the tool the chat can call is in `llm.py`.

To try it, ask in Portuguese: "Qual é a receita média por cliente?" ("What is the average revenue per customer?")

## Project structure

```text
data-pilot/
├── app.py               # Streamlit dashboard and chat
├── llm.py               # tools and OpenRouter conversation
├── metrics.py           # one function per metric
├── pre_data.py          # data cleaning
├── requirements.txt
├── .env.example
├── data/
│   ├── sales.csv
│   └── sales_prepared.csv
└── prints/         # images used in this README
```
