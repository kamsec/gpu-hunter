
from datetime import datetime, timedelta, timezone
from commons import Database


current_batch_timestamp = datetime.strptime('2023-06-29--19-10-05', '%Y-%m-%d--%H-%M-%S').replace(tzinfo=timezone.utc)
db = Database()
with open('update_daily_lowest_price.sql', 'r') as f:
    update_daily_lowest_price_query = f.read()
    db.exec(update_daily_lowest_price_query.format(param1=datetime.strftime(current_batch_timestamp, '%Y-%m-%d %H:%M:%S')))