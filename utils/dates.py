from datetime import datetime
from dateutil.relativedelta import relativedelta

def get_date_range(date):
    """
    Calculates the date range for the next month based on a given date string.
    """
    f = datetime.strptime(date, "%Y-%m-%d")
    date_from = (f + relativedelta(months=1)).replace(day=1).date()
    date_to = ((f + relativedelta(months=2)).replace(day=1) - relativedelta(days=1)).date()
    
    return date_from, date_to
