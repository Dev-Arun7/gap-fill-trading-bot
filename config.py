
# Position
POSITION_VALUE = 2000
MAX_TRADES_PER_DAY = 1

# Stop-loss
STOP_LOSS_ENABLED = True
STOP_LOSS_PERCENT = 0.2

# Target
TARGET_ENABLED = True
TARGET_PERCENT = 0.5

# Stock selection
STOCK_UNIVERSE = "NIFTY_50"

# MAX = select largest absolute gap
# RANGE = select largest absolute gap within the range
GAP_SELECTION_MODE = "MAX"

MIN_GAP_PERCENT = 0.8
MAX_GAP_PERCENT = 1.2

# Entry
ENTRY_TIME = "09:15"
MAX_ENTRY_DEVIATION_PERCENT = 0.1

# Missed entry
# NEXT = immediately check the next eligible stock
# WAIT = wait for the selected stock
# WAIT_THEN_NEXT = wait, then check the next stock
MISSED_ENTRY_MODE = "WAIT_THEN_NEXT"
WAIT_TIME_SECONDS = 15

# Order execution
ORDER_TYPE = "LIMIT"
