
from dataclasses import dataclass


@dataclass
class Rule:
    chip: str
    brand: str = None
    shop: str = None
    price: int = None

@dataclass
class ParsedInput:
    data: Rule
    success: bool


# r = Rule(price=1)
# r = ParsedInput(r, False)
# print(r.data.chip)

# print(ParsedInput((), False))

from database import Database
db = Database()
response = db.exec(f'SELECT id, chip, brand, shop, price FROM discord_notification_rules WHERE user_id = {688088890783039569}')
print(response)

rule_msg = f'Found {response["data"]} rules.\n'
for rule in response['data']:
    rule_msg = rule_msg + f"{rule[0]:<2} /add {' '.join(str(param) if param is not None else '' for param in rule[1:])}\n"

print(rule_msg)