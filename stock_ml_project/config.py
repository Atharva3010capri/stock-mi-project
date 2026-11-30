"""
Central configuration. Tweak these to experiment.
"""
TICKER      = "AAPL"
START_DATE  = "2018-01-01"
END_DATE    = None           # None = today
TEST_SIZE   = 0.20           # last 20% of rows = test set
RANDOM_STATE = 42

DATA_DIR    = "data"
OUTPUT_DIR  = "outputs"
MODELS_DIR  = "outputs/models"
PLOTS_DIR   = "outputs/plots"