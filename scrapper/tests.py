

from commons import Database
from datetime import datetime

from src.xkom import main_xkom
from src.morele import main_morele

def test_db():
    db = Database()
    # backend_daily_lowest_price backend_price

    # db.exec('delete from backend_price;', silent=False)
    # db.exec("INSERT INTO backend_price (product_id, brand_id, shop_id, price, url, full_name, timestamp) "\
    #     "VALUES (%s, %s, %s, %s, %s, %s, %s);", 
    #     ("rtx3090", "msi", "xkom", "1201", "a", "b", "2023-01-01 00:01"), silent=False)
    a = db.exec("SELECT * from backend_price where timestamp < NOW() - INTERVAL '7 days';", silent=False)
    [print(x) for x in a['data']]
    print(a["rowcount"])
test_db()

def test_shops():
    batch_timestamp = datetime.strptime('2023-01-13--22-31-38', '%Y-%m-%d--%H-%M-%S')

    main_xkom(batch_timestamp)
    main_morele(batch_timestamp)
# test_shops()