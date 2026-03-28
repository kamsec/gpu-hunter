




from database import Database
db = Database()


# response = db.exec('drop table discord_notification_rules')


# with open('create_discord_notification_rules.sql', 'r') as f:
#     create_discord_notification_rules_query = f.read()
#     db.exec(create_discord_notification_rules_query)


response = db.exec('select timestamp from backend_price ORDER BY timestamp DESC LIMIT 1;')
latest_timestamp = response.data[0][0]

response = db.exec('select * from discord_notification_rules')
[print(x) for x in response.data]

response = db.exec(f"select * from backend_price where timestamp = '{latest_timestamp}' limit 50")
print(response.rowcount)
# [print(x) for x in response.data]


params = ['rtx4090', None, None, 200]

if params[3] != None:
    response = db.exec(f"""SELECT * FROM backend_price
                            WHERE product_id = %s
                            AND coalesce(brand_id = %s, true)
                            AND coalesce(shop_id = %s, true)
                            AND price >= %s""", params)
    if response.rowcount != 0:
        print('Nie mozna dodac - obecnie sa karty spełniające tą zasade. Sprawdź na gpu-hutner.pl')
else:
    response = db.exec(f"""SELECT price FROM backend_price
                        WHERE product_id = %s
                        AND coalesce(brand_id = %s, true)
                        AND coalesce(shop_id = %s, true) ORDER BY price ASC LIMIT 1""", params[:3])
    print(response.data[0][0])

# response = db.exec('select * from discord_notification_rules')
# [print(x) for x in response.data]
# print(response["data"][0])

# # todo
# notif from scrapper or cron
# prevent adding rule if price is higher than current price
