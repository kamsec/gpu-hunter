
import os
import json
import asyncio
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

import discord
from discord.ext import commands
from psycopg2.errors import UniqueViolation

from database import Database
from logger import setup_logger
from listener import setup_server, start_server


DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
PRICE_BOT_HOST = os.getenv('PRICE_BOT_HOST')
PRICE_BOT_PORT = int(os.getenv('PRICE_BOT_PORT'))
PRICE_BOT_GUILD_ID = int(os.getenv('PRICE_BOT_GUILD_ID'))
PRICE_BOT_ADMIN_ID = int(os.getenv('PRICE_BOT_ADMIN_ID'))


with open('initial-data.json', 'r') as f:
    inital_data = json.load(f)

chips = [x["fields"]["chip"] for x in inital_data if x["model"] == "backend.product"]
brands = [x["fields"]["brand"] for x in inital_data if x["model"] == "backend.brand"]
shops = [x["fields"]["shop"] for x in inital_data if x["model"] == "backend.shop"]

log = setup_logger()
db = Database()

with open('create_discord_notification_rules.sql', 'r') as f:
    create_discord_notification_rules_query = f.read()
    db.exec(create_discord_notification_rules_query)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

welcome_message = """Witaj na serwerze gpu-hunter! :wave:
Jestem botem służącym do wysyłania powiadomień o spadkach cen.
"""

help_message = f"""Dostępne komendy:
```
/help - wyświetla pomoc
/list - wyświetla obecnie śledzone karty
/rule [karta] [producent] [sklep] [cena] - dodaje kartę do śledzenia
/remove [nr] - usuwa kartę ze śledzenia
/remove-all - usuwa wszystkie śledzone karty
```
Przykłady:
```
Komenda                           Warunek otrzymania powiadomienia:
/rule rx7600                      - gdy cena RX7600 spadnie o dowolną kwotę
/rule rtx3080 2800                - gdy cena RTX3080 spadnie do 2800zł lub niżej
/rule rx7900xtx gigabyte 4000     - gdy cena RX7900XTX marki GIGABYTE spadnie do 4000zł lub niżej
/rule rtx4060ti asus morele 1700  - gdy cena RTX4060Ti marki ASUS w sklepie morele spadnie do 1700zł lub niżej
/remove 2 3 5                     - usuwa zasady śledzenia nr 2 3 i 5
```
Karty:
```{' '.join(chips)}```
Producenci:
```{' '.join(brands)}```
Sklepy:
```{' '.join(shops)}```
Możesz ustawić maksymalnie 20 śledzonych kart.
"""


@dataclass
class ParsedInput:
    data: list
    success: bool
    error: Optional[str] = None


def parse_input_add(user_input):
    if len(user_input) < 1 or len(user_input) > 4:
        return ParsedInput((), False, 'Bład parametrów: ilość parametrów musi wynosić od 1 do 4')

    chip = [x for x in user_input if x in chips]
    if len(chip) != 1: return ParsedInput((), False, 'Bład parametru: chip')

    brand = [x for x in user_input if x in brands]
    if len(brand) < 0 or len(brand) > 1: return ParsedInput((), False, 'Bład parametru: producent')
    if len(brand) == 0: brand=[None]

    shop = [x for x in user_input if x in shops]
    if len(shop) < 0 or len(shop) > 1: return ParsedInput((), False, 'Bład parametru: sklep')
    if len(shop) == 0: shop=[None]

    price = [int(x) for x in user_input if x.isdigit()]
    if len(price) < 0 or len(price) > 1: return ParsedInput((), False, 'Bład parametru: cena')
    if len(price) == 0: price=[None]

    return ParsedInput(chip + brand + shop + price, True)


def get_notification_rules(author_id):
    try:
        db_response = db.exec(f"SELECT id, chip, brand, shop, price FROM discord_notification_rules WHERE user_id = {author_id} ORDER BY id ASC")
    except Exception as e:
        log.exception(e)
        return 'Error durign getting notification rules'
    response_msg = f'Liczba śledzonych kart: `{db_response.rowcount}`'
    if db_response.rowcount > 0:
        data_msg = ''
        for i, rule in enumerate(db_response.data, start=1):
            data_msg = data_msg + f"{i:<2} /rule {' '.join(str(param) if param is not None else '' for param in rule[1:]).replace('  ', ' ')}\n"
        response_msg = f'{response_msg}\n```{data_msg}```'
    return response_msg


notifs_query = """WITH latest_backend_price AS (
  SELECT *
  FROM backend_price
  WHERE timestamp = (
    SELECT timestamp
    FROM backend_price
    ORDER BY timestamp DESC
    LIMIT 1
  )
), ranked_backend_price AS (
  SELECT *,
         ROW_NUMBER() OVER (PARTITION BY product_id ORDER BY price) AS row_num
  FROM latest_backend_price
)
SELECT dnr.*, lbp.*
FROM discord_notification_rules AS dnr
JOIN ranked_backend_price AS lbp ON
  (dnr.chip = lbp.product_id OR dnr.chip IS NULL) AND
  (dnr.brand = lbp.brand_id OR dnr.brand IS NULL) AND
  (dnr.shop = lbp.shop_id OR dnr.shop IS NULL) AND
  (dnr.price >= lbp.price OR dnr.price IS NULL)
WHERE lbp.row_num = 1 ORDER BY dnr.user_name, dnr.id ASC;
"""

class DiscordBot(commands.Bot):
    def __init__(self, **options):
        super().__init__(command_prefix="/", help_command=None, **options)

        @self.command(name='help')
        async def cmd_help(ctx):
            await ctx.send(help_message)

        @self.command(name='list')
        async def cmd_list(ctx):
            response_msg = get_notification_rules(ctx.message.author.id)
            await ctx.send(response_msg)

        @self.command(name='rule')
        async def cmd_rule(ctx, *args):
            _rules_limit_per_user = 20

            parsed_input = parse_input_add(args)
            if parsed_input.success == False:
                return await ctx.send(parsed_input.error)

            try:
                response = db.exec(f"SELECT COUNT(*) FROM discord_notification_rules WHERE user_id = {ctx.message.author.id}")
            except Exception as e:
                log.exception(e)
                return await ctx.send('Nieznany błąd.')
            if response.data[0][0] >= _rules_limit_per_user:
                return await ctx.send(content=f'Nie mozna dodać, osiągnięto już limit 20 zasad śledzenia')

            params = parsed_input.data
            if params[3] != None:  # price
                try:
                    response = db.exec(f"""SELECT * FROM backend_price
                                        WHERE product_id = %s
                                        AND coalesce(brand_id = %s, true)
                                        AND coalesce(shop_id = %s, true)
                                        AND price <= %s ORDER BY price ASC LIMIT 1""", params)
                except Exception as e:
                    log.exception(e)
                    return await ctx.send('Nieznany błąd.')
                if response.rowcount != 0:
                    embed = discord.Embed()
                    embed.description = f"Sklep: {response.data[0][7]} Cena: {response.data[0][1]}zł\n[{response.data[0][2]}]({response.data[0][3]})"
                    return await ctx.send(content=f'Nie mozna dodać, są już karty o niższej cenie, np:\n', embed=embed)
            else:
                try:
                    response = db.exec(f"""SELECT price FROM backend_price
                                        WHERE product_id = %s
                                        AND coalesce(brand_id = %s, true)
                                        AND coalesce(shop_id = %s, true) ORDER BY price ASC LIMIT 1""", params[:3])
                except Exception as e:
                    log.exception(e)
                    return await ctx.send('Nieznany błąd.')
                current_lowest_price = int(response.data[0][0])
                params.pop()
                params.append(current_lowest_price - 1)

            extended_params = [ctx.message.author.id] + [str(ctx.message.author)] + params
            try:
                db.exec(f"INSERT INTO discord_notification_rules (user_id, user_name, chip, brand, shop, price) VALUES (%s, %s, %s, %s, %s, %s)", extended_params)
            except UniqueViolation as e:
                return await ctx.send('Podana zasada śledzenia już istnieje. Podaj inną')
            except Exception as e:
                log.exception(e)
                return await ctx.send('Nieznany błąd.')

            await ctx.send(f'Dodałem kartę {extended_params[2]} do śledzenia!')
            response_msg = get_notification_rules(ctx.message.author.id)
            await ctx.send(response_msg)

        @self.command(name='remove')
        async def cmd_remove(ctx, *args):
            if len(args) == 0:
                return await ctx.send('Podaj numery kart do usunięcia (numeracja z komendy /list)')
            try:
                db_response = db.exec(f"SELECT id, chip, brand, shop, price FROM discord_notification_rules WHERE user_id = {ctx.message.author.id} ORDER BY id ASC")
            except Exception as e:
                log.exception(e)
                return await ctx.send('Nieznany błąd')

            if db_response.rowcount == 0:
                return await ctx.send('Nie masz żadnych zasad sledzenia od usunięcia!')

            user_input = [int(x) for x in args if x.isdigit()]

            removed_ids = []
            for i, rule in enumerate(db_response.data, start=1):
                if i in user_input:
                    real_db_id = rule[0]
                    removed_ids.append(str(i))
                    try:
                        db_response = db.exec(f"DELETE FROM discord_notification_rules WHERE user_id = {ctx.message.author.id} AND id = {real_db_id}")
                    except Exception as e:
                        log.exception(e)
                        return await ctx.send('Nieznany błąd')
            await ctx.send(f'Usunąłem karty {" ".join(removed_ids)} ze śledzenia!')
            response_msg = get_notification_rules(ctx.message.author.id)
            await ctx.send(response_msg)

        @self.command(name='remove-all')
        async def cmd_remove(ctx):
            try:
                db.exec(f"DELETE FROM discord_notification_rules WHERE user_id = {ctx.message.author.id}")
            except Exception as e:
                log.exception(e)
                return await ctx.message.channel.send('Nieznany błąd')
            await ctx.message.channel.send(f'Usunąłem wszystkie karty ze śledzenia!')
            response_msg = get_notification_rules(ctx.message.author.id)
            await ctx.message.channel.send(response_msg)


        @self.command(name='debug')
        async def cmd_debug(ctx):
            if ctx.message.author.id != PRICE_BOT_ADMIN_ID:
                return await ctx.send('Nie masz uprawnień do tej komendy')
            try:
                db_response = db.exec(notifs_query)
            except Exception as e:
                log.exception(e)
                return await ctx.send('Nieznany błąd')
            if db_response.rowcount > 0:
                msg = '```'
                for row in db_response.data:
                    msg += f'rule: {row[2]} {row[3]} {row[4]} {row[5]} {row[6]} \n   match: {row[8]} {row[9]} {row[11]} {row[12]} {row[13]} {row[14]}\n'
                msg = msg + '```'
                return await ctx.send(msg)
            await ctx.send('Brak wyników')

        @self.command(name='logs')
        async def cmd_logs(ctx):
            if ctx.message.author.id != PRICE_BOT_ADMIN_ID:
                return await ctx.send('Nie masz uprawnień do tej komendy')
            db_response = db.exec('SELECT timestamp FROM backend_price ORDER BY timestamp DESC LIMIT 1;')
            last_timestamp = datetime.strftime(db_response.data[0][0], '%Y-%m-%d %H:%M:%S')
            db_response = db.exec(f"SELECT count(*) FROM backend_price WHERE timestamp = '{last_timestamp}';")
            log_msg = f'```Timestamp: {last_timestamp}    Scrapper rowcount: {db_response.data[0][0]}\n'
            for shop in shops:
                db_response = db.exec(f"SELECT count(*) FROM backend_price WHERE shop_id = '{shop}' AND timestamp = '{last_timestamp}';")
                log_msg += f'{shop}: {db_response.data[0][0]}\n'
            log_msg += '```'
            await ctx.send(log_msg)

    async def on_ready(self):
        print(f"Bot {self.user} is connected to server.")

    async def on_member_join(self, member):
        await member.send(welcome_message + help_message)

    async def on_message(self, message):
        if message.author == self.user:
            bot_response_first_line = message.content.split('\n')[0]
            log.info(f'{message.author}: {bot_response_first_line}')
            return
        if message.guild:
            return
        else:
            log.info(f'{message.author}: {message.content}')
            await self.process_commands(message)

    async def on_command_error(self, ctx, error):
        if isinstance(error, commands.CommandNotFound):
            await ctx.send('Nieznana komenda. Użyj /help żeby wyświetlić dostępne opcje')

    async def on_scrapper_trigger_received(self):
        log.info('Request received at /trigger endpoint')
        await self.broadcast_notifications()

    async def broadcast_notifications(self):
        @dataclass
        class NotifRuleMatch:
            rule_id: int
            rule_user_id: int
            rule_user_name: str
            rule_chip: str
            rule_brand: str
            rule_shop: str
            rule_price: int
            id: int
            price: int
            full_name: str
            url: str
            timestamp: str
            brand_id: str
            product_id: str
            shop_id: str
            row_num: str

        try:
            db_response = db.exec(notifs_query)
        except Exception as e:
            log.exception(e)
            return

        log.info(f'{db_response.rowcount} rules match.')
        if db_response.rowcount > 0:
            guild = self.guilds[0]
            assert guild.id == PRICE_BOT_GUILD_ID
            queue_user_id = None
            message_queue = []
            for row in db_response.data:
                data = NotifRuleMatch(*row)
                if queue_user_id == data.rule_user_id or queue_user_id == None:
                    message_queue.append(f"""/rule {data.rule_chip} {data.rule_brand if data.rule_brand else ""} {data.rule_shop if data.rule_shop else ""} {data.rule_price} - **{data.price}zł**\n[{data.full_name}]({data.url})""")
                    queue_user_id = data.rule_user_id
                else:
                    embed = discord.Embed()
                    embed.description = '\n'.join(message_queue)
                    member = guild.get_member(queue_user_id)
                    await member.send(content='Co najmniej jedna ze śledzonych kart jest dostępna w niższej cenie!', embed=embed)
                    log.info(f'Sent notification to {member.name}')
                    message_queue = []
                    message_queue.append(f"""/rule {data.rule_chip} {data.rule_brand if data.rule_brand else ""} {data.rule_shop if data.rule_shop else ""} {data.rule_price} - **{data.price}zł**\n[{data.full_name}]({data.url})""")
                    queue_user_id = data.rule_user_id
                    await asyncio.sleep(0.2)
            embed = discord.Embed()
            embed.description = '\n'.join(message_queue)
            member = guild.get_member(queue_user_id)
            await member.send('Co najmniej jedna ze śledzonych kart jest dostępna w niższej cenie!\n`Pamiętaj że wysłanie powiadomienia dla danej zasady śledzenia powoduje jej usunięcie.`', embed=embed)
            log.info(f'Sent notification to {member.name}')

            # removing rules
            for row in db_response.data:
                data = NotifRuleMatch(*row)
                try:
                    db_response = db.exec(f"DELETE FROM discord_notification_rules WHERE user_id = {data.rule_user_id} AND id = {data.rule_id}")
                except Exception as e:
                    log.exception(e)
        return

bot = DiscordBot(intents=intents)

async def start_bot(bot, token):
    await bot.start(token)

runner = setup_server(bot.dispatch, 'scrapper_trigger_received')

async def main():
    await asyncio.gather(
            start_bot(bot, DISCORD_TOKEN),
            start_server(runner, PRICE_BOT_HOST, PRICE_BOT_PORT),
        )

if __name__ == '__main__':
    asyncio.run(main())

