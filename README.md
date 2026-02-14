# Probability Theory & Mathematical Statistics Dashboard

An interactive educational dashboard for learning probability theory and mathematical statistics through visualization and hands-on exploration.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd visualize_stats_and_probability
```

### 2. Create a Virtual Environment (Recommended)

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Quick Start

```bash
streamlit run app.py
```

This will:

1. Start the Streamlit server
2. Open your default web browser automatically
3. Display the dashboard at `http://localhost:8501`

### Alternative: Specify Port

```bash
streamlit run app.py --server.port 8502
```

## Project Structure

```
visualize_stats_and_probability/
├── app.py                    # Main entry point (Home page)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
│
├── core/                     # Pure mathematical functions
│   ├── __init__.py
│   ├── combinatorics.py      # Permutations, combinations, variations
│   ├── probability.py        # Probability calculations
│   └── random_variables.py   # Random variable distributions
│
├── pages/                    # Streamlit multi-page navigation
│   ├── 1_Combinatorics.py
│   ├── 2_Basic_Probability.py
│   └── 3_Random_Variables.py
│
├── ui/                       # UI components for each module
│   ├── __init__.py
│   ├── combinatorics_ui.py
│   ├── probability_ui.py
│   └── random_variables_ui.py
│
├── utils/                    # Utility functions
│   └── __init__.py
│
└── plans/                    # Architecture documentation
    └── ARCHITECTURE.md
```

## Available Modules

| Module                 | Description                                                | Status       |
| ---------------------- | ---------------------------------------------------------- | ------------ |
| **Combinatorics**      | Factorials, permutations, combinations, variations         | ✅ Available |
| **Basic Probability**  | Event probability, conditional probability, Bayes' theorem | ✅ Available |
| **Random Variables**   | PMF, CDF, expected value, variance, distributions          | ✅ Available |
| **Math Statistics**    | Sample statistics, estimation methods                      | Coming Soon  |
| **Hypothesis Testing** | P-values, chi-squared tests, confidence intervals          | Coming Soon  |

## Features

- **Interactive Calculators**: Input parameters and see instant results
- **Step-by-Step Explanations**: Understand the math behind each calculation
- **Visual Representations**: Charts and graphs to illustrate concepts
- **Educational Content**: Learn through examples and explanations

## Technology Stack

- **[Streamlit](https://streamlit.io/)** - Web framework for rapid development
- **[NumPy](https://numpy.org/)** - Efficient numerical operations
- **[Plotly](https://plotly.com/)** - Interactive visualizations
- **[SciPy](https://scipy.org/)** - Statistical functions
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation
- **[SymPy](https://www.sympy.org/)** - Symbolic mathematics

## Troubleshooting

### Port Already in Use

If port 8501 is already in use, Streamlit will automatically try the next available port, or you can specify one:

```bash
streamlit run app.py --server.port 8502
```

### Module Not Found Error

Make sure you've activated your virtual environment and installed all dependencies:

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Streamlit Not Found

If you get "streamlit: command not found", try:

```bash
python -m streamlit run app.py
```

## License

This project is for educational purposes.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
